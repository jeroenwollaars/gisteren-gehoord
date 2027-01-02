import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import maak_podcast as m

class FragmentgrenzenTest(unittest.TestCase):
    def test_behoud_geinterpoleerd_woordeinde(self):
        aflevering = {"episode_id": 1, "passages": [{"tekst": "een twee drie",
            "start_s": 0, "eind_s": 6, "marks": [[0, 0], [4, 2], [9, 4]]}]}
        woorden = m.woorden(aflevering)
        self.assertAlmostEqual(woorden[0][2], 1.5)
        self.assertAlmostEqual(woorden[1][2], 3.6)
        _, einde, _ = m.zoek_fragment(aflevering,
            {"van": "een", "tot": "een twee", "rond": 0}, 1)
        self.assertAlmostEqual(einde, 3.6)

    def test_laatste_woord_met_afgerond_passage_einde(self):
        aflevering = {"passages": [{"tekst": "vorig jaar.",
            "start_s": 1866, "eind_s": 1866,
            "marks": [[0, 1866.28], [6, 1866.64]]}]}
        self.assertAlmostEqual(m.woorden(aflevering)[-1][2], 1867.22)

    def test_uitloop_knipt_geen_nieuw_woord(self):
        aflevering = {"episode_id": 1, "passages": [{"tekst": "Einde. Nieuw woord.",
            "start_s": 0, "eind_s": 10, "marks": [[0, 0], [7, 4], [13, 5]]}]}
        bron = m.Bron(Path("/tmp"))
        with patch.object(bron, "haal", return_value=(Path("bron.wav"), None, None)), \
             patch.object(m, "ffmpeg") as ff:
            bron.knip(aflevering, 1, 4, Path("clip.wav"), schuif=2)
            args = ff.call_args.args
            self.assertEqual(args[args.index("-ss")+1], "2.70")
            self.assertEqual(args[args.index("-t")+1], "3.30")
