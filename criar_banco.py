from fakepinterest import app, database
from fakepinterest.models import Usuario, Post

with app.app_context():
    database.drop_all()
    print('banco apagado')
    database.create_all()
    print('banco criado')