# eertree-palindromic-tree

The eertree (palindromic tree) - built entirely from scratch -
counting every distinct palindromic substring of a string in
O(n), using the classical fact that a string of length `n` has at
most `n` distinct palindromic substrings.

## Decisions worth knowing

- **Two roots for even and odd palindromes**: `root_even` (a
  conceptual length-0 palindrome, the empty string) and
  `root_odd` (a conceptual length -1 palindrome) anchor the two
  chains every real palindrome grows from by adding matching
  characters to both ends.
- **Suffix links plus a `last` pointer**: each node's suffix link
  points to the node for the longest palindromic *suffix* of its
  own palindrome. A `last` pointer tracks the longest palindromic
  suffix of the prefix processed so far; adding the next character
  walks `last`'s suffix-link chain to find where to extend.
- **At most one new node per character**: if the extension
  character doesn't already lead to an existing child, a new
  distinct palindrome is created - which is exactly why the whole
  structure never exceeds `n` nodes, and why construction is O(n)
  amortized (the suffix-link walk's total cost across the whole
  string is bounded the same way Ukkonen's suffix tree construction
  is).

## Usage

```python
from eertree_palindromic_tree import EertreePalindromicTree

tree = EertreePalindromicTree()
tree.process("abacaba")
tree.distinct_palindrome_count()   # 6
tree.distinct_palindromes()        # {'a', 'b', 'c', 'aba', 'aca', 'abacaba', ...}
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a DNA-palindromic-
motif-detection scenario, a dedicated test exercising both the
even-length and odd-length root chains, an incremental-vs-batch
processing equivalence check, and 200 random strings (small
alphabets, to force lots of repeated and overlapping palindromes)
matched against brute-force substring enumeration.

- `test_many_random_strings_match_brute_force_palindrome_enumeration`
  is the strongest available correctness check - confirming the
  exact set of distinct palindromic substrings found matches a
  brute-force scan, across many random strings, which is exactly
  what would catch a bug in the suffix-link walk or the new-node
  suffix-link construction.

## Known limitations

- Each node stores its full palindrome string directly (for
  simplicity and easy testing), rather than only its length and
  suffix link - a memory-optimal implementation would reconstruct
  the string on demand instead of storing `O(n)` extra characters
  per node in the worst case.
- Only counts and lists distinct palindromic *substrings*, not
  their occurrence counts within the string (a common eertree
  extension that tracks an occurrence counter per node).
