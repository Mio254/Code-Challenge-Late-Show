from app import app
from models import db, Episode, Guest, Appearance

with app.app_context():
    Appearance.query.delete()
    Episode.query.delete()
    Guest.query.delete()

    e1 = Episode(date="1/11/99", number=1)
    e2 = Episode(date="1/12/99", number=2)
    db.session.add_all([e1, e2])

    g1 = Guest(name="Michael J. Fox", occupation="actor")
    g2 = Guest(name="Sandra Bernhard", occupation="Comedian")
    g3 = Guest(name="Tracey Ullman", occupation="television actress")
    db.session.add_all([g1, g2, g3])

    db.session.commit()

    a1 = Appearance(rating=4, episode_id=e1.id, guest_id=g1.id)
    db.session.add(a1)
    db.session.commit()

    print("Seeded database.")
