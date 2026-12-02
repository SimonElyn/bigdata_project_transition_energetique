import unittest
from pathlib import Path
from unittest.mock import patch

import matplotlib.pyplot as plt
import pandas as pd

from src.gold import graphique


class BarresTests(unittest.TestCase):
    def test_barres_ignores_solutions_without_return_period(self):
        resultats = pd.DataFrame({
            "departement": ["67", "67"],
            "solution": ["Isolation des murs", "Pompe à chaleur (remplace gaz)"],
            "retour_annees": [8.0, None],
        })

        with patch.object(graphique, "_enregistrer", return_value=Path("graphique.png")) as enregistrer:
            chemin = graphique.barres(resultats)
            fig = enregistrer.call_args.args[0]
            try:
                ax = fig.axes[0]
                self.assertEqual(chemin, Path("graphique.png"))
                self.assertEqual(len(ax.patches), 1)
                self.assertEqual([text.get_text() for text in ax.texts], ["8.0 ans"])
            finally:
                plt.close(fig)

    def test_barres_handles_no_profitable_solutions(self):
        resultats = pd.DataFrame({
            "departement": ["67", "75", "35", "13"],
            "solution": ["Pompe à chaleur"] * 4,
            "retour_annees": [None] * 4,
        })

        with patch.object(graphique, "_enregistrer", return_value=Path("graphique.png")) as enregistrer:
            graphique.barres(resultats)
            fig = enregistrer.call_args.args[0]
            try:
                self.assertTrue(all(not ax.patches for ax in fig.axes))
                self.assertTrue(all("Aucune solution rentable" in ax.texts[0].get_text()
                                    for ax in fig.axes))
            finally:
                plt.close(fig)


if __name__ == "__main__":
    unittest.main()
