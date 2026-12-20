import requests
# GET 请求：把参数拼在 URL 后面
r = requests.get("https://httpbin.org/get", params={"task": "A-S2-01", "method": "GET"}, timeout=10)
print("GET 状态码:", r.status_code)
print("GET 响应体前200字符:")
print(r.text[:200])

# POST 请求：把数据放在 JSON 请求体里
r = requests.post("https://httpbin.org/post", json={"task": "A-S2-01", "method": "POST", "ok": True}, timeout=10)
print("POST 状态码:", r.status_code)
print("POST 响应体前200字符:")
print(r.text[:200])