#!/usr/bin/env python3
"""Production engine CLI for the agent-agnostic Animation Studio.

Standard library only. Phases implemented so far: project configuration,
project creation, scene/asset metadata foundation, asset scanning,
content fingerprinting, and preflight checks.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDIO = json.loads((ROOT / "studio.json").read_text(encoding="utf-8"))
ASPECT_RESOLUTIONS = STUDIO["defaults"]["resolutions"]
TOOLING = STUDIO["tooling"]

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
ATTR_RE = re.compile(r'(?:data-composition-src|src)="([^"]+)"')
ASSET_CATEGORIES = ("characters", "environments", "objects", "backgrounds", "maps")
TOOLING_DIRS = ("vendor", "fonts", "textures")


def now_iso() -> str:
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def project_dir(slug: str) -> Path:
    if not SLUG_RE.match(slug):
        fail(f"Invalid project slug '{slug}' (use lowercase letters, digits and hyphens)")
    path = ROOT / STUDIO["projects_dir"] / slug
    if not path.is_dir():
        fail(f"Project not found: {path}")
    return path


def load_style(style_id: str) -> dict:
    path = ROOT / STUDIO["styles_dir"] / f"{style_id}.json"
    if not path.is_file():
        available = ", ".join(sorted(p.stem for p in (ROOT / STUDIO["styles_dir"]).glob("*.json")))
        fail(f"Unknown style '{style_id}'. Available: {available}")
    return read_json(path)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def image_info(path: Path) -> dict:
    """Read dimensions and basic transparency from common image formats, stdlib only."""
    info = {"width": None, "height": None, "has_transparency": None}
    suffix = path.suffix.lower()
    try:
        with path.open("rb") as f:
            head = f.read(65536)
        if suffix == ".png" and head[:8] == b"\x89PNG\r\n\x1a\n" and len(head) >= 26:
            width, height = struct.unpack(">II", head[16:24])
            color_type = head[25]
            info.update(width=width, height=height, has_transparency=color_type in (4, 6) or b"tRNS" in head)
        elif suffix in (".jpg", ".jpeg") and head[:2] == b"\xff\xd8":
            i = 2
            while i + 9 < len(head):
                if head[i] != 0xFF:
                    i += 1
                    continue
                marker = head[i + 1]
                if marker in (0xD8, 0xD9, 0x01) or 0xD0 <= marker <= 0xD7:
                    i += 2
                    continue
                length = struct.unpack(">H", head[i + 2:i + 4])[0]
                if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    height, width = struct.unpack(">HH", head[i + 5:i + 9])
                    info.update(width=width, height=height, has_transparency=False)
                    break
                i += 2 + length
        elif suffix == ".svg":
            text = head.decode("utf-8", errors="ignore")
            view = re.search(r'viewBox=["\'][\d.\s-]+?([\d.]+)[\s,]+([\d.]+)["\']', text)
            w = re.search(r'\bwidth=["\']([\d.]+)', text)
            h = re.search(r'\bheight=["\']([\d.]+)', text)
            if w and h:
                info.update(width=int(float(w.group(1))), height=int(float(h.group(1))), has_transparency=True)
            elif view:
                info.update(width=int(float(view.group(1))), height=int(float(view.group(2))), has_transparency=True)
        elif suffix in (".webp", ".gif"):
            cmd = [TOOLING["ffprobe_bin"], "-v", "error", "-select_streams", "v:0",
                   "-show_entries", "stream=width,height,pix_fmt", "-of", "json", str(path)]
            out = subprocess.run(cmd, capture_output=True, text=True, check=False)
            if out.returncode == 0:
                streams = json.loads(out.stdout).get("streams", [])
                if streams:
                    s = streams[0]
                    info.update(width=s.get("width"), height=s.get("height"),
                                has_transparency="alpha" in str(s.get("pix_fmt", "")).lower())
    except (OSError, struct.error, ValueError, json.JSONDecodeError):
        pass
    if info["width"] is not None and info["height"] is not None:
        info["dimensions"] = f"{info['width']}x{info['height']}"
    else:
        info["dimensions"] = None
    return info


def asset_type_for(rel_path: str) -> str:
    parts = Path(rel_path).parts
    category = parts[1] if len(parts) > 2 and parts[0] == "assets" else "uncategorized"
    ext = Path(rel_path).suffix.lower().lstrip(".")
    if category in TOOLING_DIRS:
        return f"tooling-{category}"
    if category == "maps":
        return "map"
    if ext in ("png", "jpg", "jpeg", "webp", "gif", "svg"):
        return f"{category}-image" if category in ASSET_CATEGORIES else "image"
    if ext in ("mp3", "wav", "m4a", "ogg"):
        return "audio"
    if ext in ("mp4", "mov", "webm"):
        return "video"
    return ext or "file"


def canonical_manifest(manifest: dict) -> dict:
    """Production content only; excludes outputs and approval state."""
    return {k: v for k, v in manifest.items()
            if k not in ("approval", "content_fingerprint", "previews", "exports", "assets_scanned_at")}


def content_fingerprint(pdir: Path) -> str:
    manifest = read_json(pdir / "manifest.json")
    parts = {"manifest": canonical_manifest(manifest), "files": {}}
    skip_dirs = {".hyperframes", "preview", "final", "__pycache__", ".git"}
    for path in sorted(pdir.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(pdir)
        if any(part in skip_dirs or part.startswith(".") for part in rel.parts):
            continue
        if rel.as_posix() == "manifest.json":
            continue
        parts["files"][rel.as_posix()] = sha256_file(path)
    blob = json.dumps(parts, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def cmd_init_project(args: argparse.Namespace) -> None:
    slug = args.slug
    pdir = ROOT / STUDIO["projects_dir"] / slug
    if pdir.exists():
        if not args.force:
            fail(f"Project already exists: {pdir} (use --force to replace)")
        shutil.rmtree(pdir)

    style = load_style(args.style)
    aspect = args.aspect
    if aspect not in ASPECT_RESOLUTIONS:
        fail(f"Unknown aspect ratio '{aspect}'. Available: {', '.join(ASPECT_RESOLUTIONS)}")
    res = ASPECT_RESOLUTIONS[aspect]
    language = args.language
    fps = STUDIO["defaults"]["fps"]
    title = args.title or slug.replace("-", " ").title()
    duration = args.duration if args.duration is not None else 1.0

    # Seed offline vendor assets and fonts from proven local sources.
    for item in TOOLING["seed_assets"]:
        src = (ROOT / item["src"]).resolve()
        dst = pdir / item["dst"]
        if not src.is_file():
            fail(f"Seed asset missing: {src}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    fonts_src = (ROOT / TOOLING["seed_fonts_dir"]).resolve()
    if fonts_src.is_dir():
        fonts_dst = pdir / "assets" / "fonts"
        fonts_dst.mkdir(parents=True, exist_ok=True)
        for f in sorted(fonts_src.iterdir()):
            if f.is_file() and f.suffix.lower() in (".ttf", ".otf", ".woff2", ".css"):
                shutil.copy2(f, fonts_dst / f.name)

    project = {
        "schema_version": 1,
        "id": slug,
        "title": title,
        "style": style["id"],
        "language": language,
        "aspect_ratio": aspect,
        "width": res["width"],
        "height": res["height"],
        "fps": fps,
        "duration_seconds": 0.0,
        "target_duration_seconds": args.duration,
        "target_audience": args.audience,
        "status": "initialized",
        "created_at": now_iso(),
        "paths": {
            "script": "script",
            "storyboard": "storyboard",
            "assets": "assets",
            "asset_categories": {c: f"assets/{c}" for c in ASSET_CATEGORIES},
            "scenes": "scenes",
            "audio": "audio",
            "subtitles": "subtitles",
            "preview": "preview",
            "final": "final"
        },
        "narration": {
            "voice": STUDIO["defaults"]["voice"],
            "rate": STUDIO["defaults"]["rate"],
            "pitch": STUDIO["defaults"]["pitch"],
            "subtitles": STUDIO["defaults"]["subtitles"]
        }
    }
    manifest = {
        "schema_version": 1,
        "project_id": slug,
        "revision": 1,
        "style": style["id"],
        "content_fingerprint": None,
        "assets": [],
        "scenes": [],
        "previews": [],
        "approval": {
            "status": "pending",
            "timestamp": None,
            "approved_preview_version": None,
            "content_fingerprint": None
        },
        "exports": []
    }
    hyperframes = {
        "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
        "paths": {
            "blocks": "scenes",
            "components": "scenes/components",
            "assets": "assets"
        },
        "media": {"autoProxy": True},
        "authoringSkill": "hyperframes"
    }
    cli = TOOLING["hyperframes_cli"]
    package = {
        "name": slug,
        "private": True,
        "type": "module",
        "scripts": {
            "dev": f"npx --yes {cli} preview",
            "check": f"npx --yes {cli} check",
            "snapshot": f"npx --yes {cli} snapshot",
            "render": f"npx --yes {cli} render"
        }
    }
    orientation = "landscape" if res["width"] > res["height"] else "portrait" if res["height"] > res["width"] else "square"
    index_html = f"""<!doctype html>
