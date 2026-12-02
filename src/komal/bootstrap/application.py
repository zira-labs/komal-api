from fastapi import FastAPI


def create_app() -> FastAPI:
    """Create and configure the Komal application."""

    app = FastAPI(
        title="Komal API",
        description="Multi-tenant restaurant management platform",
        version="0.1.0",
    )

    return app
