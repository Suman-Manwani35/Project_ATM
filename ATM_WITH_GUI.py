import streamlit as st  # Import Streamlit and use `st` as the shorter module name.


PIN = "1234"  # Store the PIN users must enter to access the ATM.
INITIAL_BALANCE = 5000.0  # Store the starting account balance.


st.set_page_config(page_title="ATM", page_icon=":material/account_balance:", layout="centered")  # Configure the browser page title, icon, and centered layout.

st.session_state.setdefault("balance", INITIAL_BALANCE)  # Initialize the balance once and preserve it across Streamlit reruns.
st.session_state.setdefault("authenticated", False)  # Initialize login status as logged out.

st.title("ATM")  # Display the main heading at the top of the page.


if not st.session_state.authenticated:  # Run the login section only when the user is logged out.
    st.subheader("Login")  # Display a heading for the login section.
    entered_pin = st.text_input("Enter your PIN:", type="password", key="entered_pin")  # Display a hidden PIN field and store its value in `entered_pin`.

    if st.button("Login", type="primary", width="stretch"):  # Display a full-width Login button and run its block only when clicked.
        if entered_pin == PIN:  # Compare the entered PIN with the correct PIN.
            st.session_state.authenticated = True  # Mark the session as authenticated.
            st.rerun()  # Restart the app script so the ATM menu is shown.
        else:  # Execute this block when the entered PIN is incorrect.
            st.error("Invalid PIN. Please try again.")  # Show an error message for an invalid PIN.

    st.stop()  # Stop rendering the rest of the page while the login section is active.


st.write("Welcome to the ATM")  # Display a welcome message for an authenticated user.

header_left, header_right = st.columns([3, 1])  # Create two columns: a wide left column and narrower right column.
with header_left:  # Place content assigned to this block in the left column.
    st.caption("Account: Demo account")  # Display account text below the welcome message.
with header_right:  # Place content assigned to this block in the right column.
    if st.button("Exit", width="stretch"):  # Display a full-width Exit button and run this block when clicked.
        st.session_state.authenticated = False  # Log the user out.
        st.rerun()  # Restart the app script so the login screen is displayed.

action = st.segmented_control(  # Display action choices and store the selected one in `action`.
    "Choose an action",  # Label the segmented-control choices.
    ["Check balance", "Deposit", "Withdraw"],  # Provide the available ATM actions.
    default="Check balance",  # Select Check balance initially.
)

if action == "Check balance":  # Run this block when Check balance is selected.
    st.metric("Your balance", f"${st.session_state.balance:,.2f}")  # Format and display the current balance.

elif action == "Deposit":  # Run this block when Deposit is selected.
    with st.form("deposit_form"):  # Group deposit inputs and submit action in a form.
        amount = st.number_input(  # Display a numeric amount field and store it in `amount`.
            "Enter amount to deposit",  # Label the deposit amount field.
            min_value=0.01,  # Require a minimum deposit of 0.01.
            value=0.01,  # Set 0.01 as the initial deposit amount.
            step=10.0,  # Increase or decrease the amount in steps of 10.
            format="%.2f",  # Display the amount with two decimal places.
        )
        submitted = st.form_submit_button("Deposit", width="stretch")  # Create a full-width submit button and store whether it was clicked.

    if submitted:  # Run deposit processing only after the form submit button is clicked.
        st.session_state.balance += amount  # Add the entered deposit amount to the session balance.
        st.success(  # Display a success message on the page.
            f"Amount deposited successfully. New balance: "  # Start the success-message text.
            f"${st.session_state.balance:,.2f}"  # Append the updated balance formatted as currency.
        )

    st.metric("Your balance", f"${st.session_state.balance:,.2f}")  # Display the current balance after the deposit section.

elif action == "Withdraw":  # Run this block when Withdraw is selected.
    with st.form("withdraw_form"):  # Group withdrawal inputs and submit action in a form.
        amount = st.number_input(  # Display a numeric amount field and store it in `amount`.
            "Enter amount to withdraw",  # Label the withdrawal amount field.
            min_value=0.01,  # Require a minimum withdrawal of 0.01.
            value=0.01,  # Set 0.01 as the initial withdrawal amount.
            step=10.0,  # Increase or decrease the amount in steps of 10.
            format="%.2f",  # Display the amount with two decimal places.
        )
        submitted = st.form_submit_button("Withdraw", width="stretch")  # Create a full-width submit button and store whether it was clicked.

    if submitted:  # Run withdrawal processing only after the form submit button is clicked.
        if amount > st.session_state.balance:  # Check whether the requested amount exceeds the balance.
            st.error("Insufficient balance.")  # Display an error if funds are insufficient.
        else:  # Execute this block when sufficient funds are available.
            st.session_state.balance -= amount  # Subtract the entered withdrawal amount from the balance.
            st.success(  # Display a success message on the page.
                f"Amount withdrawn successfully. New balance: "  # Start the success-message text.
                f"${st.session_state.balance:,.2f}"  # Append the updated balance formatted as currency.
            )

    st.metric("Your balance", f"${st.session_state.balance:,.2f}")  # Display the current balance after the withdrawal section.
