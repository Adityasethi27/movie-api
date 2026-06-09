from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base

# ─── DATABASE SETUP ─────────────────────────────────────
DATABASE_URL = "sqlite:///./movies.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ─── DATABASE MODEL ─────────────────────────────────────
class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    year = Column(Integer)
    director = Column(String)
    rating = Column(Float)

# Create the table in the database (if it doesn't exist yet)
Base.metadata.create_all(bind=engine)

# ─── PYDANTIC SCHEMAS ───────────────────────────────────
class MovieCreate(BaseModel):
    title: str
    year: int
    director: str
    rating: float

class MovieUpdate(BaseModel):
    rating: float

# ─── FASTAPI APP ────────────────────────────────────────
app = FastAPI()

# Helper function — gives each request its own database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ─── ROUTES ─────────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "Hello, internship hunt!"}

# GET — list all movies
@app.get("/movies")
def list_movies():
    db = SessionLocal()
    movies = db.query(Movie).all()
    db.close()
    return movies

# GET — top-rated movies, sorted by rating
@app.get("/movies/top")
def top_movies(limit: int = 5):
    db = SessionLocal()
    movies = db.query(Movie).order_by(Movie.rating.desc()).limit(limit).all()
    db.close()
    return movies

# GET — find a movie by title
@app.get("/movies/{title}")
def get_movie(title: str):
    db = SessionLocal()
    movie = db.query(Movie).filter(Movie.title.ilike(f"%{title}%")).first()
    db.close()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

# POST — add a new movie
@app.post("/movies")
def add_movie(movie: MovieCreate):
    db = SessionLocal()
    new_movie = Movie(
        title=movie.title,
        year=movie.year,
        director=movie.director,
        rating=movie.rating,
    )
    db.add(new_movie)
    db.commit()
    db.refresh(new_movie)
    db.close()
    return new_movie

# DELETE — remove a movie by its id
@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):
    db = SessionLocal()
    movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if not movie:
        db.close()
        raise HTTPException(status_code=404, detail="Movie not found")
    db.delete(movie)
    db.commit()
    db.close()
    return {"message": f"Movie with id {movie_id} deleted successfully"}

# PUT — update a movie's rating by its id
@app.put("/movies/{movie_id}")
def update_movie(movie_id: int, update: MovieUpdate):
    db = SessionLocal()
    movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if not movie:
        db.close()
        raise HTTPException(status_code=404, detail="Movie not found")
    movie.rating = update.rating
    db.commit()
    db.close()
    return movie
