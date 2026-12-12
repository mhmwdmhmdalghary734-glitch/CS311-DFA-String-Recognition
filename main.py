"""
CS311 Phase 2 - DFA-Based String Pattern Recognition
Independent Python implementation inspired by the workflow described in:
Prajana et al., "Pattern Recognition for Identifying a String Within a Text File
Using Finite Automata", IEEE ICCCNT 2024.
DOI: 10.1109/ICCCNT61001.2024.10723912

This is an independent DFA implementation. It does not reproduce the authors'
SSFSM library code because the complete implementation details are not available
in the paper abstract used for this project.
"""

from pathlib import Path
from time import perf_counter


def prefix_function(pattern: str) -> list[int]:
    """Compute the longest proper-prefix/suffix length for every pattern position."""
    if not pattern:
        raise ValueError("The search pattern must not be empty.")

    pi = [0] * len(pattern)
    j = 0

    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = pi[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        pi[i] = j

    return pi


def build_dfa(pattern: str, alphabet: set[str]) -> tuple[dict, list[int]]:
    """
    Build a deterministic transition table for the pattern.

    States 0..m-1 represent the number of matched pattern characters.
    State m is the accepting state. After a match, scanning continues from
    the longest proper prefix so overlapping matches are not missed.
    """
    if not pattern:
        raise ValueError("The search pattern must not be empty.")

    pi = prefix_function(pattern)
    m = len(pattern)
    transitions = {}

    # Each state and input character has exactly one next state.
    for state in range(m):
        for char in alphabet:
            next_state = state
            while next_state > 0 and pattern[next_state] != char:
                next_state = pi[next_state - 1]
            if pattern[next_state] == char:
                next_state += 1
            transitions[(state, char)] = next_state

    return transitions, pi


def dfa_search(text: str, pattern: str) -> list[int]:
    """Return zero-based starting positions of all (including overlapping) matches."""
    if not pattern:
        raise ValueError("The search pattern must not be empty.")

    alphabet = set(text) | set(pattern)
    transitions, pi = build_dfa(pattern, alphabet)

    state = 0
    matches = []
    m = len(pattern)

    for index, char in enumerate(text):
        state = transitions[(state, char)]
        if state == m:
            matches.append(index - m + 1)
            # Continue from the longest suffix that is also a pattern prefix.
            state = pi[m - 1]

    return matches


def search_file(file_path: str, pattern: str) -> dict:
    """Read a UTF-8 text file, search it, and report positions and elapsed time."""
    path = Path(file_path)
    text = path.read_text(encoding="utf-8")
    start = perf_counter()
    positions = dfa_search(text, pattern)
    elapsed = perf_counter() - start

    return {
        "file": str(path),
        "pattern": pattern,
        "occurrences": len(positions),
        "positions": positions,
        "execution_time_seconds": elapsed,
        "characters_scanned": len(text),
    }


def naive_search(text: str, pattern: str) -> list[int]:
    """Simple baseline used only for comparison in the experiments."""
    if not pattern:
        raise ValueError("The search pattern must not be empty.")

    matches = []
    for i in range(len(text) - len(pattern) + 1):
        if text[i:i + len(pattern)] == pattern:
            matches.append(i)
    return matches


def run_tests() -> list[tuple[str, bool, str]]:
    """Run different correctness tests and compare DFA output with expected results."""
    cases = [
        ("single match", "hello world", "world", [6]),
        ("multiple matches", "cat dog cat cat", "cat", [0, 8, 12]),
        ("overlapping matches", "aaaaa", "aaa", [0, 1, 2]),
        ("no match", "theoretical computer science", "python", []),
        ("match at beginning and end", "abc---abc", "abc", [0, 6]),
        ("case sensitive", "Dfa dfa DFA", "dfa", [4]),
    ]

    results = []
    for name, text, pattern, expected in cases:
        actual = dfa_search(text, pattern)
        passed = actual == expected and actual == naive_search(text, pattern)
        results.append((name, passed, f"expected={expected}, actual={actual}"))

    return results


def run_benchmarks() -> list[dict]:
    """Compare DFA and naive search on reproducible generated text inputs."""
    base_text = "abacabadabacaba " * 1000
    patterns = ["aba", "abacaba", "abacabadabacaba"]
    rows = []

    for multiplier in [1, 2, 4]:
        text = base_text * multiplier
        for pattern in patterns:
            start = perf_counter()
            dfa_positions = dfa_search(text, pattern)
            dfa_time = perf_counter() - start

            start = perf_counter()
            naive_positions = naive_search(text, pattern)
            naive_time = perf_counter() - start

            rows.append({
                "text_characters": len(text),
                "pattern_length": len(pattern),
                "dfa_matches": len(dfa_positions),
                "naive_matches": len(naive_positions),
                "results_equal": dfa_positions == naive_positions,
                "dfa_time_seconds": dfa_time,
                "naive_time_seconds": naive_time,
            })

    return rows


if __name__ == "__main__":
    print("CS311 - DFA String Pattern Recognition")
    print("\nCorrectness tests:")
    for name, passed, details in run_tests():
        print(f"{'PASS' if passed else 'FAIL'} | {name} | {details}")

    sample_file = Path("sample_text.txt")
    if not sample_file.exists():
        sample_file.write_text(
            "finite automata recognize patterns. "
            "A DFA can find a pattern in text. "
            "Patterns can overlap: ana ana banana.",
            encoding="utf-8",
        )

    print("\nSample file search:")
    print(search_file(str(sample_file), "pattern"))

    print("\nPerformance experiments:")
    for row in run_benchmarks():
        print(row)
