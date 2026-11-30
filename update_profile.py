"""Render dark_mode.svg / light_mode.svg — a neofetch-style profile card with live GitHub stats.

Runs daily via GitHub Actions (.github/workflows/update.yml). Stdlib only.
Edit PROFILE below to change what the card says.
"""
import calendar
import html
import json
import os
import urllib.request
from datetime import date, datetime, timezone

USER = "odmandakh"
SINCE = date(2016, 9, 18)  # GitHub account creation date -> "Uptime"
W = 56  # info column width in characters

PROFILE = [
    ("OS", "macOS, Linux"),
    ("Uptime", None),  # filled in from SINCE
    ("Host", "Ulaanbaatar, Mongolia"),
    ("Kernel", "Software Engineer"),
    ("Shell", "Backend, ML, Software Architecture"),
    ("IDE", "IntelliJ, Zed, Sublime"),
    None,
    ("Languages.Programming", "Java, Go, PHP, Python, JS"),
    ("Languages.Real", "Mongolian, English"),
    ("Frameworks", "Spring, Quarkus, Flask, Symfony"),
    ("Data", "PostgreSQL, MySQL, MongoDB, Redis"),
    ("Cloud", "AWS, Azure, Docker, Kubernetes"),
    ("Learning", "Kubernetes, AI, ML"),
]
CONTACT = [
    ("Website", "odmandakh.dev"),
    ("LinkedIn", "in/odmandakh"),
]
MOTTO = "Simple solutions for complex problems."

