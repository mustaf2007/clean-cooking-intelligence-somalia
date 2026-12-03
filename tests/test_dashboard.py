from streamlit.testing.v1 import AppTest

PAGES = [
    "5-minute briefing",
    "Explore the evidence",
    "Time and economic burden",
    "Clean cooking transition",
    "Gender and protection",
    "Scenario explorer",
    "Sources and methodology",
]


def test_dashboard_pages_render_without_exceptions():
    for page in PAGES:
        app = AppTest.from_file("app.py", default_timeout=60).run()
        app.radio[0].set_value(page).run()
        assert not app.exception, f"Dashboard failed on page: {page}"


THEMES = ["Light", "Dark", "Green", "Blue", "Sand"]


def test_all_appearance_themes_render_without_exceptions():
    for theme in THEMES:
        app = AppTest.from_file("app.py", default_timeout=60).run()
        app.selectbox[0].set_value(theme).run()
        assert not app.exception, f"Dashboard failed with appearance: {theme}"
