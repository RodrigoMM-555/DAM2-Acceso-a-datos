from typing import Optional

from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

# PASO 1: conectar con la base de datos
engine = create_engine("sqlite:///biblioteca.db")


# PASO 2: clase Base
class Base(DeclarativeBase):
    pass


# PASO 3: clase Libro con sus anotaciones
class Libro(Base):
    __tablename__ = "libros"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str]
    autor: Mapped[str]
    paginas: Mapped[Optional[int]]


# PASO 4: crear la tabla
Base.metadata.create_all(engine)

with Session(engine) as session:
    # PASO 5: guardar los tres libros
    session.add(Libro(titulo="Don Quijote de la Mancha",
                      autor="Miguel de Cervantes", paginas=1250))
    session.add(Libro(titulo="La casa de los espíritus",
                      autor="Isabel Allende", paginas=480))
    session.add(Libro(titulo="Platero y yo",
                      autor="Juan Ramón Jiménez"))
    session.commit()

    # PASO 6: consultas
    libro = session.get(Libro, 1)
    print(f"{libro.titulo} - {libro.autor}")

    for l in session.scalars(select(Libro).where(Libro.paginas > 400)):
        print(l.titulo, l.paginas)

    # PASO 7: actualizar Platero y yo
    platero = session.get(Libro, 3)
    platero.paginas = 150
    session.commit()

    # PASO 8: eliminar La casa de los espíritus
    casa = session.get(Libro, 2)
    session.delete(casa)
    session.commit()

    # PASO 9: estado final
    for l in session.scalars(select(Libro)):
        print(l.id, l.titulo, l.paginas)