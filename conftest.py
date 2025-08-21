import os

import pytest

from playwright.sync_api import sync_playwright

import platform

import subprocess


ROOT_PATH = os.path.dirname(os.path.abspath(__file__))
@pytest.fixture(scope='session', autouse=True)
def project_root() -> str:
    return os.path.dirname(os.path.abspath(__file__))

def get_screen_size():
    """Auto-detect screen resolution based on OS."""

    system = platform.system()

    if system == "Darwin":  # macOS

        try:

            output = subprocess.check_output(

                "system_profiler SPDisplaysDataType", shell=True

            ).decode()

            for line in output.splitlines():

                if "Resolution" in line:
                    parts = line.strip().split(":")[-1].strip().split(" x ")

                    return int(parts[0]), int(parts[1])

        except Exception:

            return 1920, 1080  # fallback

    elif system == "Windows":

        try:

            from ctypes import windll

            user32 = windll.user32

            return user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)

        except Exception:

            return 1920, 1080  # fallback

    else:  # Linux

        try:

            output = subprocess.check_output(

                "xdpyinfo | grep dimensions", shell=True

            ).decode()

            dimensions = output.split()[1].split("x")

            return int(dimensions[0]), int(dimensions[1])

        except Exception:

            return 1920, 1080  # fallback


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance):
    browser = playwright_instance.chromium.launch(headless=False)

    yield browser

    browser.close()


@pytest.fixture(scope="function")
def context(browser):
    width, height = get_screen_size()

    context = browser.new_context(

        viewport={"width": width, "height": height}

    )

    yield context

    context.close()


@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()

    yield page

    page.close()
