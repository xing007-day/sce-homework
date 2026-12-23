1、<font style="color:rgb(23, 24, 28);">通过浏览器开发者工具 Application → Storage → Cookies 观察到站点下的 Cookie 列表</font>

<font style="color:rgb(23, 24, 28);">2、浏览器之后每次向该域名对应路径发起 HTTP 请求时，都会自动在请求头 </font>`<font style="color:rgb(23, 24, 28);">Cookie:</font>`<font style="color:rgb(23, 24, 28);"> 中带上它们，服务器用响应头 </font>`<font style="color:rgb(23, 24, 28);">Set-Cookie:</font>`<font style="color:rgb(23, 24, 28);"> 下发或更新 Cookie</font>

<font style="color:rgb(23, 24, 28);">3、HTTP 协议本身无状态，Cookie 保存在</font>**<font style="color:rgb(23, 24, 28);">客户端浏览器</font>**<font style="color:rgb(23, 24, 28);">，用于识别用户、保持登录、记住偏好和统计跟踪</font>

<font style="color:rgb(23, 24, 28);">4、Session（会话）则是</font>**<font style="color:rgb(23, 24, 28);">服务端</font>**<font style="color:rgb(23, 24, 28);">保存用户状态的方式：服务器为每个用户创建会话并生成 Session ID（如 </font>`<font style="color:rgb(23, 24, 28);">JSESSIONID</font>`<font style="color:rgb(23, 24, 28);">、</font>`<font style="color:rgb(23, 24, 28);">PHPSESSID</font>`<font style="color:rgb(23, 24, 28);">、</font>`<font style="color:rgb(23, 24, 28);">connect.sid</font>`<font style="color:rgb(23, 24, 28);"> 等），把 Session ID 通过 Cookie 交给浏览器，后续请求带上该 ID，服务器据此找到对应 Session 数据</font>

<font style="color:rgb(23, 24, 28);">5、Cookie 与 Session 通常配合：Cookie 存"凭证/标识和少量数据"，Session 数据留在服务端更安全。常见的 Cookie 属性中，</font>`<font style="color:rgb(23, 24, 28);">HttpOnly</font>`<font style="color:rgb(23, 24, 28);"> 防止脚本通过 </font>`<font style="color:rgb(23, 24, 28);">document.cookie</font>`<font style="color:rgb(23, 24, 28);"> 窃取 Cookie（缓解 XSS），</font>`<font style="color:rgb(23, 24, 28);">Secure</font>`<font style="color:rgb(23, 24, 28);"> 表示只经 HTTPS 发送，</font>`<font style="color:rgb(23, 24, 28);">SameSite=Strict/Lax/None</font>`<font style="color:rgb(23, 24, 28);"> 限制跨站发送以缓解 CSRF；设置 </font>`<font style="color:rgb(23, 24, 28);">Expires/Max-Age</font>`<font style="color:rgb(23, 24, 28);"> 的是持久 Cookie，未设置的是会话 Cookie（关闭浏览器即失效）</font>

<font style="color:rgb(23, 24, 28);">6、DevTools 的 Application → Storage → Session Storage 是</font>**<font style="color:rgb(23, 24, 28);">浏览器标签页本地</font>**<font style="color:rgb(23, 24, 28);">的键值存储，按标签页隔离、关闭标签即清空、不会自动随请求发送，与服务端的 Session 不是同一个概念</font>

