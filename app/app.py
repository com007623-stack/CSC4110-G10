# Simba United FC player value estimator (Group G10, CSC 4110). Run: streamlit run app/app.py
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

# The model sits in ../models relative to this file, so the path works locally AND on Streamlit Cloud
MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "G10_model.joblib"

# The seven inputs, with the same names the model was trained with
FEATURES = ["age", "overall", "potential", "position_group",
            "international_reputation", "skill_moves", "league_level"]


@st.cache_resource            # load the model once, not on every click
def load_model():
    return joblib.load(MODEL_PATH)


def predict_value_eur(model, age, overall, potential, position_group,
                      international_reputation, skill_moves, league_level):
    """Return the estimated market value in euros (the model predicts log_value, so we use exp)."""
    row = pd.DataFrame([{"age": age, "overall": overall, "potential": potential,
                         "position_group": position_group,
                         "international_reputation": international_reputation,
                         "skill_moves": skill_moves, "league_level": league_level}],
                       columns=FEATURES)
    log_value = float(model.predict(row)[0])
    return float(np.exp(log_value))


def main():
    st.title("Simba United FC: Player Market Value Estimator")
    st.write("**Group:** G10  |  **Dataset:** FIFA 22 Complete Player Dataset (players_22.csv)")
    st.write("**Members:** Cleophas Dishon, Ruth Magena, Ian Kipkogei, Jackson Mamboleo, Jacob Masika")
    st.caption("Ratings come from a video game, not real scouting. Use the result as a first estimate only.")

    model = load_model()

    col1, col2 = st.columns(2)
    with col1:
        age = st.slider("Age", 15, 45, 24)
        overall = st.slider("Overall rating", 40, 99, 70)
        potential = st.slider("Potential rating", 40, 99, 75)
        position_group = st.selectbox("Position group", ["GK", "DEF", "MID", "FWD"], index=2)
    with col2:
        international_reputation = st.selectbox("International reputation (1 to 5)", [1, 2, 3, 4, 5])
        skill_moves = st.selectbox("Skill moves (1 to 5)", [1, 2, 3, 4, 5], index=1)
        league_level = st.selectbox("League level (1 = top division)", [1, 2, 3, 4, 5])
        rate = st.number_input("Exchange rate: Kenyan shillings (KES) per 1 euro. Type today's rate.",
                               min_value=0.0, value=140.0, step=0.5)   # 140 is only a placeholder

    if st.button("Predict"):
        eur = predict_value_eur(model, age, overall, potential, position_group,
                                international_reputation, skill_moves, league_level)
        st.success(f"Estimated market value: EUR {eur:,.0f}")
        st.info(f"In Kenyan shillings at {rate} KES per EUR: KES {eur * rate:,.0f}")


if __name__ == "__main__":
    main()
