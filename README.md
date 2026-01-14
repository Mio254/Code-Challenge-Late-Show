# Code-Challenge-Late-Show
Late Show API
Description

The Late Show API is a Flask-based RESTful API that models episodes of The Late Show, guests who appear on the show, and their appearances. The API supports viewing episodes and guests, creating appearances with validations, and deleting episodes with cascading deletes.

This project demonstrates:

Flask + SQLAlchemy ORM

One-to-many and many-to-many relationships

Model validations

Serialization control

RESTful routing

Database migrations and seeding

Technologies Used

Python 3

Flask

Flask-SQLAlchemy

Flask-Migrate

SQLite

SQLAlchemy Serializer

Postman (for API testing)

Database Models
Episode

id (Integer, Primary Key)

date (String)

number (Integer)

Has many Appearances

Deleting an episode cascades to delete its appearances

Guest

id (Integer, Primary Key)

name (String)

occupation (String)

Has many Appearances

Deleting a guest cascades to delete its appearances

Appearance

id (Integer, Primary Key)

rating (Integer, must be between 1 and 5)

episode_id (Foreign Key)

guest_id (Foreign Key)

Belongs to an Episode and a Guest

Validations

Appearance.rating must be between 1 and 5 (inclusive)

An appearance must be associated with an existing episode and guest

Setup Instructions
1. Clone the repository
git clone <your-repo-url>
cd lateshow-firstname-lastname/server

2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

Database Setup
Run migrations
python3 -m flask --app app:app db init
python3 -m flask --app app:app db migrate -m "initial"
python3 -m flask --app app:app db upgrade head

Seed the database
python seed.py

Running the Server
python app.py


The server will run on:

http://localhost:5555

API Endpoints
GET /episodes

Returns all episodes.

Response

[
  { "id": 1, "date": "1/11/99", "number": 1 }
]

GET /episodes/:id

Returns a single episode and its appearances.

If found

{
  "id": 1,
  "date": "1/11/99",
  "number": 1,
  "appearances": [
    {
      "id": 1,
      "rating": 4,
      "guest_id": 1,
      "episode_id": 1,
      "guest": {
        "id": 1,
        "name": "Michael J. Fox",
        "occupation": "actor"
      }
    }
  ]
}


If not found

{ "error": "Episode not found" }

DELETE /episodes/:id

Deletes an episode and all associated appearances.

Response

Status: 204 No Content

GET /guests

Returns all guests.

[
  { "id": 1, "name": "Michael J. Fox", "occupation": "actor" }
]

POST /appearances

Creates a new appearance.

Request

{
  "rating": 5,
  "episode_id": 2,
  "guest_id": 3
}


Success Response

{
  "id": 10,
  "rating": 5,
  "guest_id": 3,
  "episode_id": 2,
  "episode": {
    "id": 2,
    "date": "1/12/99",
    "number": 2
  },
  "guest": {
    "id": 3,
    "name": "Tracey Ullman",
    "occupation": "television actress"
  }
}


Validation Error

{ "errors": ["validation errors"] }

Testing with Postman

Import the provided Postman collection:
challenge-4-lateshow.postman_collection.json

Ensure the server is running on port 5555

Run each request to verify functionality

Author

Michael Ogato

