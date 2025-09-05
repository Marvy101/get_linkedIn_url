from typing import List

try:
    # googlesearch-python exposes `search(query, num_results=...)`
    from googlesearch import search  # type: ignore
except Exception as import_error:  # pragma: no cover - surfaced to UI
    # Defer error until call time so the app can show a friendly message
    search = None  # type: ignore
    _import_error = import_error


def perform_google_search(query: str, num_results: int = 10) -> List[str]:
    """
    Perform a Google search and return a list of result URLs.

    The function supports both popular variants of the library:
    - googlesearch-python: search(query, num_results=...)
    - googlesearch: search(query, num=..., stop=...)
    """
    if not query or not query.strip():
        return []

    if search is None:  # type: ignore
        raise RuntimeError(
            "Dependency missing: please install 'googlesearch-python' to enable search"
        ) from _import_error

    try:
        try:
            # Variant: googlesearch-python
            results = list(search(query, num_results=num_results))  # type: ignore[arg-type]
        except TypeError:
            # Variant: googlesearch (uses num/stop)
            results = list(search(query, num=num_results, stop=num_results))

        return results[:num_results]
    except Exception as error:
        # Surface a clean error to the UI
        raise RuntimeError(f"Google search error: {error}") from error
