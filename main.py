import streamlit as st 

def checkanagram(str1, str2):
    if sorted(str1) == sorted(str2):
        return "anagram"
    else:
        return "not anagram"
    
def validateanagram():
    str1 = st.session_state.string1.lower()
    str2 = st.session_state.string2.lower()
    result = checkanagram(str1, str2)
    
    if result == "anagram":
        st.session_state.result_color = "green"
        st.session_state.result_text = result
    else:
        st.session_state.result_color = "red"
        st.session_state.result_text = result
        
st.set_page_config(page_title="anagram checker", layout="centered", initial_sidebar_state ="collapsed")

st. title("anagram checker")
e
st.text_input("enter the first string:", key="string1")
st.text_input("enter the second string:", key="string2")

if st.button("check for anagram"):
    validateanagram()
    
if 'result_text' in st.session_state:
    st.markdown(f"<h2 style = 'color: {st.session_state.result_color};'>{st.session_state.result_text}</h2>",unsafe_allow_html=True)