<html lang="{language}" data-resolution="{orientation}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={res['width']}, height={res['height']}" />
    <title>{title}</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <script src="assets/vendor/MotionPathPlugin.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {res['width']}px; height: {res['height']}px; overflow: hidden; background: {style['palette']['background']}; }}
      #root {{ position: relative; width: {res['width']}px; height: {res['height']}px; overflow: hidden; background: {style['palette']['background']}; }}
    </style>
  </head>
  <body>
    <div
      id="root"
      data-composition-id="main"
      data-start="0"
      data-duration="{duration:g}"
      data-fps="{fps}"
      data-width="{res['width']}"
      data-height="{res['height']}"
    ></div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
    write_json(pdir / "project.json", project)
    write_json(pdir / "manifest.json", manifest)
    write_json(pdir / "hyperframes.json", hyperframes)
    write_json(pdir / "package.json", package)
    (pdir / "index.html").write_text(index_html, encoding="utf-8")
    manifest["content_fingerprint"] = content_fingerprint(pdir)
    write_json(pdir / "manifest.json", manifest)
    print(f"Created project: {pdir}")
    print(f"  style={style['id']}  aspect={aspect}  {res['width']}x{res['height']}@{fps}  language={language}")
    print("  Empty content directories are created lazily when scenes/assets/narration are added.")


