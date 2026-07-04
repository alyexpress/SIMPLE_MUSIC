import sqlalchemy
from .db_session import SqlAlchemyBase


class Artist(SqlAlchemyBase):
    __tablename__ = 'artists'
    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True, autoincrement=True)
    hitmo_id = sqlalchemy.Column(sqlalchemy.Integer, nullable=True)
    name = sqlalchemy.Column(sqlalchemy.VARCHAR)
    avatar = sqlalchemy.Column(sqlalchemy.String)