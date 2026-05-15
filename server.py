from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from database import crear_tabla

from usuarios import (
    registrar_usuario,
    listar_usuarios,
    obtener_usuario_por_id,
    buscar_usuario_por_nombre,
    editar_usuario,
    eliminar_usuario
)


app = FastAPI(title="API Usuarios")

crear_tabla()


class Usuario(BaseModel):
    nombre: str
    edad: int


@app.get("/")
def inicio():
    return {"mensaje": "API funcionando correctamente"}


@app.post("/usuarios")
def crear_usuario(usuario: Usuario):

    registrar_usuario(usuario.nombre, usuario.edad)

    return {
        "mensaje": "Usuario creado correctamente"
    }


@app.get("/usuarios")
def get_usuarios():

    usuarios = listar_usuarios()

    resultado = []

    for u in usuarios:

        resultado.append({
            "id": u[0],
            "nombre": u[1],
            "edad": u[2]
        })

    return resultado


@app.get("/usuarios/{id_usuario}")
def get_usuario(id_usuario: int):

    usuario = obtener_usuario_por_id(id_usuario)

    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    return {
        "id": usuario[0],
        "nombre": usuario[1],
        "edad": usuario[2]
    }


@app.get("/buscar")
def buscar(nombre: str):

    resultados = buscar_usuario_por_nombre(nombre)

    usuarios = []

    for u in resultados:

        usuarios.append({
            "id": u[0],
            "nombre": u[1],
            "edad": u[2]
        })

    return usuarios


@app.put("/usuarios/{id_usuario}")
def actualizar(id_usuario: int, datos: Usuario):

    actualizado = editar_usuario(
        id_usuario,
        datos.nombre,
        datos.edad
    )

    if not actualizado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    return {
        "mensaje": "Usuario actualizado"
    }


@app.delete("/usuarios/{id_usuario}")
def eliminar(id_usuario: int):

    eliminado = eliminar_usuario(id_usuario)

    if not eliminado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    return {
        "mensaje": "Usuario eliminado"
    }