def cmd_asset_scan(args: argparse.Namespace) -> None:
    pdir = project_dir(args.slug)
    mpath = pdir / "manifest.json"
    manifest = read_json(mpath)
    assets_root = pdir / "assets"
    existing = {a.get("path"): a for a in manifest.get("assets", []) if a.get("path")}
    scanned = []

    if assets_root.is_dir():
        for path in sorted(assets_root.rglob("*")):
            if not path.is_file() or path.name.startswith("."):
                continue
            rel = path.relative_to(pdir).as_posix()
            category = path.relative_to(assets_root).parts[0]
            if category in TOOLING_DIRS and not args.include_tooling:
                continue
            prev = existing.get(rel, {})
            info = image_info(path)
            entry = {
                "path": rel,
                "filename": path.name,
                "asset_type": asset_type_for(rel),
                "description": prev.get("description", ""),
                "related_character": prev.get("related_character", ""),
                "related_location": prev.get("related_location", ""),
                "scenes_used": prev.get("scenes_used", []),
                "dimensions": info["dimensions"],
                "has_transparency": info["has_transparency"],
                "size_bytes": path.stat().st_size,
                "sha256": sha256_file(path),
                "status": "available",
                "notes": prev.get("notes", "")
            }
            if info["width"] is not None:
                entry["width"] = info["width"]
                entry["height"] = info["height"]
            scanned.append(entry)

    scanned_paths = {a["path"] for a in scanned}
    for prev in existing.values():
        if prev["path"] not in scanned_paths:
            updated = dict(prev)
            updated["status"] = "missing"
            scanned.append(updated)
    scanned.sort(key=lambda a: a["path"])
    manifest["assets"] = scanned
    manifest["content_fingerprint"] = content_fingerprint(pdir)
    write_json(mpath, manifest)

    print(f"Scanned {len(scanned)} asset(s) in {pdir}")
    for a in scanned:
        dims = a.get("dimensions") or "n/a"
        alpha = "alpha" if a.get("has_transparency") else ""
        print(f"  [{a['status']}] {a['path']}  {a['asset_type']}  {dims} {alpha}".rstrip())

    # Report storyboard requirements that are not yet satisfied, if a plan exists.
    plan_path = pdir / "storyboard" / "plan.json"
    if plan_path.is_file():
        plan = read_json(plan_path)
        names = {a["filename"].lower() for a in scanned if a.get("status") == "available"}
        required = set()
        for scene in plan.get("scenes", []):
            for item in scene.get("required_assets", []):
                name = item.get("filename") if isinstance(item, dict) else str(item)
                if name:
                    required.add(name)
        missing = sorted(name for name in required if Path(name).name.lower() not in names)
        if missing:
            print(f"Missing required assets ({len(missing)}):")
            for name in missing:
                print(f"  - {name}")
        elif required:
            print("All storyboard-required assets are present.")


def cmd_fingerprint(args: argparse.Namespace) -> None:
    pdir = project_dir(args.slug)
    digest = content_fingerprint(pdir)
    manifest = read_json(pdir / "manifest.json")
    if args.check:
        approved = manifest.get("approval", {}).get("content_fingerprint")
        ok = bool(approved) and approved == digest
        print(f"fingerprint: {digest}")
        print(f"approval matches current content: {ok}")
        if not ok:
            raise SystemExit(1)
    else:
        print(digest)


