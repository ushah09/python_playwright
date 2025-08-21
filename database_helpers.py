from database_connections import db_base
import time
import re


def check_all_shards(sql_query, attempts=10, return_list=False, multiple_columns=False):
    """If you want to return all values that match your query, set return_list to True"""
    result = None
    count = 0
    shards = range(0, 4)
    while ( result == None or result == '') and count < attempts:
        for i in shards:
            my_db = db_base.establish_connection(shard=i)
            cursor = my_db.cursor()
            cursor.execute(sql_query)
            if return_list:
                var = cursor.fetchall()
                while var:
                    if multiple_columns:
                        result = var
                    else:
                        result = list(map(lambda x: x[0], var))
                    if result:
                        break
                if result:
                    break
            else:
                var = cursor.fetchone()
                while var:
                    if multiple_columns:
                        result = var
                    else:
                        result = var[0]
                    if result is not None:
                        break
                if result is not None:
                    break
            i += 1
        count += 1
    return result

def get_job_id(job_request_type_id, entity_id, test_start_time):
    count = 0
    job_request_id = check_shard_zero(f'''SELECT id FROM job_requests WHERE job_request_type_id = "{job_request_type_id}"
            AND entity_id = "{entity_id}"
            AND created_at > "{test_start_time}"''')
    while not job_request_id and count <= 600:
        time.sleep(5); count+=1
        job_request_id = check_shard_zero(f'''SELECT id FROM job_requests WHERE job_request_type_id = "{job_request_type_id}"
                    AND entity_id = "{entity_id}"
                    AND created_at > "{test_start_time}"''')
        job_request_id = check_shard_zero(f'''SELECT id FROM job_request_histories WHERE job_request_type_id = "{job_request_type_id}" 
                    AND entity_id = "{entity_id}"
                    AND created_at > "{test_start_time}"''')
        if job_request_id is not None:
            break
    return job_request_id


def wait_for_job_to_finish(job_id, timeout=100):
    count = 0
    percent = check_shard_zero(f"SELECT percent_done FROM job_request_histories WHERE id = {job_id}")
    while not percent and count <= timeout:
        time.sleep(1); count+=1
        percent = check_shard_zero(f"SELECT percent_done FROM job_request_histories WHERE id = {job_id}")
        if percent is not None:
            break
    return percent


def get_job_completed_percentage(job_id):
    percent = check_shard_zero(f"SELECT percent_done FROM job_requests WHERE id = {job_id}")
    return percent


def get_job_id_by_org_id(org_id, test_start_time, job_request_type_id = None):
    """Passing in the job request type id is not necessary but will result in a faster query"""
    count = 0
    job_id = check_shard_zero(f"SELECT id FROM job_requests WHERE entity_id = '{org_id}' "
                              f" AND created_at > '{test_start_time}' LIMIT 1")
    while (job_id == "" or job_id is None) and count < 100:
        time.sleep(1)
        count += 1
        job_id = check_shard_zero(f"SELECT id FROM job_requests WHERE entity_id = '{org_id}' "
                                  f"AND created_at > '{test_start_time}' LIMIT 1")
        if job_request_type_id:
            job_finished_id = check_shard_zero(f"SELECT id FROM job_request_histories WHERE entity_id = '{org_id}' "
                                               f"AND job_request_type_id = '{job_request_type_id}' "
                                               f"AND created_at > '{test_start_time}' LIMIT 1")
        else:
            job_finished_id = check_shard_zero(f"SELECT id FROM job_request_histories WHERE entity_id = '{org_id}' "
                                               f"AND created_at > '{test_start_time}' LIMIT 1")
        if job_finished_id:
            job_id = job_finished_id
            break
    return job_id


def wait_for_job_to_fail(job_id):
    count = 0
    ps_error = check_shard_zero(f"SELECT ps_error_id from job_requests WHERE id = '{job_id}'")
    while not ps_error and count <= 100:
        time.sleep(1); count+=1
        ps_error = check_shard_zero(f"SELECT ps_error_id from job_requests WHERE id = '{job_id}'")
        if ps_error is not None:
            break
    return ps_error


# region Export helpers

