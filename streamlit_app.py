import runpy
from pathlib import Path

# Compatibility entry point whether Streamlit Community Cloud launches streamlit_app.py or web_app.py
_TARGET = str(Path(__file__).resolve().parent / "web_app.py")
runpy.run_path(_TARGET, run_name="__main__")
