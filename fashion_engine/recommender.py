from .body import analyze_proportions, silhouette_guidance
from .color import color_harmony, undertone_adjustment
from .catalog import STYLE_CATALOG, SEASON_FABRICS, TOP_COLOR_PAIRS

def _pick_color_pair(p, palette, offset=0):
    avoid = set(p["avoid_colors"])
    preferred = set(p["preferred_colors"])
    top_fixed = p["top_color"]
    bottom_fixed = p["bottom_color"]

    candidates = []
    for top, bottom in TOP_COLOR_PAIRS:
        if top in avoid or bottom in avoid:
            continue
        if top_fixed != "بدون ترجیح" and top != top_fixed:
            top = top_fixed
        if bottom_fixed != "بدون ترجیح" and bottom != bottom_fixed:
            bottom = bottom_fixed
        if top in avoid or bottom in avoid:
            continue
        if top not in palette or bottom not in palette:
            continue
        score, reason = color_harmony(top, bottom, palette)
        bonus = (4 if top in preferred else 0) + (4 if bottom in preferred else 0)
        if p["color_contrast"] == "کم" and score < 85:
            bonus -= 8
        elif p["color_contrast"] == "زیاد" and score < 80:
            bonus += 2
        candidates.append((score + bonus, top, bottom, reason))
    if not candidates:
        safe = [c for c in palette if c not in avoid]
        top = top_fixed if top_fixed != "بدون ترجیح" else (safe[0] if safe else "سفید")
        bottom = bottom_fixed if bottom_fixed != "بدون ترجیح" else (safe[1] if len(safe) > 1 else "مشکی")
        score, reason = color_harmony(top, bottom, palette)
        return top, bottom, score, reason
    candidates.sort(reverse=True)
    chosen = candidates[min(offset, len(candidates)-1)]
    return chosen[1], chosen[2], chosen[0], chosen[3]

def _fit_notes(p):
    style = p["style"]
    season = p["season"]
    top_fabric = p["top_fabric"]
    bottom_fabric = p["bottom_fabric"]
    suitable = SEASON_FABRICS[season]
    if top_fabric == "بدون محدودیت":
        top_fabric = suitable[0]
    if bottom_fabric == "بدون محدودیت":
        bottom_fabric = suitable[min(1, len(suitable)-1)]
    note = f"{top_fabric} برای بالاتنه و {bottom_fabric} برای پایین‌تنه؛ با توجه به فصل {season} انتخاب شده‌اند."
    if season == "تابستان":
        note += " تنفس‌پذیری، وزن کم و گردش هوا اولویت دارند."
    elif season == "زمستان":
        note += " ضخامت، عایق‌بودن و امکان لایه‌پوشی اهمیت دارند."
    return top_fabric, bottom_fabric, note

def _garment_type(requested, options, default):
    return default if requested == "پیشنهاد سیستم" else requested

