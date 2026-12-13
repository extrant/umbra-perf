"""Maintains repo.json, the Dalamud custom plugin repository file.

  python update_repo.py release <manifest.json> <version>
      Writes the plugin entry for a new release.
  python update_repo.py downloads
      Sums the download count of every release's latest.zip and stores it
      in DownloadCount.

Needs GITHUB_REPOSITORY; "downloads" also needs GITHUB_TOKEN.
"""
import json
import os
import sys
import time
import urllib.request

REPO_FILE = "repo.json"
ASSET = "latest.zip"
REPO = os.environ["GITHUB_REPOSITORY"]


def load():
    if os.path.exists(REPO_FILE):
        with open(REPO_FILE, encoding="utf-8") as f:
            return json.load(f)
    return []


def save(data):
    with open(REPO_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def release(manifest_path, version):
    with open(manifest_path, encoding="utf-8-sig") as f:
        m = json.load(f)

    data = load()
    old = next((e for e in data if e.get("InternalName") == m["InternalName"]), {})
    link = f"https://github.com/{REPO}/releases/download/v{version}/{ASSET}"

    entry = {
        "Author": m.get("Author", ""),
        "Name": m.get("Name", ""),
        "InternalName": m["InternalName"],
        "AssemblyVersion": version,
        "TestingAssemblyVersion": version,
        "Description": m.get("Description", ""),
        "Punchline": m.get("Punchline", ""),
        "ApplicableVersion": "any",
        "RepoUrl": m.get("RepoUrl", f"https://github.com/{REPO}"),
        "Tags": m.get("Tags", []),
        "DalamudApiLevel": m.get("DalamudApiLevel", 15),
        "TestingDalamudApiLevel": m.get("DalamudApiLevel", 15),
        "LoadPriority": 0,
        "IconUrl": f"https://raw.githubusercontent.com/{REPO}/main/Umbra/images/logo.png",
        "AcceptsFeedback": False,
        "DownloadLinkInstall": link,
        "DownloadLinkUpdate": link,
        "DownloadLinkTesting": link,
        "DownloadCount": old.get("DownloadCount", 0),
        "LastUpdate": int(time.time()),
    }

    data = [e for e in data if e.get("InternalName") != m["InternalName"]]
    data.append(entry)
    save(data)


def downloads():
    total = 0
    page = 1
    while True:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{REPO}/releases?per_page=100&page={page}",
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            },
        )
        with urllib.request.urlopen(req) as r:
            releases = json.load(r)
        if not releases:
            break
        for rel in releases:
            for asset in rel.get("assets", []):
                if asset.get("name") == ASSET:
                    total += asset.get("download_count", 0)
        page += 1

    data = load()
    for e in data:
        e["DownloadCount"] = total
    save(data)
    print(f"DownloadCount = {total}")


if __name__ == "__main__":
    if sys.argv[1] == "release":
        release(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "downloads":
        downloads()
    else:
        sys.exit(f"unknown command {sys.argv[1]}")
