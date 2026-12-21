def analyze_proportions(p):
    """Visual garment-fit heuristics; not a medical or attractiveness assessment."""
    shoulder = float(p["shoulder"])
    chest = float(p["chest"])
    waist = float(p["waist"])
    hip = float(p["hip"])
    height = float(p["height"])
    inseam = float(p["inseam"])
    torso = float(p["torso"])
    thigh = float(p["thigh"])

    delta = chest - hip
    waist_drop_chest = chest - waist
    waist_drop_hip = hip - waist

    if abs(delta) <= 5 and waist_drop_chest >= 12 and waist_drop_hip >= 12:
        shape = "توازن سینه و باسن با کمر مشخص"
    elif delta >= 7:
        shape = "حجم نسبی بیشتر در بالاتنه"
    elif delta <= -7:
        shape = "حجم نسبی بیشتر در پایین‌تنه"
    elif waist_drop_chest < 10 and waist_drop_hip < 10:
        shape = "تفاوت محیطی ملایم در تنه"
    else:
        shape = "تناسبات ترکیبی"

    shoulder_chest = shoulder / max(chest, 1)
    leg_ratio = inseam / max(height, 1)
    torso_leg = torso / max(inseam, 1)

    notes = []
    if leg_ratio < 0.43:
        notes.append("قد داخل پا نسبت به قد کلی کوتاه‌تر است؛ می‌توان خط عمودی پایین‌تنه و فاق متناسب را بررسی کرد.")
    elif leg_ratio > 0.49:
        notes.append("قد داخل پا نسبت به قد کلی بلندتر است؛ قد شلوار و محل شکست پارچه روی کفش را دقیق تنظیم کن.")
    else:
        notes.append("نسبت قد داخل پا به قد کلی در محدوده میانی ورودی قرار دارد.")

    if shoulder_chest < 0.39:
        notes.append("برای انتخاب کت یا بالاتنه ساختارمند، اندازه سرشانه و آزادی حلقه آستین را با دقت بررسی کن.")
    if waist_drop_chest < 10 and waist_drop_hip < 10:
        notes.append("برش‌های ساختارمند یا لایه‌پوشی کنترل‌شده می‌توانند خطوط بصری بیشتری ایجاد کنند.")
    if thigh > hip * 0.62:
        notes.append("در انتخاب شلوار، فضای ران و الگوی فاق را در اولویت قرار بده؛ فقط به سایز کمر اکتفا نکن.")

    return {
        "shape": shape,
        "chest_hip_delta": round(delta, 1),
        "chest_hip_delta_label": f"{abs(delta):.0f} cm اختلاف",
        "wh_ratio": waist / max(hip, 1),
        "leg_ratio": leg_ratio,
        "torso_leg_ratio": torso_leg,
        "notes": notes,
    }


def silhouette_guidance(p, body):
    height = p["height"]
    fit = p["fit"]
    shape = body["shape"]
    tips = []

    if height < 165:
        tips.append("برای ایجاد امتداد بصری، می‌توان رنگ‌های نزدیک در بالا و پایین یا خطوط عمودی ظریف را امتحان کرد؛ این یک انتخاب زیبایی‌شناختی است، نه الزام.")
    elif height > 185:
        tips.append("قد بلند امکان بازی با لایه‌ها و اختلاف طول بالاتنه و پایین‌تنه را می‌دهد؛ قد آستین و شلوار را دقیق تنظیم کن.")
    else:
        tips.append("برای حفظ تعادل کلی، نسبت قد بالاتنه به پایین‌تنه و محل قرارگیری کمر شلوار را هنگام پرو بررسی کن.")

    if "بالاتنه" in shape:
        tips.append("برای تعادل بصری، پایین‌تنه با ساختار یا حجم کنترل‌شده و بالاتنه با جزئیات کمتر را می‌توان امتحان کرد.")
    elif "پایین‌تنه" in shape:
        tips.append("برای ایجاد تعادل بصری، جزئیات یقه، لایه سبک یا ساختار ملایم در بالاتنه قابل بررسی است.")
    elif "کمر مشخص" in shape:
        tips.append("برش‌هایی که خط کمر را بدون کشش یا تنگی اضافه مشخص می‌کنند، گزینه مناسبی برای امتحان هستند.")

    if fit == "اورسایز":
        tips.append("در استایل اورسایز، بهتر است حجم لباس با قد و ساختار شانه هماهنگ شود و همه اجزا هم‌زمان بیش از حد حجیم نباشند.")
    elif fit == "اسلیم":
        tips.append("فیت اسلیم باید بدون کشش در سینه، باسن، ران و محل دکمه‌ها باشد.")
    elif fit == "ریلکس":
        tips.append("فیت ریلکس آزادی حرکت می‌دهد؛ طول و افت پارچه را کنترل کن تا فرم لباس بیش از حد بی‌شکل نشود.")
    else:
        tips.append("در فیت رگولار، خط سرشانه، آزادی سینه و فضای ران معیارهای مهم‌تری از برچسب سایز هستند.")

    return tips
