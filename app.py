import streamlit as st

# عنوان الموقع يظهر في الأعلى بشكل أنيق
st.title("📊 برنامج حساب المعدل الموزون للتلميذ")
st.write("أدخل النقاط والمعاملات بالأسفل لحساب المعدل تلقائياً.")

# تهيئة قائمة حفظ المواد في ذاكرة الموقع
if 'materials' not in st.session_state:
    st.session_state.materials = []

# خانات إدخال البيانات في الموقع
score = st.number_input("أدخل نقطة المادة:", min_value=0.0, max_value=20.0, step=0.25)
coefficient = st.number_input("أدخل معامل المادة:", min_value=1, max_value=10, step=1)

# زر لإضافة المادة إلى القائمة
if st.button("إضافة هذه المادة"):
    st.session_state.materials.append({'score': score, 'coeff': coefficient})
    st.success(f"✅ تم إضافة النقطة: {score} مع المعامل: {coefficient}")

# عرض المواد التي تم إدخالها حتى الآن
if st.session_state.materials:
    st.write("### المواد المدخلة حالياً:")
    total_points = 0
    total_coeffs = 0
    
    for mat in st.session_state.materials:
        st.write(f"🔹 النقطة: **{mat['score']}** | المعامل: **{mat['coeff']}**")
        total_points += mat['score'] * mat['coeff']
        total_coeffs += mat['coeff']

    # حساب وطباعة المعدل النهائي
    if total_coeffs > 0:
        average = total_points / total_coeffs
        st.markdown("---")
        st.header(f"🏆 المعدل النهائي هو: `{average:.2f}`")

# زر لمسح البيانات والبدء من جديد
if st.button("مسح البيانات والبدء من جديد"):
    st.session_state.materials = []
    st.rerun()