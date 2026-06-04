# MSI

Projekt dotyczy przewidywania wyniku meczu reprezentacji narodowych na podstawie danych historycznych. Zadanie jest traktowane jako klasyfikacja trójklasowa:

- `HomeWin`
- `Draw`
- `AwayWin`

## Dane

Głównym źródłem danych jest zbiór historycznych meczów reprezentacji narodowych. Pliki wejściowe znajdują się w katalogu `data/`.

Najważniejsze pliki:

- `data/results.csv` - surowe wyniki meczów,
- `data/processed_results.csv` - dane po podstawowym preprocessingu,
- `data/experiment2/` - dane z cechami formy dla różnych okien,
- `data/experiment3/` - dane z cechami formy i head-to-head.

## Eksperymenty

Projekt składa się z czterech głównych notebooków eksperymentalnych:

1. `notebooks/01_baseline_comparison.ipynb`
   - porównanie modeli na cechach bazowych,
   - modele: Logistic Regression, Decision Tree, Random Forest.

2. `notebooks/02_form_features.ipynb`
   - generowanie cech formy drużyn.

3. `notebooks/02_form_features_experiment.ipynb`
   - porównanie modeli dla różnych okien formy.

4. `notebooks/03_h2h_history.ipynb`
   - dodanie cech historii bezpośrednich spotkań.

5. `notebooks/04_error_analysis.ipynb`
   - analiza błędów najlepszego wariantu modelu.

## Wyniki

Wyniki eksperymentów są zapisywane w katalogu `results/`:

- `results/experiment1/` - wyniki eksperymentu bazowego,
- `results/experiment2/` - wyniki dla cech formy,
- `results/experiment3/` - wyniki dla cech head-to-head,
- `results/experiment4/` - analiza błędów,
- `results/statistical_tests/` - testy statystyczne.

## Testy statystyczne

Skrypt:

```bash
python src/statistical_tests.py
```

wykonuje sparowane testy t-Studenta dla metryki `macro_f1` na wynikach fold-level. Wyniki są zapisywane do:

- `results/statistical_tests/macro_f1_models.csv`,
- `results/statistical_tests/macro_f1_ex2_form_windows.csv`,
- `results/statistical_tests/macro_f1_ex3_h2h_windows.csv`.

## Kolejność uruchamiania

1. `src/data_processing.py`
2. `notebooks/01_baseline_comparison.ipynb`
3. `notebooks/02_form_features.ipynb`
4. `notebooks/02_form_features_experiment.ipynb`
5. `notebooks/03_h2h_history.ipynb`
6. `notebooks/04_error_analysis.ipynb`
7. `src/statistical_tests.py`
