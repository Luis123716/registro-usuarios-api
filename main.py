from usuarios import registrar_usuario, listar_usuarios, buscar_usuario_por_nombre, editar_usuario, eliminar_usuario, crear_usuario,obtener_usuario_por_id
from utils import pausar, cargar_usuarios, guardar_usuarios, configurar_logging, manejar_error
from logger import logger
from database import crear_tabla
import logging

configurar_logging()
crear_tabla()
logger = logging.getLogger(__name__)

def mostrar_menu():
    print("=" * 40)
    print("SISTEMA DE REGISTRO DE USUARIOS")
    print("=" * 40)
    print("1. Registrar usuario")
    print("2. Listar usuarios")
    print("3. Buscar usuario")
    print("4. Editar usuario")
    print("5. Eliminar usuario")
    print("6. Salir")
    print("=" * 40)

def main():
    logger.debug("Aplicacion iniciada en modo DEBUG")
    try:
        logger.info("Aplicacion iniciada")

        crear_usuario("")
        crear_usuario("Luis")

        logger.info("Aplicacion finalizada correctamente")

    except Exception as e:
          manejar_error("Error critico en main.")

    usuarios = cargar_usuarios() #Lista principal donde se almacenan los usuarios 

    while True:
        mostrar_menu()
        try:
            opcion = input("Seleccione una opcion: ").strip()
            if not opcion:
                raise ValueError("Entrada vacia")
        except Exception:
            print("Entrada invalida. Intente nuevamente.")
            pausar()
            continue

        if opcion == "1":
              print("\n========REGISTRAR USUARIO=========\n")
              nombre = input("Nombre: ")
              edad = input("Edad: ")

              if registrar_usuario(nombre, edad):
                    print("Usuario registrado exitosamente")
              else:
                    print("No se pudo registrar")

        elif opcion == "2":
              print("\n======LISTAR USUARIOS==========\n")
              usuarios = listar_usuarios()
              for u in usuarios:
                 print(f"ID: {u[0]} | Nombre: {u[1]} | Edad: {u[2]}")

        elif opcion == "3":
                print("\n======BUSCAR USUARIO==========\n")
                nombre = input("Ingrese nombre a buscar: ").strip()
                if nombre == "":
                    print("Debe ingresar un nombre")
                    continue
                resultados = buscar_usuario_por_nombre(nombre)
                
                if not resultados:
                      print("No se encontraron usuarios")
                      continue
                
                print("\nResulatdos encontrados: ")
                print("ID | NOMBRE | EDAD")
                print("------------------")

                for u in resultados:
                      print(f"{u[0]} | {u[1]} | {u[2]}")

        elif opcion == "4":
             
                print("\n====EDITAR USUARIO======\n")

                usuarios = listar_usuarios()

                if not usuarios:
                  print("No hay usuarios registrados")
                  continue
             
                print("N° | NOMBRE | EDAD")
                print("-------------------")

                for i, u in enumerate(usuarios, start=1):
                         print(f"{i} | {u[1]} | {u[2]}")
             
            # SELECCION SEGURA 
                try:
                        seleccion = int(input("Seleccione un usuario (numero): "))
                except ValueError:
                        print("Debe ingresar un numero valido")
                        continue
                if seleccion < 1 or seleccion > len(usuarios):
                      print("Seleccion fuera del rango")
                      continue
                
            # OBTENER EL USUARIO SELECCIONADO
                usuario = usuarios[seleccion - 1]
                id_usuario = usuario[0]

                print("\nDatos Actuales: ")
                print(f"Nombre: {usuario[1]}")
                print(f"Edad: {usuario[2]}")
            
                #VALIDAR NOMBRE
                nuevo_nombre = input("\nNuevo_nombre(Enter para mantener): ").strip()
                if nuevo_nombre == "":
                      nuevo_nombre = usuario[1]
                elif not nuevo_nombre.replace(" ", "").isalpha():
                      print("El nombre solo debe contener letras")
                      continue

                #VALIDAR EDAD
                nueva_edad = input("nueva_edad(Enter para mantener): ").strip()
                if nueva_edad == "":
                      nueva_edad = usuario[2]
                else:
                      if not nueva_edad.isdigit():
                            print("La edad debe ser un numero")
                            continue
                      nueva_edad = int(nueva_edad)
                
                #ACTUALIZAR
                if editar_usuario(id_usuario, nuevo_nombre, nueva_edad):
                                print("Usuario actualizado correctamente.")
                else:
                                print("Error al actualizar.")

        elif opcion == "5":
                 print("\n====ELIMAR USUARIO======\n")

                 usuarios = listar_usuarios()

                 if not usuarios:
                   print("No hay usuarios registrados")
                   continue
             
                 print("ID | NOMBRE | EDAD")
                 print("-------------------")

                 for u in usuarios:
                         print(f"{u[0]} | {u[1]} | {u[2]}")

                 id_usuario = input("Seleccione un usuario a eliminar(numero): ")
                 if eliminar_usuario(id_usuario):
                   print("Usuario eliminado.")
                 else:
                   print("Usuario no se pudo eliminar.")

        elif opcion == "6":
                logger.info("Aplicacion finalizada por el usuario.")
                print("\nGracias por usar el sistema. ¡Hasta luego!\n")
                break

        else:
                print("\nOpcion no valida. Intente nuevamente.")

        pausar()

if __name__ == "__main__":
    main()