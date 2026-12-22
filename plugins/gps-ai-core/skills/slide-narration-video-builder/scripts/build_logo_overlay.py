#!/usr/bin/env python3
"""
build_logo_overlay.py - choose and prepare the logo overlay for a narrated
slide video.

The GPS-AI rule: pick the logo slide by slide from the corner behind it.
  - light corner -> standard logo (assets/GPS_AI_Logo.png)
  - dark corner  -> reverse logo  (assets/gpsai-logo-reverse-tight.png)
  - busy corner (a photo, text or graphics) -> try another corner for the
    whole video; if a slide is still busy, use the white badge (build_badge)
    on that slide only, as the last resort.
A typical deck mixes navy title and closing slides with white content
slides, so most videos use both logos.

Typical use (paths are relative to this script, so it works wherever the
skill is installed):

    import os, sys
    sys.path.insert(0, SCRIPTS_DIR)
    from build_logo_overlay import (corner_tones, choose_treatment,
                                    prepare_logo, build_badge,
                                    preview_on_backgrounds, asset_path)

    tones = corner_tones(slide_pngs, corner="top-right")
    plan = choose_treatment(tones)     # one of "standard", "reverse", "badge" per slide
    overlays = build_overlays(plan, target_width=170)   # {treatment: png path}
    # overlay overlays[plan[i]] onto slide segment i
    preview_on_backgrounds(overlays["reverse"], [dark_slide], margin=40, out_dir="previews")

Confirm size and margin with Andrew before finalising; look at the previews,
don't assume visibility. Then overlay each slide's own PNG onto its
segment (ffmpeg command in references/technical-notes.md).
"""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageStat

HERE = os.path.dirname(os.path.abspath(__file__))


def asset_path(name):
    """Absolute path to a file in this skill's assets folder."""
    return os.path.normpath(os.path.join(HERE, "..", "assets", name))


def _corner_box(size, corner, box=(260, 150)):
    w, h = size
    bw, bh = box
    if corner == "top-right":
        return (w - bw, 0, w, bh)
    if corner == "top-left":
        return (0, 0, bw, bh)
    if corner == "bottom-right":
        return (w - bw, h - bh, w, h)
    return (0, h - bh, bw, h)


def corner_tones(slide_paths, corner="top-right", canvas_size=(1920, 1080),
                 light_threshold=170, dark_threshold=110, busy_stddev=38):
    """
    For each slide, classify the target corner as "light", "dark" or "busy".

    Brightness is the mean luminance of the corner region (0-255). Navy and
    teal backgrounds fall under the dark threshold; amber counts as light.
    "busy"
    means a high spread of luminance (photos, text or graphics in the
    corner). A corner between the light and dark thresholds also counts as
    busy, because neither logo reads reliably on mid-tones.

    Returns a list of dicts: {"slide", "tone", "mean", "stddev"}.
    Always look at the busiest-looking slides yourself as well; the numbers
    are a guide, not a guarantee that no content sits in the corner.
    """
    results = []
    for path in slide_paths:
        img = Image.open(path).convert("L").resize(canvas_size, Image.LANCZOS)
        region = img.crop(_corner_box(canvas_size, corner))
        stat = ImageStat.Stat(region)
        mean, std = stat.mean[0], stat.stddev[0]
        if std > busy_stddev:
            tone = "busy"
        elif mean >= light_threshold:
            tone = "light"
        elif mean <= dark_threshold:
            tone = "dark"
        else:
            tone = "busy"
        results.append({"slide": os.path.basename(path), "tone": tone,
                        "mean": round(mean, 1), "stddev": round(std, 1)})
    return results


TREATMENT = {"light": "standard", "dark": "reverse", "busy": "badge"}


def choose_treatment(tones):
    """
    One treatment per slide, in slide order: "standard" for a light corner,
    "reverse" for a dark corner, "badge" for a busy one. If any slide comes
    back "badge", try corner_tones() with another corner first.
    """
    return [TREATMENT[t["tone"]] for t in tones]


def build_overlays(plan, target_width=170, out_dir="."):
    """
    Build only the overlay PNGs the plan needs and return {treatment: path}.
    """
    out = {}
    for treatment in sorted(set(plan)):
        path = os.path.join(out_dir, f"logo_{treatment}.png")
        if treatment == "standard":
            prepare_logo(asset_path("GPS_AI_Logo.png"), path, target_width)
        elif treatment == "reverse":
            prepare_logo(asset_path("gpsai-logo-reverse-tight.png"), path, target_width)
        else:
            build_badge(asset_path("GPS_AI_Logo.png"), path, target_width)
        out[treatment] = path
    return out


