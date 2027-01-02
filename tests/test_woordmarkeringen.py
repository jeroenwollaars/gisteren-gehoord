import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import maak_podcast as m

class WoordmarkeringenTest(unittest.TestCase):
    def test_markering_midden_in_woord(self):
        for woord, splitsing in [("van", 1), ("Weel", 1), ("Heijden", 2),
                                 ("Aalberts", 1), ("Doppen", 2)]:
            with self.subTest(woord=woord):
                aflevering = {"passages": [{"tekst": woord + " klaar.", "start_s": 0,
                    "eind_s": 3, "marks": [[0, 0], [splitsing, 0.2], [len(woord)+1, 1]]}]}
                woorden = m.woorden(aflevering)
                self.assertEqual([w[0] for w in woorden], [woord.lower(), "klaar"])
                self.assertEqual(woorden[0][1], 0)
                self.assertGreater(woorden[0][2], 0.2)

    def test_fragment_met_gesplitste_woorden(self):
        aflevering = {"episode_id": 1, "passages": [{
            "tekst": "Van Weel spreekt vandaag.", "start_s": 0, "eind_s": 4,
            "marks": [[0, 0], [1, 0.1], [5, 0.5]]}]}
        _, _, tekst = m.zoek_fragment(aflevering,
            {"van": "Van Weel", "tot": "spreekt vandaag.", "rond": 0}, 1)
        self.assertEqual(tekst, "van weel spreekt vandaag")
