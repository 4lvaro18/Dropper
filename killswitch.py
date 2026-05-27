import urllib.request
import urllib.error

def is_killswitch_active(url):
    try:
        respuesta = urllib.request.urlopen(url, timeout=5)

        contenido = respuesta.read().decode('utf-8')

        if "QUIETO PARAO" in contenido:
            print("Killswitch detectado!")
            return True
        else:
            print("No se detectado killswitch")
            return False

    except Exception as e:
        print("Error al conectar. Killswitch activado")
        return True

if __name__ == "__main__":
    URL_prueba = "https://gist.githubusercontent.com/4lvaro18/6ea4c6addfba10a24de776134e35ef87/raw/43f29c3b43a16c2a6b8d89c5efbd6ad4f34b1531/estado1.txt"
    activo = is_killswitch_active(URL_prueba)
    print(f"Resultado -> {activo}")