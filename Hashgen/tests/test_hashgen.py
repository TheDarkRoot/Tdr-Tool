import hashlib
import zlib

import Hashgen as hg


def test_order_unique():
    assert len(hg.ORDER) == len(set(hg.ORDER))


def test_all_labels_resolvable():
    for label in hg.ORDER:
        assert label in hg.BUILTIN or label in hg.PASSLIB, label


def test_builtin_values():
    assert hg.compute("MD5", "test") == hashlib.md5(b"test").hexdigest()
    assert hg.compute("SHA1", "test") == hashlib.sha1(b"test").hexdigest()
    assert hg.compute("SHA256", "test") == hashlib.sha256(b"test").hexdigest()
    assert hg.compute("SHA3-256", "test") == hashlib.sha3_256(b"test").hexdigest()
    assert hg.compute("SHA3-512", "test") == hashlib.sha3_512(b"test").hexdigest()
    assert hg.compute("BLAKE2b", "test") == hashlib.blake2b(b"test").hexdigest()
    assert hg.compute("BLAKE2s", "test") == hashlib.blake2s(b"test").hexdigest()
    assert hg.compute("CRC32", "test") == "%08x" % (zlib.crc32(b"test") & 0xffffffff)
    assert hg.compute("ADLER32", "test") == "%08x" % (zlib.adler32(b"test") & 0xffffffff)


def test_md4_fallback():
    # md4 hashlib'de olmasa bile passlib yedegiyle calismali
    assert hg.compute("MD4", "test") == "db346d691d7acc4dc2625db19f9e3f52"


def test_compute_never_raises():
    # Desteklenmeyen bir algoritma bile exception yerine (None, note) donmeli
    for label in hg.ORDER:
        r = hg.compute(label, "test")
        assert isinstance(r, str) or (isinstance(r, tuple) and r[0] is None), (label, r)


def test_modern_password_hashes_roundtrip():
    from passlib.hash import argon2, bcrypt, scrypt
    assert bcrypt.verify("test", hg.compute("bcrypt", "test"))
    assert argon2.verify("test", hg.compute("Argon2", "test"))
    assert scrypt.verify("test", hg.compute("scrypt", "test"))


def test_generate_returns_all():
    results, _ = hg.generate("test")
    assert len(results) == len(hg.ORDER)


def test_guess_type_prefix():
    assert hg.guess_type("$2b$12$abcdefghijklmnopqrstuv") == ["bcrypt"]
    assert hg.guess_type("$argon2id$v=19$m=65536") == ["Argon2"]


def test_guess_type_length():
    assert "MD5" in hg.guess_type(hashlib.md5(b"x").hexdigest())
    assert "SHA256" in hg.guess_type(hashlib.sha256(b"x").hexdigest())


def test_guess_type_unknown():
    assert hg.guess_type("zzz") == []
