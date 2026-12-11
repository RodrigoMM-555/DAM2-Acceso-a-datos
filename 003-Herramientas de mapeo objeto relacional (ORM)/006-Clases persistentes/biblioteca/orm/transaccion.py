from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from modelos import Libro

IP_VM = "127.0.0.1"  # <-- CAMBIA POR TU IP
engine = create_engine(f"mysql+pymysql://alumno:alumno123@{IP_VM}:3307/biblioteca")


def contar(session):
    return session.scalar(select(func.count()).select_from(Libro))


with Session(engine) as session:
    print("Libros antes de la transacción:", contar(session))
    try:
        # Primer libro: correcto
        session.add(Libro(titulo="Fortunata y Jacinta", autor="Galdós", anio=1887))
        # Segundo libro: sin título, la base de datos lo rechazará
        session.add(Libro(titulo=None, autor="Anónimo", anio=1554))
        session.commit()
    except IntegrityError:
        session.rollback()
        print("Error: un libro no tiene título.")
        print("Se deshace toda la transacción (rollback).")
    print("Libros después de la transacción:", contar(session))