def _check_ref(ref: str, html_file: Path, pdir: Path) -> str | None:
    if not ref or ref.startswith(("http://", "https://", "data:", "//")):
        return None
    ref = ref.split("?")[0].split("#")[0]
    if (html_file.parent / ref).is_file() or (pdir / ref).is_file():
        return None
    return ref


def cmd_preflight(args: argparse.Namespace) -> None:
    pdir = project_dir(args.slug)
    errors: list[str] = []
    checks: list[str] = []
    project_path = pdir / "project.json"
    manifest_path = pdir / "manifest.json"
    index_path = pdir / "index.html"

    if not project_path.is_file():
        fail(f"Missing {project_path}")
    project = read_json(project_path)
    if not manifest_path.is_file():
        errors.append("Missing manifest.json")
        manifest = {}
    else:
        manifest = read_json(manifest_path)

    style_id = project.get("style")
    try:
        load_style(style_id)
        checks.append(f"style: {style_id}")
    except SystemExit:
        errors.append(f"Unknown style: {style_id}")

    if not index_path.is_file():
        errors.append("Missing root index.html")
    else:
        html = index_path.read_text(encoding="utf-8")
        for attr in ("data-composition-id", "data-width", "data-height", "data-fps", "data-duration"):
            if attr not in html:
                errors.append(f"Root index.html missing {attr}")
        m = re.search(r'data-duration="([\d.]+)"', html)
        if m and float(m.group(1)) <= 0:
            errors.append("Root data-duration must be > 0")
        checks.append("root composition attributes")

    for fname in ("hyperframes.json", "package.json"):
        if not (pdir / fname).is_file():
            errors.append(f"Missing {fname}")
    checks.append("HyperFrames config and package scripts")

    # Resolve composition and media references in root + scene HTML.
    html_files = [index_path] + sorted((pdir / "scenes").glob("*.html")) if (pdir / "scenes").is_dir() else [index_path]
    seen_ids: set[str] = set()
    for hfile in html_files:
        text = hfile.read_text(encoding="utf-8")
        id_m = re.search(r'data-composition-id="([^"]+)"', text)
        if id_m:
            cid = id_m.group(1)
            if cid in seen_ids:
                errors.append(f"Duplicate composition id '{cid}' in {hfile.relative_to(pdir)}")
            seen_ids.add(cid)
        for ref in ATTR_RE.findall(text):
            broken = _check_ref(ref, hfile, pdir)
            if broken:
                errors.append(f"Broken reference '{broken}' in {hfile.relative_to(pdir).as_posix()}")
    checks.append(f"references across {len(html_files)} composition file(s)")

    assets = manifest.get("assets", [])
    for a in assets:
        rel = a.get("path", "")
        status = a.get("status")
        exists = (pdir / rel).is_file() if rel else False
        if status == "available" and not exists:
            errors.append(f"Manifest asset marked available but missing: {rel}")
        elif status == "missing" and exists:
            errors.append(f"Manifest asset marked missing but present (run asset-scan): {rel}")
    checks.append(f"{len(assets)} manifest asset(s)")

    approval = manifest.get("approval", {})
    if approval.get("status") == "approved":
        digest = content_fingerprint(pdir)
        if approval.get("content_fingerprint") != digest:
            errors.append("Approval invalid: production content changed since approval")
        version = approval.get("approved_preview_version")
        if not version:
            errors.append("Approval missing approved_preview_version")
        else:
            pv = next((p for p in manifest.get("previews", []) if p.get("version") == version), None)
            if not pv:
                errors.append(f"Approved preview version '{version}' not found")
            elif pv.get("type") != "browser-preview" and not (pdir / pv.get("path", "")).is_file():
                errors.append(f"Approved preview file for '{version}' not found")
        checks.append("approval gate")
    else:
        checks.append("approval gate (pending)")

    # Timeline continuity & determinism lint.
    warnings: list[str] = []
    if index_path.is_file():
        index_html = index_path.read_text(encoding="utf-8")
        root_dur_m = re.search(r'data-duration="([\d.]+)"', index_html)
        root_dur = float(root_dur_m.group(1)) if root_dur_m else None
        clip_tags = re.findall(r'<div\b[^>]*class="[^"]*\bclip\b[^"]*"[^>]*>', index_html)
        clips: list[tuple[str, float, float, str]] = []
        for idx, tag in enumerate(clip_tags, 1):
            cid_m = re.search(r'data-composition-id="([^"]+)"', tag)
            st_m = re.search(r'data-start="([\d.]+)"', tag)
            du_m = re.search(r'data-duration="([\d.]+)"', tag)
            tk_m = re.search(r'data-track-kind="([^"]+)"', tag)
            ti_m = re.search(r'data-track-index="([^"]+)"', tag)
            cid = cid_m.group(1) if cid_m else f"clip-{idx}"
            tk = tk_m.group(1) if tk_m else "graphics"
            ti = ti_m.group(1) if ti_m else "0"
            if not st_m or not du_m:
                errors.append(f"Clip '{cid}' in index.html missing numeric data-start or data-duration")
                continue
            st, du = float(st_m.group(1)), float(du_m.group(1))
            if du <= 0:
                errors.append(f"Clip '{cid}' in index.html must have data-duration > 0")
            clips.append((cid, st, du, f"{tk}:{ti}"))
        # Check sequential continuity on the primary graphics track (track 0, excluding captions/overlays).
        primary_clips = [(c, s, d) for c, s, d, tr in clips if tr == "graphics:0" and "caption" not in c.lower()]
        if primary_clips:
            clips_sorted = sorted(primary_clips, key=lambda c: c[1])
            for (c1, s1, d1), (c2, s2, _) in zip(clips_sorted, clips_sorted[1:]):
                end1 = s1 + d1
                if abs(end1 - s2) > 0.05:
                    warnings.append(f"Timeline gap/overlap between '{c1}' (ends {end1:.2f}s) and '{c2}' (starts {s2:.2f}s)")
        if clips:
            max_end = max(s + d for _, s, d, _ in clips)
            if root_dur is not None and abs(max_end - root_dur) > 0.05:
                warnings.append(f"Root data-duration ({root_dur:.2f}s) differs from clip end ({max_end:.2f}s)")
        checks.append(f"timeline ({len(clips)} clip(s))")

    for hfile in html_files:
        text = hfile.read_text(encoding="utf-8")
        rel_h = hfile.relative_to(pdir).as_posix()
        if "Date.now(" in text:
            errors.append(f"Non-deterministic Date.now() in {rel_h}")
        if re.search(r'\brepeat\s*:\s*-1\b', text):
            errors.append(f"Non-deterministic GSAP repeat: -1 in {rel_h}")
        if "requestAnimationFrame(" in text:
            errors.append(f"Non-deterministic requestAnimationFrame() in {rel_h} (drive rendering from GSAP/HyperFrames timeline)")
        if hfile.parent.name == "scenes" and "window.__timelines" not in text:
            errors.append(f"Scene {rel_h} missing window.__timelines registration")
        if "Math.random(" in text:
            warnings.append(f"Math.random() found in {rel_h} (ensure a deterministic seeded PRNG is used)")
        if re.search(r'(?:src|href)=["\']https?://', text):
            warnings.append(f"External HTTP(S) URL in {rel_h} (prefer local vendored assets for offline determinism)")
    checks.append("determinism and HyperFrames contract lint")

    if getattr(args, "strict", False) and warnings:
        errors.extend(f"[strict] {w}" for w in warnings)

    result = {"ok": not errors, "checks": checks, "warnings": warnings, "errors": errors}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for item in checks:
            print(f"[OK] {item}")
        for warn in warnings:
            print(f"[WARN] {warn}")
        for err in errors:
            print(f"[ERROR] {err}")
        print(f"PREFLIGHT: {'PASS' if not errors else 'FAIL'} ({len(errors)} error(s), {len(warnings)} warning(s))")
    if errors:
        raise SystemExit(1)


