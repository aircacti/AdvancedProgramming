import csv

from sqlalchemy.orm import Session

from database import Base, engine
from models.link import Link
from models.movie import Movie
from models.rating import Rating
from models.tag import Tag


def read_lines(file_name):
    lines = []
    with open("db/" + file_name, encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            lines.append(row)
    return lines


def load_movies(session):
    for row in read_lines("movies.csv"):
        movie = Movie(id=int(row[0]), title=row[1], genres=row[2])
        session.add(movie)


def load_links(session):
    for row in read_lines("links.csv"):
        tmdb_id = row[2]
        if tmdb_id == "":
            tmdb_id = None
        link = Link(movie_id=int(row[0]), imdb_id=row[1], tmdb_id=tmdb_id)
        session.add(link)


def load_ratings(session):
    for row in read_lines("ratings.csv"):
        rating = Rating(
            user_id=int(row[0]),
            movie_id=int(row[1]),
            rating=float(row[2]),
            timestamp=int(row[3]),
        )
        session.add(rating)


def load_tags(session):
    for row in read_lines("tags.csv"):
        tag = Tag(
            user_id=int(row[0]),
            movie_id=int(row[1]),
            tag=row[2],
            timestamp=int(row[3]),
        )
        session.add(tag)


Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

with Session(engine) as session:
    load_movies(session)
    load_links(session)
    load_ratings(session)
    load_tags(session)
    session.commit()

print("Przetworzono baze")
