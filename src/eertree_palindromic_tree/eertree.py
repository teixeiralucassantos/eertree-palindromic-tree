"""The eertree (palindromic tree) - built from scratch - counting
every **distinct** palindromic substring of a string in O(n),
using the classical fact that a string of length `n` has at most
`n` distinct palindromic substrings (adding one character can
create at most one new distinct palindrome).

## Two roots for even and odd palindromes

Every palindrome extends an existing shorter palindrome by adding
matching characters to both ends - except the two shortest cases,
length 0 (the empty palindrome, which can grow into any length-2
palindrome) and length -1 (a conceptual "imaginary" root that any
single character can grow into, since removing both ends of a
length-1 palindrome leaves nothing). The tree keeps two root nodes
to anchor both chains: `root_even` (length 0) and `root_odd`
(length -1).

## The suffix link and the "last" pointer

Each node's **suffix link** points to the node representing the
longest palindromic *suffix* of that node's own palindrome - the
same role a suffix automaton's suffix links play. Processing the
string left to right, a `last` pointer always tracks the node for
the longest palindromic suffix of the prefix processed *so far*.
Adding the next character `c`: walk `last`'s suffix-link chain
(not just `last` itself) to find the first palindrome `X` such
that `c + X + c` is still a palindrome that fits in the string
(checking the character just before `X` begins equals `c`) - that
`X` is the node to extend. If `c + X + c` doesn't exist yet as a
node, this is a **new distinct palindrome**, and its own suffix
link is found the same way, one level further back.

## Why this is O(n) amortized

Each new character creates at most one new node (one new distinct
palindrome), so there are at most `n` nodes total - and the
suffix-link walk, while looking expensive per step, is bounded in
total amortized cost by a potential-function argument similar to
other O(n) automaton-construction algorithms (such as Ukkonen's
suffix tree).
"""

from __future__ import annotations

__all__ = ["EertreePalindromicTree"]

_ROOT_ODD = 0
_ROOT_EVEN = 1


class _Node:
    __slots__ = ("length", "suffix_link", "children", "value")

    def __init__(self, length: int, suffix_link: int, value: str) -> None:
        self.length = length
        self.suffix_link = suffix_link
        self.children: dict[str, int] = {}
        self.value = value


class EertreePalindromicTree:
    """Processes a string incrementally, maintaining every
    distinct palindromic substring seen so far as a node in the
    eertree."""

    def __init__(self) -> None:
        self._nodes = [
            _Node(-1, _ROOT_ODD, ""),
            _Node(0, _ROOT_ODD, ""),
        ]
        self._text = ""
        self._last = _ROOT_EVEN

    def _get_suffix_extension(self, node_index: int) -> int:
        pos = len(self._text) - 1
        while True:
            node = self._nodes[node_index]
            start = pos - node.length - 1
            if start >= 0 and self._text[start] == self._text[pos]:
                return node_index
            node_index = node.suffix_link

    def add_char(self, c: str) -> bool:
        """Processes the next character. Returns True if it
        created a new distinct palindrome."""
        self._text += c
        extension_node = self._get_suffix_extension(self._last)
        extension = self._nodes[extension_node]

        if c in extension.children:
            self._last = extension.children[c]
            return False

        new_length = extension.length + 2
        new_value = c + extension.value + c if extension.length >= 0 else c

        if new_length == 1:
            suffix_link = _ROOT_EVEN
        else:
            suffix_link_source = self._get_suffix_extension(extension.suffix_link)
            suffix_link = self._nodes[suffix_link_source].children[c]

        new_node_index = len(self._nodes)
        self._nodes.append(_Node(new_length, suffix_link, new_value))
        extension.children[c] = new_node_index
        self._last = new_node_index
        return True

    def process(self, text: str) -> None:
        for c in text:
            self.add_char(c)

    def distinct_palindrome_count(self) -> int:
        return len(self._nodes) - 2

    def distinct_palindromes(self) -> set[str]:
        return {node.value for node in self._nodes[2:]}
