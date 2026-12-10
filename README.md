# STEM Virtual Lab

An interactive STEM learning app built with Streamlit. Students can explore pendulum motion, Ohm’s law, and Newton’s law of cooling by adjusting variables, running simulations, and inspecting plotted results.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy

Push this repository to GitHub, then create a new app at [Streamlit Community Cloud](https://share.streamlit.io/) and select `app.py` as the entry point.

## Notes

This is an educational prototype inspired by the linked STEM virtual lab. It provides three deterministic science simulations. The current version does not connect to an AI model; its learning prompts are curated and the models simplify real-world effects.
