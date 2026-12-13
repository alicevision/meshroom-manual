"""Write the changelog page of the manual from the pull requests merged in Meshroom and AliceVision.

Usage, from the root of the manual, with local clones of both repositories:

    python scripts/changelog.py --meshroom ../Meshroom --alicevision ../AliceVision

It lists the pull requests merged on the `develop` branch of each repository since the given tags,
grouped by area from keywords of their titles, and writes source/references/changelog.md.
Check the groups by hand after running it: a few titles may land in the wrong one.
"""
import argparse
import re
import subprocess

# (group, regex searched in the lower-case title), the first match wins.
MESHROOM_GROUPS = [
    ("Build, packaging and tests", r"\[(ci|build|docker|tests?|packaging|release|doc|qt6\.\d+|python)\]|\bci\b|nightly|cx_freeze|pyinstaller|unit test|\btests?\b|docker|readme|changes\.md|agents\.md|setup\.py|\bbump\b|debugging|claude|banner|wording|rez environment"),
    ("Home page", r"homepage|home page|recent project|project card"),
    ("Plugins", r"plugin"),
    ("Render farms", r"submit|farm|\bjob\b"),
    ("Command line", r"\[(bin|meshroom_batch)\]|meshroom_\w+|command line|cli\b"),
    ("Fixes", r"\[bug\]|\bfix(es|ed)?\b"),
    ("Interface", r"\[(ui|qml|grapheditor|controls|viewer3d|imagegallery|components|ui/core)\]|viewer|gallery|editor|panel|dock|workspace|menu|shortcut|player|ui\b|display|waveform|histogram|vectorscope|scope|backdrop|textfield|widget|slider|thumbnail|status ?bar|tooltip|icons?\b|zoom|drag|drop|selection|layout|scene3d|qml"),
    ("Nodes and templates", r"\[(nodes?|desc)\]|node|template|attribute|pipeline|describer|param|commandlinegroup"),
    ("Core", r".*"),
]
ALICEVISION_GROUPS = [
    ("Build and packaging", r"\[(cmake|ci|vcpkg|build|docker|release|pytest|docs/cmake|nonfree)\]|cmake|vcpkg|\bci\b|nightly|docker|swig|build|sonar|install|dependenc|bundle|onnx"),
    ("Meshroom nodes and templates", r"\[meshroom\]|template|\bnodes?\b|\.mgt|pipeline"),
    ("Fixes", r"\[fix\]|\bfix(es|ed)?\b"),
    ("Structure-from-Motion and camera tracking", r"sfm|track|bundle|pose|intrinsic|calibration|lidar|survey|resection|keyframe|rig|camera|matching|feature|geometric|triangulat|nodal|bootstrap|expanding|roma|depth prior"),
    ("Depth maps, meshing and texturing", r"depth|mesh|mvs|textur|fusecut|lidar"),
    ("Images, panoramas and file formats", r"image|panorama|hdr|usd|alembic|exr|colmap|gltf|sensordb|export|color|oiio|raw"),
    ("Other changes", r".*"),
]


def mergedPullRequests(repoDir, fromTag, branch):
    """Return the pull requests merged on `branch` since `fromTag`, most recent first.

    Each one is (title used to sort it into a group, title shown, number, merge date).
    """
    log = subprocess.run(
        ["git", "-C", repoDir, "log", "--first-parent", f"{fromTag}..{branch}",
         "--format=%cs%x1f%s%x1f%b%x1e"],
        check=True, capture_output=True, text=True).stdout
    pullRequests = []
    for record in log.split("\x1e"):
        fields = record.strip("\n").split("\x1f")
        if len(fields) < 3:
            continue
        date, subject, body = fields
        merged = re.search(r"Merge pull request #(\d+)", subject)
        squashed = re.search(r"\(#(\d+)\)\s*$", subject)
        if merged:
            # The title of the pull request is the body of the merge commit
            number, title = merged.group(1), re.sub(r"\s+", " ", body).strip() or subject
        elif squashed:
            # Squash merge with the GitHub default message: "Title (#123)"
            number, title = squashed.group(1), subject[:squashed.start()].strip()
        else:
            continue
        # Drop the leading "[tag]" prefixes, only used to sort the title into a group
        shown = re.sub(r"^(\s*\[[^\]]*\]\s*)+", "", title).strip().replace("`", "")
        if re.match(r"[a-z]+\b(?![._])", shown):  # leave code names such as "setup.py" as they are
            shown = shown[:1].upper() + shown[1:]
        pullRequests.append((title.lower(), shown, number, date))
    return pullRequests


