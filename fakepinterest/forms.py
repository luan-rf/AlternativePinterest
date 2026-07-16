from fakepinterest import app, routes, database
from fakepinterest.models import Usuario, Post
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, FileField
from wtforms.validators import EqualTo, DataRequired, Length, Email, ValidationError


class FormLogin(FlaskForm):
    email = StringField('Digite seu e-mail', validators=[DataRequired(), Email()])
    senha = PasswordField('Digite sua senha', validators=[DataRequired(), Length(8,20)])
    botao_login = SubmitField('Fazer login')

    def validate_email(self, email):
        usuario = Usuario.query.filter_by(email=email.data).first()
        if not usuario:
            raise ValidationError('Usuário não encontrado.')

class FormCriar(FlaskForm):
    nome_usuario = StringField('Escolha seu nome de usuário', validators=[DataRequired()])
    email = StringField('Escolha seu e-mail', validators=[DataRequired(), Email()])
    senha = PasswordField("Escolha sua senha", validators=[DataRequired(), Length(8,20)])
    confirmacao_senha = PasswordField('Confirme a senha', validators=[DataRequired(), EqualTo("senha")])
    botao_criar = SubmitField('Criar conta')

    def validate_email(self, email):
        usuario_email = Usuario.query.filter_by(email=email.data).first()
        if usuario_email:
            raise ValidationError('Email já cadastrado. Utilize outro para cadastrar sua conta') # Adicionado raise

    def validate_nome_usuario(self, nome_usuario):
        usuario = Usuario.query.filter_by(nome_usuario=nome_usuario.data).first()
        if usuario:
            raise ValidationError('Nome de usuário escolhido já está em uso.') # Adicionado raise


class SubirFoto(FlaskForm):
    foto = FileField('Carregar imagem', validators=[DataRequired()])
    botao_confirmacao = SubmitField("Enviar")