ART = r"""
                                          =;;~~=~
                                    =;.,,,,,,,,,,,,,:;
                                -..,,,,,,,,,.,,,,.,,,,.,~
                             ;,,,,,,,.,,...............,,,,
                          -....,..,....,,,,,..,......,..,,,.,~
                         :...,,.,.,,.,,,,,,,,.,,,.,,,.,,,.,,,..;
                       -......,,,::::::::::::::::::::,::,,,,.....,
                      ~.....,:::;;-~~~~~~~~~~~=+===~~~~--;;::.....:
                      :....,:;;-=+**xxxxxxxxoooooxx***++=~~-;:,....
                      ....,:;~~=**xxooo##########oooox**++=~--;,...:
                      ...,:;~~++*xxooo#%%%%%%%%%%%%##oxx*++=~~-:,..:
                     ~..,::;~~=+**xxo#%&&&&&&&&&&&%%##ox**+==~-;:,..
                     =,,:::;~~=+***xo#%&@&&@@@@@&&&%%##ox**+=~--::,,
                     ~,:::;;~~~=+**o#%&@@&&&@&&&&&&&%%##ox*+=~--;:,:
                      ,:::;~~~~==*x#%%&@&&@&@@@@@@@@&&%##x*+=~~~-::~
                      :::;-~~~~===+o%&&&&&%%&&@@@@@@&&&%o+~~-~~~-;:
                      :::;-==~-;;;;;;-~=*oooo#%&%##ox+~-;;;;;;--~;:
                      ~::;~+=~-~+***x*=~~-~=*o##o++~-~=+***+=--~~;:
                     *;-;-~++=-~~~~~--;-~~=+x%%%o*=~~-;;:-;----==--~
                     +;=;-=+xx+-;-~=--~x~~+*#&@&#x++~*~~~*~-;-+*+~--
                     *~*-~=*oox*+++**++=+xo#%&@@%oxx*=+***+==+*x*=~=
                     #=x=~=*oo#%%%%###o##%%&@@@@&###%#oo#%%%%%#o*+=x
                      +o=-=*o#%&&&@&&&&&&&&&&&@@%###&&&&&&@@@&%#x+=o
                      x==-=*o#%&&@@@@@@&%###%&@@%%o*o&@@@@@@&&#ox+~
                       =~-~=*o%&&@@@@@&oxx##%&@@&%#o=*#&@@@&&%#x+=~
                       +~--~=*o#%&&&%#xx++##*xo#oxox=xxo%%%%%oo*=-~
                        =----~=*xo#ox*x%#+~-:-~~-;-~x%#oo##oxx+=~~
                         =~~~;-=+**+=+xo###ooxx**xxo#%%#ooo*+=~==~
                          ~=*=~=+**~-=*xo#######oooox**+xxx*+++==*
                          =~+*==**=+~;-~~=~~~=++~~~-~~-;~*xxx*+=~
                           -~++~=xo**+~;--~x+o*o#x*-;:~*xoxx*++~
                            ;-==~=+*o#o+-~=*xo##o+=~-=o#ox*+==-;
                          :.,;-~=~==+xox*=~~===+=~=+*xoox+==~-;.,:
                         ,,..:;;~=++++xox**+~~-~=***ooox*+=~-;..,,,:
                      =-,:,..:;;;~===+*###ooxxoxxoo#%%o*+~--;;,,,,:::,-
                   -,:::::,.,:;;;;---~+o%&&&&&%%%&&&%o*=~-;;;;:,,::::::::~
                -:,:::::::,,:;--;;;--;-=x#######%%%%o=~--;;;-;::,:::::::::::,,:~
          =-:,::::::::::::,:;;-~~-;;;;;;;-~=+xxx+=---;;-;;-~-;--,::::::::::::::::::~
      ~:::::::::::::::::::,~---=++~-;;---;;;;;-;;;;;---;-~=+~-%;:::::::::::::::::::::::~
  =;:::::::::::::::::::::::-*-=+***+=-----~~~~~~~~~~--~=+*+=*&%,:::::::::::::::::::::::::::-
:::::::::::::::::::::::::::,#%x**xxxx*+~~----------~=+**+*o@@@+,::::::::::::::::::::::::::::
:::::::::::::::::::::::::::,-@@@&#ox*xxxx*++=====++**xo%@@@@@%::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::=@@@@@@@&%#ooxxx**xxo%@@@@@@@@@@~::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::o@@@@@@@@@@@@@@@@@@@@@@@@@@@@@x:::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::;@@@@@@@@@@@@@@@@@@@@@@@@@@@@@:::::::::::::::::::::,,:::::::::
:::::::::,,,:::::::::::::::::::~@@@@@@@@@@@@@@@@@@@@@@@@@@@x:::::::::::::::,,,,,,:::::::::::
::::::::::::,,,,,,::::::::::::::o@@@@@@@@@@@@@@@@@@@@@@@@@@;:::::::::,,,,,,:::::::::::::::::
:::::::::::::::::,,,,,::::::::::;@@@@@@@@@@@@@@@@@@@@@@@@@x:::::::::::::::::::::::::::::::::
:::::::::::::::::::::::::::::::::*@@@@@@@@@@@@@@@@@@@@@@@@;:::::::::::::::::::::::::::::::::
::::::::::::::::::::::::::::::::::&@@@@@@@@@@@@@@@@@@@@@@x::::::::::::::::::::::::::::::::::
::::::::::::::::::::,:::::::::::::=@@@@@@@@@@@@@@@@@@@@@@-:::::::::::,::::::::::::::::::::::
:::::::::::::::::::::,,::::::::::::%@@@@@@@@@@@@@@@@@@@@#:::::::::,,,:::::::::::::::::::::::
:::::::::::::::::::::::,,::::::::::=@@@@@@@@@@@@@@@@@@@@=:::::::,,,:::::::::::::::::::::::::
:::::::::::::::::::::::::,::::::::::#@@@@@@@@@@@@@@@@@@&::::::,,,:::::::::::::::::::::::::::
:::::::::::::::::::::::::::,::::::::-@@@@@@@@@@@@@@@@@@+::::,,,:::::::::::::::::::::::::::::
"""

# GITHUB_TOKEN (Actions) is enough for public stats. Add an ACCESS_TOKEN secret
# (classic PAT with `repo`) to include private repos in repo count and LOC.
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("ACCESS_TOKEN") or ""
PRIV_TOKEN = os.environ.get("ACCESS_TOKEN") or TOKEN


