<h1 align="center">ARTIFICIAL INTELLIGENCE</h1>
<p align="center">AI Laboratory, CS39002, KIIT, Spring 2026-27. Every lab, written twice: once properly, once short enough to copy into a record book.</p>

<p align="center">
  <img src="https://img.shields.io/github/last-commit/shreyaroy2024/AI-Lab?style=flat-square" alt="last commit" />
  <img src="https://img.shields.io/badge/language-Python%203.12-blue?style=flat-square" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/programs-1-brightgreen?style=flat-square" alt="programs" />
</p>

---

## START HERE

Open the repo in a GitHub Codespace: green **Code** button, then **Codespaces**, then **Create codespace on main**. The container installs Python 3.12, NumPy, Matplotlib, NetworkX and the Jupyter kernel before it hands you a terminal, and adds the Python and Jupyter extensions to the editor.

Then run a program whichever way suits you.

**Open a .py file and press the Run button**, the triangle at the top right of the editor. It runs that one file in a terminal panel, started from the file's own folder. Nothing to configure.

**Or use the terminal:**

```bash
./run                  # list everything
./run 0.1              # prime numbers up to n, full version
./run compact/0.1      # the same thing, short enough to hand write
```

Words after the number go to the program, for the labs that take arguments.

## TWO VERSIONS OF EVERY PROGRAM

Each lab folder holds the full version, and a `compact/` folder beside it holds the short one.

**Full versions** are what the question deserves. Input is validated, edge cases are handled on purpose and explained in the docstring, and the searches print their progress step by step so the algorithm can be watched rather than trusted. Read these to understand the idea.

**Compact versions** are the shortest code that still works and still prints what the sheet asks for. No validation, no tracing, a smaller example. Every compact file carries its sample input and its real output in the header, so the program and its sample run can be copied into the record book straight from the file. Each `compact/README.md` lists exactly what was given up, since that is what a TA tends to ask about.

The rule of thumb: learn from the full one, write the compact one, and be ready to say why they differ.

## THE LABS

| Lab | Topic | What it teaches |
|-----|-------|-----------------|
| [0](Lab%200%20-%20Prerequisites%20and%20Python%20Setup) | Prerequisites and Python Setup | loops and functions in Python, and why the Sieve of Eratosthenes beats trial division |

The rest arrive as the semester goes, following the lab manual:

| Exp. | Topic |
|------|-------|
| 1 | Introduction and Uninformed Search: BFS and DFS on a grid maze |
| 2 | Route Finder using Bi-directional BFS |
| 3 | Uniform Cost Search for Optimal Path |
| 4 | Informed Search: Best-First Search and heuristics |
| 5 | 8-Puzzle using A* Search |
| 6 | Robot Path Planning using A* Search |
| 7 | Game AI using Search Algorithms |
| 8 | Robot Navigation with Multiple Goals |
| 9 | Task Scheduling using A* Search |
| 10 | Comparative Analysis of Uninformed and Informed Search |
| 11 | Local Optimization using Hill Climbing (8-Queens) |
| 12 | Genetic Algorithm |
| 13 | Minimax and Alpha-Beta Pruning |
| 14 | Water-Jugs Problem using Adversarial Search |
| 15 | Tower of Hanoi using Minimax and Alpha-Beta Pruning |
| 16 | 8-Puzzle using Heuristic Search (A* and GBFS) |

## WHAT IS IN A LAB FOLDER

```
Lab 0 - Prerequisites and Python Setup/
  README.md                  the questions, how to run, how each program works
  0.1_prime_numbers.py       full version, docstring with the aim and the method
  output/                    images the programs save, gitignored
  compact/
    README.md                what the short versions gave up
    0.1_prime_numbers.py     short version, with its input and output in the header
```

Program files are named by the number the lab sheet uses, then a short name, so `0.1_prime_numbers.py` is question 1 of Lab 0. Nothing is renamed to be tidy, because matching the sheet matters more.

Notebooks follow the manual's naming rule, `RollNo_AssignmentNo.ipynb`, and sit in the lab folder they belong to.

## HOW THE RUN BUTTON IS SET UP

The programs that draw something save the picture to `output/` by a relative path, so the folder a program is started FROM decides where its images land.

`.vscode/settings.json` turns on `python.terminal.executeInFileDir`, so the Run button always starts a program in its own folder, and sets the notebook root to the notebook's folder for the same reason. `.vscode/launch.json` does the same for the debugger, so breakpoints work too.

In a Codespace there is no screen, so plots are saved and not shown. Open the `.png` from the Explorer to see it. Run locally on Windows or macOS and a plot window opens as well.

## IF SOMETHING GOES WRONG

**`ModuleNotFoundError: No module named 'numpy'`** (or matplotlib, or networkx). The packages are installed for a different Python than the one running the file. Run `pip install -r requirements.txt` with the same interpreter.

**`./run` says permission denied.** The executable bit did not survive the clone. Run `chmod +x run` once, or call it as `bash run 0.1`.

**The notebook asks for a kernel and lists nothing.** The Jupyter extension needs `ipykernel`, which is in `requirements.txt`. Install it and reload the window.

**Your copy behaves differently from what a README describes.** Pull first, with `git stash` before it if you have local edits.

**Codespaces will not open.** Nothing here depends on it. Any machine with Python 3 works:

```bash
git clone https://github.com/shreyaroy2024/AI-Lab.git
cd AI-Lab
pip install -r requirements.txt
./run 0.1
```

On Windows, run `./run` from Git Bash, or skip it and use `python 0.1_prime_numbers.py` from inside the lab folder.

Images and Python caches are gitignored, so running things never dirties the repo. `.gitattributes` pins line endings to LF, which is what keeps the `run` script working when the repo is cloned on Windows and opened in a Linux container.

## WHY IT IS PUBLIC

Mostly so I have one place to track my own work across the semester, and so it is easy to point someone at a specific solution when they ask. If you are taking a similar course and you found this, read the lab READMEs rather than only copying the code. The explanations are the part that survives the exam.

---

<p align="center">Shreya, updated as the semester goes.</p>
