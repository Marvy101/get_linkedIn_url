import streamlit as st

from components.search_form import render_search_form
from services.google_search import perform_google_search


st.set_page_config(page_title="Google Search", page_icon="🔎", layout="centered")


def main() -> None:
    st.title("Google Search")

    query, submitted = render_search_form()

    if submitted:
        if not query.strip():
            st.warning("Please enter a search query.")
            return

        with st.spinner("Searching..."):
            try:
                results = perform_google_search(query=query, num_results=10)
            except Exception as error:
                st.error(f"Search failed: {error}")
                return

        if not results:
            st.info("No results found.")
            return

        st.subheader("Results")
        for index, url in enumerate(results, start=1):
            st.write(f"{index}. [{url}]({url})")


if __name__ == "__main__":
    main()
