#uso de los tipos de datos en python
# 1. Datos basicos (str, int, bool, float)

nombre = "Margedys Aguirre Henao"
edad = 16
estatura = 1.55
es_estudiante = True

# 2. Redes_Sociales = (tuple)

Redes_sociales = ("cuenta de Github:" "Margedisaguirrehenao", " cuenta de instagram:" "Margedysaguirre12345")

# 3. Playlist de cantantes favoritos = (list en un dict)

Playlist = [{"titulo": "Siete palabras", "artista": "Kaleth Morales", "duracion": "4:26"},
{"titulo": "Cuatro Babys", "artista": "Maluma", "duracion": "4:38"},
{"titulo": "propuesta indecente", "artista": "Romeo Santos", "duracion": "3:55"}]

print("presentacion personal")
print("Mi nombre es:", nombre)
print("Mi edad es:", edad)
print("Mi estatura es:", estatura)
print("¿estoy activo en el colegio?", es_estudiante)
print("Mis redes sociales son:", Redes_sociales)
print("Mi playlist favorita:") 
print(f"{cancion["titulo"]} - {cancion["artista"]})({cancion["duracion"]})min")
print ("----------------------------------")
