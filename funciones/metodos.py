from flask import Flask, jsonify, request
from modelos.productoModelo import Producto

#alumnos = [
#    {'id': 1, 'curso':'developer', 'accion':'certificado'},
#    {'id': 2, 'curso':'developer', 'accion':'cancelado'},
#    {'id': 3, 'curso':'developer', 'accion':'condicionado'}
#    ]
    
#GET.
def cargar():
    dato = {"mensaje: " : "Esta es una prueba..."}
    return jsonify(dato)

def mostrar ():
    producto = Producto.query.all()
    prod = jsonify([producto.to_dict() for producto in producto])
    return prod

def mostrarxId(id):
    producto = Producto.query.get(id)
    if producto: 
        return jsonify([producto.to_dict()])
    else:
        return jsonify({'ERROR': 'Producto no encontrado...'}), 404

#POST
def guardar(db):
    newProducto = request.get_json()
    if not newProducto or "nombre" not in newProducto:
        return jsonify( {'ERROR': 'Los campos no pueden estar vacios...'})
    producto = Producto(id_producto = newProducto['id_producto'],
                        nombre = newProducto['nombre'],
                        proveedor = newProducto['proveedor'])
    db.session.add(producto)
    db.session.commit()
    return jsonify({"Mensaje: " : "El producto ha sido creado..."}), 201

#PUT
def actProd(id, db):
    producto = Producto.query.get(id)
    newProducto = request.get_json()
    if producto:
        producto.nombre = newProducto['nombre']
        producto.proveedor = newProducto['proveedor']
        db.session.commit()
        return ({"Mensaje: " : "El producto con ID: {id}, ha sido actualizado..."}), 201
    else: 
        return ({"Mensaje: " : "El producto no ha sido actualizado..."}), 201

#DELETE
def borrarProd(id, db):
    producto = Producto.query.get(id)
    if producto:
        db.session.delete(producto)
        db.session.commit()
        return jsonify({"Mensaje: " : "El producto ha sido borrado..."}), 201
    else:
        return jsonidy({"Mensaje: " : "El producto NO EXISTE..."}), 404

