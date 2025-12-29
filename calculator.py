import streamlit as st
st.title('CALCULATOR')

num1 = st.number_input('Enter Your First Number: ')
num2 = st.number_input('Enter Your Second Number: ')

operation = st.selectbox('Select Operator',['+','-','*','/'])
ans = None


if operation == '+':
    ans = num1 + num2
elif operation == '-':
    ans = num1 - num2
elif operation == '*':
    ans = num1 * num2
elif operation == '/':
    if num2 == 0:
        st.error('ERROR,Cant Divide By Zero')
    else:
        ans = num1 / num2
else:
    st.error('Error')

st.success(f'Answer: {ans}')