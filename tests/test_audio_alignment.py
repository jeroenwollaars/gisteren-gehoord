import random
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import maak_podcast as m

class AudioAlignmentTest(unittest.TestCase):
    def meet(self, ref, actual, start, einde):
        bron = m.Bron(Path("/tmp"))
        with patch.object(bron, "haal", return_value=(Path("bron.wav"), ref, actual)):
            return bron.meet({}, start, einde)

    def test_directe_match(self):
        rng = random.Random(1)
        ref = bytes(rng.randrange(70, 170) for _ in range(600))
        self.assertEqual(self.meet(ref, bytes(30) + ref, 15, 35), 3.0)

    def test_ruimere_context_herkent_fragment(self):
        rng = random.Random(2)
        ref = bytes(rng.randrange(70, 170) for _ in range(800))
        veranderd = bytearray(ref)
        veranderd[150:200] = bytes(rng.randrange(70, 170) for _ in range(50))
        veranderd[400:450] = bytes(rng.randrange(70, 170) for _ in range(50))
        actual = bytes(25) + veranderd
        self.assertIsNone(m.verschuiving(ref, actual, 20, 40))
        self.assertEqual(self.meet(ref, actual, 20, 40), 2.5)

    def test_goede_context_met_verkeerd_fragment(self):
        rng = random.Random(78)
        ref = bytes(rng.randrange(70, 170) for _ in range(1800))
        actual = bytearray(ref)
        actual[800:1000] = bytes(rng.randrange(70, 170) for _ in range(200))
        self.assertIsNone(m.verschuiving(ref, actual, 80, 100))
        self.assertEqual(m.verschuiving(ref, actual, 20, 160), 0.0)
        self.assertIsNone(self.meet(ref, actual, 80, 100))

    def test_kort_fragment_geen_onbevestigde_contextmatch(self):
        bron = m.Bron(Path("/tmp"))
        ref = bytes(range(100)) * 6
        with patch.object(bron, "haal", return_value=(Path("bron.wav"), ref, ref)), \
             patch.object(m, "verschuiving", side_effect=[None, 0.0, 0.0, 0.0]):
            self.assertIsNone(bron.meet({}, 10, 15))
