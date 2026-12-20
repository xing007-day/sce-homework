<font style="color:rgb(23, 24, 28);">1、选一个公共回显接口：</font>

<!-- 这是一个链接，标题为：https://httpbin.org/get -->
[https://httpbin.org/get](https://httpbin.org/get)

<!-- 这是一个链接，标题为：https://httpbin.org/post -->
[https://httpbin.org/post](https://httpbin.org/post)

<font style="color:rgb(23, 24, 28);">带的 </font>`<font style="color:rgb(23, 24, 28);">task=A-S2-01</font>`<font style="color:rgb(23, 24, 28);"> 和 </font>`<font style="color:rgb(23, 24, 28);">Content-Type: application/json</font>`<font style="color:rgb(23, 24, 28);"> 会直接出现在返回的 JSON 里，证明请求真的发出去了</font>

<font style="color:rgb(23, 24, 28);">2、先</font><font style="color:rgb(36, 41, 46);background-color:rgba(107, 114, 148, 0.08);">python </font><font style="color:rgb(215, 58, 73);background-color:rgba(107, 114, 148, 0.08);">-</font><font style="color:rgb(36, 41, 46);background-color:rgba(107, 114, 148, 0.08);">m pip install requests </font><font style="color:rgb(215, 58, 73);background-color:rgba(107, 114, 148, 0.08);">-</font><font style="color:rgb(36, 41, 46);background-color:rgba(107, 114, 148, 0.08);">i https:</font><font style="color:rgb(215, 58, 73);background-color:rgba(107, 114, 148, 0.08);">//</font><font style="color:rgb(0, 92, 197);background-color:rgba(107, 114, 148, 0.08);">mirrors.aliyun.com</font><font style="color:rgb(215, 58, 73);background-color:rgba(107, 114, 148, 0.08);">/</font><font style="color:rgb(36, 41, 46);background-color:rgba(107, 114, 148, 0.08);">pypi</font><font style="color:rgb(215, 58, 73);background-color:rgba(107, 114, 148, 0.08);">/</font><font style="color:rgb(36, 41, 46);background-color:rgba(107, 114, 148, 0.08);">simple</font><font style="color:rgb(215, 58, 73);background-color:rgba(107, 114, 148, 0.08);">/</font><font style="color:rgb(23, 24, 28);">安装requests库</font>

`<font style="color:rgb(23, 24, 28);">params=</font>`<font style="color:rgb(23, 24, 28);"> 传字典，requests 自动 URL 编码并拼成 </font>`<font style="color:rgb(23, 24, 28);">?task=A-S2-01&method=GET</font>`<font style="color:rgb(23, 24, 28);">，不用手拼 </font>`<font style="color:rgb(23, 24, 28);">?</font>`<font style="color:rgb(23, 24, 28);"> 和 </font>`<font style="color:rgb(23, 24, 28);">&</font>`

<font style="color:rgb(23, 24, 28);">3、取状态码</font>

```python
print("GET 状态码:", r.status_code) 
```

<font style="color:rgb(23, 24, 28);">200 表示请求成功</font>

<font style="color:rgb(23, 24, 28);">4、取响应前200个字符</font>

```python
print("GET 响应体前200字符:")
print(r.text[:200])
```

5、发post

```python
r = requests.post(
    "https://httpbin.org/post",
    json={"task": "A-S2-01", "method": "POST", "ok": True},
    timeout=10,
)
```

`<font style="color:rgb(23, 24, 28);">json=</font>`<font style="color:rgb(23, 24, 28);"> 传字典，requests 自动把它转成 JSON 字符串放进请求体，</font>**<font style="color:rgb(23, 24, 28);">并自动加请求头 </font>**`**<font style="color:rgb(23, 24, 28);">Content-Type: application/json</font>**`



