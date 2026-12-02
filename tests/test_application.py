from fastapi import FastAPI

from komal.bootstrap.application import create_app


def test_create_app_returns_fastapi_instance() -> None:
    app = create_app()

    assert isinstance(app, FastAPI)


def test_application_metadata() -> None:
    app = create_app()

    assert app.title == "Komal API"
    assert app.version == "0.1.0"


def test_create_app_returns_independent_instances() -> None:
    first_app = create_app()
    second_app = create_app()

    assert first_app is not second_app
