import colorsys
import math

def hex_to_hue(hex_color):
    h = hex_color.lstrip("#")
    r, g, b = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    hue, sat, val = colorsys.rgb_to_hsv(r, g, b)
    return hue * 360, sat, val

def color_harmony(name_a, name_b, palette):
    a, b = palette[name_a], palette[name_b]
    hue_a, sat_a, val_a = hex_to_hue(a)
    hue_b, sat_b, val_b = hex_to_hue(b)
    diff = abs(hue_a - hue_b)
    diff = min(diff, 360 - diff)

    neutral_a = sat_a < 0.16 or val_a < 0.16 or val_a > 0.92
    neutral_b = sat_b < 0.16 or val_b < 0.16 or val_b > 0.92

    if neutral_a or neutral_b:
        return 94, "یکی از رنگ‌ها خنثی است و به‌راحتی با رنگ دیگر ترکیب می‌شود."
    if diff < 25:
        return 91, "ترکیب هم‌خانواده و نزدیک؛ مناسب استایل یکپارچه و آرام."
    if 145 <= diff <= 215:
        return 86, "کنتراست مکمل؛ پرانرژی و چشمگیر، بهتر است شدت یکی از رنگ‌ها کنترل شود."
    if 25 <= diff < 65 or 295 < diff <= 335:
        return 88, "هارمونی نزدیک یا همسایه؛ ترکیب رنگی متعادل با تفاوت قابل مشاهده."
    if 65 <= diff < 145:
        return 78, "کنتراست متوسط تا زیاد؛ با انتخاب یک رنگ غالب و یک رنگ مکمل قابل کنترل است."
    return 82, "ترکیب قابل استفاده؛ نسبت سطح رنگ‌ها و شدت آن‌ها اهمیت دارد."

def undertone_adjustment(color_name, undertone):
    warm = {"کرم", "بژ", "شتری", "قهوه‌ای", "زیتونی", "خردلی", "نارنجی سوخته"}
    cool = {"سرمه‌ای", "آبی روشن", "آبی نفتی", "آبی کبالت", "یاسی", "بنفش", "صورتی چرک"}
    if undertone == "گرم" and color_name in warm:
        return 4, "این رنگ معمولاً با پالت گرم هم‌جهت است."
    if undertone == "سرد" and color_name in cool:
        return 4, "این رنگ معمولاً با پالت سرد هم‌جهت است."
    if undertone == "خنثی":
        return 2, "آندرتون خنثی معمولاً انعطاف بیشتری در انتخاب رنگ دارد."
    return 0, "هماهنگی رنگ با پوست به نور، اشباع و رنگ واقعی پارچه هم وابسته است."
