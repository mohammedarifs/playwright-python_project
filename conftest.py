import base64
import logging
import os
from encodings import utf_8
from idlelib import browser
from pathlib import Path

import dotenv
from playwright.sync_api import  sync_playwright,Page,Browser, expect  # fixture
import pytest

from sauseproject.utils import decode_data


@pytest.fixture(scope="session")
# @pytest.mark.parametrize("browser_name", ["chromium", "firefox", "webkit"])
def setup():
        with sync_playwright() as playwright:
                browser = playwright.chromium.launch(headless=False)
                context = browser.new_context()
                context.tracing.start(screenshots=True, snapshots=True, sources=True)
                page = context.new_page()
                print("create a page")
                yield page
                trace_path = f"custom_traces/{request.node.name}_trace.zip"
                context.tracing.stop(path=trace_path)
                # browser = getattr(playwright, "chromium").launch(headless=False)
                # context=browser.new_context()
                # page = context.new_page()
                # yield page
                # trace_path = f"custom_traces/{request.node.name}_trace.zip"
                # context.tracing.stop(path=trace_path)
                # browser.close()


@pytest.fixture(scope="session")
def load_data():
        env_file = Path(__file__).resolve().parent / "sauseproject" / "testdata" / "qa.env"
        if not env_file.is_file():
                raise FileNotFoundError(f"Environment data file not found: {env_file}")
        dotenv.load_dotenv(env_file)
        print(os.environ)
        for key,value in os.environ.items():
                try:
                        decode_value = decode_data(value)
                        os.environ[key] = decode_value
                except Exception:
                        os.environ[key] = value

# @pytest.fixture(scope="session")
# def logger():
#         logger = logging.getLogger("sauseproject")
#         logger.basicConfig(level=logging.DEBUG)
#         return logger


# load_data()
# print(os.environ)
# env_file = Path(__file__).resolve().parent / "sauseproject" / "testdata" / "qa.env"
# with open(env_file,encoding='utf-8') as f:
#         print(f.readlines())


from dotenv import dotenv_values


def load_and_decode_env():
    # 1. Read key-value pairs into a dictionary without loading into os.environ yet
    filepath = Path(__file__).resolve().parent / "sauseproject" / "testdata" / "qa.env"
    raw_env = dotenv_values(filepath)
    print(os.environ)
    for key, value in raw_env.items():
        if value is not None:
            try:
                # 2. Decode the Base64 value
                decoded_bytes = base64.b64decode(value)
                decoded_value = decoded_bytes.decode("utf-8")

                # 3. Load the decoded value into the environment
                os.environ[key] = decoded_value
            except Exception:
                # Fallback: if a value wasn't Base64 encoded, load it as-is
                os.environ[key] = value


# Run the custom loader
# load_and_decode_env()
# print(os.environ)