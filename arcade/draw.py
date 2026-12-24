"""Draws the pictures of my profile. Only the standard library.

    python arcade/draw.py              # everything
    python arcade/draw.py stars        # what shows a star count
    python arcade/draw.py langs still  # the languages, and what never changes

Reads the GitHub API with PROFILE_TOKEN if set, otherwise GITHUB_TOKEN.
"""
import json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import games, hero, screens  # noqa: E402

USER = "SenseiIssei"
OUT = os.path.join(HERE, "..", "assets", "arcade")
SKIP = {"Caruspex-private-archive", "SF-Assistant-Private", "Lovebyte-certs"}


def api(path):
    head = {"Accept": "application/vnd.github+json", "User-Agent": "profile-arcade"}
    token = os.environ.get("PROFILE_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token: head["Authorization"] = "Bearer " + token
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com/" + path, headers=head), timeout=30) as r: return json.load(r)


def save(name, text):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8", newline="\n") as f: f.write(text)
    print(name, len(text))


def stars():
    count = {r["full_name"]: r["stargazers_count"] for r in api(f"users/{USER}/repos?per_page=100") if not r["fork"]}
    save("hero", hero.hero(sum(count.values())))
    for g in games.GAMES: save(g[0], games.game(g, count.get(g[5], 0)))


def langs():
    # Private repositories count too, but only a token of mine can see them. In CI that is PROFILE_TOKEN.
    mine = "PROFILE_TOKEN" in os.environ or "CI" not in os.environ
    repos = [r for r in api("user/repos?affiliation=owner&per_page=100" if mine else f"users/{USER}/repos?per_page=100")
             if not r["fork"] and not r["archived"] and r["name"] not in SKIP]
    total = {}
    for r in repos:
        for name, n in api(f"repos/{r['full_name']}/languages").items(): total[name] = total.get(name, 0) + n
    every = sum(total.values()) or 1
    order = sorted(((k, v / every) for k, v in total.items()), key=lambda x: -x[1])
    rest = sum(x[1] for x in order[7:])
    save("languages", screens.languages(order[:7] + ([("Other", rest)] if rest else []), len(repos)))


def still():
    save("terminal", screens.terminal()); save("select", screens.select()); save("coin", screens.coin())


if __name__ == "__main__":
    jobs = {"stars": stars, "langs": langs, "still": still}
    for job in sys.argv[1:] or jobs: jobs[job]()
