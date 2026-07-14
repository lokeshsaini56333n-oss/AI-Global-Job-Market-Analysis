"""
Root-level convenience note.

Streamlit's multi-page app discovery (the sidebar page list) is based on the
folder that the *entry script* lives in -- it looks for a sibling `pages/`
directory. Our entry script and pages/ folder live under dashboard/, so the
app must be launched from there for page navigation to work:

    streamlit run dashboard/Home.py

Running `streamlit run app.py` from the repo root would not discover the
pages/ folder, so this file intentionally does not try to relaunch the app --
see README.md > "Run the dashboard" for the exact command.
"""
