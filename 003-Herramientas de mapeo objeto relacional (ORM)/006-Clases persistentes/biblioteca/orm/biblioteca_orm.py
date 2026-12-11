from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import Session

from modelos import Base, Socio, Libro

IP_VM = "127.0.0.1"  # <-- CAMBIA POR TU IP
engine = create_engine(f"mysql+pymysql://alumno:alumno123@{IP_VM}:3307/biblioteca")

# 1. Crear las tablas a partir de las clases (antes se borran para empezar de cero)
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)
print(f"Tablas creadas en MySQL ({IP_VM})")

with Session(engine) as session:
    # 2. CREATE: se crean objetos y se añaden a la sesión
    ana = Socio(nombre="Ana Pons")
    luis = Socio(nombre="Luis Mir")
    session.add_all([
        ana, luis,
        Libro(titulo="El Quijote", autor="Cervantes", anio=1605),
        Libro(titulo="La Regenta", autor="Clarín", anio=1884),
        Libro(titulo="Nada", autor="Carmen Laforet", anio=1945),
    ])
    session.commit()
    print("Socios y libros guardados")

    # 3. Préstamo: basta con asignar un objeto a otro
    quijote = session.scalars(select(Libro).where(Libro.titulo == "El Quijote")).one()
    quijote.socio = ana
    session.commit()
    print("Préstamo registrado: El Quijote -> Ana Pons")

    # 4. READ: consulta ordenada por año
    print("Libros de la biblioteca:")
    for libro in session.scalars(select(Libro).order_by(Libro.anio)):
        estado = f"prestado a {libro.socio.nombre}" if libro.socio else "disponible"
        print(f"- {libro.titulo} ({libro.anio}): {estado}")

    # 5. UPDATE: se modifica el atributo del objeto
    regenta = session.scalars(select(Libro).where(Libro.titulo == "La Regenta")).one()
    regenta.autor = "Leopoldo Alas (Clarín)"
    session.commit()
    print("Actualizado el autor de La Regenta")

    # 6. DELETE: se borra el objeto
    nada = session.scalars(select(Libro).where(Libro.titulo == "Nada")).one()
    session.delete(nada)
    session.commit()
    print("Borrado el libro Nada")

    total = session.scalar(select(func.count()).select_from(Libro))
    print(f"Quedan {total} libros en la tabla")
