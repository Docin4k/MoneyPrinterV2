"""Tools for the script queue in content/queue.

Run from the project folder:

    python scripts/queue_tools.py check             # validate every script in the queue
    python scripts/queue_tools.py topics            # list every topic/title already used
    python scripts/queue_tools.py add new.json      # validate, number and add new scripts
    python scripts/queue_tools.py preview 155 168 out.png   # render a QA contact sheet

`add` takes a JSON list of scripts, each like:

    {"slug": "pluto-heart",
     "topic": "Pluto's heart",
     "sentences": ["Five fact sentences...", "...", "...", "...", "..."],
     "title": "Pluto Has a Giant Heart #Pluto #SpaceFacts #Shorts",
     "description": "One or two sentences for YouTube.",
     "hashtags": "#Pluto #Space #ScienceFacts #Shorts",
     "scenes": ["planet:pluto", "planet:pluto:75:215", "rocket", "sun", "planet:moon"],
     "stat": "A HEART 1,000 KM WIDE",                          (optional, HUD layout)
     "gauge": {"label": "DISTANCE", "value": 5.9, "max": 7, "unit": "BN KM"},   (optional)
     "hook_type": "impossible_number",     (optional, one of HOOK_TYPES; used to learn what works)
     "experiment": "short question hook",  (optional, what this video is testing)
     "sources": ["https://..."]}           (optional, the fact checker's sources)

New scripts must also pass the hook rules (see content/PIPELINE.md): the first
sentence fits in one caption box so the hook reads in a single glance, and the
title fits the title box.

Scene shorthand: "planet:<preset>[:radius[:y]]", "surface:<preset>[:rover|:volcano|:footprints]",
or a scene name (see content/README.md). The call to action sentence, its scene and
a music style (rotating so neighbours differ) are added automatically. Nothing is
written unless every new script passes validation.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "content", "queue")
sys.path.insert(0, os.path.join(ROOT, "src"))
import pixel_art as pa  # noqa: E402
from chiptune import STYLES  # noqa: E402

# Channel details (name, call to action, scenes and music styles) live in content/channel.json
CHANNEL = json.load(open(os.path.join(ROOT, "content", "channel.json")))
CTA = CHANNEL["cta"]
# Scenes for the closing call to action, rotating (set "cta_scenes" in channel.json)
CTA_SCENES = CHANNEL.get("cta_scenes", ["starfield", "nebula", "galaxy", "comet"])


# Hook styles the Hook Editor labels each script with (content/PIPELINE.md)
HOOK_TYPES = ("impossible_number", "comparison", "myth_bust", "superlative",
              "you_hook", "question", "secret", "countdown")
HOOK_MAX_WORDS = 14


def split_sentences(script: str) -> list:
    return [s for s in re.split(r"(?<=[.!?])(?<!\b[A-Z]\.)\s+", script.strip()) if s.strip()]


def parse_scene(short) -> dict:
    if isinstance(short, dict):
        return short
    parts = short.split(":")
    if parts[0] == "planet":
        scene = {"scene": "planet", "preset": parts[1]}
        if len(parts) > 2:
            scene["radius"] = int(parts[2])
        if len(parts) > 3:
            scene["y"] = int(parts[3])
        return scene
    if parts[0] == "surface":
        scene = {"scene": "surface", "preset": parts[1]}
        for flag in parts[2:]:
            scene[flag] = True
        return scene
    return {"scene": parts[0]}


def queue_files() -> list:
    return sorted(f for f in os.listdir(QUEUE) if f.endswith(".json"))


def validate(name: str, spec: dict) -> list:
    """Problems with one finished script spec (empty list if fine)."""
    problems = []
    sentences = split_sentences(spec.get("script", ""))
    scenes = spec.get("scenes", [])
    if not spec.get("title"):
        problems.append("missing title")
    elif len(spec["title"]) > 100:
        problems.append(f"title is {len(spec['title'])} characters (max 100)")
    if len(sentences) < 3:
        problems.append(f"only {len(sentences)} sentences")
    if scenes and len(scenes) != len(sentences):
        problems.append(f"{len(scenes)} scenes for {len(sentences)} sentences")
    for scene in scenes:
        kind = scene.get("scene")
        if kind not in pa.SCENES:
            problems.append(f"unknown scene '{kind}'")
        elif kind == "planet" and scene.get("preset") not in pa.PLANET_PRESETS:
            problems.append(f"unknown planet '{scene.get('preset')}'")
        elif kind == "surface" and scene.get("preset") not in pa.SURFACE_PRESETS:
            problems.append(f"unknown surface '{scene.get('preset')}'")
    gauge = spec.get("gauge")
    overlay_text = spec.get("stat", "") + " " + (" ".join(str(gauge.get(k, "")) for k in ("label", "unit")) if gauge else "")
    if gauge is not None and not (isinstance(gauge, dict) and isinstance(gauge.get("value"), (int, float))
                                  and isinstance(gauge.get("max"), (int, float)) and 0 <= gauge["value"] <= gauge["max"]):
        problems.append("gauge needs a numeric value between 0 and max")
    if gauge and len(str(gauge.get("label", ""))) > 11:
        problems.append("gauge label is longer than 11 characters")
    if len(spec.get("stat", "")) > 52:
        problems.append(f"stat is {len(spec['stat'])} characters (max 52)")
    missing = sorted({c for c in (spec.get("script", "") + overlay_text).upper() if c not in pa.GLYPHS})
    if missing:
        problems.append(f"characters the pixel font lacks: {missing}")
    if spec.get("music_style") and spec["music_style"] not in STYLES:
        problems.append(f"unknown music_style '{spec['music_style']}'")
    if spec.get("title"):
        import pixel_hud
        title = re.sub(r"\s*#\w+", "", spec["title"]).strip()
        inner = pixel_hud.HW - 2 * pixel_hud.MARGIN - 20
        scale, lines = pixel_hud.title_layout(title)
        if len(pixel_hud._lines(title, scale, inner)) > len(lines) or \
                max((len(w) for w in title.split()), default=0) * 6 * scale - scale > inner:
            problems.append("title is too long for the title box; shorten it")
    if spec.get("hook_type") and spec["hook_type"] not in HOOK_TYPES:
        problems.append(f"unknown hook_type '{spec['hook_type']}' (use one of {', '.join(HOOK_TYPES)})")
    for s in sentences:
        if len(s.split()) > 28:
            problems.append(f"sentence too long to read in time: {s[:50]}...")
    return [f"{name}: {p}" for p in problems]


def hook_problems(first: str) -> list:
    """Hook rules for new scripts: the opening sentence reads in one glance."""
    import pixel_hud
    problems = []
    if len(first.split()) > HOOK_MAX_WORDS:
        problems.append(f"hook is {len(first.split())} words (max {HOOK_MAX_WORDS}): {first}")
    elif len(caption_chunks(first)) > 1:
        problems.append(f"hook doesn't fit in one caption box: {first}")
    return problems


def caption_chunks(sentence: str) -> list:
    """The caption pieces a sentence is shown in (same rule as YouTube._balanced_chunks)."""
    import pixel_hud
    words = sentence.split()
    width = pixel_hud.HW - 2 * pixel_hud.MARGIN - 24
    for n in range(1, len(words) + 1):
        target = len(sentence) / n
        chunks, current = [], []
        for word in words:
            if current and len(" ".join(current)) >= target and len(chunks) < n - 1:
                chunks.append(" ".join(current))
                current = []
            current.append(word)
        chunks.append(" ".join(current))
        if all(len(pixel_hud._lines(c, 3, width)) <= 3 for c in chunks):
            return chunks
    return words


def cmd_preview(first: int, last: int, out: str) -> int:
    """Contact sheet for Visual QA: per script, the opening frame exactly as
    viewers first see it (title, stat, gauge, hook caption) and every scene."""
    import numpy as np
    from PIL import Image, ImageDraw
    files = [f for f in queue_files() if first <= int(f.split("-", 1)[0]) <= last]
    if not files:
        print("no scripts in that range")
        return 1
    handle = CHANNEL.get("handle") or "@" + re.sub(r"\W", "", CHANNEL.get("name", "")).upper()
    rows = []
    for f in files:
        spec = json.load(open(os.path.join(QUEUE, f)))
        sentences = split_sentences(spec["script"])
        pa.OVERLAY = {"title": re.sub(r"\s*#\w+", "", spec["title"]).strip(), "stat": spec.get("stat", ""),
                      "gauge": spec.get("gauge"), "handle": handle}
        pa.CAPTIONS = [(0.0, 99.0, caption_chunks(sentences[0])[0])]
        n = len(sentences) - 1
        opening = pa.render_frame(spec["scenes"][0], 1.5, 7, footer=f"FACT 1 / {n}", t_abs=5.0)
        pa.OVERLAY, pa.CAPTIONS = None, None
        thumbs = [pa.upscale(pa.render_frame(sc, 1.0, 7 + i)) for i, sc in enumerate(spec["scenes"])]
        h = 480
        tiles = [Image.fromarray(opening).resize((270, h))]
        tiles += [Image.fromarray(t).resize((135, 240)) for t in thumbs]
        row = Image.new("RGB", (270 + 135 * 4 + 20, h + 24), (20, 20, 20))
        row.paste(tiles[0], (0, 24))
        for i, t in enumerate(tiles[1:]):
            row.paste(t, (280 + (i % 4) * 135, 24 + (i // 4) * 240))
        ImageDraw.Draw(row).text((4, 4), f[:-5], fill=(255, 220, 80))
        rows.append(np.array(row))
    sheet = np.concatenate(rows, axis=0)
    Image.fromarray(sheet).save(out)
    print(f"wrote {out} ({len(files)} scripts)")
    return 0


def cmd_check() -> int:
    problems = []
    for f in queue_files():
        problems += validate(f, json.load(open(os.path.join(QUEUE, f))))
    print("\n".join(problems) if problems else f"all {len(queue_files())} scripts valid")
    return 1 if problems else 0


def cmd_topics() -> int:
    for f in queue_files():
        spec = json.load(open(os.path.join(QUEUE, f)))
        print(f"{f[:-5]:42} | {spec.get('topic', '')} | {spec['title'].split('#')[0].strip()}")
    return 0


def cmd_add(path: str) -> int:
    new = json.load(open(path))
    files = queue_files()
    next_num = max((int(f.split("-", 1)[0]) for f in files), default=0) + 1
    used_slugs = {f.split("-", 1)[1][:-5] for f in files}
    used_titles = {json.load(open(os.path.join(QUEUE, f)))["title"].split("#")[0].strip().lower() for f in files}
    last_style = json.load(open(os.path.join(QUEUE, files[-1]))).get("music_style") if files else None
    styles = CHANNEL.get("music_styles") or list(STYLES)   # the channel's own styles, if it lists them

    out, problems = [], []
    for i, item in enumerate(new):
        slug = re.sub(r"[^a-z0-9-]+", "-", item["slug"].lower()).strip("-")
        name = f"{next_num + i:03d}-{slug}.json"
        if slug in used_slugs:
            problems.append(f"{name}: slug already used")
        if item["title"].split("#")[0].strip().lower() in used_titles:
            problems.append(f"{name}: title already used")
        sentences = item["sentences"]
        scenes = [parse_scene(s) for s in item["scenes"]]
        if len(scenes) != len(sentences):
            problems.append(f"{name}: {len(scenes)} scenes for {len(sentences)} sentences")
        style = styles[(styles.index(last_style) + 1 + i * 3) % len(styles)] if last_style in styles else styles[i % len(styles)]
        prev = out[-1][1]["music_style"] if out else last_style
        if style == prev:
            style = styles[(styles.index(style) + 1) % len(styles)]
        spec = {
            "topic": item["topic"],
            "script": " ".join(sentences + [CTA]),
            "title": item["title"],
            "description": f"{item['description']}\n\n{CTA}\n\n{item['hashtags']}",
            "last_sentence_is_cta": True,
            "scenes": scenes + [{"scene": CTA_SCENES[(next_num + i) % len(CTA_SCENES)]}],
            "music_style": style,
        }
        if item.get("stat"):
            spec["stat"] = item["stat"]
        if item.get("gauge"):
            spec["gauge"] = item["gauge"]
        for key in ("hook_type", "experiment", "sources"):
            if item.get(key):
                spec[key] = item[key]
        problems += validate(name, spec)
        problems += [f"{name}: {p}" for p in hook_problems(sentences[0] if sentences else "")]
        used_slugs.add(slug)
        out.append((name, spec))

    if problems:
        print("Not added; fix these first:\n" + "\n".join(problems))
        return 1
    for name, spec in out:
        with open(os.path.join(QUEUE, name), "w") as f:
            json.dump(spec, f, indent=2)
            f.write("\n")
        print("added", name, f"({spec['music_style']})")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("check", "topics", "add", "preview"):
        print(__doc__)
        sys.exit(2)
    if sys.argv[1] == "preview":
        sys.exit(cmd_preview(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]))
    if sys.argv[1] == "add":
        sys.exit(cmd_add(sys.argv[2]))
    sys.exit(cmd_check() if sys.argv[1] == "check" else cmd_topics())
