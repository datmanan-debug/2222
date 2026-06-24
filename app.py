import streamlit as st

# 1. إعدادات الصفحة الأساسية
st.set_page_config(
    page_title="MammoCheck AI",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. إدارة حالة اللغة (عربي / English)
if 'language' not in st.session_state:
    st.session_state.language = 'العربية'

# شريط جانبي بسيط لتغيير اللغة ومعلومات الفريق
with st.sidebar:
    st.markdown("### 🌐 Language / اللغة")
    lang = st.selectbox("اختر اللغة / Choose Language", ["العربية", "English"], index=0 if st.session_state.language == 'العربية' else 1)
    st.session_state.language = lang
    
    st.markdown("---")
    # مكان لوجو الفريق (يمكنك استبداله برابط صورتكم أو ملف محلي)
    # st.image("team_logo.png", width=150) 
    st.markdown("### 👥 شعار وفريق العمل / Team Logo")
    st.info("🎯 [لوجو الفريق هنا / Team Logo Here]")
    
    if st.session_state.language == "العربية":
        st.markdown("""
        أعضاء الفريق:
        * العضو الأول (مطور الذكاء الاصطناعي)
        * العضو الثاني (مطور الواجهات)
        * العضو الثالث (محلل البيانات)
        """)
    else:
        st.markdown("""
        Team Members:
        * Member 1 (AI Engineer)
        * Member 2 (Frontend Developer)
        * Member 3 (Data Analyst)
        """)

# 3. محتوى الصفحة بناءً على اللغة المختارة

if st.session_state.language == "العربية":
    # --- العرض باللغة العربية ---
    st.title("🩺 منصة MammoCheck الذكية")
    st.subheader("نظام مساندة القرار الطبي لتحليل صور الماموغرام باستخدام الذكاء الاصطناعي")
    
    st.markdown("""
    مرحباً بك في المنصة الطبية الآمنة والمخصصة للمستشفيات والمراكز الصحية. 
    يساعد هذا النظام الأطباء والاختصاصيين في الكشف المبكر عن سرطان الثدي وتصنيف الأورام (حميد / خبيث) بدقة عالية.
    """)
    
    st.markdown("---")
    
    # قسم تسجيل دخول المستشفى
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("### 🔑 تسجيل دخول الحساب الخاص بالمستشفى")
        hospital_id = st.text_input("معرّف المستشفى / الرقم السري للمنشأة")
        doctor_user = st.text_input("اسم المستخدم الطبيب (Username)")
        doctor_pass = st.text_input("كلمة المرور (Password)", type="password")
        
        if st.button("تسجيل الدخول والانتفال للتحليل ➡️"):
            if hospital_id and doctor_user and doctor_pass:
                st.success(f"تم تسجيل الدخول بنجاح! مرحباً دكتور {doctor_user}")
                # هنا لاحقاً نضع الكود للانتقال للواجهة الثانية (رفع الصور)
            else:
                st.error("الرجاء إدخال جميع الحقول المطلوبة.")
                
    with col2:
        st.markdown("### 📞 تواصل مع الفريق")
        st.write("إذا واجهتك مشكلة تقنية أو لطلب تفعيل حساب المستشفى:")
        st.caption("📧 البريد الإلكتروني: team@example.com")
        st.caption("📱 الدعم الفني: +964 XXXXXXXXX")

    # التذييل والحقوق
    st.markdown("---")
    st.markdown("<center>جميع الحقوق محفوظة © ٢٠٢٦ | فريق عمل MammoCheck AI</center>", unsafe_allow_html=True)
    st.markdown("<center><small>إخلاء مسؤولية: هذا النظام أداة استشارية مساعدة للطبيب ولا يغني عن التشخيص الطبي النهائي.</small></center>", unsafe_allow_html=True)

else:
    # --- English Display ---
    st.title("🩺 MammoCheck AI Platform")
    st.subheader("Medical Decision Support System for Mammogram Analysis using AI")
    
    st.markdown("""
    Welcome to the secure medical platform dedicated to hospitals and healthcare centers. 
    This system assists doctors and specialists in early breast cancer detection and classification (Benign / Malignant) with high accuracy.
    """)
    
    st.markdown("---")
    
    # Hospital Login Section
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("### 🔑 Hospital Account Login")
        hospital_id = st.text_input("Hospital ID / Facility Code")
        doctor_user = st.text_input("Doctor Username")
        doctor_pass = st.text_input("Password", type="password")
        
        if st.button("Login & Proceed to Analysis ➡️"):
            if hospital_id and doctor_user and doctor_pass:
                st.success(f"Login successful! Welcome Dr. {doctor_user}")
# Future code to transition to interface 2
            else:
                st.error("Please fill in all required fields.")
                
    with col2:
        st.markdown("### 📞 Contact Team")
        st.write("For technical support or to activate your hospital account:")
        st.caption("📧 Email: team@example.com")
        st.caption("📱 Support: +964 XXXXXXXXX")

    # Footer & Copyright
    st.markdown("---")
    st.markdown("<center>All Rights Reserved © 2026 | MammoCheck AI Team</center>", unsafe_allow_html=True)
    st.markdown("<center><small>Disclaimer: This system is a supportive tool for doctors and does not replace final clinical judgment.</small></center>", unsafe_allow_html=True)