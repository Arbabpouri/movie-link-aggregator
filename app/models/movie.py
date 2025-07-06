from sqlalchemy.orm import Mapped, mapped_column
from settings.database import Base


class MovieModel(Base):
    __tablename__ = "movies"
    name: Mapped[str]
    
    
    
    
    
    