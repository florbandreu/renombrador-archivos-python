import os

carpeta = input("Ingrese la ruta de la carpeta a utilizar: ")

if os.path.exists(carpeta):
    print("Carpeta localizada con exito.")

    nombre_base = input("Ingrese el nuevo nombre para renombrar los archivos: ")

    contador = 1

    print(os.listdir(carpeta))

    for archivo in os.listdir(carpeta):
        
        if archivo.endswith((".jpg", ".jpeg", ".png")):
            
            nombre_original, extension = os.path.splitext(archivo)

            nuevo_nombre = f"{nombre_base}_{contador}{extension}"

            ruta_vieja = os.path.join(carpeta, archivo)

            ruta_nueva = os.path.join(carpeta, nuevo_nombre)

            os.rename(ruta_vieja, ruta_nueva)

            contador += 1
    
    print("Se ha renombrado los archivos de la carpeta exitosamente.")

