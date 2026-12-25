**查看IP**

输入ip a 回车，找到 eth0 下的 inet 192.168.133.128/24 ，记下扫描机的IP。

<font style="color:#000000;background-color:rgb(251, 253, 251);">启动靶机，查看它的 IP：</font>

<font style="color:#000000;background-color:rgb(251, 253, 251);">Windows靶机输入 ipconfig ，查看IPv4地址（确认两者前三位相同）</font>

**<font style="color:#000000;background-color:rgb(251, 253, 251);">1、ping确认连同</font>**

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798186095400-0467c1c7-1e65-417f-a1e5-8eb1f81632c3.png)

<font style="color:#000000;background-color:rgb(251, 253, 251);">2、默认扫描</font>

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798186105072-fb775714-1ac7-4e7a-87a8-94d44b721cf6.png)

<font style="color:#000000;background-color:rgb(251, 253, 251);">3、全端口扫描</font>

```bash
nmap -p- -T4 --min-rate 1000 192.168.133.1
```

-p- 扫描所有的端口；-T4 使用较快的扫描速； --min--rate 1000 每秒至少发送1000个数据包



4、探测服务版本可脚本

<font style="color:#000000;background-color:rgb(251, 253, 251);">把前两步扫出的开放端口用逗号拼起来填进 -p </font>

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798186130503-ae37400d-2272-48ed-8d00-dda22bf9e3d5.png)<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798186125943-95faca54-49e4-4c59-99cc-062d621e9cd9.png)

<font style="color:#000000;background-color:rgb(251, 253, 251);">5、在靶机上核对是哪个进程在监听</font>

<font style="color:#000000;background-color:rgb(251, 253, 251);">11434端口正在监听，PID是5484</font>

```bash
sudo ss -tulnp，查看 :22 对应 users:
netstat -ano | findstr :11434，得到 PID
tasklist | findstr 5484  //查出PID 5484对应的程序名
```

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798186144880-60dafa93-7ed0-4d85-912d-8e00811806fc.png)<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798186145089-baf3986d-df00-415f-bb06-93737ff2f002.png)