def _load_cropped(logo_path):
    """Load a logo and trim transparent padding to its visible mark."""
    logo = Image.open(logo_path).convert("RGBA")
    alpha = logo.getchannel("A")
    if alpha.getextrema()[0] == 255:
        print("WARNING: logo has no transparency (baked-in background); it "
              "will show as a box on coloured slides. Use a transparent logo "
              "for video overlays.")
    bbox = alpha.getbbox()
    if bbox is None:
        raise ValueError(f"{logo_path} is fully transparent; nothing to overlay")
    return logo.crop(bbox)


def prepare_logo(logo_path, out_path, target_width=170):
    """Trim padding, resize to target width (aspect kept) and save."""
    logo = _load_cropped(logo_path)
    scale = target_width / logo.size[0]
    logo = logo.resize((target_width, round(logo.size[1] * scale)), Image.LANCZOS)
    logo.save(out_path)
    print(f"Saved logo overlay: {logo.size} -> {out_path}")
    return logo.size


def build_badge(logo_path, out_path, target_width=170, padding=18,
                corner_radius=16, plate_opacity=235, shadow_opacity=110,
                supersample=4):
    """
    Last resort for busy or mixed corners: the standard logo on a white
    rounded plate with a soft shadow. Not for slides where a plain logo
    would read cleanly.
    """
    logo = _load_cropped(logo_path)
    scale = target_width / logo.size[0]
    target_height = round(logo.size[1] * scale)
    logo = logo.resize((target_width, target_height), Image.LANCZOS)

    badge_w, badge_h = target_width + padding * 2, target_height + padding * 2
    ss = supersample
    big_w, big_h, radius = badge_w * ss, badge_h * ss, corner_radius * ss

    shadow = Image.new("RGBA", (big_w, big_h), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        [(0, 0), (big_w - 1, big_h - 1)], radius=radius,
        fill=(0, 0, 0, shadow_opacity))
    shadow = shadow.filter(ImageFilter.GaussianBlur(6 * ss))
    shifted = Image.new("RGBA", (big_w, big_h), (0, 0, 0, 0))
    shifted.paste(shadow, (0, 3 * ss), shadow)

    plate = Image.new("RGBA", (big_w, big_h), (0, 0, 0, 0))
    ImageDraw.Draw(plate).rounded_rectangle(
        [(0, 0), (big_w - 1, big_h - 1)], radius=radius,
        fill=(255, 255, 255, plate_opacity))

    badge = Image.alpha_composite(shifted, plate).resize((badge_w, badge_h), Image.LANCZOS)
    badge.alpha_composite(logo, (padding, padding))
    badge.save(out_path)
    print(f"Saved badge: {badge.size} -> {out_path}")
    return badge.size


def preview_on_backgrounds(overlay_path, slide_image_paths, margin, out_dir,
                           corner="top-right", canvas_size=(1920, 1080)):
    """
    Composite the overlay onto sample slides (pick at least one light and one
    dark or busy slide) and save preview crops to look at before committing.
    """
    overlay = Image.open(overlay_path).convert("RGBA")
    ow, oh = overlay.size
    os.makedirs(out_dir, exist_ok=True)
    results = []
    cw, ch = canvas_size
    for path in slide_image_paths:
        img = Image.open(path).convert("RGBA").resize(canvas_size, Image.LANCZOS)
        if corner == "top-right":
            x, y = cw - ow - margin, margin
        elif corner == "top-left":
            x, y = margin, margin
        elif corner == "bottom-right":
            x, y = cw - ow - margin, ch - oh - margin
        else:
            x, y = margin, ch - oh - margin
        img.alpha_composite(overlay, (x, y))
        crop = img.crop((max(0, x - 40), max(0, y - 40),
                         min(cw, x + ow + 40), min(ch, y + oh + 40)))
        name = os.path.splitext(os.path.basename(path))[0]
        out_path = os.path.join(out_dir, f"preview_{name}.png")
        crop.save(out_path)
        results.append(out_path)
    return results


if __name__ == "__main__":
    print(__doc__)
