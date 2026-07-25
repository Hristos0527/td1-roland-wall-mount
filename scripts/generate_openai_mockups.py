#!/usr/bin/env python3
"""Generate photoreal use-case mockups via OpenAI Images API (DALL-E 3 / gpt-image-1).

Requires OPENAI_API_KEY in the environment (GluX team secret — copy to personal
Cloud Environment if this agent runs there).

Usage:
  export OPENAI_API_KEY=sk-...
  python3 scripts/generate_openai_mockups.py
  python3 scripts/generate_openai_mockups.py --model dall-e-3 --quality hd
"""

from __future__ import annotations

import argparse
import base64
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / "preview"

MOCKUPS = [
    {
        "file": "20_use_case_playing.png",
        "prompt": (
            "Photorealistic interior side view of a small European bedroom. "
            "A Roland TD-1K electronic drum kit mounted on the wall: two black printed "
            "folding wall brackets with door hinges attach to a white wall at cymbal height "
            "and snare height. Each bracket holds a horizontal chrome 25mm rack pipe extending "
            "into the room with Roland pads and cymbals. No vertical center spine pipe, "
            "no floor-standing rack legs — only kick pedal and hi-hat stand on the floor. "
            "Natural daylight, realistic proportions, product visualization style, 16:9."
        ),
    },
    {
        "file": "21_use_case_stowed_guest_bed.png",
        "prompt": (
            "Photorealistic interior side view of the same bedroom. "
            "The Roland TD-1 wall-mounted drum rack is folded flat against the wall — "
            "two hinged black wall arms collapsed so pipes and pads hang vertically beside "
            "the wall. A guest pull-out bed (vendégágy) is extended from a sofa or cabinet "
            "into the cleared floor space where the drum rack legs used to be. "
            "No drum stand legs on the floor. Warm evening light, cozy apartment, 16:9."
        ),
    },
    {
        "file": "22_use_case_wall_arms_diagram.png",
        "prompt": (
            "Clean technical illustration, slight 3D render style, white background. "
            "Wall on the left with TWO separate folding wall-mount brackets at different "
            "heights (upper cymbal rod, lower snare/tom rod). Each bracket: hinge plate on "
            "wall, angled arm, clamp on horizontal chrome pipe. Roland TD-1 pads on pipes. "
            "Labels implied by layout only — no text. Show absence of vertical Pipe C and "
            "floor rack legs. Orthographic side view, educational product diagram."
        ),
    },
]


def generate_image(
    api_key: str,
    prompt: str,
    model: str,
    size: str,
    quality: str,
) -> bytes:
    body = {
        "model": model,
        "prompt": prompt,
        "n": 1,
        "size": size,
    }
    if model == "dall-e-3":
        body["quality"] = quality

    data = __import__("json").dumps(body).encode()
    req = urllib.request.Request(
        "https://api.openai.com/v1/images/generations",
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        payload = __import__("json").load(resp)

    item = payload["data"][0]
    if "b64_json" in item:
        return base64.b64decode(item["b64_json"])
    url = item.get("url")
    if not url:
        raise RuntimeError(f"No image in response: {payload}")
    with urllib.request.urlopen(url, timeout=120) as img_resp:
        return img_resp.read()


def main() -> int:
    parser = argparse.ArgumentParser(description="OpenAI mockups for TD-1 wall mount")
    parser.add_argument(
        "--model",
        default=os.environ.get("OPENAI_IMAGE_MODEL", "dall-e-3"),
        help="dall-e-3 or gpt-image-1",
    )
    parser.add_argument("--size", default="1792x1024", help="Image size")
    parser.add_argument("--quality", default="standard", choices=["standard", "hd"])
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print(
            "ERROR: OPENAI_API_KEY not set.\n"
            "Copy from GluX team Cloud Environment (see linx-presentation-site "
            "docs/TEAM_SECRETS.md) into personal environment "
            "7e21c823-4e0d-48a2-a1b6-1094da13c477.",
            file=sys.stderr,
        )
        return 1

    PREVIEW.mkdir(parents=True, exist_ok=True)

    for spec in MOCKUPS:
        out = PREVIEW / spec["file"]
        print(f"Generating {out.name} ...")
        if args.dry_run:
            print(f"  prompt: {spec['prompt'][:80]}...")
            continue
        try:
            raw = generate_image(
                api_key, spec["prompt"], args.model, args.size, args.quality
            )
        except urllib.error.HTTPError as e:
            err = e.read().decode(errors="replace")
            print(f"OpenAI API error for {out.name}: {e.code} {err}", file=sys.stderr)
            return 1
        out.write_bytes(raw)
        print(f"  wrote {out} ({len(raw)} bytes)")

    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
