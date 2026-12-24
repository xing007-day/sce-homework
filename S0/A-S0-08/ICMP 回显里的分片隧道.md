**一、题目分析**

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798090243417-343a8088-4d1e-4474-b328-d0c828ff25a4.png)

<font style="color:rgb(23, 24, 28);">3 条 ICMP 载荷，每条 12 字节，共 </font>**<font style="color:rgb(23, 24, 28);">36 字节</font>**<font style="color:rgb(23, 24, 28);">密文。</font>

<font style="color:rgb(23, 24, 28);">提示：载荷被</font>**<font style="color:rgb(23, 24, 28);">重复 ASCII 密钥 XOR</font>**

**<font style="color:rgb(23, 24, 28);"></font>**

**<font style="color:rgb(23, 24, 28);">二、解题过程</font>**

<font style="color:rgb(23, 24, 28);">1、拼接密文</font>

```plain
330e151831000d193a5f411c 6b4a3b520f1d5f491b2f5a07 3d2369150a0d3f1632011150
```

十六进制字符需要转换成一个字节（HEX解码）<font style="color:rgb(23, 24, 28);">爆破重复密钥，结果都是乱码，说明明文不是普通文本</font>

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798090649359-0c44c6ef-165b-460a-bf5c-ae643d25505e.png)

<font style="color:rgb(23, 24, 28);">观察第一行开头 </font>`<font style="color:rgb(23, 24, 28);">33 0e 15 18</font>`<font style="color:rgb(23, 24, 28);">，尝试用 Base64 常见前缀当已知明文：</font>  
<font style="color:rgb(23, 24, 28);">Base64 的 </font>`<font style="color:rgb(23, 24, 28);">"fla"</font>`<font style="color:rgb(23, 24, 28);"> = </font>`<font style="color:rgb(23, 24, 28);">"Zmxh"</font>`<font style="color:rgb(23, 24, 28);">逐字节反推：</font>

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798091395825-2e5bd26f-1956-4c03-b7c0-5d9fad41146e.png)

<font style="color:rgb(23, 24, 28);">2、推出密钥</font>

**<font style="color:rgb(23, 24, 28);">密文=明文 XOR 密钥</font>**

**<font style="color:rgb(23, 24, 28);">密钥=密文 XOR 明文</font>**

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798091814775-0237ca28-594e-4e95-9eaa-eaa3da89aa37.png)<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798091815019-d847bbe5-16d6-4783-99f1-a86dbb040567.png)

| 密文 | 猜测明文 | XOR得密钥 |
| --- | --- | --- |
| <font style="color:rgb(23, 24, 28);">0x33</font> | z | i |
| <font style="color:rgb(23, 24, 28);">0x0e</font> | m | c |
| <font style="color:rgb(23, 24, 28);">0x15</font> | x | m |
| <font style="color:rgb(23, 24, 28);">0x18</font> | h | p |
| <font style="color:rgb(23, 24, 28);">0x31</font> | z | k |
| <font style="color:rgb(23, 24, 28);">0x00</font> | 3 | 3 |
| <font style="color:rgb(23, 24, 28);">0x0d</font> | t | y |


<font style="color:rgb(23, 24, 28);">得到重复密钥：icmpk3y（典型的leet写法：icmp+k3y）长度为7</font>

<font style="color:rgb(23, 24, 28);"></font>

<font style="color:rgb(23, 24, 28);">3、XOR 解密 → Base64 解码得flag</font>

<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798092638744-fe4e92ef-4b31-4abd-9d8a-af5c557c06c5.png)<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798092632860-529372a9-d572-4555-b217-2ee6a517bb7b.png)

<font style="color:rgb(23, 24, 28);"></font>

**<font style="color:rgb(23, 24, 28);">三、总结</font>**

<font style="color:rgb(23, 24, 28);">本题为两层编码：</font>`<font style="color:rgb(23, 24, 28);">flag{}</font>`<font style="color:rgb(23, 24, 28);"> → Base64（</font>`<font style="color:rgb(23, 24, 28);">ZmxhZ3...</font>`<font style="color:rgb(23, 24, 28);">）→ 用 </font>`<font style="color:rgb(23, 24, 28);">icmpk3y</font>`<font style="color:rgb(23, 24, 28);"> 循环 XOR 得到 ICMP 载荷密文。  
</font><font style="color:rgb(23, 24, 28);">破题点是把「重复 ASCII 密钥 XOR」与「Base64 前缀 </font>`<font style="color:rgb(23, 24, 28);">Zmxh</font>`<font style="color:rgb(23, 24, 28);">」结合，用已知明文反推密钥。</font>

