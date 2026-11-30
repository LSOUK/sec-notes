# HTTP 速查

## 请求结构

```
POST /api/login HTTP/1.1        ← 请求行：方法 + 路径 + 版本
Host: example.com               ← 请求头开始
Content-Type: application/json
Cookie: session=abc123

{"user":"admin","pass":"123"}   ← 空行之后是请求体
```

## 常见状态码

| 码 | 含义 | 渗透中的意义 |
|---|---|---|
| 200 | 成功 | |
| 301 | 永久重定向 | 可能是 HTTP→HTTPS |
| 302 | 临时重定向 | SSRF 可能靠它绕过 |
| 401 | 未认证 | 需要 token |
| 403 | 已认证但无权限 | 越权测试的边界 |
| 404 | 不存在 | 目录爆破的主要过滤条件 |
| 500 | 服务端错误 | 可能泄露堆栈信息 |

## 关键请求头

| 头 | 作用 | 测试价值 |
|---|---|---|
| `Host` | 目标主机名 | 主机头攻击 |
| `X-Forwarded-For` | 代理链的真实 IP | 绕过 IP 白名单 |
| `Referer` | 来源页 | CSRF 校验点 |
| `Cookie` | 会话凭证 | 越权、会话固定 |
| `User-Agent` | 客户端标识 | SQL 注入、XSS 常见注入点 |

## 抓包过滤（Wireshark）

```
http
ip.addr == 192.168.56.10
tcp.port == 443
http.request.method == "POST"
```