def graphql(query, variables=None, token=None):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables or {}}).encode(),
        headers={"Authorization": f"Bearer {token or TOKEN}", "Accept": "application/vnd.github+json"},
    )
    with urllib.request.urlopen(req) as r:
        resp = json.loads(r.read() or "{}")
    if resp.get("errors"):
        raise RuntimeError(resp["errors"])
    return resp["data"]


def elapsed(start, today):
    years = today.year - start.year - ((today.month, today.day) < (start.month, start.day))
    months = (today.month - start.month - (today.day < start.day)) % 12
    if today.day >= start.day:
        days = today.day - start.day
    else:
        py, pm = (today.year, today.month - 1) if today.month > 1 else (today.year - 1, 12)
        days = max(calendar.monthrange(py, pm)[1] - start.day, 0) + today.day
    return years, months, days


def fetch_stats():
    years = range(SINCE.year, datetime.now(timezone.utc).year + 1)
    aliases = "\n".join(
        f'y{y}: contributionsCollection(from: "{y}-01-01T00:00:00Z", to: "{y + 1}-01-01T00:00:00Z")'
        " { totalCommitContributions restrictedContributionsCount }"
        for y in years
    )
    contrib = graphql(f'query {{ user(login: "{USER}") {{ {aliases} }} }}')["user"]
    commits = sum(v["totalCommitContributions"] + v["restrictedContributionsCount"] for v in contrib.values())

    u = graphql(f"""
    query {{
      user(login: "{USER}") {{
        id
        followers {{ totalCount }}
        repositories(first: 100, ownerAffiliations: OWNER) {{
          totalCount
          nodes {{ name stargazerCount isFork }}
        }}
        repositoriesContributedTo(first: 1, contributionTypes: [COMMIT, PULL_REQUEST, REPOSITORY]) {{
          totalCount
        }}
      }}
    }}""", token=PRIV_TOKEN)["user"]
    repos = u["repositories"]["nodes"]
    stats = {
        "followers": u["followers"]["totalCount"],
        "repos": u["repositories"]["totalCount"],
        "contributed": u["repositoriesContributedTo"]["totalCount"],
        "stars": sum(n["stargazerCount"] for n in repos),
        "commits": commits,
    }
    stats.update(lines_of_code([n["name"] for n in repos if not n["isFork"]], u["id"]))
    return stats


LOC_QUERY = """
query($owner: String!, $name: String!, $id: ID!, $cursor: String) {
  repository(owner: $owner, name: $name) {
    defaultBranchRef { target { ... on Commit {
      history(first: 100, author: {id: $id}, after: $cursor) {
        pageInfo { hasNextPage endCursor }
        nodes { additions deletions }
      }
    } } }
  }
}"""


def lines_of_code(repo_names, user_id):
    add = rem = 0
    for name in repo_names:
        cursor = None
        try:
            while True:
                data = graphql(LOC_QUERY, {"owner": USER, "name": name, "id": user_id, "cursor": cursor}, token=PRIV_TOKEN)
                ref = data["repository"]["defaultBranchRef"]
                if ref is None:
                    break  # empty repo
                hist = ref["target"]["history"]
                add += sum(n["additions"] for n in hist["nodes"])
                rem += sum(n["deletions"] for n in hist["nodes"])
                if not hist["pageInfo"]["hasNextPage"]:
                    break
                cursor = hist["pageInfo"]["endCursor"]
        except Exception as e:  # one bad repo shouldn't kill the card
            print(f"loc {name}: {e}")
    return {"loc_add": add, "loc_del": rem, "loc": add - rem}


PALETTES = {
    "dark": {"bg": "#0d1117", "border": "#30363d", "art": "#8b949e", "h": "#58a6ff",
             "k": "#ffa657", "v": "#c9d1d9", "d": "#484f58", "g": "#3fb950", "r": "#f85149", "m": "#d2a8ff"},
    "light": {"bg": "#ffffff", "border": "#d0d7de", "art": "#57606a", "h": "#0969da",
              "k": "#953800", "v": "#24292f", "d": "#afb8c1", "g": "#1a7f37", "r": "#cf222e", "m": "#8250df"},
}


def kv(key, val, width=W):
    dots = "." * max(width - len(key) - len(str(val)) - 3, 1)
    return [(f"{key}: ", "k"), (dots + " ", "d"), (str(val), "v")]


