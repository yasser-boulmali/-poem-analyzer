import streamlit as st
from splitter import split_hemistichs
import patterns
import normalizer
import meters

st.set_page_config(page_title="محلل العروض", page_icon="📜")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=swap');
.stApp { direction: rtl; text-align: right; }
h1, p, input, button { font-family: 'Amiri', serif !important; }
h1 { text-align: center; }
input { font-size: 1.3rem !important; }
</style>
""", unsafe_allow_html=True)

st.title("محلل العروض")
st.info("""
**نسخة أولية، وقد تخطئ أحيانًا.**

- اكتب البيت **مشكولًا** تشكيلًا كاملًا, بما في ذلك السكون .
- اكتب كل شطر في حقله، وصِل الحروف المفردة (مثل الواو) بما بعدها.
""")
col1, col2 = st.columns(2)
sadr = col1.text_input("الصدر")
ajz = col2.text_input("العجز")
poem = f"{sadr} * {ajz}"

if st.button("حلّل", type="primary", width="stretch"):
    try:
        first, second = split_hemistichs(poem)
        firstPattern = patterns.patterns(normalizer.normalizing(first))
        secondPattern = patterns.patterns(normalizer.normalizing(second))
        label = meters.match_meter(firstPattern, secondPattern, meters.meters, meters.names)
        if not label:
            firstPattern = patterns.patterns(normalizer.normalizing(first), True)
            secondPattern = patterns.patterns(normalizer.normalizing(second))
            label = meters.match_meter(firstPattern, secondPattern, meters.meters, meters.names)
        if not label:
            firstPattern = patterns.patterns(normalizer.normalizing(first))
            secondPattern = patterns.patterns(normalizer.normalizing(second), True)   
            label = meters.match_meter(firstPattern, secondPattern, meters.meters, meters.names)     
        if not label:
            firstPattern = patterns.patterns(normalizer.normalizing(first), True)
            secondPattern = patterns.patterns(normalizer.normalizing(second), True)
            label = meters.match_meter(firstPattern, secondPattern, meters.meters, meters.names)
        if len(label)==1:
            st.success(f"البيت على بحر {label[0]}")
        elif len(label)>1:
            st.success("يحتمل أن يكون البيت على بحر "+ " أو ".join(label))
        else:
            st.warning("لم يطابق البيت أي\u0651ا من البحور")
            for word in f"{sadr} {ajz}".split():
                if not any("\u064B" <= c <= "\u0652" for c in word) and any("\u0621" <= c <= "\u064A" for c in word):
                    st.info(f"الكلمة «{word}» بلا تشكيل")
    except ValueError as e:
        st.error(str(e))