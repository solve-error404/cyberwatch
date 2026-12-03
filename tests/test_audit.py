from cyberwatch.audit import sha256_file

def test_sha256_file(tmp_path):
    sample = tmp_path / "sample.txt"
    sample.write_text("solve-error404")
    assert sha256_file(sample) == "a9a56b6f1f2b0b2e0c9c8d9f7c1c0d8e"