def kv2(k1, v1, k2, v2):
    return kv(k1, v1, 30) + [(" | ", "d")] + kv(k2, v2, W - 33)


def rule(title):
    label = f"─ {title} "
    return [(label, "h"), ("─" * (W - len(label)), "d")]


def info_lines(s):
    y, m, d = elapsed(SINCE, date.today())
    n = lambda x: f"{x:,}"
    lines = [[(f"{USER}@github ", "h"), ("─" * (W - len(USER) - 8), "d")], []]
    for item in PROFILE:
        if item is None:
            lines.append([])
        elif item[0] == "Uptime":
            lines.append(kv("Uptime", f"{y} years, {m} months, {d} days"))
        else:
            lines.append(kv(*item))
    lines += [[], rule("Contact")] + [kv(*c) for c in CONTACT]
    lines += [
        [],
        rule("GitHub Stats"),
        kv2("Repos", f"{s['repos']} {{Contributed: {s['contributed']}}}", "Stars", n(s["stars"])),
        kv2("Commits", n(s["commits"]), "Followers", n(s["followers"])),
        [("Lines of Code: ", "k"), (n(s["loc"]), "v"), (" ( ", "d"),
         (n(s["loc_add"]) + "++", "g"), (", ", "d"), (n(s["loc_del"]) + "--", "r"), (" )", "d")],
        [],
        [("> ", "d"), (MOTTO, "m")],
    ]
    return lines


WIDTH, HEIGHT, INFO_X, INFO_Y, INFO_STEP = 860, 540, 400, 42, 19
ART_LINES = ART.strip("\n").split("\n")
ART_X, ART_W = 16, 372  # portrait box: every char cell is forced to ART_W / cols px wide
ART_CELL = ART_W / max(map(len, ART_LINES))
ART_STEP = ART_CELL * 1.84  # keeps the photo's proportions (crop was sampled at this cell aspect)
ART_FONT = ART_STEP * 0.98
ART_Y = (HEIGHT - ART_STEP * (len(ART_LINES) - 1)) / 2 + ART_FONT * 0.35


def render(mode, stats):
    p = PALETTES[mode]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" '
        'font-family="Consolas, Menlo, monospace" font-size="13px">',
        f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="10" fill="{p["bg"]}" stroke="{p["border"]}"/>',
    ]
    for i, line in enumerate(ART_LINES):
        out.append(
            f'<text x="{ART_X}" y="{ART_Y + i * ART_STEP:.1f}" font-size="{ART_FONT:.2f}px" fill="{p["art"]}" '
            f'textLength="{len(line) * ART_CELL:.1f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{html.escape(line)}</text>'
        )
    for i, segs in enumerate(info_lines(stats)):
        if segs:
            spans = "".join(f'<tspan fill="{p[c]}">{html.escape(t)}</tspan>' for t, c in segs)
            out.append(f'<text x="{INFO_X}" y="{INFO_Y + i * INFO_STEP}" xml:space="preserve">{spans}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def selfcheck():
    assert elapsed(date(2016, 9, 18), date(2026, 11, 30)) == (10, 2, 12)
    assert elapsed(date(2000, 3, 31), date(2026, 4, 1)) == (26, 0, 1)
    assert elapsed(date(2000, 1, 1), date(2026, 1, 1)) == (26, 0, 0)
    dummy = dict(repos=99, contributed=99, stars=9999, commits=99999, followers=9999, loc=0, loc_add=0, loc_del=0)
    for segs in info_lines(dummy)[:-4]:
        assert len("".join(t for t, _ in segs)) <= W, segs
    assert ART_X + ART_W < INFO_X and ART_STEP * len(ART_LINES) < HEIGHT, "art does not fit its box"


if __name__ == "__main__":
    selfcheck()
    stats = fetch_stats()
    print("stats:", stats)
    for mode in PALETTES:
        with open(f"{mode}_mode.svg", "w", encoding="utf-8") as f:
            f.write(render(mode, stats))
    print("wrote dark_mode.svg, light_mode.svg")
