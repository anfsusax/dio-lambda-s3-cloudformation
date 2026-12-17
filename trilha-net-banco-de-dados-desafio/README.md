# Desafio DIO: consultas em banco de dados

Solução do desafio de banco de dados da trilha .NET da DIO. O exercício usa
SQL Server e um banco de filmes com as tabelas `Filmes`, `Atores`, `Generos`,
`ElencoFilme` e `FilmesGenero`.

## Preparar o banco

1. Abra o SQL Server Management Studio e conecte-se à sua instância do SQL
   Server.
2. Baixe e execute o script de preparação disponibilizado no
   [repositório oficial do desafio](https://github.com/digitalinnovationone/trilha-net-banco-de-dados-desafio/blob/main/Script%20Filmes.sql).
   Ele cria o banco `Filmes`, as tabelas e os dados de exemplo.
3. Abra [`consultas.sql`](consultas.sql) e execute as consultas no banco
   `Filmes`. O arquivo contém uma consulta por exercício, numerada de 1 a 12.

## Consultas incluídas

1. Nome e ano dos filmes.
2. Nome e ano dos filmes, ordenados pelo ano.
3. Dados de *De Volta para o Futuro*.
4. Filmes lançados em 1997.
5. Filmes lançados após 2000.
6. Filmes com duração entre 100 e 150 minutos (limites exclusivos).
7. Quantidade de filmes por ano.
8. Atores do gênero masculino.
9. Atores do gênero feminino, ordenados pelo primeiro nome.
10. Filmes e seus gêneros.
11. Filmes do gênero Mistério.
12. Filmes, atores e papéis.

Na consulta 7, a descrição original menciona ordenação pela duração, mas a
consulta agrupa os filmes por ano e retorna a quantidade; duração não faz
parte do resultado agrupado. Por isso, a solução ordena pela quantidade de
filmes em ordem decrescente.
