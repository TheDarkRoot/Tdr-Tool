import binascii
import hashlib

import Hasher as h


def test_digest_builtin():
    assert h.digest_line("sha256", "abc") == hashlib.sha256(b"abc").hexdigest()
    assert h.digest_line("md5", "abc") == hashlib.md5(b"abc").hexdigest()
    assert h.digest_line("sha1", "abc") == hashlib.sha1(b"abc").hexdigest()


def test_digest_ntlm():
    ref = binascii.hexlify(h._md4("abc".encode("utf-16le"))).decode()
    assert h.digest_line("ntlm", "abc") == ref


def test_digest_passlib_roundtrip():
    from passlib.hash import mysql323, nthash
    assert mysql323.verify("abc", h.digest_line("mysql1323", "abc"))
    assert nthash.verify("abc", h.digest_line("nthash", "abc").lower())


def test_type_aliases():
    assert h.TYPE_ALIASES["mysql323"] == "mysql1323"
    assert h.TYPE_ALIASES["ntlm"] == "ntlm"


def test_detect_unambiguous():
    sha = hashlib.sha256(b"x").hexdigest()
    assert h.detect_type(sha, interactive=False) == "sha256"
    sha224 = hashlib.sha224(b"x").hexdigest()
    assert h.detect_type(sha224, interactive=False) == "sha224"


def test_detect_ambiguous_noninteractive_none():
    md5 = hashlib.md5(b"x").hexdigest()
    assert h.detect_type(md5, interactive=False) is None


def test_crack_single():
    words = ["alpha", "TheDarkRoot", "beta"]
    tgt = hashlib.sha256(b"TheDarkRoot").hexdigest()
    assert h.crack_wordlist("sha256", tgt, words, workers=1, quiet=True) == "TheDarkRoot"


def test_crack_multiprocessing():
    words = ["w%d" % i for i in range(3000)] + ["TheDarkRoot"]
    tgt = hashlib.sha256(b"TheDarkRoot").hexdigest()
    assert h.crack_wordlist("sha256", tgt, words, workers=2, quiet=True) == "TheDarkRoot"


def test_crack_not_found():
    words = ["alpha", "beta"]
    tgt = hashlib.sha256(b"nope").hexdigest()
    assert h.crack_wordlist("sha256", tgt, words, workers=1, quiet=True) is None


def test_identify_unique():
    assert h.identify(hashlib.sha256(b"x").hexdigest()) == ["sha256"]
    assert h.identify(hashlib.sha512(b"x").hexdigest()) == ["sha512"]
    assert h.identify(hashlib.sha224(b"x").hexdigest()) == ["sha224"]


def test_identify_ambiguous():
    assert "md5" in h.identify(hashlib.md5(b"x").hexdigest())
    assert "sha1" in h.identify(hashlib.sha1(b"x").hexdigest())


def test_identify_unknown():
    assert h.identify("zzz") == []


def test_resolve_charset():
    assert h.resolve_charset("digits") == "0123456789"
    assert h.resolve_charset("abc") == "abc"


def test_brute_force():
    target = hashlib.md5(b"ab").hexdigest()
    assert h.brute_force("md5", target, "ab", 1, 2) == "ab"
    assert h.brute_force("md5", target, "xy", 1, 2) is None
