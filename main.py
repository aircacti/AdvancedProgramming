import csv

from fastapi import FastAPI
from models.movie import Movie
from models.link import Link
from models.rating import Rating
from models.tag import Tag

app = FastAPI()


def read_lines(file_name):
    lines = []
    with open("db/" + file_name, encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            lines.append(row)
    return lines


@app.get("/")
def hello():
    return {"hello": "world"}


@app.get("/movies")
def get_movies():
    movies = []
    for row in read_lines("movies.csv"):
        movie = Movie(row[0], row[1], row[2])
        movies.append(movie.__dict__)
    return movies


@app.get("/links")
def get_links():
    links = []
    for row in read_lines("links.csv"):
        link = Link(row[0], row[1], row[2])
        links.append(link.__dict__)
    return links


@app.get("/ratings")
def get_ratings():
    ratings = []
    for row in read_lines("ratings.csv"):
        rating = Rating(row[0], row[1], row[2], row[3])
        ratings.append(rating.__dict__)
    return ratings


@app.get("/tags")
def get_tags():
    tags = []
    for row in read_lines("tags.csv"):
        tag = Tag(row[0], row[1], row[2], row[3])
        tags.append(tag.__dict__)
    return tags
