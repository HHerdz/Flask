from flask import Flask, jsonify, request
from funciones.metodos import cargar, mostrar, mostrarxId, guardar, actProd, borrarProd
from modelos.productoModelo import Producto, db
from conexion.config import app

@app.route("/")
def index():
    dato = cargar()
    return dato

#GET
@app.route("/api/producto" , methods = ['GET'])
def get_productos():
    return mostrar()

@app.route("/api/producto/<int:id>", methods=['GET'])
def get_producto(id):
    return mostrarxId(id)

#POST
@app.route("/api/addProducto" , methods = ['POST'])
def post_producto():
    return guardar(db)

#PUT
@app.route("/api/updProducto/<int:id>" , methods = ['PUT'])
def put_producto(id):
    return actProd(id, db)

#DELETE
@app.route("/api/delete/<int:id>" , methods = ['DELETE'])
def delete_producto(id):
    return borrarProd(id, db)

if __name__ == '__main__':
    app.run( debug=True , port=5000)
