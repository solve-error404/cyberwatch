from cyberwatch.audit import sha256_file

def test_sha256_file(tmp_path):
    sample = tmp_path / "sample.txt"
    sample.write_text("solve-error404")
    assert sha256_file(sample) == "8c40ae51e2d2bb127caa468914c3eb29e49fa4b35dc75dbec60146440288d76d"