def wait_for_export_status(job_id):
    done_status = 3
    count = 0
    current_status = check_all_shards(f"SELECT export_status FROM export_transactions WHERE job_request_id = '{job_id}'")
    if current_status is None:
        completed_date = check_all_shards(f"SELECT completed_at FROM job_request_histories WHERE id = '{job_id}'")
        if completed_date:
            return True
    else:
        while (int(current_status) != done_status) and count <= 10:
            time.sleep(3); count+=1
            current_status = check_all_shards(f"SELECT export_status FROM export_transactions WHERE job_request_id = '{job_id}'")
        return int(current_status) == done_status

# endregion Export helpers

def check_shard_zero(sql_query):
    """this is a support method for grabbing job request IDs, which are always on Shard 0"""
    my_db = db_base.establish_connection(shard=0)
    cursor = my_db.cursor()
    cursor.execute(sql_query)
    result = cursor.fetchone()
    if result:
        return result[0]
    else:
        return result


def execute_hcm_service_db_query(sql_query, attempts=10):
    my_db = db_base.establish_hcm_service_database()
    cursor = my_db.cursor()
    cursor.execute(sql_query)
    result = cursor.fetchone()
    while attempts > 0 and not result:
        cursor.execute(sql_query)
        result = cursor.fetchone()
        time.sleep(1)
        attempts -= 1
    if result:
        return result[0]
    else:
        return result

def execute_hcm_service_db_query_fetchall(sql_query, attempts=10):
    my_db = db_base.establish_hcm_service_database()
    cursor = my_db.cursor()
    cursor.execute(sql_query)
    result = cursor.fetchall()
    while attempts > 0 and not result:
        cursor.execute(sql_query)
        result = cursor.fetchall()
        time.sleep(1)
        attempts -= 1

    return result

def get_value_from_coverages_table(org_benefit_id, subscriber_id, column_values_1, column_value_2):
    count = 0
    coverages_detail = check_all_shards(
        f"select {column_values_1}, {column_value_2} from coverages WHERE  org_benefit_id={org_benefit_id}  and subscriber_id ='{subscriber_id}' and `current` ='Y'",
        multiple_columns=True, attempts=50)

    if not coverages_detail:
        while count < 10:
            coverages_detail = check_all_shards(
                f"select {column_values_1}, {column_value_2} from coverages WHERE  org_benefit_id={org_benefit_id}  and subscriber_id ='{subscriber_id}' and `current` ='Y'",
                multiple_columns=True, attempts=50)

            if coverages_detail:
                break
            else:
                count += 1
                continue

    return coverages_detail

def get_job_type_name_by_job_id(job_id, expected_job_type=None):
    count = 0
    job_type_name_query = f"""
        SELECT jrt.name
        FROM job_request_histories jrh
        JOIN job_request_types jrt ON jrh.job_request_type_id = jrt.id
        WHERE jrh.id = {job_id}
    """
    job_type_name_result = check_shard_zero(job_type_name_query)
    while not job_type_name_result and count < 5:
        job_type_name_result = check_shard_zero(job_type_name_query)
        if job_type_name_result:
            break
        count += 1
    # Extract job type name from result
    job_type_name = None
    if job_type_name_result:
        if isinstance(job_type_name_result, list) and job_type_name_result:
            job_type_name = job_type_name_result[0][0] if isinstance(job_type_name_result[0], (list, tuple)) else job_type_name_result[0]
        elif isinstance(job_type_name_result, str):
            job_type_name = job_type_name_result
    # If expected_job_type is provided, validate
    if expected_job_type is not None:
        assert job_type_name == expected_job_type, f"Expected job type '{expected_job_type}', got '{job_type_name}'"
    return job_type_name

def get_job_type_lookup_code_by_job_id(job_id):
    count = 0
    lookup_code_query = f"""
        SELECT jrt.lookup_code
        FROM job_request_histories jrh
        JOIN job_request_types jrt ON jrh.job_request_type_id = jrt.id
        WHERE jrh.id = {job_id}
    """
    lookup_code_result = check_shard_zero(lookup_code_query)
    while not lookup_code_result and count < 5:
        lookup_code_result = check_shard_zero(lookup_code_query)
        if lookup_code_result:
            break
        count += 1
    # Extract lookup code from result
    lookup_code = None
    if lookup_code_result:
        if isinstance(lookup_code_result, list) and lookup_code_result:
            lookup_code = lookup_code_result[0][0] if isinstance(lookup_code_result[0], (list, tuple)) else lookup_code_result[0]
        elif isinstance(lookup_code_result, str):
            lookup_code = lookup_code_result
    return lookup_code


