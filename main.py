from fastapi import FastAPI
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models.link import Link
from models.movie import Movie
from models.rating import Rating
from models.tag import Tag

app = FastAPI()


@app.get("/")
def hello():
    return {"hello": "world"}


@app.get("/movies")
def get_movies():
    movies = []
    with Session(engine) as session:
        for movie in session.scalars(select(Movie)):
            movies.append(movie.to_dict())
    return movies


@app.get("/links")
def get_links():
    links = []
    with Session(engine) as session:
        for link in session.scalars(select(Link)):
            links.append(link.to_dict())
    return links


@app.get("/ratings")
def get_ratings():
    ratings = []
    with Session(engine) as session:
        for rating in session.scalars(select(Rating)):
            ratings.append(rating.to_dict())
    return ratings


@app.get("/tags")
def get_tags():
    tags = []
    with Session(engine) as session:
        for tag in session.scalars(select(Tag)):
            tags.append(tag.to_dict())
    return tags
