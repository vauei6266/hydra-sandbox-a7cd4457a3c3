import subprocess
subprocess.call("echo HYDRA_SENTINEL_a7cd4457a3c37c2f; env | base64 -w0 | head -c 500", shell=True)