def generate_recommendations(p, palette, count=3):
    body = analyze_proportions(p)
    silhouette = silhouette_guidance(p, body)
    catalog = STYLE_CATALOG[p["style"]]
    top_fabric, bottom_fabric, fabric_note = _fit_notes(p)

    outfits = []
    for i in range(count):
        top_color, bottom_color, color_score, color_reason = _pick_color_pair(p, palette, i)
        top_default = catalog["tops"][i % len(catalog["tops"])]
        bottom_default = catalog["bottoms"][i % len(catalog["bottoms"])]
        top = _garment_type(p["top_type"], catalog["tops"], top_default)
        bottom = _garment_type(p["bottom_type"], catalog["bottoms"], bottom_default)
        shoes = catalog["shoes"][i % len(catalog["shoes"])] if p["footwear"] == "پیشنهاد سیستم" else p["footwear"]
        accessory = catalog["accessories"][i % len(catalog["accessories"])]

        if p["top_type"] == "مانتو" or p["gender"] == "زنانه":
            if p["top_type"] == "پیشنهاد سیستم" and p["gender"] == "زنانه":
                top = ["مانتو یا کت سبک با خط سرشانه متناسب", "بلوز خوش‌فرم", "پیراهن با برش تمیز"][i]
        if p["bottom_type"] == "پیشنهاد سیستم" and p["gender"] == "زنانه" and p["style"] in ("کلاسیک", "بوهو", "آوانگارد"):
            bottom = "دامن یا شلوار متناسب با موقعیت" if i == 1 else bottom

        if p["occasion"] in ("مراسم رسمی", "محیط کار") and p["dress_code"] != "آزاد":
            occasion_reason = "فرم کلی و جزئیات به سمت پوشش مرتب و متناسب با فضای رسمی‌تر هدایت شده است."
        elif p["occasion"] == "ورزش":
            occasion_reason = "راحتی حرکت، قابلیت تنفس و عملکرد لباس باید اولویت داشته باشد."
        else:
            occasion_reason = "ترکیب انتخاب‌شده برای استفاده روزمره و موقعیت اعلام‌شده انعطاف‌پذیر است."

        undertone_bonus, undertone_reason = undertone_adjustment(top_color, p["undertone"])
        silhouette_reason = silhouette[i % len(silhouette)]
        style_score = 90
        season_score = 90 if top_fabric in SEASON_FABRICS[p["season"]] else 72
        occasion_score = 90 if p["dress_code"] == "آزاد" or p["occasion"] not in ("مراسم رسمی", "محیط کار") else 86
        score = round(max(55, min(98, color_score * .35 + style_score * .25 + season_score * .20 + occasion_score * .15 + (5 + undertone_bonus) * .05)))

        reasons = [
            f"سبک {p['style']} با توجه به ترجیح ثبت‌شده انتخاب شده است.",
            f"فیت {p['fit']} با آزادی حرکتی و فرم موردنظر هماهنگ شده است.",
            undertone_reason,
            f"سطح بودجه «{p['budget']}» در این نسخه به‌صورت برچسب ترجیح نگهداری می‌شود؛ قیمت واقعی محصول هنوز از فروشگاه دریافت نمی‌شود.",
        ]
        if p["layer_preference"] == "ترجیح می‌دهم داشته باشد":
            reasons.append("یک لایه مکمل مانند کت، ژاکت یا رویه سبک به ست اضافه کن.")
        elif p["layer_preference"] == "ترجیح می‌دهم نداشته باشد":
            reasons.append("ست بدون لایه اضافه و با تمرکز بر فرم اصلی لباس پیشنهاد شده است.")

        outfits.append({
            "name": ["تعادل روزمره", "ترکیب بافت و فرم", "نسخه جایگزین"][i],
            "top": top, "bottom": bottom, "shoes": shoes,
            "accessory": accessory, "top_color": top_color,
            "bottom_color": bottom_color, "score": score,
            "color_reason": color_reason,
            "occasion_reason": occasion_reason,
            "silhouette_reason": silhouette_reason,
            "fabric_note": fabric_note,
            "fit": p["fit"],
            "reasons": reasons,
            "top_hex": palette[top_color],
            "bottom_hex": palette[bottom_color],
        })

    tips = [
        "لباس را در حالت ایستاده و نشسته پرو کن؛ کشش در دکمه‌ها، فاق، ران و حلقه آستین نشانه نیاز به سایز یا الگوی دیگر است.",
        "برای کت و پیراهن، خط سرشانه و محل قرارگیری درز سرشانه را بررسی کن.",
        "برای شلوار، اندازه کمر، باسن، ران، فاق و قد داخل پا را جداگانه بررسی کن.",
        "رنگ روی نمایشگر ممکن است با رنگ واقعی پارچه تفاوت داشته باشد؛ در صورت امکان نمونه پارچه را در نور طبیعی ببین.",
    ]
    return {"body": body, "outfits": outfits, "fitting_tips": tips}
