from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Link(Base):
    __tablename__ = "links"

    movie_id: Mapped[int] = mapped_column(
        ForeignKey("movies.id"), primary_key=True
    )
    imdb_id: Mapped[str]
    tmdb_id: Mapped[str | None]
