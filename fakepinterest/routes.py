from fakepinterest import app, bcript
from flask import redirect, url_for, render_template
from flask_login import current_user, login_manager, login_required, login_user, logout_user
from fakepinterest.forms import FormLogin, FormCriar, SubirFoto
from fakepinterest.models import database, Usuario, Post
import os
from werkzeug.utils import secure_filename

@app.route('/')
def homepage():
    return render_template('homepage.html')


@app.route('/perfil/<int:id_usuario>', methods=['GET', 'POST'])
@login_required
def perfil(id_usuario):
    if id_usuario == int(current_user.id):
        form = SubirFoto()
        if form.validate_on_submit():
            arquivo = form.foto.data
            nome_seguro = secure_filename(arquivo.filename)
            #------------------------------------------------#
            caminho = os.path.join(os.path.abspath(os.path.dirname(__file__)),
                                   app.config['UPLOAD_FOLDER'],
                                   nome_seguro)
            arquivo.save(caminho)
            # ------------------------------------------------#
            foto = Post(imagem=nome_seguro, id_usuario=current_user.id)
            database.session.add(foto)
            database.session.commit()
        return render_template('perfil.html', usuario=current_user, form=form)
    else:
        usuario_visitado = Usuario.query.get(id_usuario)
        return render_template('perfil.html', usuario=usuario_visitado, form=None)


@app.route('/login_criar', methods=['GET', 'POST'])
def login_criar():
    form_criar = FormCriar()
    form_login = FormLogin()
    # ---------------------------------------------------------------#
    if form_login.validate_on_submit():
        usuario = Usuario.query.filter_by(email=form_login.email.data).first()
        if usuario and bcript.check_password_hash(usuario.senha, form_login.senha.data):
            login_user(usuario)
            # Padronizado para redirecionar usando o ID do usuário
            return redirect(url_for('perfil', id_usuario=usuario.id))
    #---------------------------------------------------------------#
    if form_criar.validate_on_submit():
        senha = bcript.generate_password_hash(form_criar.senha.data)
        usuario = Usuario(nome_usuario=form_criar.nome_usuario.data,
                          senha=senha,
                          email=form_criar.email.data)
        database.session.add(usuario)
        database.session.commit()
        login_user(usuario)
        return redirect(url_for('perfil', id_usuario=usuario.id))
    return render_template('login.html', form_criar=form_criar, form_login=form_login)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('homepage'))


@app.route('/feed')
@login_required
def feed():
    fotos = Post.query.order_by(Post.data_criacao.desc()).all()
    return render_template('feed.html', fotos=fotos)