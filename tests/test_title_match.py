from jobscout.sources.company_sites import title_matches

K = ["technical program manager", "tpm", "delivery lead"]


def test_title_forms_match():
    assert title_matches("Head of Technical Program Management, Applied AI", K)
    assert title_matches("Director, Technical Program Management", K)
    assert title_matches("Sr. Technical Program Mgr - Payments", K)
    assert title_matches("Staff TPM, Infra", K)
    assert title_matches("Customer Delivery Leader", K)
    assert not title_matches("Software Engineer, Delivery Platform", K)
    assert not title_matches("Principal Product Manager", K)
    assert not title_matches("Program Manager, Workplace", ["technical program manager"])
