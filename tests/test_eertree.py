import random

from eertree_palindromic_tree import EertreePalindromicTree


def _brute_force_distinct_palindromes(s):
    result = set()
    n = len(s)
    for i in range(n):
        for j in range(i + 1, n + 1):
            substring = s[i:j]
            if substring == substring[::-1]:
                result.add(substring)
    return result


class TestEertreePalindromicTree:
    def test_an_empty_string_has_no_palindromes(self):
        tree = EertreePalindromicTree()
        tree.process("")
        assert tree.distinct_palindrome_count() == 0

    def test_a_single_character_is_a_palindrome(self):
        tree = EertreePalindromicTree()
        tree.process("a")
        assert tree.distinct_palindromes() == {"a"}

    def test_repeated_characters_count_as_one_distinct_palindrome_per_length(self):
        tree = EertreePalindromicTree()
        tree.process("aaaa")
        assert tree.distinct_palindromes() == {"a", "aa", "aaa", "aaaa"}

    def test_a_classic_example_matches_brute_force(self):
        tree = EertreePalindromicTree()
        tree.process("abacaba")
        expected = _brute_force_distinct_palindromes("abacaba")
        assert tree.distinct_palindromes() == expected

    def test_no_repeated_characters_gives_only_single_character_palindromes(self):
        tree = EertreePalindromicTree()
        tree.process("abcdef")
        assert tree.distinct_palindromes() == set("abcdef")

    def test_even_and_odd_length_palindromes_are_both_found(self):
        """'abba' introduces an even-length palindrome and 'aba'
        an odd-length one - both root chains (length 0 and length
        -1) must be exercised correctly."""
        tree = EertreePalindromicTree()
        tree.process("abba")
        assert "bb" in tree.distinct_palindromes()
        assert "abba" in tree.distinct_palindromes()

    def test_processing_incrementally_matches_processing_all_at_once(self):
        tree_incremental = EertreePalindromicTree()
        for c in "racecar":
            tree_incremental.add_char(c)

        tree_batch = EertreePalindromicTree()
        tree_batch.process("racecar")

        assert tree_incremental.distinct_palindromes() == tree_batch.distinct_palindromes()


class TestRandomStressAgainstBruteForce:
    def test_many_random_strings_match_brute_force_palindrome_enumeration(self):
        """The core correctness property: the set of distinct
        palindromic substrings found must exactly match a
        brute-force scan of every substring, across many random
        strings with small alphabets (to force lots of repeated
        and overlapping palindromes) - this is exactly what would
        catch a bug in the suffix-link walk or the new-node
        suffix-link construction."""
        rng = random.Random(1)
        alphabets = ["ab", "abc", "aaab"]
        for _ in range(200):
            alphabet = rng.choice(alphabets)
            n = rng.randint(0, 40)
            s = "".join(rng.choice(alphabet) for _ in range(n))

            tree = EertreePalindromicTree()
            tree.process(s)

            assert tree.distinct_palindromes() == _brute_force_distinct_palindromes(s)
            assert tree.distinct_palindrome_count() == len(_brute_force_distinct_palindromes(s))