| **<font style="color:rgb(23, 24, 28);">名词</font>** | **<font style="color:rgb(23, 24, 28);">含义</font>** |
| :--- | :--- |
| <font style="color:rgb(23, 24, 28);">Cookie</font> | <font style="color:rgb(23, 24, 28);">服务器让浏览器保存的一小段</font><font style="color:rgb(23, 24, 28);"> </font>`<font style="color:rgb(23, 24, 28);">Name=Value</font>`<br/><font style="color:rgb(23, 24, 28);"> </font><font style="color:rgb(23, 24, 28);">文本（通常 ≤4KB）。浏览器在后续访问同一站点/路径时，自动把它放进 HTTP 请求头</font><font style="color:rgb(23, 24, 28);"> </font>`<font style="color:rgb(23, 24, 28);">Cookie</font>`<br/><font style="color:rgb(23, 24, 28);"> </font><font style="color:rgb(23, 24, 28);">中发回。</font> |
| <font style="color:rgb(23, 24, 28);">Set-Cookie</font> | **<font style="color:rgb(23, 24, 28);">响应头</font>**<font style="color:rgb(23, 24, 28);">：服务器用来创建/更新 Cookie，例如</font><font style="color:rgb(23, 24, 28);"> </font>`<font style="color:rgb(23, 24, 28);">Set-Cookie: sid=abc; Path=/; HttpOnly; Secure; SameSite=Lax</font>`<br/><font style="color:rgb(23, 24, 28);">。</font> |
| <font style="color:rgb(23, 24, 28);">Cookie 请求头</font> | **<font style="color:rgb(23, 24, 28);">请求头</font>**<font style="color:rgb(23, 24, 28);">：浏览器自动带上</font><font style="color:rgb(23, 24, 28);"> </font>`<font style="color:rgb(23, 24, 28);">Cookie: a=1; b=2</font>`<br/><font style="color:rgb(23, 24, 28);">，不需要页面 JS 手动发送（HttpOnly 的 JS 也读不到）。</font> |
| <font style="color:rgb(23, 24, 28);">Name / Value</font> | <font style="color:rgb(23, 24, 28);">Cookie 的键和值。名称在同一 Domain+Path 下唯一。</font> |
| <font style="color:rgb(23, 24, 28);">Domain</font> | <font style="color:rgb(23, 24, 28);">该 Cookie 对哪些域名有效（可含子域名）；浏览器只向匹配域发送。</font> |
| <font style="color:rgb(23, 24, 28);">Path</font> | <font style="color:rgb(23, 24, 28);">生效路径前缀，如</font><font style="color:rgb(23, 24, 28);"> </font>`<font style="color:rgb(23, 24, 28);">Path=/</font>`<br/><font style="color:rgb(23, 24, 28);"> </font><font style="color:rgb(23, 24, 28);">表示全站有效。</font> |
| <font style="color:rgb(23, 24, 28);">Expires / Max-Age</font> | <font style="color:rgb(23, 24, 28);">过期时间/有效秒数。都有的是</font>**<font style="color:rgb(23, 24, 28);">持久 Cookie</font>**<font style="color:rgb(23, 24, 28);">（关闭浏览器后仍在）；都没有的是</font>**<font style="color:rgb(23, 24, 28);">会话 Cookie（Session Cookie）</font>**<font style="color:rgb(23, 24, 28);">，浏览器关闭就清除。注意"会话 Cookie"是 Cookie 的生命周期说法，不等于服务端 Session。</font> |
| <font style="color:rgb(23, 24, 28);">HttpOnly</font> | <font style="color:rgb(23, 24, 28);">禁止 JavaScript（</font>`<font style="color:rgb(23, 24, 28);">document.cookie</font>`<br/><font style="color:rgb(23, 24, 28);">）读取，只有 HTTP 请求会携带；用于保护会话凭据，降低 XSS 窃取风险。</font> |
| <font style="color:rgb(23, 24, 28);">Secure</font> | <font style="color:rgb(23, 24, 28);">仅通过 HTTPS 发送（HTTP 明文不发送），防窃听。</font> |
| <font style="color:rgb(23, 24, 28);">SameSite</font> | <font style="color:rgb(23, 24, 28);">跨站请求是否携带 Cookie：</font>`<font style="color:rgb(23, 24, 28);">Strict</font>`<br/><font style="color:rgb(23, 24, 28);">（最严）/</font>`<font style="color:rgb(23, 24, 28);">Lax</font>`<br/><font style="color:rgb(23, 24, 28);">（默认常用，跨站 GET 顶级导航允许）/</font>`<font style="color:rgb(23, 24, 28);">None</font>`<br/><font style="color:rgb(23, 24, 28);">（必须配合 Secure）。用于缓解 CSRF 跨站请求伪造。</font> |
| <font style="color:rgb(23, 24, 28);">Size</font> | <font style="color:rgb(23, 24, 28);">Cookie 名字+值的大小（字节），低于约 4KB 上限。</font> |
| <font style="color:rgb(23, 24, 28);">Partition Key（CHIPS）</font> | <font style="color:rgb(23, 24, 28);">Chrome 的第三方 Cookie 分区机制，不同顶层站点隔离使用。</font> |
| <font style="color:rgb(23, 24, 28);">Priority</font> | <font style="color:rgb(23, 24, 28);">浏览器回收 Cookie 时的优先级（低/中/高），不是安全属性。</font> |
| <font style="color:rgb(23, 24, 28);">第三方 Cookie</font> | <font style="color:rgb(23, 24, 28);">与当前地址栏域名不同的站点种的 Cookie（如广告/统计），常被浏览器限制。</font> |


| **<font style="color:rgb(23, 24, 28);">名词</font>** | **<font style="color:rgb(23, 24, 28);">含义</font>** |
| :--- | :--- |
| <font style="color:rgb(23, 24, 28);">Session（会话）</font> | <font style="color:rgb(23, 24, 28);">服务端为某一用户/浏览器会话保存的状态数据（登录身份、购物车、验证码状态等）。数据放在服务端（内存/Redis/数据库），通常有一个有效期。</font> |
| <font style="color:rgb(23, 24, 28);">Session ID</font> | <font style="color:rgb(23, 24, 28);">服务端生成的一串随机标识（如</font><font style="color:rgb(23, 24, 28);"> </font>`<font style="color:rgb(23, 24, 28);">JSESSIONID</font>`<br/><font style="color:rgb(23, 24, 28);">、</font>`<font style="color:rgb(23, 24, 28);">PHPSESSID</font>`<br/><font style="color:rgb(23, 24, 28);">、</font>`<font style="color:rgb(23, 24, 28);">connect.sid</font>`<br/><font style="color:rgb(23, 24, 28);">、</font>`<font style="color:rgb(23, 24, 28);">SESSION</font>`<br/><font style="color:rgb(23, 24, 28);">）。浏览器通过 Cookie（或 URL 重写）带回它，服务器据此查对应的 Session 数据。</font> |
| <font style="color:rgb(23, 24, 28);">Session Cookie（服务端视角）</font> | <font style="color:rgb(23, 24, 28);">存放 Session ID 的 Cookie，通常配合 HttpOnly/Secure；很多框架设成浏览器关闭即失效。</font> |
| <font style="color:rgb(23, 24, 28);">会话固定/会话劫持</font> | <font style="color:rgb(23, 24, 28);">攻击者让用户使用已知 Session ID（固定）或窃取 Session ID（劫持）来冒用登录态；防御：登录后更换 Session ID、HttpOnly、Secure、SameSite。</font> |
| <font style="color:rgb(23, 24, 28);">为什么需要 Session</font> | <font style="color:rgb(23, 24, 28);">HTTP 是无状态协议，每个请求相互独立；Session 让服务器能"记住"用户。</font> |


<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798032448596-cc0bbdfa-0fa7-4601-9715-a446e872a847.png)<!-- 这是一张图片，ocr 内容为： -->
![](https://cdn.nlark.com/yuque/0/2026/png/68387380/1798032448451-a72c9fdd-bb40-4c84-a9e0-c26b37391e08.png)

