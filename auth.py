import hashlib
import hmac
import streamlit as st


# Admin credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "Admin@123"


def verify_login(username, password):

    expected_hash = hashlib.sha256(
        ADMIN_PASSWORD.encode()
    ).hexdigest()

    entered_hash = hashlib.sha256(
        password.encode()
    ).hexdigest()

    return (
        username == ADMIN_USERNAME
        and hmac.compare_digest(
            entered_hash,
            expected_hash
        )
    )


def login_page():

    st.title("🩸 Blood Bank Admin Login")

    st.write("Please login to access the management system.")

    with st.form("admin_login"):

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        submit = st.form_submit_button("Login")

        if submit:

            if verify_login(username, password):

                st.session_state["logged_in"] = True

                st.success("Login successful!")

                st.rerun()

            else:

                st.error("Invalid username or password!")


def logout():

    st.session_state["logged_in"] = False

    st.rerun()