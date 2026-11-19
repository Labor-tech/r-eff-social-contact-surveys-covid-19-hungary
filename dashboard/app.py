import os

from dashboard.application.main_app import app
import dashboard.application.main_callback
# nem használjuk, de így kötjük össze a main_callback-el, emiatt fut


if __name__ == "__main__":
    app.run(
        host=os.getenv("DASH_HOST", "127.0.0.1"),
        port=int(os.getenv("DASH_PORT", "8050")),
        debug=os.getenv("DASH_DEBUG", "0") == "1",
    )

