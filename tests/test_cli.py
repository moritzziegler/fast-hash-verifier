from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_ea2f58():
    raw = [" nord ", "orbit\n", "  ", "delta"]
    assert process_data(raw) == ["nord", "orbit", "delta"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
