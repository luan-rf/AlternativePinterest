function mostrarCadastro() {
            document.getElementById('loginForm').style.display = 'none';
            document.getElementById('cadastroForm').style.display = 'block';

            document.querySelector('h3').innerText = 'Criar Conta';
            document.querySelector('.card-header p').innerText = 'Preencha os dados abaixo';        }

function mostrarLogin() {
            document.getElementById('cadastroForm').style.display = 'none';
            document.getElementById('loginForm').style.display = 'block';

            document.querySelector('h3').innerText = 'Bem-vindo';
            document.querySelector('.card-header p').innerText = 'Acesse sua conta';
}