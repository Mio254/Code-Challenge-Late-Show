from flask import Flask, request, jsonify
from flask_migrate import Migrate

from models import db, Episode, Guest, Appearance

app = Flask(__name__)

# DB config (creates app.db in server/instance/ when running from server/)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate = Migrate(app, db)


@app.get("/episodes")
def get_episodes():
    episodes = Episode.query.all()
    return jsonify([e.to_dict(only=("id", "date", "number")) for e in episodes]), 200


@app.get("/episodes/<int:id>")
def get_episode_by_id(id):
    episode = Episode.query.filter_by(id=id).first()
    if episode is None:
        return jsonify({"error": "Episode not found"}), 404
    return jsonify(episode.to_dict()), 200


@app.delete("/episodes/<int:id>")
def delete_episode(id):
    episode = Episode.query.filter_by(id=id).first()
    if episode is None:
        return jsonify({"error": "Episode not found"}), 404

    db.session.delete(episode)
    db.session.commit()
    return "", 204


@app.get("/guests")
def get_guests():
    guests = Guest.query.all()
    return jsonify([g.to_dict(only=("id", "name", "occupation")) for g in guests]), 200


@app.post("/appearances")
def create_appearance():
    data = request.get_json() or {}

    try:
        rating = data.get("rating")
        episode_id = data.get("episode_id")
        guest_id = data.get("guest_id")

        episode = Episode.query.filter_by(id=episode_id).first()
        guest = Guest.query.filter_by(id=guest_id).first()

        if episode is None or guest is None:
            return jsonify({"errors": ["validation errors"]}), 400

        appearance = Appearance(rating=rating, episode_id=episode_id, guest_id=guest_id)

        db.session.add(appearance)
        db.session.commit()

        return jsonify({
            "id": appearance.id,
            "rating": appearance.rating,
            "guest_id": appearance.guest_id,
            "episode_id": appearance.episode_id,
            "episode": episode.to_dict(only=("id", "date", "number")),
            "guest": guest.to_dict(only=("id", "name", "occupation")),
        }), 201

    except Exception:
        db.session.rollback()
        return jsonify({"errors": ["validation errors"]}), 400


if __name__ == "__main__":
    app.run(port=5555, debug=True)
