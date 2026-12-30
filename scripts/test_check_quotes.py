"""Tests for scripts/check_quotes.py."""

from check_quotes import check, norm, parts, quotes, source_keys


def test_norm_ignores_wraps_case_punctuation_and_timestamps():
    assert norm("The model’s\n[12:04] Output, again") == norm("the model's output again")


def test_ellipsis_and_brackets_split_a_quote():
    assert parts("one two three… four [five] six seven eight") == ["one two three", "six seven eight"]


def test_an_unpaired_quote_mark_does_not_leak_into_the_next_bullet():
    assert quotes('- a 5" screen\n- she said "one two three"') == ["one two three"]


def test_quote_must_be_in_a_cited_source(tmp_path):
    (tmp_path / "wiki").mkdir()
    (tmp_path / "wiki" / "sources.md").write_text("# S\n\n## gist\n[[Raw A]] · article\n\n## other\n[[Raw B]] · talk\n")
    page = tmp_path / "wiki" / "P.md"
    page.write_text('- [[sources#gist]] "alpha beta gamma"\n- [[sources#gist]] "delta epsilon zeta"\n- [[sources#nope]] x\n')
    raw = {"Raw A": norm("alpha beta gamma"), "Raw B": norm("delta epsilon zeta")}
    total, misses = check(page, raw, source_keys(tmp_path))
    assert total == 2
    assert misses == ["delta epsilon zeta", "unknown source key: nope"]
