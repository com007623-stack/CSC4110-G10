# Model card: G10 player market value estimator

## Model purpose
<Ruth> Estimate a football player's market value in euros (regression on log_value) so Simba United FC scouts get a quick first estimate before transfer talks. The project also tests a second model that predicts preferred foot (Left or Right) from skills.

## Intended users
<Ruth> Club scouts and the technical bench of Simba United FC (a fictional Kenyan Premier League club). The estimate supports a scout's judgement; it does not replace it.

## Data source and licence
FIFA 22 Complete Player Dataset (players_22.csv, about 19,200 players, 110 columns), owner Stefano Leone, Kaggle, link: <paste link>. Licence: <paste exact licence from the Kaggle page>. Downloaded on <date>. **The ratings come from a video game, not from real scouting.**

## Features used
<Ruth> Inputs of the deployed model: age, overall, potential, position group, international reputation, skill moves, league level. Target: log_value (log of value_eur). Dropped to avoid leakage or identification: wage_eur, release_clause_eur, names, ids, URLs, date of birth, text columns.

## Performance on test data
<Jackson> Test set: 20% of players (random_state=42). Test RMSE (log): <number>. Test MAE (log): <number>. Test R2: <number>. Typical error in euros: <number>. Best alternative models and their scores: <numbers from Tasks 3.1, 3.2, 6, 8>.

## Fairness check results
Mean absolute error by league level and by position group (outputs/fairness.csv). Largest gap: <group> with <MAE> against <group> with <MAE>, a ratio of <x>. Groups with very few test rows are unreliable: <list>.

## Limitations
<Ruth> Values come from a video game, so **Kenyan Premier League values will differ** from these estimates. The model does not know injuries, contract length, form, or league finances. Star players are rare and are estimated less reliably. Estimates are for 2021/22 FIFA ratings and age quickly.

## Who should not use the model
<Ruth> Anyone who would use it as the only basis for a transfer fee, a salary or a contract decision; anyone using it for real Kenyan Premier League valuations without recalibrating on local data; anyone using it to judge or rank an individual player's worth as a person.

## Testing before release
<Jackson> Test set used: the 20% hold-out set (random_state=42), plus the three rows in tests/smoke_test.py. Scores the model must reach before release: R2 of at least <number> and typical error below <number> euros, and the smoke test must print SMOKE TEST PASSED. Who pilots the app first: <for example the Simba United head scout and two assistant scouts>, who compare its estimates with their own for <number> players and report any large differences.
