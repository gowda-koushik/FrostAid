

from backend.app.services.nlp_service import analyze_description


def test_detects_multiple_emergency_signals():

    description = (
        "Our roof is damaged, "
        "cold air is entering, "
        "and we don't have enough blankets."
    )

    result = analyze_description(description)

    categories = [
        signal["category"]
        for signal in result["detected_signals"]
    ]

    assert "shelter_damage" in categories
    assert "cold_exposure" in categories
    assert "lack_of_blankets" in categories


def test_detects_heating_problem():

    description = "Our house has no heating."

    result = analyze_description(description)

    categories = [
        signal["category"]
        for signal in result["detected_signals"]
    ]

    assert "lack_of_heating" in categories


def test_no_emergency_signals():

    description = "Our family is safe and comfortable."

    result = analyze_description(description)

    assert result["signal_count"] == 0
