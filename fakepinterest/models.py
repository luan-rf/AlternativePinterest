from fakepinterest import database, login_manager
from flask_login import UserMixin

class Usuario(database.Model, UserMixin):
    id = database.Column(database.Integer, primary_key= True)
    nome_usuario = database.Column(database.String, nullable=False, unique=True)
    email = database.Column(database.String, nullable=False, unique=True)
    senha = database.Column(database.String, nullable=False)
    posts = database.relationship("Post", backref="usuario", lazy=True)


class Post(database.Model):
    id = database.Column(database.Integer, primary_key= True)
    imagem = database.Column(database.String, default='default.jpg')
    data_criacao = database.Column(database.DateTime(timezone=True), nullable=False, default=database.func.now())
    id_usuario = database.Column(database.Integer, database.ForeignKey('usuario.id'), nullable=False)

# Movido para o final do arquivo para que "Usuario" já exista quando a função for chamada
@login_manager.user_loader
def load_usuario(id_usuario):
    return Usuario.query.get(int(id_usuario))