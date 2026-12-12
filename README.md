# CS311 Phase 2: DFA-Based String Pattern Recognition

## 1. Project overview
This project implements a Deterministic Finite Automaton (DFA) for finding every
occurrence of a target string inside a text. It is based on the problem and
high-level workflow described in the following IEEE conference paper:

**Mamidi Prajana, Harsha Rajkumar, Akepati Sai Sannidhi, Kammari Vidyasri,
and Niharika Panda.** "Pattern Recognition for Identifying a String Within a
Text File Using Finite Automata." 2024 15th International Conference on
Computing Communication and Networking Technologies (ICCCNT), IEEE, 2024.

DOI: https://doi.org/10.1109/ICCCNT61001.2024.10723912

## 2. Problem
Given a text file and a search pattern, identify and count all occurrences of
the pattern. The implementation reports zero-based starting positions and
execution time.

## 3. Methodology
The program uses DFA states to represent how many characters of the pattern
have been matched so far. For each input character, the transition table
determines exactly one next state. Reaching the accepting state means that the
pattern has been found. After a match, the automaton continues from the longest
proper prefix that is also a suffix, so overlapping occurrences are detected.

Main functions:
- `prefix_function(pattern)`: computes prefix/suffix fallback information.
- `build_dfa(pattern, alphabet)`: creates deterministic state transitions.
- `dfa_search(text, pattern)`: scans the text and returns all match positions.
- `search_file(file_path, pattern)`: reads a UTF-8 file and measures search time.
- `naive_search(text, pattern)`: simple baseline for comparison.
- `run_tests()`: checks different test cases.
- `run_benchmarks()`: compares the DFA implementation with the baseline.

## 4. How to run
### Option A: Google Colab
1. Upload `main.py` to Colab, or upload the notebook `CS311_DFA_Phase2.ipynb`.
2. Run all notebook cells.
3. To search your own file, upload a `.txt` file and call:
   `search_file("your_file.txt", "your search text")`.

### Option B: Local Python
Python 3.9 or later is recommended. No external libraries are required.

```bash
python main.py
```

## 5. Tests and sample output
The test suite covers:
- one occurrence,
- multiple occurrences,
- overlapping matches,
- no match,
- matches at the beginning and end,
- case-sensitive matching.

The DFA results are checked against expected positions and against the naive
baseline. Run `python main.py` to see the actual output on your machine.

## 6. Experimental evaluation
The benchmark varies:
- text size,
- pattern length.

For each input, it records the number of matches and execution time for both
DFA search and the naive baseline. Execution times depend on the computer and
runtime environment; therefore, the program measures them when it is run rather
than claiming fixed timings.

## 7. Complexity discussion
Let `n` be the number of text characters, `m` the pattern length, and `|Σ|`
the number of distinct input characters. Scanning the text after building the
transition table takes O(n) time. Prefix preprocessing takes O(m). The simple
transition-table construction used here can take up to O(m² × |Σ|) time in
the worst case. The table uses O(m × |Σ|) space. This implementation favors
clarity and a visible DFA transition table for the course project.

## 8. Simplifications and differences from the paper
The paper abstract describes a Python implementation using the SSFSM library,
scanning text word by word and then character by character, and evaluating
execution time as input characteristics change. This project uses an
independent, pure-Python DFA transition table rather than the SSFSM library.
It scans the text as a continuous character sequence, preserving spaces and
punctuation, and explicitly supports overlapping matches. It also includes a
naive-search baseline for comparison.

The available abstract does not provide the complete SSFSM source code or all
transition-construction details. This implementation is therefore an
independent implementation of the DFA-based pattern-matching idea, not a
claim of exact reproduction of the authors' internal code.

## 9. Limitations
- Matching is case-sensitive (`DFA` and `dfa` are different).
- Input is read as UTF-8 text.
- The pattern must not be empty.
- Runtime results vary by device and environment.
- The implementation is intended for educational evaluation and does not
  reproduce every implementation detail of the SSFSM library.

## 10. Reference
Prajana, M., Rajkumar, H., Sannidhi, A. S., Vidyasri, K., & Panda, N. (2024).
Pattern Recognition for Identifying a String Within a Text File Using Finite
Automata. 2024 15th International Conference on Computing Communication and
Networking Technologies (ICCCNT). IEEE.
https://doi.org/10.1109/ICCCNT61001.2024.10723912