def section(heading, pullRequests, groups, repoName):
    """Return the lines of one repository: a heading, then one folded list per group."""
    items = {name: [] for name, _ in groups}
    for key, shown, number, _ in pullRequests:
        name = next(name for name, rule in groups if re.search(rule, key))
        items[name].append(f"- {shown} ([#{number}](https://github.com/alicevision/{repoName}/pull/{number}))")
    lines = [f"## {heading}", ""]
    for name, _ in groups:
        if items[name]:
            lines += [f":::{{dropdown}} {name} ({len(items[name])})", ""] + items[name] + [":::", ""]
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--meshroom", required=True, help="Local clone of Meshroom.")
    parser.add_argument("--alicevision", required=True, help="Local clone of AliceVision.")
    parser.add_argument("--meshroom-from", default="v2025.1.0", help="Tag of the previous Meshroom release.")
    parser.add_argument("--alicevision-from", default="v3.3.0", help="Tag of the previous AliceVision release.")
    parser.add_argument("--meshroom-version", default="2026.1", help="Meshroom version of the changes.")
    parser.add_argument("--alicevision-version", default="3.4", help="AliceVision version of the changes.")
    parser.add_argument("--branch", default="develop", help="Branch to read in both repositories.")
    parser.add_argument("-o", "--output", default="source/references/changelog.md", help="Page to write.")
    args = parser.parse_args()

    meshroom = mergedPullRequests(args.meshroom, args.meshroom_from, args.branch)
    alicevision = mergedPullRequests(args.alicevision, args.alicevision_from, args.branch)
    if not meshroom or not alicevision:
        parser.error("no merged pull requests found since the given tags")
    meshroomFrom = args.meshroom_from.lstrip("v")
    alicevisionFrom = args.alicevision_from.lstrip("v")
    previousRelease = ".".join(meshroomFrom.split(".")[:2])

    lines = [
        "# Changelog",
        "",
        f"Changes since the {previousRelease} release, from the pull requests merged in [Meshroom](https://github.com/alicevision/Meshroom/pulls?q=is%3Apr+is%3Amerged) and [AliceVision](https://github.com/alicevision/AliceVision/pulls?q=is%3Apr+is%3Amerged).",
        "Click a category to see its changes, and a number to open the pull request on GitHub.",
        "",
        "For a short overview, see {doc}`/getting-started/whats-new`.",
        "For older releases, see the release notes of [Meshroom](https://github.com/alicevision/Meshroom/blob/develop/CHANGES.md) and [AliceVision](https://github.com/alicevision/AliceVision/blob/develop/CHANGES.md).",
        "",
        ":::{note}",
        f"This list covers Meshroom {meshroomFrom} to {meshroom[0][3]} ({len(meshroom)} pull requests) and AliceVision {alicevisionFrom} to {alicevision[0][3]} ({len(alicevision)} pull requests).",
        f"Some of these changes were already released in the {previousRelease}.x patch releases.",
        ":::",
        "",
    ]
    lines += section(f"Meshroom {args.meshroom_version}", meshroom, MESHROOM_GROUPS, "Meshroom")
    lines += section(f"AliceVision {args.alicevision_version}", alicevision, ALICEVISION_GROUPS, "AliceVision")
    with open(args.output, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    print(f"Wrote {args.output}: {len(meshroom)} Meshroom and {len(alicevision)} AliceVision pull requests.")


if __name__ == "__main__":
    main()
