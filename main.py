
import streamlit as st

balance = 20000
correct_pin = 1234

st.title("ATM Machine")
st.write(f"Balance: ₦{balance}")

entered_pin = st.text_input("Enter Your PIN", type="password")
amount = st.number_input("Enter amount", min_value=0.0)

st.divider()

col1, col2 = st.columns(2)

with col1:
    if st.button("Deposit"):
        if entered_pin != correct_pin:
            st.error("Invalid PIN")

        elif amount <= 0:
            st.error("Enter a valid amount")

    else:
        new_balance = balance + amount
        st.success(f"Transaction successful: ₦{amount}")
        st.write(f"New Balance: ₦{new_balance}")

with col2:
    if st.button("Withdraw"):
        if entered_pin != correct_pin:
            st.error("Invalid PIN")

        elif amount <= 0:
            st.error("Enter a valid amount")

        elif amount > balance:
            st.error("Insufficient Balance")

        else:
            new_balance = balance - amount
            st.success(f"Transaction successful: ₦{amount}")
            st.write(f"New Balance: ₦{new_balance}")
