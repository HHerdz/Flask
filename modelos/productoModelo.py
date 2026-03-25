from flask_sqlalchemy import SQLAlchemy
from conexion.config import app

db = SQLAlchemy(app)

class Producto(db.Model):
    id_producto = db.Column(db.Integer, primary_key = True)
    nombre = db.Column(db.String(100), unique = True, nullable = False)
    proveedor = db.Column(db.String(100), unique = True, nullable = False)

    def to_dict(self):
        return {'id_producto': self.id_producto, 
                'nombre': self.nombre,
                'proveedor': self.proveedor
                }