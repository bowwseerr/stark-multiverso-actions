# STARK MULTIVERSO
# Sistema de gestión de héroes

universos = {
    "Tierra-616": ["Iron Man", "Thor", "Hulk"],
    "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
    "Tierra-199999": ["Spider-Man", "Ant-Man"]
}


def obtener_heroes(universo):
    """Devuelve los héroes de un universo."""
    return universos.get(universo, [])


def contar_heroes(universo):
    """Cuenta cuántos héroes tiene un universo."""
    return len(obtener_heroes(universo))


def agregar_heroe(universo, heroe):
    """Incorpora un héroe a un universo."""
    if universo not in universos:
        universos[universo] = []

    if heroe not in universos[universo]:
        universos[universo].append(heroe)

    return universos[universo]


def existe_heroe(universo, heroe):
    """Comprueba si un héroe existe en un universo."""
    return heroe in obtener_heroes(universo)


if __name__ == "__main__":
    print("=== SISTEMA STARK MULTIVERSO ===")

    for nombre in universos:
        print(f"{nombre}: {contar_heroes(nombre)} héroes")



def transferir_heroe(origen, destino, heroe):
    if origen not in universos or destino not in universos:
        return False
    if heroe not in universos[origen] or heroe in universos[destino]:
        return False
    universos[origen].remove(heroe)
    universos[destino].append(heroe)
    return True
