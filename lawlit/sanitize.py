"""脱敏：上传/分享前把 Cookie、令牌、私有路径、机构名替换成占位符。

原则：能结构化识别的才替换，不做拍脑袋的全局替换；替换结果必须保持文本可用。
"""
from __future__ import annotations

import re

# 常见 Cookie / 令牌字段（大小写不敏感）——只认 key=value，避免把 "Cookie:" 头本身吃掉
_SECRET_KEY_RE = re.compile(
    r"(?i)\b(BDUSS|STOKEN|PTOKEN|SUBP|SUB|SU|SESSIONID|SESSION|TOKEN|"
    r"ACCESS_TOKEN|REFRESH_TOKEN|AUTH|PASSWORD|PASSWD|PWD|SECRET|APIKEY|API_KEY|"
    r"X-CSRF-TOKEN|CSRF|SIGNATURE|SIGN)\s*=\s*([^\s;,'\"&]+)"
)
# JSON 里的敏感字段： "token": "...."
_JSON_SECRET_RE = re.compile(
    r'(?i)("(?:[a-z_]*(?:token|secret|password|passwd|cookie|session)[a-z_]*)"\s*:\s*")([^"]+)(")'
)
# 带 webEnc / token 之类的查询参数
_QUERY_SECRET_RE = re.compile(r"(?i)([?&](?:webenc|token|key|sig|sign|auth|ticket)=)([^&#\s]+)")
# 长十六进制串（32 位以上）
_LONG_HEX_RE = re.compile(r"\b[a-fA-F0-9]{32,}\b")
# 邮箱
_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
# Windows 路径里的用户目录
_USER_PATH_RE = re.compile(r"[A-Za-z]:\\Users\\[^\\\s\"']+")
# 个人目录名（常见占位：工作区）
_WORKDIR_RE = re.compile(r"[A-Za-z]:\\(?:昔涟工作区|昔涟学习区|[^\s\"']*?(?:工作区|学习区))")

# 需要脱敏的机构名（正则，含缩写）
_ORG_PATTERNS = [
    re.compile(r"西南政法大学"),
    re.compile(r"西政"),
    re.compile(r"(?i)\bswupl\b"),
    re.compile(r"(?i)lib\.swupl\.edu\.cn"),
]


def redact_cookie(text: str) -> str:
    """把 Cookie 串里的值换成 ***。保留字段名，方便判断是否已登录。"""
    if not text:
        return text
    out = _SECRET_KEY_RE.sub(lambda m: f"{m.group(1)}=***", text)
    out = _JSON_SECRET_RE.sub(lambda m: f"{m.group(1)}***{m.group(3)}", out)
    return out


def cookie_names(cookie: str) -> list[str]:
    """只列出 cookie 字段名，不返回值。"""
    names = []
    for chunk in (cookie or "").split(";"):
        if "=" in chunk:
            name = chunk.split("=", 1)[0].strip()
            if name:
                names.append(name)
    return sorted(set(names))


def redact(text: str) -> str:
    """通用脱敏。"""
    if not text:
        return text
    out = redact_cookie(text)
    out = _QUERY_SECRET_RE.sub(lambda m: f"{m.group(1)}***", out)
    out = _LONG_HEX_RE.sub("<HEX>", out)
    out = _EMAIL_RE.sub("<EMAIL>", out)
    out = _USER_PATH_RE.sub("<USER>", out)
    out = _WORKDIR_RE.sub("<WORKDIR>", out)
    for pat in _ORG_PATTERNS:
        out = pat.sub("<ORG>", out)
    return out
