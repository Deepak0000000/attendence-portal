# Attendence/config.py
import os
from dotenv import load_dotenv
import streamlit as st

# ✅ FORCE correct path to .env
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(BASE_DIR, ".env")

load_dotenv(dotenv_path=ENV_PATH)


def get_env(var_name: str, default=None):
    """
    Prefer Streamlit secrets if available, else environment variable.
    """
    try:
        if hasattr(st, "secrets") and st.secrets and var_name in st.secrets:
            return st.secrets[var_name]
    except Exception:
        pass

    return os.getenv(var_name, default)
