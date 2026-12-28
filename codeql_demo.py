import os

from flask import Flask, request

app = Flask(__name__)


@app.get("/")
def run_command():
    command = request.args.get("command")
    os.system(command)
    return "ok"
