# CSC4110-G10: Player market value (FIFA 22)

Group G10, CSC 4110 Machine Learning, Kibabii University.
We built a player-value estimator (regression) and a preferred-foot classifier for the fictional Simba United FC, using the public FIFA 22 database.

## Public app
https://csc4110-g10-w6ehf3snesmcnyixkatsgm.streamlit.app/

## What the app does (for a club scout)
The app gives scouts a quick estimate of a player’s market value. Enter details such as age, overall rating, potential, position, skill moves and league level, then select **Predict** to see the estimated value in euros and Kenyan shillings. Use the estimate as a starting point for discussion, not as a final transfer price: the model is based on FIFA 22 video-game ratings, so it may differ from real scouting assessments and Kenyan Premier League values.

## How to run the notebooks
1. Open the Google Drive folder CSC4110_G10 (shared with you) and add a shortcut to My Drive.
2. Open a notebook from the `notebooks` folder with Google Colaboratory.
3. Run **Runtime, Restart session and run all**. Notebooks read and write inside the group folder, so `data/players_22.csv` must be in the `data` folder.
4. Run the notebooks in this order: T01, U2.1, U2.2, U3.1, U3.2, U4, U5, U6, U7, U8, U9.1, U9.2, U9.3.

## How to run the app on your own computer
1. Install Python 3.10 or newer.
2. In a terminal, in this folder: `pip install -r app/requirements.txt`
3. Run: `streamlit run app/app.py`
4. Your browser opens the app. Enter a player's details and click Predict.

## How to run the smoke test
`python tests/smoke_test.py` (in Colab: `!python tests/smoke_test.py`). It should end with SMOKE TEST PASSED.

## Who owned each task
| Task | Owner |
| --- | --- |
| 1 Set-up | Whole group (started by Cleophas Dishon) |
| 2.1 Data inspection and cleaning | Cleophas Dishon |
| 2.2 Transformation, EDA and split | Ruth Magena |
| 3.1 Linear regression and gradient descent | Ian Kipkogei |
| 3.2 Polynomial and regularised regression | Jackson Mamboleo |
| 4 Classification | Jacob Masika |
| 5 Model evaluation and selection | Ian Kipkogei |
| 6 Decision trees and ensembles | Jacob Masika |
| 7 Unsupervised and reinforcement learning | Cleophas Dishon |
| 8 Neural networks | Ruth Magena |
| 9.1 Model packaging and web app | Jackson Mamboleo |
| 9.2 Responsible AI and model card | Whole group |
| 9.3 Publishing | Whole group |

## Important
The ratings come from a video game, not real scouting, and Kenyan Premier League values will differ. See report/model_card.md.
