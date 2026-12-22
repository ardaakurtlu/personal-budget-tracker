from app.config import cors_origins


def test_cors_origins_come_from_the_environment(monkeypatch) -> None:
    monkeypatch.setenv("CORS_ORIGINS", "https://one.test, https://two.test")

    assert cors_origins() == ["https://one.test", "https://two.test"]


def test_cors_origins_default_to_local_addresses(monkeypatch) -> None:
    monkeypatch.delenv("CORS_ORIGINS", raising=False)

    assert "http://localhost:3000" in cors_origins()