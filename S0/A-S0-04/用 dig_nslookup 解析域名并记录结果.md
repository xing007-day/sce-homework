<font style="color:#000000;background-color:rgb(251, 253, 251);">1、</font>`<font style="color:#000000;background-color:rgb(232, 240, 227) !important;">nslookup 域名</font>`<font style="color:#000000;background-color:rgb(251, 253, 251);"> 是最简单写法：不指定服务器时，自动用本机系统配置的 DNS 查询；不加参数会默认同时查 A（IPv4）和 AAAA（IPv6）</font>

<font style="color:#000000;background-color:rgb(251, 253, 251);">2、dig 默认只查 </font>**<font style="color:#000000;background-color:rgb(251, 253, 251);">A 记录</font>**<font style="color:#000000;background-color:rgb(251, 253, 251);">（IPv4），且会打印完整报文解析（QUESTION / ANSWER / 统计尾部），适合用来“证明这是真实 dig 输出”。</font>

<font style="color:#000000;background-color:rgb(251, 253, 251);">3、</font>

```bash
for d in baidu.com example.com qq.com; do echo "==== $d ===="; dig "$d" +noall +answer; done
```

dig "$d" +noall +answer：查询当前域名，只显示回答部分，隐藏标题，状态，权威服务器等额外信息

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1797830887611-9ff8b6d5-2640-4e2e-aef6-285c46f57b91.png)<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1797830887778-8f62044b-a88c-4b37-bf39-44fef8ab3aa0.png)<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1797830887767-8a4949a0-347d-40fd-9e6c-97c09042d2c1.png)

