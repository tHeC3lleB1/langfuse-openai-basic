import requests
print("GET cloud.langfuse.com ...")
r = requests.get("https://cloud.langfuse.com/health", verify=r"C:\Temp\zscaler_root.pem")
print(r.status_code, r.text[:200])