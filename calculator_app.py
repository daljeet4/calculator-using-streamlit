import streamlit as st

# Set page title
st.title("Basic Calculator")

# Get user inputs
st.subheader("Input Numbers")
num1 = st.number_input("Enter first number:", step=0.1)
num2 = st.number_input("Enter second number:", step=0.1)

# Create columns for buttons
col1, col2, col3, col4 = st.columns(4)

# Initialize result variable if not in session state
if 'result' not in st.session_state:
    st.session_state.result = 0

# Define operation functions
def add():
    st.session_state.result = num1 + num2
    
def subtract():
    st.session_state.result = num1 - num2
    
def multiply():
    
    st.session_state.result = num1 * num2
    
def divide():
    if num2 == 0:
        st.error("Error: Cannot divide by zero!")
        return
    st.session_state.result = num1 / num2

# Create buttons
with col1:
    st.button("Add (+)", on_click=add)
    
with col2:
    st.button("Subtract (-)", on_click=subtract)
    
with col3:
    st.button("Multiply (×)", on_click=multiply)
    
with col4:
    st.button("Divide (÷)", on_click=divide)

# Display result
st.subheader("Result:")
st.write(f"{st.session_state.result}")

# Add some styling and instructions
st.markdown("---")
st.markdown("**Instructions:** Enter two numbers and click an operation button to calculate.")