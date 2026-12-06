# ICPC Team Reference Document

Heads up for anyone wanting to use this in an ICPC competition. Typically ICPC competitions have the following rules for the Team Reference document:

Each contestant may bring a copy of a Team Reference Document. This document may contain up to 25 pages of reference materials, single-sided, letter or A4 size, with pages numbered in the upper right-hand corner and your university name printed in the upper left-hand corner. Text and illustrations must be readable by a person with correctable eyesight without magnification from a distance of 1⁄2 meter. It may include hand-written comments and corrections on the fronts of pages only. The document should be in some type of notebook or folder with the name of your educational institution on the front.

**TLDR:** You are required to have your university name on the top left of every page. So make sure to add your university name to `config.tex`.

## What's Included

This TRD is designed primarily for **Python** competitors, while also providing the essentials of coding in **C++**.

- **Algorithms from PyRival:** A curated selection of core algorithms and data structures from Pyrival.
- **KACTL C++ Template:** The standard competitive programming C++ setup from [KACTL](https://github.com/kth-competitive-programming/kactl) for quick switching if Python TLE.
- **Python Troubleshooting Guide:** Practical debugging and optimization tips tailored for Python, adapted from KACTL's troubleshooting checklist.
- **Standard Library Snippets:** Quick-reference utilities and common patterns for both Python and C++.

## How to add your own code

1. Drop your file inside the `custom/` folder.
2. Add `\customfile{myfile.py}` to `main.tex`. Supported file endings are .py, .cpp, .txt, .md, and .vimrc.
3. Compile the PDF and verify that the total page count is 25 pages or fewer. 
