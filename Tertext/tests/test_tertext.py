import Tertext as t


def test_tr_lower():
    assert t.tr_lower("IİŞĞÜÇÖ") == "ıişğüçö"


def test_basic_possible():
    assert t.is_word_possible("kitap", "kitapx")
    assert not t.is_word_possible("kitap", "kita")  # p eksik


def test_wildcard():
    # bir '?' eksik 'p'yi karsilar
    assert t.is_word_possible("kitap", "kita", wildcards=1)
    assert not t.is_word_possible("kitap", "kit", wildcards=1)  # 2 eksik, 1 joker


def test_repeat_mode():
    assert t.is_word_possible("anana", "an", repeat=True)
    assert not t.is_word_possible("anana", "ae", repeat=True)  # n yok


def test_word_score():
    assert t.word_score("kitap") == 8   # k1 i1 t1 a1 p4
    assert t.word_score("jaguar") == 14  # j7 a1 g3 u1 a1 r1


def test_find_min_len():
    wl = ["ab", "abc", "abcd"]
    res = t.find_possible_words("abcd", wl, min_len=3)
    assert "abc" in res and "abcd" in res and "ab" not in res


def test_match_pattern():
    assert t.match_pattern("kitap", "k_t_p")
    assert not t.match_pattern("kalem", "k_t_p")
    assert not t.match_pattern("kita", "k_t_p")  # uzunluk farki


def test_find_by_pattern():
    wl = ["kitap", "katip", "masa", "kotap"]
    assert set(t.find_by_pattern("k_t_p", wl)) == {"kitap", "katip", "kotap"}
