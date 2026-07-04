import sqlalchemy
from .db_session import SqlAlchemyBase


class Album(SqlAlchemyBase):
    __tablename__ = 'albums'
    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True, autoincrement=True)
    hitmo_id = sqlalchemy.Column(sqlalchemy.Integer, nullable=True)
    name = sqlalchemy.Column(sqlalchemy.VARCHAR)
    cover = sqlalchemy.Column(sqlalchemy.String)