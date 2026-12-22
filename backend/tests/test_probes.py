from sqlalchemy.exc import OperationalError

from app.database import get_db
from app.main import app


class UnreachableSession:
    def execute(self, *args, **kwargs):
        raise OperationalError("SELECT 1", {}, Exception("connection refused"))


def break_database() -> None:
    app.dependency_overrides[get_db] = lambda: UnreachableSession()


def test_healthz_ignores_the_database(client) -> None:
    break_database()

    assert client.get("/healthz").status_code == 200


def test_readyz_returns_ok_with_a_database(client) -> None:
    response = client.get("/readyz")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_readyz_returns_503_without_a_database(client) -> None:
    break_database()

    assert client.get("/readyz").status_code == 503