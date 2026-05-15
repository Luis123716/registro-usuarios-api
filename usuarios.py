from database import conectar


def registrar_usuario(nombre, edad):

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO usuarios(nombre, edad) VALUES (?, ?)",
        (nombre, edad)
    )

    conn.commit()

    print("USUARIO INSERTADO:", nombre, edad)

    conn.close()



def listar_usuarios():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios")

    usuarios = cursor.fetchall()

    print("USUARIOS ENCONTRADOS:", usuarios)

    conn.close()

    return usuarios



def obtener_usuario_por_id(id_usuario):

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE id=?",
        (id_usuario,)
    )

    usuario = cursor.fetchone()

    conn.close()

    return usuario



def buscar_usuario_por_nombre(nombre):

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE LOWER(nombre) LIKE LOWER(?)",
        (f"%{nombre}%",)
    )

    resultados = cursor.fetchall()

    conn.close()

    return resultados



def editar_usuario(id_usuario, nombre, edad):

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE usuarios SET nombre=?, edad=? WHERE id=?",
        (nombre, edad, id_usuario)
    )

    conn.commit()

    actualizado = cursor.rowcount > 0

    conn.close()

    return actualizado



def eliminar_usuario(id_usuario):

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM usuarios WHERE id=?",
        (id_usuario,)
    )

    conn.commit()

    eliminado = cursor.rowcount > 0

    conn.close()

    return eliminado
