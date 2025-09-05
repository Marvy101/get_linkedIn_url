from typing import Tuple

import streamlit as st


def render_search_form() -> Tuple[str, bool]:
    """Render the search form and return the query and submit state."""
    with st.form("search_form", clear_on_submit=False):
        query = st.text_input("Search Google", placeholder="Type your query…")
        submitted = st.form_submit_button("Search")
    return query, submitted
