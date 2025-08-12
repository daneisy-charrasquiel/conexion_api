import requests

# Obtener todas las razas
url = "https://api.thecatapi.com/v1/breeds"
resp = requests.get(url)

if resp.status_code == 200:
    razas = resp.json()

    # Elegir una raza aleatoria
    import random
    raza = random.choice(razas)

    print(f"🐱 Raza: {raza['name']}")
    print(f"📜 Descripción: {raza['description']}")
    print(f"🖼 Imagen: {raza['image']['url'] if 'image' in raza else 'Sin imagen disponible'}")
else:
    print("Error al obtener datos.")
