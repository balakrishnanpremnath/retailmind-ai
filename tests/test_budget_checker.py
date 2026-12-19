from budget_checker import calculate_total_cost, check_budget


def test_within_budget():
    assert check_budget(96000, 100000) is True


def test_exact_budget():
    assert check_budget(100000, 100000) is True


def test_one_rupee_over_budget():
    assert check_budget(100001, 100000) is False


def test_zero_purchase():
    assert check_budget(0, 100000) is True


def test_zero_budget():
    assert check_budget(96000, 0) is False


def test_sample_order_total():
    total_cost = calculate_total_cost("examples/sample_order.csv")
    assert total_cost == 96000