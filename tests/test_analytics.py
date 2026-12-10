import pytest

from analytics import align_series, calculate_base_100, calculate_period_return


def test_align_series_keeps_only_common_dates():
    instrument = [{"date": "2026-09-01"}, {"date": "2026-09-02"}]
    benchmark = [{"date": "2026-09-02"}, {"date": "2026-09-03"}]

    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)

    assert (aligned_instrument, aligned_benchmark) == ([instrument[1]], [benchmark[0]])


def test_period_return_matches_known_value():
    prices = [{"close": 100}, {"close": 110}]

    assert calculate_period_return(prices) == pytest.approx(10.0)


def test_base_100_starts_at_100_for_one_observation():
    prices = [{"date": "2026-09-01", "ticker": "AAPL", "close": 250}]

    assert calculate_base_100(prices)[0]["value"] == pytest.approx(100.0)


def test_period_return_rejects_empty_series():
    with pytest.raises(ValueError):
        calculate_period_return([])
