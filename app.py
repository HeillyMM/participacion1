import sqlite3

conn = sqlite3.connect("instituto.db")

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS cursos(
    id INTEGER PRIMARY KEY,
    descripcion TEXT NOT NULL,
    horas INTEGER NOT NULL
    )
    """
)

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS estudiantes(
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    apellidos TEXT NOT NULL,
    fecha_nacimiento DATE NOT NULL
    )
    """
)

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS inscripciones(
    id INTEGER PRIMARY KEY,
    fecha DATE NOT NULL,
    curso_id INTEGER NOT NULL,
    estudiante_id INTEGER NOT NULL,
    FOREIGN KEY (curso_id) REFERENCES cursos(id),
    FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
    )
    """
)

conn.execute(
    """
    INSERT INTO inscripciones(fecha,estudiante_id,curso_id)
    VALUES('2026-05-01',1,1),
    ('2026-05-01',1,2)
    """
)
conn.commit()

# conn.execute(
#     """
#     INSERT INTO cursos(descripcion,horas)
#     VALUES('Typescript para iniciantes',100)
#     """
#)

# conn.execute(
#     """
#     INSERT INTO estudiantes(nombre,apellidos,fecha_nacimiento)
#     VALUES('Helen Keilly','Mamani Mollinedo','2003-11-27')
#     """
# )
# conn.commit()

print("\nCURSOS:")
cursor = conn.execute("SELECT * FROM cursos")
for curso in cursor:
    print (curso[1])

print("\nESTUDIANTES:")
cursor = conn.execute("SELECT * FROM estudiantes")
for estudiante in cursor:
    print(estudiante[1],estudiante[2])

print("\nINSCRIPCIONES:")
cursor = conn.execute("""
SELECT e.nombre, c.descripcion 
FROM inscripciones i 
JOIN estudiantes e ON i.estudiante_id = e.id 
JOIN cursos c ON i.curso_id = c.id;
""")
for estudiante in cursor:
    print(estudiante[0], estudiante[1])