def cmd_approve(args: argparse.Namespace) -> None:
    pdir = project_dir(args.slug)
    expected = STUDIO["approval"]["phrase"]
    if args.phrase.strip() != expected:
        fail(f"Approval phrase mismatch. Expected exact phrase: {expected!r}")
    manifest_path = pdir / "manifest.json"
    if not manifest_path.is_file():
        fail(f"Missing {manifest_path}")
    manifest = read_json(manifest_path)
    previews = manifest.setdefault("previews", [])
    if args.preview == "live-browser":
        if not any(p.get("version") == "live-browser" for p in previews):
            previews.append({"version": "live-browser", "type": "browser-preview", "timestamp": now_iso()})
    else:
        pv = next((p for p in previews if p.get("version") == args.preview), None)
        if not pv or not (pdir / pv.get("path", "")).is_file():
            fail(f"Preview version '{args.preview}' not found on disk. Run preview first or pass --preview live-browser.")
    digest = content_fingerprint(pdir)
    manifest["content_fingerprint"] = digest
    manifest["approval"] = {
        "status": "approved",
        "timestamp": now_iso(),
        "approved_preview_version": args.preview,
        "content_fingerprint": digest,
    }
    write_json(manifest_path, manifest)
    print(f"Approved '{args.slug}' (preview={args.preview}, fingerprint={digest[:12]}...)")


