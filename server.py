from flask import Flask, render_template
from config import *


app = Flask(import_name=__name__,
            static_folder=STATIC_DIR,
            template_folder=TEMPLATES_DIR)

app.secret_key = SECRET_KEY


@app.route("/")
def index():
    pass


if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=DEBUG)