from flask import Flask, jsonify, request

app = Flask(__name__)

#Repositorio temporal de datos 
#Esto no representa persistencia de datos 
libros = {
    101:{
        "Id": 101, "titulo": "Clean Code", "Autor": "Robert C. Martin", "Disponible":True},
    102:{
        "Id": 101, "titulo": "Python Crash C", "Autor": "Eric Matthes", "Disponible":True},
    103:{
        "Id": 101, "titulo": "Architecture Patterns", "Autor": "GoF", "Disponible":False},      
}

@app.get("/")
def inicio():
    return jsonify(
        {
            "mensaje":"API REST de Biblioteca Universitaria",
            "version": "1.0",
            "endpoints": [
                "GET/libros", #Muestra todos los libros
                "GET/libros/<id>",#Informacion de UN libro
                "POST/libros",#Crear un nuevo libro 
                "PUT/libros/<id>",#Modificar la disponibilidad 
                "DELETE/libros/<id>"#Bprrar un libro
            ]
        }
    )

if __name__ == "__main__":
    app.run(debug=True)


