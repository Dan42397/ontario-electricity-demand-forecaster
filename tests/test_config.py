import demand_forecaster.config

# using monkeypatch since Githubs CI has no .env file and thus no API key to test with


def test_get_api_key(monkeypatch):

    # This sets the environment variable for the duration of this one test.
    monkeypatch.setenv("EXAMPLE_API_KEY", "fake-value")

    assert demand_forecaster.config.get_api_key() == "fake-value"
