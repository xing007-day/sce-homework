**目的：让客户端和服务器在传数据之前，互相确认"我能发、你能收；你能发、我能收"，并同步双方各自的初始序列号 ISN，再协商 MSS/窗口缩放等参数，然后才进入 ESTABLISHED 状态传数据。**

1、打开 Wireshark.exe，在欢迎页接口列表双击 WLAN 2，WLAN 2 是当前上网网卡（IP 172.20.10.3）

2、看到工具栏显示正在抓包（可用捕获过滤器填 tcp port 80 减少杂包）

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798014474583-f7c643f8-8570-45ef-8998-f8f901165e34.png)

3、按 Win + R → 输入 cmd → 回车 → 执行 curl -I <!-- 这是一个链接，标题为：http://example.com -->
[http://example.com](http://example.com)（必须产生 TCP 流量；不要用ping，ping 是 ICMP，没有 TCP 握手）

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798014485538-41092391-0c8a-430a-ad8e-29c03b784eb0.png)

4、回 Wireshark 点左上红色方块停止

5、显示过滤器输入 tcp.flags → 找同一对端口的三行 [SYN] → [SYN, ACK] → [ACK]

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798014497260-30861f71-45df-4983-8275-2f2d75b6e154.png)

6、展开下方 Transmission Control Protocol → Flags

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798014505889-888662ee-59e6-4d61-bf42-01ce321b2d2d.png)

** **

```plain
方向	                                              Flags（值）	 相对序号	      窗口/选项                                 作用
客户端 172.20.10.3:61467 → 服务器 180.76.76.200:80	SYN（0x0002）	 Seq=0	   Win=65535，MSS=1460，WS=256，SACK_PERM=1	客户端发起连接：告知自己的初始序列号 ISN（这里显示的是相对值 0）、接收窗口 65535、最大报文段 1460 字节、窗口缩放因子 256（2^8）、支持 SACK 选择性确认

服务器 → 客户端	SYN, ACK（0x0012）	Seq=0，Ack=1	Win=8192，MSS=1380，WS=32，SACK_PERM=1	服务器同意建连：Ack=1 表示确认了客户端的 SYN（期望下一个序号 x+1=1），同时通告自己的 ISN（相对 0）、窗口和参数

客户端 → 服务器	ACK（0x0010）	Seq=1，Ack=1，Len=0	Win=65280	客户端确认服务器的 SYN（Ack=1 = 服务器 ISN+1），握手完成，双方进入 ESTABLISHED；这一行没有选项、没有数据（长度 54 字节 = 14 以太网 + 20 IP + 20 TCP）
```