def _parse_focus(value: str) -> float:
    named = {"left": 0.25, "center": 0.5, "right": 0.75}
    low = value.strip().lower()
    if low in named:
        return named[low]
    try:
        num = float(low)
    except ValueError:
        fail(f"Invalid --focus value '{value}'. Use left, center, right, or a float in [0.0, 1.0].")
    if not (0.0 <= num <= 1.0):
        fail(f"--focus must be between 0.0 and 1.0 (got {num}).")
    return num


def _probe_media(path: Path) -> dict:
    ffprobe_bin = shutil.which(TOOLING.get("ffprobe_bin", "ffprobe"))
    if not ffprobe_bin:
        fail("ffprobe not found on PATH.")
    res = subprocess.run(
        [ffprobe_bin, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
        capture_output=True, text=True, check=False,
    )
    if res.returncode != 0:
        fail(f"ffprobe failed on {path}: {res.stderr.strip()}")
    return json.loads(res.stdout)


def cmd_export_vertical(args: argparse.Namespace) -> None:
    pdir = project_dir(args.slug)
    preset = STUDIO.get("export_presets", {}).get("vertical", {})
    out_w = int(preset.get("width", 1080))
    out_h = int(preset.get("height", 1920))
    fps = int(preset.get("fps", 30))
    crf = int(preset.get("crf", 18))
    x264_preset = preset.get("preset", "medium")
    profile = preset.get("profile", "high")
    level = preset.get("level", "4.1")
    pix_fmt = preset.get("pixel_format", "yuv420p")
    aud_sr = int(preset.get("audio_sample_rate", 48000))
    aud_br = str(preset.get("audio_bitrate", "192k"))

    if not args.test:
        manifest_path = pdir / "manifest.json"
        manifest = read_json(manifest_path) if manifest_path.is_file() else {}
        approval = manifest.get("approval", {})
        if approval.get("status") != "approved":
            fail("Final export blocked: preview approval not recorded. Run 'studio.py approve' first or pass --test for preview/.")
        if content_fingerprint(pdir) != approval.get("content_fingerprint"):
            fail("Final export blocked: content changed since approval. Re-preview and re-approve first.")

    src_path = Path(args.input) if Path(args.input).is_absolute() else (pdir / args.input)
    if not src_path.is_file():
        fail(f"Input video not found: {src_path}")

    default_dir = "preview" if args.test else "final"
    out_rel = args.output or f"{default_dir}/{args.slug}_{args.platform}.mp4"
    out_path = Path(out_rel) if Path(out_rel).is_absolute() else (pdir / out_rel)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    probe = _probe_media(src_path)
    v_stream = next((s for s in probe.get("streams", []) if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in probe.get("streams", []) if s.get("codec_type") == "audio"), None)
    if not v_stream:
        fail(f"No video stream found in {src_path}")
    src_w = int(v_stream["width"])
    src_h = int(v_stream["height"])
    in_dur = float(probe.get("format", {}).get("duration", 0.0))

    target_ar = out_w / out_h
    src_ar = src_w / src_h
    if src_ar <= target_ar + 0.02:
        # Portrait or 9:16 source: preserve composition, scale cleanly without distortion or blur fill.
        vf = f"scale={out_w}:{out_h}:flags=lanczos,setsar=1"
        reframe_mode = "portrait-preserve"
    else:
        # Landscape/wider source: full-screen subject-aware crop (no blurred background, no letterboxing).
        crop_w = int(round(src_h * target_ar))
        if crop_w % 2 != 0:
            crop_w -= 1
        max_x = max(0, src_w - crop_w)
        if args.pan_from is not None and args.pan_to is not None and in_dur > 0:
            p0 = _parse_focus(str(args.pan_from))
            p1 = _parse_focus(str(args.pan_to))
            x_expr = f"'{max_x}*({p0:.4f}+({p1 - p0:.4f})*t/{in_dur:.3f})'"
            vf = f"crop={crop_w}:{src_h}:x={x_expr}:y=0,scale={out_w}:{out_h}:flags=lanczos,setsar=1"
            reframe_mode = f"dynamic-pan({p0:.2f}->{p1:.2f})"
        else:
            focus = _parse_focus(args.focus)
            crop_x = int(round(max_x * focus))
            vf = f"crop={crop_w}:{src_h}:{crop_x}:0,scale={out_w}:{out_h}:flags=lanczos,setsar=1"
            reframe_mode = f"subject-crop(focus={focus:.2f},crop={crop_w}x{src_h}@{crop_x})"

    ffmpeg_bin = shutil.which(TOOLING.get("ffmpeg_bin", "ffmpeg"))
    if not ffmpeg_bin:
        fail("ffmpeg not found on PATH.")
    cmd = [
        ffmpeg_bin, "-y", "-i", str(src_path),
        "-vf", vf,
        "-c:v", "libx264", "-preset", x264_preset, "-crf", str(crf),
        "-profile:v", profile, "-level", level, "-pix_fmt", pix_fmt, "-r", str(fps),
    ]
    if a_stream:
        cmd.extend(["-c:a", "aac", "-ar", str(aud_sr), "-ac", "2", "-b:a", aud_br])
    else:
        cmd.append("-an")
    cmd.extend(["-movflags", "+faststart", str(out_path)])

    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        fail(f"ffmpeg vertical export failed:\n{res.stderr[-1500:]}")

    out_probe = _probe_media(out_path)
    ov = next((s for s in out_probe.get("streams", []) if s.get("codec_type") == "video"), None)
    oa = next((s for s in out_probe.get("streams", []) if s.get("codec_type") == "audio"), None)
    out_dur = float(out_probe.get("format", {}).get("duration", 0.0))
    out_size = int(out_probe.get("format", {}).get("size", 0))
    if not ov or int(ov["width"]) != out_w or int(ov["height"]) != out_h:
        fail(f"Output dimension mismatch: expected {out_w}x{out_h}, got {ov}")
    if ov.get("pix_fmt") != pix_fmt or ov.get("codec_name") != "h264":
        fail(f"Output video codec/pix_fmt mismatch: {ov.get('codec_name')}/{ov.get('pix_fmt')}")
    if oa and (oa.get("codec_name") != "aac" or int(oa.get("sample_rate", 0)) != aud_sr):
        fail(f"Output audio mismatch: {oa.get('codec_name')}@{oa.get('sample_rate')}")

    if not args.test and (pdir / "manifest.json").is_file():
        manifest = read_json(pdir / "manifest.json")
        manifest.setdefault("exports", []).append({
            "platform": args.platform,
            "path": str(out_path.relative_to(pdir)),
            "width": out_w,
            "height": out_h,
            "fps": fps,
            "duration_seconds": round(out_dur, 3),
            "size_bytes": out_size,
            "video_codec": "h264",
            "pixel_format": pix_fmt,
            "audio_codec": "aac" if oa else None,
            "audio_sample_rate": aud_sr if oa else None,
            "reframe_mode": reframe_mode,
            "content_fingerprint": manifest.get("content_fingerprint", ""),
            "timestamp": now_iso(),
        })
        write_json(pdir / "manifest.json", manifest)

    print(f"Exported vertical MP4: {out_path}")
    print(f"  platform={args.platform}  {out_w}x{out_h}@{fps}fps  {pix_fmt}  reframe={reframe_mode}")
    print(f"  audio={'aac/' + str(aud_sr) + 'Hz' if oa else 'none'}  duration={out_dur:.2f}s  size={out_size}B")


def _find_skill_dirs() -> set[str]:
    found: set[str] = set()
    for base in (
        ROOT / ".agents" / "skills",
        Path.home() / ".agents" / "skills",
        Path.home() / ".gemini" / "antigravity" / "skills",
    ):
        if base.is_dir():
            for item in base.iterdir():
                if (item / "SKILL.md").is_file() or item.is_symlink():
                    found.add(item.name)
    return found


def cmd_doctor(args: argparse.Namespace) -> None:
    tools = {
        "hyperframes": shutil.which(TOOLING.get("hyperframes_bin", "hyperframes")),
        "npx": shutil.which("npx"),
        "ffmpeg": shutil.which(TOOLING.get("ffmpeg_bin", "ffmpeg")),
        "ffprobe": shutil.which(TOOLING.get("ffprobe_bin", "ffprobe")),
        "watch-skill": shutil.which(TOOLING.get("watch_skill_bin", "watch-skill"))
        or (str(Path.home() / ".local" / "bin" / "watch-skill") if (Path.home() / ".local" / "bin" / "watch-skill").is_file() else None),
    }
    edge_py = (ROOT / TOOLING["edge_tts_python"]).resolve()
    tools["edge_tts_python"] = str(edge_py) if edge_py.is_file() else None

    installed_skills = _find_skill_dirs()
    skill_groups = {
        "studio_core": [
            "studio-production-director", "studio-script-analyzer", "studio-storyboard-designer",
            "studio-asset-manager", "studio-animation-director", "studio-voice-director",
            "studio-sound-designer", "studio-quality-inspector", "studio-export-manager",
        ],
        "hyperframes": ["hyperframes", "hyperframes-cli", "hyperframes-registry", "media-use", "reverse-any-video", "style-sampling"],
        "threejs": ["threejs-fundamentals", "threejs-animation", "threejs-materials", "threejs-lighting", "threejs-performance"],
        "watch_skill": ["watch", "watching-videos", "the-loop", "extracting-structure", "asking-with-evidence", "video-memory"],
        "rea": ["reverse-engineer-anything"],
        "reel_styles": [
            "breakdown", "dan-koe", "graph", "kurzgesagt", "map-route", "minecraft",
            "minimalistic-graphics", "ps2", "roblox", "sims", "stick-figure", "vox",
            "zach-3d-films", "zach-d-films",
        ],
    }
    skill_report = {
        group: {
            "present": [s for s in names if s in installed_skills],
            "missing": [s for s in names if s not in installed_skills],
        }
        for group, names in skill_groups.items()
    }
    ok = all(tools.values()) and not skill_report["studio_core"]["missing"] and not skill_report["hyperframes"]["missing"]
    report = {"ok": ok, "tools": tools, "skills": skill_report}
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print("=== Tooling ===")
        for name, path in tools.items():
            print(f"[{'OK' if path else 'MISSING'}] {name}: {path or 'not found'}")
        print("=== Skill Groups ===")
        for group, data in skill_report.items():
            miss = data["missing"]
            status = "OK" if not miss else "WARN"
            print(f"[{status}] {group}: {len(data['present'])}/{len(data['present']) + len(miss)} installed"
                  + (f" (missing: {', '.join(miss)})" if miss else ""))
    if not ok:
        raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Animation Studio production engine")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("init-project", help="Create a new isolated video project")
    p.add_argument("slug")
    p.add_argument("--style", default=STUDIO["default_style"])
    p.add_argument("--title", default=None)
    p.add_argument("--language", default=STUDIO["defaults"]["language"])
    p.add_argument("--aspect", default=STUDIO["defaults"]["aspect_ratio"])
    p.add_argument("--duration", type=float, default=None)
    p.add_argument("--audience", default="")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_init_project)

    p = sub.add_parser("asset-scan", help="Scan supplied assets and update manifest.json")
    p.add_argument("slug")
    p.add_argument("--include-tooling", action="store_true")
    p.set_defaults(func=cmd_asset_scan)

    p = sub.add_parser("fingerprint", help="Compute or verify the production content fingerprint")
    p.add_argument("slug")
    p.add_argument("--check", action="store_true", help="Compare with approved fingerprint")
    p.set_defaults(func=cmd_fingerprint)

    p = sub.add_parser("preflight", help="Run structural and approval preflight checks")
    p.add_argument("slug")
    p.add_argument("--json", action="store_true")
    p.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    p.set_defaults(func=cmd_preflight)

    p = sub.add_parser("approve", help="Record explicit preview approval in manifest.json")
    p.add_argument("slug")
    p.add_argument("--preview", default="live-browser", help="Preview version (e.g. v1 or live-browser)")
    p.add_argument("--phrase", required=True, help="Exact approval phrase from studio.json")
    p.set_defaults(func=cmd_approve)

    p = sub.add_parser("doctor", help="Verify studio CLI tooling and installed skill groups")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_doctor)

    p = sub.add_parser("export-vertical", help="Export full-screen 9:16 (1080x1920) vertical MP4 without blur/letterbox")
    p.add_argument("slug")
    p.add_argument("--input", required=True, help="Source MP4 path (relative to project dir or absolute)")
    p.add_argument("--platform", default="tiktok", choices=["tiktok", "reels", "shorts", "instagram"])
    p.add_argument("--output", default=None, help="Output MP4 path (defaults to final/<slug>_<platform>.mp4)")
    p.add_argument("--focus", default="center", help="Horizontal crop focus: left, center, right, or 0.0..1.0")
    p.add_argument("--pan-from", type=float, default=None, help="Optional dynamic pan start focus (0.0..1.0)")
    p.add_argument("--pan-to", type=float, default=None, help="Optional dynamic pan end focus (0.0..1.0)")
    p.add_argument("--test", action="store_true", help="Write test render to preview/ without requiring final approval")
    p.set_defaults(func=cmd_export_vertical)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
