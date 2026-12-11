from . import app
import os
import json
from flask import jsonify, request, abort

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")

with open(json_url, encoding="utf-8") as picture_file:
    data: list = json.load(picture_file)


######################################################################
# RETURN HEALTH OF THE APP
######################################################################


@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200


######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################


@app.route("/count")
def count():
    """Return the number of pictures."""
    if data:
        return jsonify(length=len(data)), 200

    return {"message": "Internal server error"}, 500


######################################################################
# GET ALL PICTURES
######################################################################


@app.route("/picture", methods=["GET"])
def get_pictures():
    return jsonify(data), 200


######################################################################
# GET A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    picture = next((item for item in data if item["id"] == id), None)
    if picture is None:
        abort(404)
    return jsonify(picture), 200


######################################################################
# CREATE A PICTURE
######################################################################


@app.route("/picture", methods=["POST"])
def create_picture():
    picture = request.get_json(silent=True)
    if not isinstance(picture, dict) or "id" not in picture:
        return jsonify(Message="A valid picture with an id is required"), 400

    picture_id = picture["id"]
    if any(item["id"] == picture_id for item in data):
        return jsonify(
            Message=f"picture with id {picture_id} already present"
        ), 302

    data.append(picture)
    return jsonify(picture), 201


######################################################################
# UPDATE A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    picture = request.get_json(silent=True)
    if not isinstance(picture, dict):
        return jsonify(Message="A valid picture object is required"), 400

    for index, existing_picture in enumerate(data):
        if existing_picture["id"] == id:
            picture["id"] = id
            data[index] = picture
            return jsonify(picture), 200

    abort(404)


######################################################################
# DELETE A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    for index, picture in enumerate(data):
        if picture["id"] == id:
            data.pop(index)
            return "", 204

    abort(404)
