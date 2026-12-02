#!/usr/bin/env python3
"""Set the browser policy on deploy HTML."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import re
import posixpath
from urllib.parse import urlsplit


CDN = "https://cdn.jsdelivr.net"
MATHJAX = CDN + "/npm/mathjax@3.2.2/es5/tex-chtml-full.js"
INTEGRITY = "sha384-NR8saakDju74wZ6sprPPhEoWbaP3iVtXVJH12mRSiaIgxMdi33mOQj8bnF2WxzY3"
SCRIPT = re.compile(r"<script\b([^>]*)>(.*?)</script\s*>", re.I | re.S)
POLICY = re.compile(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n', re.I)


def secure(html, endpoint, page):
    hashes = set()
    mathjax = False
    comments = False

    def script(match):
        nonlocal mathjax, comments
        attrs, body = match.groups()
        src = re.search(r'\bsrc\s*=\s*["\']([^"\']+)', attrs, re.I)
        if src:
            url = src[1]
            if url == "https://giscus.app/client.js":
                path = posixpath.relpath("comments.js", page.parent.as_posix())
                attrs = attrs.replace(url, path)
                comments = True
                return f"<script{attrs}></script>"
            if url.split("/")[-1] == "comments.js":
                comments = True
            if url.startswith(CDN + "/npm/mathjax@"):
                if mathjax:
                    return ""
                mathjax = True
                loading = " async" if re.search(r"\sasync\b", attrs) else (
                    " defer" if re.search(r"\sdefer\b", attrs) else "")
                return (f'<script{loading} src="{MATHJAX}" integrity="{INTEGRITY}"'
                        ' crossorigin="anonymous"></script>')
        elif body.lstrip().startswith("window.MathJax =") and mathjax:
            # Org can add its own configuration after the guide's MathJax setup.
            return ""
        elif body:
            # The HTML parser strips the CDATA delimiters in inline SVG.
            if body.startswith("//<![CDATA[") and body.endswith("//]]>"):
                body = "//" + body[len("//<![CDATA["):-len("]]>")]
            digest = hashlib.sha256(body.encode("utf-8")).digest()
            hashes.add("'sha256-" + base64.b64encode(digest).decode("ascii") + "'")
        return match[0]

    html = SCRIPT.sub(script, POLICY.sub("", html))
    scripts = " ".join(["'self'", CDN, *sorted(hashes)])
    connect = " ".join(filter(None, ["'self'", "https://api.anthropic.com", "https://api.openai.com", endpoint]))
    policy = (f"default-src 'none'; script-src {scripts}; connect-src {connect}; "
              f"style-src 'self' 'unsafe-inline'; font-src 'self' {CDN}; "
              "img-src 'self' data:; base-uri 'none'; form-action 'none'; object-src 'none'")
    if comments:
        policy += "; frame-src https://giscus.app"
    meta = f'<meta http-equiv="Content-Security-Policy" content="{policy}">\n'
    return re.sub(r"(<head\b[^>]*>)[ \t]*\n?", lambda head: head[1] + "\n" + meta,
                  html, count=1, flags=re.I)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages", nargs="*", type=Path)
    args = parser.parse_args()
    config = json.loads(Path("config.json").read_text(encoding="utf-8"))
    endpoint = config["modules"]["exercises"]["sync"]["endpoint"]
    if endpoint:
        url = urlsplit(endpoint)
        endpoint = f"{url.scheme}://{url.netloc}"
    for page in args.pages or sorted(Path(".").rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        # Standalone workbook pages share the site's light and dark themes.
        if page.parent == Path(".") and '<meta name="color-scheme"' not in html:
            html = html.replace("<head>", '<head>\n<meta name="color-scheme" content="light dark">', 1)
            if 'href="site-theme.css"' not in html:
                html = html.replace("</head>", '<link rel="stylesheet" href="site-theme.css">\n</head>', 1)
        output = secure(html, endpoint, page)
        if output != html:
            page.write_text(output, encoding="utf-8")


if __name__ == "__main__":
    main()
