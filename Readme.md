#  Gerador de Senhas

Um aplicativo web simples e elegante para gerar senhas seguras, desenvolvido com **Python** e **Flask**.

##  Funcionalidades

- Geração de senhas aleatórias.
- Personalização do comprimento da senha (até 100 caracteres).
- Interface responsiva e moderna.
- Proteção básica contra reenvio de formulário (PRG Pattern).

##  Tecnologias Utilizadas

- **Backend:** [Python](https://www.python.org/) & [Flask](https://flask.palletsprojects.com/)
- **Frontend:** HTML5, CSS3 e JavaScript

## Como Instalar e Rodar

### Pré-requisitos
- Python 3.10 ou superior instalado.

### Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seu-usuario/gerador-de-senha.git
   cd gerador-de-senha
   ```

2. **Crie um ambiente virtual (recomendado):**
   ```bash
   python -m venv venv
   ```

3. **Ative o ambiente virtual:**
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Execute a aplicação:**
   ```bash
   python main.py
   ```

6. **Acesse no navegador:**
   Abra `http://127.0.0.1:5000`

## Estrutura do Projeto

```text
├── static/          # Arquivos CSS e JS
├── templates/       # Templates HTML (Jinja2)
├── main.py          # Arquivo principal da aplicação Flask
├── requirements.txt # Lista de dependências
├── .gitignore       # Arquivos ignorados pelo Git
└── README.md        # Documentação do projeto
```

## Contribuindo

Contribuições são sempre bem-vindas!
1. Faça um **Fork** do projeto.
2. Crie uma **Branch** para sua feature (`git checkout -b feature/MinhaNovaFeature`).
3. Faça o **Commit** das suas mudanças (`git commit -m 'Adiciona nova feature'`).
4. Faça o **Push** para a Branch (`git push origin feature/MinhaNovaFeature`).
5. Abra um **Pull Request**.

## Licença

Este projeto está sob a licença [MIT](LICENSE).

---
Criado por [Caio Souza](https://github.com/CaioSouza122)