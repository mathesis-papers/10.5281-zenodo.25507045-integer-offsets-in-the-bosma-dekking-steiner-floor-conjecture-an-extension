Integer offsets in the Bosma–Dekking–Steiner floor conjecture: An extension of Zixuan He's proof

Run tectonic note.tex using Tectonic 0.17.0, or run pdflatex note.tex twice with Latin Modern and the packages listed in note.tex. The bibliography is included.

Zixuan He first proved the Bosma–Dekking–Steiner floor formula for v = −1 on 4 December 2026. We give an alternative proof, classify the integer offsets v ≥ −u, bound truncation errors and extend Fokkink and Joshi’s lower Wythoff formula. Lean covers the original case with convergence and eventual floor agreement, and the counterexample at (2,1).
D5.S1.Recurrence.Asymptotic.BosmaConjecture20.conjecture20 also proves uniqueness of the positive starting value.
https://github.com/the-omega-institute/trureturing/blob/dd1a29b7377d3058d0736069dd1a604b28d1a6a5/D5/S1/Recurrence/Asymptotic/BosmaConjecture20.lean
D5.S1.Recurrence.ContinuedFractionTailBeattyRefutation.result disproves the unrestricted prediction.
https://github.com/the-omega-institute/trureturing/blob/dd1a29b7377d3058d0736069dd1a604b28d1a6a5/D5/S1/Recurrence/ContinuedFractionTailBeattyRefutation.lean

Run python3 check.py with Python 3.9 or later and assertions enabled. Integer square roots at scale 10^35 give rational bounds for the line and interval width. All 19456 intervals and 38912 ordinary truncations (depths 48 and 49) agree for integers 1 <= u <= 16, -u <= v <= 0, 1 <= n <= 128. At (1,-1,137) a depth-64 truncation with bound (1) gives the rounded tail 221 versus 220 for the line.

Copyright 2026 Haobo Ma and Wenlin Zhang. CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/
