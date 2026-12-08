from app.integrations.bedrock import sanitize_evidence

def test_redacts_common_secret_assignments():
    result = sanitize_evidence("password=verysecret token: abc123 AKIA1234567890123456", 500)
    assert "verysecret" not in result
    assert "abc123" not in result
    assert "AKIA1234567890123456" not in result

def test_truncates_evidence():
    assert sanitize_evidence("abcdefgh", 4) == "abcd"
