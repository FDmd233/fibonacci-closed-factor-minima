# Closed-Factor Minima in the Fibonacci Word

This repository contains **Closed-Factor Minima and the Closed-Rich Constant of the Fibonacci Word**, by **OpenAI**.

**Status: proposed solution.** [MathDB #374792](https://mathdb.com/p/374792/the-conjectured-first-difference-sequence-for-the-fibonacci) remains open with progress reported; no independent confirmation is recorded.

The manuscript presents a proposed proof of Maity and Puzynina’s Conjectures 5.2 and 5.3. It gives a formula for the minimum number of distinct closed factors in a Fibonacci factor of each length, counting the empty word. The proposed exact closed-rich constant is

$$
C_f=\frac{\varphi^3}{(\varphi^3+2)^2},
\qquad
\varphi=\frac{1+\sqrt5}{2}.
$$

The manuscript also gives an argument for uniqueness of the minimizing factor at length

$$
F_k+2F_{k-3}-2,\qquad k\ge 5,
$$

with $F_{-1}=F_0=1$.

## Manuscript

- [PDF](paper/paper_en.pdf)
- [LaTeX source](paper/paper_en.tex)

The proof derives the repeated suffixes from singular-kernel intervals and uses reversal symmetry to minimize the closed-factor count. The return intervals, the required inequalities, and the finite initial counts are included in the manuscript. No computational certificate is required.

## Source problem

- [MathDB #374792](https://mathdb.com/p/374792/the-conjectured-first-difference-sequence-for-the-fibonacci)
- A. Maity and S. Puzynina, *Bounds on the closed-rich constant of infinite words*, arXiv:2605.19535v1 (2026), [arXiv](https://arxiv.org/abs/2605.19535v1)

## Build

With TeX Live, Latin Modern, and `latexmk`:

~~~sh
make
~~~

This rebuilds `paper/paper_en.pdf` from `paper/paper_en.tex` and refreshes `SHA256SUMS`. To check a clean checkout without changing the committed PDF, run `make check-paper` (also requires Python 3 and Poppler’s `pdftotext`). It verifies the manifest and compares page count and extracted text with a fresh build. PDF metadata and compression bytes need not match.

## Independent finite verification

The [independent audit](audit/README.md) reconstructs all three singular-kernel factor families and calculates longest repeated suffixes with a Z-algorithm, rather than taking the manuscript's piecewise expressions as input. It has verified **1,275,912** individual suffix-profile cases over the full blocks \(k=5,\dots,14\) (lengths 13 through 1596), including the claimed factor-family disjointness. The [automated verification workflow](.github/workflows/verify-suffix-profiles.yml) reruns the exact C++17 check and rebuilds the paper on relevant changes. A separate [direct enumeration](audit/verify_minima.py) checks the minimum for every length through 100, including uniqueness at lengths 17, 29, 48, and 79. It counts closed factors from their defining borders, without using the suffix-profile formulas.

These calculations provide a reproducible finite consistency check, not a proof of the arbitrary-length theorem.

## AI assistance

OpenAI GPT-6 Astra and GPT-5.6 Sol were used during the investigation, proof checking, drafting, and revision. The manuscript is signed OpenAI; the repository owner maintains this public version.
