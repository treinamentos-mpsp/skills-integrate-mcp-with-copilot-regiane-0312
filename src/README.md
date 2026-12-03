# API de Atividades da Mergington High School

Uma aplicação FastAPI super simples que permite aos estudantes visualizar e se inscrever em atividades extracurriculares.

## Funcionalidades

- Visualizar todas as atividades extracurriculares disponíveis
- Inscrever-se em atividades

## Primeiros Passos

1. Instale as dependências:

   ```
   pip install fastapi uvicorn
   ```

2. Execute a aplicação:

   ```
   python app.py
   ```

3. Abra seu navegador e vá para:
   - Documentação da API: http://localhost:8000/docs
   - Documentação alternativa: http://localhost:8000/redoc

## Endpoints da API

| Método | Endpoint                                                          | Descrição                                                           |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Obter todas as atividades com seus detalhes e contagem atual de participantes |
| POST   | `/auth/login`                                                     | Login de professor (corpo JSON com `username` e `password`); retorna um token |
| POST   | `/auth/logout`                                                    | Encerrar a sessão do professor (cabeçalho `Authorization: Bearer <token>`) |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Inscrever um estudante em uma atividade (somente professor logado)  |
| DELETE | `/activities/{activity_name}/unregister?email=student@mergington.edu` | Desinscrever um estudante de uma atividade (somente professor logado) |

## Professores

Somente professores logados podem inscrever e desinscrever estudantes. Estudantes podem ver as atividades sem login.

As contas ficam em `src/teachers.json`, com a senha guardada apenas como hash PBKDF2. Para cadastrar ou trocar a senha de um professor, execute a partir da pasta `src`:

```
python manage_teachers.py <usuario>
```

## Modelo de Dados

A aplicação usa um modelo de dados simples com identificadores significativos:

1. **Atividades** - Usa o nome da atividade como identificador:

   - Descrição
   - Cronograma
   - Número máximo de participantes permitidos
   - Lista de emails de estudantes que estão inscritos

2. **Estudantes** - Usa email como identificador:
   - Nome
   - Nível da série

Todos os dados são armazenados na memória, o que significa que os dados serão resetados quando o servidor reiniciar.
