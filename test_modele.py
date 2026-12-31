import unittest
import pandas as pd
from modele import X, variables, prevoir


class TestPrevisions(unittest.TestCase):
    def setUp(self):
        self.df = pd.read_csv("data/jours.csv", parse_dates=["date"])

    def test_complet(self):
        self.assertEqual(self.df.pays.nunique(), 5)
        for _, d in self.df.groupby("pays"):
            self.assertEqual(list(d.date), list(pd.date_range("2024-01-01", periods=84)))

    def test_pas_de_fuite(self):
        avant = variables(self.df)
        jour = pd.Timestamp("2024-03-10")
        self.df.loc[self.df.date >= jour, ["volume", "ton", "goldstein"]] = 99999
        apres = variables(self.df)
        masque = avant.date <= jour
        pd.testing.assert_frame_equal(avant.loc[masque, X], apres.loc[masque, X])

    def test_reference(self):
        d = prevoir(self.df)
        self.assertEqual(len(d), 105)
        source = self.df.set_index(["pays", "date"]).volume
        for r in d.itertuples():
            self.assertEqual(r.semaine, source[r.pays, r.date - pd.Timedelta(days=7)])
            self.assertGreaterEqual(r.prevision, 0)
