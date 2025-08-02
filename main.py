import streamlit as st
import re

st.title("Calculator 1.0")

if "current" not in st.session_state:
    st.session_state.current="0"

col1, col2, col3, col4, col5 = st.columns([1,1,1,1,5])
with col1:
    one=st.button("1")
    four=st.button("4")
    seven=st.button("7")
with col2:
    two=st.button("2")
    five=st.button("5")
    eight=st.button("8")
    zero=st.button("0")
with col3:
    three=st.button("3")
    six=st.button("6")
    nine=st.button("9")
with col4:
    plus=st.button("➕​")
    minus=st.button("​➖​")
    multiply=st.button("​✖️​")
    divide=st.button("➗")
    equals=st.button("🟰")
with col5:
    reset=st.button("AC")

if one:
    if st.session_state.current == "0":
        st.session_state.current = "1"
    else:
        st.session_state.current += "1"
if two:
    if st.session_state.current == "0":
        st.session_state.current = "2"
    else:
        st.session_state.current += "2"
if three:
    if st.session_state.current == "0":
        st.session_state.current = "3"
    else:
        st.session_state.current += "3"
if four:
    if st.session_state.current == "0":
        st.session_state.current = "4"
    else:
        st.session_state.current += "4"
if five:
    if st.session_state.current == "0":
        st.session_state.current = "5"
    else:
        st.session_state.current += "5"
if six:
    if st.session_state.current == "0":
        st.session_state.current = "6"
    else:
        st.session_state.current += "6"
if seven:
    if st.session_state.current == "0":
        st.session_state.current = "7"
    else:
        st.session_state.current += "7"
if eight:
    if st.session_state.current == "0":
        st.session_state.current = "8"
    else:
        st.session_state.current += "8"
if nine:
    if st.session_state.current == "0":
        st.session_state.current = "9"
    else:
        st.session_state.current += "9"
if zero:
    if st.session_state.current == "0":
        st.session_state.current = "0"
    else:
        st.session_state.current += "0"
if plus:
    st.session_state.current+="+"
if minus:
    st.session_state.current+="-"
if multiply:
    st.session_state.current+="×"
if divide:
    st.session_state.current+="/"

if equals:
    tokens=[]
    x=0
    for i in st.session_state.current:
        if i=="0" or i=="1" or i=="2" or i=="3" or i=="4" or i=="5" \
        or i=="6" or i=="7" or i=="8" or i=="9":
            if x<len(tokens):
                tokens[x]+=i
            else:
                tokens.append(i)
        else:
            tokens[x]=float(tokens[x])
            x+=1
            if x<len(tokens):
                tokens[x]+=i
            else:
                tokens.append(i)
            x+=1
    try:
        tokens[-1]=float(tokens[-1])
    except ValueError:
        st.error(f"L'entrée {tokens[-1]} n'est pas un nombre valide. Veuillez corriger la saisie.")
    for i in range(len(tokens)-1):
        if tokens[i]=="×":
            tokens[i-1]=tokens[i-1]*tokens[i+1]
            tokens.pop(i)
            tokens.pop(i)
    for i in range(len(tokens)-1):
        if tokens[i]=="/":
            tokens[i-1]=tokens[i-1]/tokens[i+1]
            tokens.pop(i)
            tokens.pop(i)
    for i in range(len(tokens)-1):
        if tokens[i]=="+":
            tokens[i-1]=tokens[i-1]+tokens[i+1]
            tokens.pop(i)
            tokens.pop(i)
    for i in range(len(tokens)-1):
        if tokens[i]=="-":
            tokens[i-1]=tokens[i-1]-tokens[i+1]
            tokens.pop(i)
            tokens.pop(i)
    st.session_state.current=tokens[0]

if reset:
    st.session_state.current="0"

st.markdown(f"<div style='font-size:36px;'> {st.session_state.current} </div>", unsafe_allow_html=True)