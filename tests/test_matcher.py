from resume_skill_matcher import match
def test_full_match():
    r = match("Java Python Git", "Need Java, Python and Git")
    assert r.score == 100 and not r.missing
def test_gap():
    r = match("Java", "Java and Docker and AWS")
    assert r.score == 33 and set(r.missing) == {"docker","aws"}
def test_alias():
    assert match("JS and ML", "JavaScript machine learning").score == 100
