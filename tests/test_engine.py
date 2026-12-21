from fashion_engine.recommender import generate_recommendations

PALETTE = {"سفید":"#F7F5EF", "سرمه‌ای":"#1D2D50", "کرم":"#E9DCC6",
           "مشکی":"#171717", "زیتونی":"#68734A", "شتری":"#B77B4B"}

def sample_profile():
    return {
        "gender":"مرد","height":175,"weight":75,"shoulder":44,"chest":98,
        "waist":82,"hip":99,"inseam":80,"torso":56,"thigh":56,
        "fit":"رگولار","style":"اسمارت کژوال","occasion":"قرار ملاقات",
        "season":"پاییز","budget":"متوسط","dress_code":"نیمه‌رسمی",
        "color_contrast":"متوسط","top_type":"پیشنهاد سیستم",
        "bottom_type":"پیشنهاد سیستم","top_fabric":"بدون محدودیت",
        "bottom_fabric":"بدون محدودیت","top_color":"بدون ترجیح",
        "bottom_color":"بدون ترجیح","footwear":"پیشنهاد سیستم",
        "pattern":"ساده","layer_preference":"آزاد","undertone":"نامشخص",
        "intensity":"متعادل","avoid_colors":[],"preferred_colors":[],
    }

def test_returns_three_outfits():
    result = generate_recommendations(sample_profile(), PALETTE, count=3)
    assert len(result["outfits"]) == 3
    assert 0 < result["outfits"][0]["score"] <= 100

def test_body_ratio_is_positive():
    result = generate_recommendations(sample_profile(), PALETTE)
    assert result["body"]["wh_ratio"] > 0
