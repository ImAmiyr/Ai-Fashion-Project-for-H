import streamlit as st
from fashion_engine.recommender import generate_recommendations
from fashion_engine.visual import outfit_svg

st.set_page_config(
    page_title="Fashion AI | استایلیست هوشمند",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {font-family: Vazirmatn, sans-serif;}
.stApp {direction:rtl;}
h1,h2,h3,h4,p,label,div {text-align:right;}
.hero {padding:1.4rem 1.5rem;border:1px solid rgba(128,128,128,.25);
border-radius:18px;background:linear-gradient(135deg,rgba(117,91,160,.12),rgba(70,130,140,.08));}
.hero h1 {font-size:2.1rem;margin:0;}
.hero p {opacity:.78;margin:.4rem 0 0;}
.section {padding-top:.6rem;}
.metric-note {font-size:.85rem;opacity:.72;}
.small-note {font-size:.82rem;opacity:.72;}
</style>
""", unsafe_allow_html=True)

COLORS = {
    "مشکی": "#171717", "سفید": "#F7F5EF", "شیری": "#EEE5D5",
    "طوسی روشن": "#C6C7C9", "خاکستری": "#777A80", "ذغالی": "#34363A",
    "سرمه‌ای": "#1D2D50", "آبی روشن": "#9BC8E5", "آبی نفتی": "#15566A",
    "آبی کبالت": "#3157A4", "بژ": "#D8C2A3", "کرم": "#E9DCC6",
    "قهوه‌ای": "#76513D", "شتری": "#B77B4B", "زیتونی": "#68734A",
    "سبز یشمی": "#18745F", "سبز تیره": "#244C3A", "زرشکی": "#76283D",
    "قرمز": "#C63C45", "صورتی چرک": "#C98F9B", "یاسی": "#BBA4D0",
    "بنفش": "#71518D", "نارنجی سوخته": "#BD6338", "خردلی": "#C69A35",
    "جین آبی": "#42688B",
}

STYLES = [
    "مینیمال", "کژوال", "اسمارت کژوال", "کلاسیک", "رسمی",
    "استریت‌ویر", "اولد مانی", "بوهو", "اسپرت", "آوانگارد"
]
OCCASIONS = ["روزمره", "محیط کار", "دانشگاه", "قرار ملاقات", "مهمانی", "مراسم رسمی", "سفر"]
SEASONS = ["بهار", "تابستان", "پاییز", "زمستان", "چهارفصل"]
FITS = ["اسلیم", "رگولار", "ریلکس", "اورسایز"]
FABRICS = ["بدون محدودیت", "پنبه", "لینن", "جین", "کتان", "پشم", "ویسکوز", "پلی‌استر", "چرم", "ساتن", "بافت"]
TOP_TYPES = ["پیشنهاد سیستم", "تیشرت", "پیراهن", "پولوشرت", "بلوز", "بافت", "هودی", "سوییشرت", "کت تک", "مانتو", "ژاکت", "تاپ"]
BOTTOM_TYPES = ["پیشنهاد سیستم", "جین", "شلوار پارچه‌ای", "چینو", "کارگو", "شلوار واید", "دامن", "شلوارک", "لگ", "شلوار راسته"]

st.markdown("""
<div class="hero">
  <h1>FASHION AI</h1>
  <p>استایلیست شخصی مبتنی بر تناسبات، تئوری رنگ و مهندسی پوشاک</p>
</div>
""", unsafe_allow_html=True)

st.caption("نسخه Professional · تحلیل قاعده‌محور · بدون ذخیره پروفایل دائمی")
st.write("اطلاعات را وارد کن تا چند ترکیب پیشنهادی همراه با منطق انتخاب و پیش‌نمایش بصری دریافت کنی.")

with st.form("styling_form"):
    st.subheader("۱. مشخصات پایه")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        gender = st.selectbox("گروه الگوی پوشاک", ["زنانه", "مردانه", "یونیسکس", "ترجیح می‌دهم مشخص نکنم"])
        height = st.number_input("قد (cm)", 120, 230, 170)
    with c2:
        weight = st.number_input("وزن (kg)", 30, 250, 70)
        age_group = st.selectbox("گروه سنی", ["نوجوان", "۱۸ تا ۲۹", "۳۰ تا ۴۴", "۴۵ تا ۵۹", "۶۰ به بالا", "ترجیح می‌دهم نگویم"])
    with c3:
        shoulder = st.number_input("عرض شانه (cm)", 25, 75, 42)
        chest = st.number_input("دور سینه (cm)", 50, 180, 96)
    with c4:
        waist = st.number_input("دور کمر (cm)", 40, 180, 82)
        hip = st.number_input("دور باسن (cm)", 50, 190, 98)

    st.subheader("۲. جزئیات تکمیلی تناسبات")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        inseam = st.number_input("قد داخل پا / فاق تا زمین (cm)", 45, 115, 78)
    with c2:
        torso = st.number_input("طول بالاتنه (cm)", 35, 85, 55)
    with c3:
        thigh = st.number_input("دور ران (cm)", 35, 100, 55)
    with c4:
        fit = st.selectbox("فیت دلخواه", FITS, index=1)

    st.subheader("۳. سلیقه و موقعیت")
    c1, c2, c3 = st.columns(3)
    with c1:
        style = st.selectbox("استایل هدف", STYLES, index=0)
        occasion = st.selectbox("موقعیت استفاده", OCCASIONS, index=0)
    with c2:
        season = st.selectbox("فصل", SEASONS, index=4)
        budget = st.selectbox("سطح بودجه", ["اقتصادی", "متوسط", "بالارده", "بدون محدودیت"], index=1)
    with c3:
        dress_code = st.selectbox("میزان رسمی بودن", ["آزاد", "نیمه‌رسمی", "رسمی"], index=0)
        color_contrast = st.selectbox("کنتراست رنگی دلخواه", ["کم", "متوسط", "زیاد"], index=1)

    st.subheader("۴. ترجیحات پوشاک")
    c1, c2 = st.columns(2)
    with c1:
        top_type = st.selectbox("نوع بالاتنه", TOP_TYPES)
        top_fabric = st.selectbox("جنس بالاتنه", FABRICS)
        top_color = st.selectbox("رنگ ترجیحی بالاتنه", ["بدون ترجیح"] + list(COLORS.keys()), index=0)
    with c2:
        bottom_type = st.selectbox("نوع پایین‌تنه", BOTTOM_TYPES)
        bottom_fabric = st.selectbox("جنس پایین‌تنه", FABRICS)
        bottom_color = st.selectbox("رنگ ترجیحی پایین‌تنه", ["بدون ترجیح"] + list(COLORS.keys()), index=0)

    c1, c2, c3 = st.columns(3)
    with c1:
        footwear = st.selectbox("کفش", ["پیشنهاد سیستم", "اسنیکر", "لوفر", "درِبی", "آکسفورد", "بوت", "صندل", "کفش ورزشی"])
    with c2:
        pattern = st.selectbox("طرح پارچه", ["ساده", "راه‌راه", "چهارخانه", "طرح‌دار", "بدون محدودیت"])
    with c3:
        layer_preference = st.selectbox("لایه‌پوشی", ["آزاد", "ترجیح می‌دهم داشته باشد", "ترجیح می‌دهم نداشته باشد"])

    st.subheader("۵. رنگ و ظاهر")
    c1, c2 = st.columns(2)
    with c1:
        undertone = st.selectbox("آندرتون پوست (اختیاری)", ["نامشخص", "گرم", "سرد", "خنثی"])
    with c2:
        intensity = st.selectbox("شدت رنگ‌های مورد علاقه", ["ملایم", "متعادل", "اشباع و پررنگ"], index=1)
    avoid_colors = st.multiselect("رنگ‌هایی که نمی‌خواهی استفاده شوند", list(COLORS.keys()))
    preferred_colors = st.multiselect("رنگ‌های مورد علاقه (اختیاری)", list(COLORS.keys()))

    submitted = st.form_submit_button("✨ تحلیل و طراحی استایل", use_container_width=True, type="primary")

if submitted:
    profile = {
        "gender": gender, "height": height, "weight": weight,
        "shoulder": shoulder, "chest": chest, "waist": waist, "hip": hip,
        "inseam": inseam, "torso": torso, "thigh": thigh, "fit": fit,
        "style": style, "occasion": occasion, "season": season,
        "budget": budget, "dress_code": dress_code,
        "color_contrast": color_contrast, "top_type": top_type,
        "bottom_type": bottom_type, "top_fabric": top_fabric,
        "bottom_fabric": bottom_fabric, "top_color": top_color,
        "bottom_color": bottom_color, "footwear": footwear,
        "pattern": pattern, "layer_preference": layer_preference,
        "undertone": undertone, "intensity": intensity,
        "avoid_colors": avoid_colors, "preferred_colors": preferred_colors,
    }
    recommendations = generate_recommendations(profile, COLORS, count=3)
    st.session_state["fashion_result"] = recommendations
    st.session_state["fashion_profile"] = profile

if "fashion_result" in st.session_state:
    results = st.session_state["fashion_result"]
    profile = st.session_state["fashion_profile"]
    st.divider()
    st.header("نتیجه تحلیل استایل")
    st.caption("این نتایج فقط در نشست فعلی مرورگر نگهداری می‌شوند؛ با پایان نشست ممکن است از دست بروند.")
    body = results["body"]
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("نمای کلی تناسبات", body["shape"])
    m2.metric("نسبت سینه به باسن", body["chest_hip_delta_label"])
    m3.metric("نسبت کمر به باسن", f'{body["wh_ratio"]:.2f}')
    m4.metric("قد", f'{profile["height"]} cm')
    st.info("تحلیل تناسبات برای پیشنهاد فرم و برش لباس است؛ این دسته‌بندی تشخیص پزشکی یا قضاوت درباره بدن نیست. BMI در امتیاز استایل استفاده نمی‌شود.")

    for idx, outfit in enumerate(results["outfits"], start=1):
        st.subheader(f'پیشنهاد {idx}: {outfit["name"]}')
        left, right = st.columns([1, 1.15], vertical_alignment="center")
        with left:
            st.markdown(outfit_svg(outfit, COLORS), unsafe_allow_html=True)
            st.caption("پیش‌نمایش شماتیک کانسپت لباس است، نه تصویر واقعی تن‌خور یا شبیه‌سازی دقیق روی بدن.")
        with right:
            st.markdown(f'### امتیاز تناسب: {outfit["score"]}/100')
            st.progress(outfit["score"] / 100)
            st.markdown(f'**بالاتنه:** {outfit["top"]} · {outfit["top_color"]}')
            st.markdown(f'**پایین‌تنه:** {outfit["bottom"]} · {outfit["bottom_color"]}')
            st.markdown(f'**کفش:** {outfit["shoes"]}')
            st.markdown(f'**اکسسوری:** {outfit["accessory"]}')
            st.markdown(f'**پارچه پیشنهادی:** {outfit["fabric_note"]}')
            st.markdown(f'**فیت:** {outfit["fit"]}')
        with st.expander("چرا این ترکیب پیشنهاد شده؟"):
            for reason in outfit["reasons"]:
                st.write("• " + reason)
            st.write(f'**هارمونی رنگ:** {outfit["color_reason"]}')
            st.write(f'**تناسب با موقعیت:** {outfit["occasion_reason"]}')
            st.write(f'**نکته برش و سیلوئت:** {outfit["silhouette_reason"]}')
        st.divider()

    st.subheader("راهنمای خرید و پرو")
    for tip in results["fitting_tips"]:
        st.write("• " + tip)
    st.caption("راهنمای سایز برندها متفاوت است. برای خرید نهایی، جدول سایزبندی همان برند و اندازه واقعی لباس را بررسی کن.")
    if st.button("پاک کردن نتیجه این نشست"):
        del st.session_state["fashion_result"]
        del st.session_state["fashion_profile"]
        st.rerun()

st.divider()
st.caption("Fashion AI Professional · Rule-based styling engine · اطلاعات ورودی برای ساخت حساب یا پروفایل دائمی ذخیره نمی‌شوند.")
