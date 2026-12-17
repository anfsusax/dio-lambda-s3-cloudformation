USE Filmes;
GO

-- 1. Nome e ano dos filmes
SELECT Nome, Ano
FROM dbo.Filmes;
GO

-- 2. Nome e ano dos filmes, ordenados pelo ano crescente
SELECT Nome, Ano
FROM dbo.Filmes
ORDER BY Ano ASC;
GO

-- 3. Nome, ano e duracao de De Volta para o Futuro
SELECT Nome, Ano, Duracao
FROM dbo.Filmes
WHERE Nome = N'De Volta para o Futuro';
GO

-- 4. Filmes lancados em 1997
SELECT Nome, Ano
FROM dbo.Filmes
WHERE Ano = 1997;
GO

-- 5. Filmes lancados apos 2000
SELECT Nome, Ano
FROM dbo.Filmes
WHERE Ano > 2000;
GO

-- 6. Filmes com duracao maior que 100 e menor que 150 minutos
SELECT Nome, Duracao
FROM dbo.Filmes
WHERE Duracao > 100
  AND Duracao < 150
ORDER BY Duracao ASC;
GO

-- 7. Quantidade de filmes por ano, ordenada pela quantidade decrescente
SELECT Ano, COUNT(Id) AS Quantidade
FROM dbo.Filmes
GROUP BY Ano
ORDER BY Quantidade DESC;
GO

-- 8. Atores do genero masculino
SELECT PrimeiroNome, UltimoNome
FROM dbo.Atores
WHERE Genero = 'M';
GO

-- 9. Atores do genero feminino, ordenados pelo primeiro nome
SELECT PrimeiroNome, UltimoNome
FROM dbo.Atores
WHERE Genero = 'F'
ORDER BY PrimeiroNome ASC;
GO

-- 10. Nome dos filmes e seus generos
SELECT f.Nome, g.Genero
FROM dbo.Filmes AS f
INNER JOIN dbo.FilmesGenero AS fg ON fg.IdFilme = f.Id
INNER JOIN dbo.Generos AS g ON g.Id = fg.IdGenero;
GO

-- 11. Nome dos filmes do genero Misterio
SELECT f.Nome, g.Genero
FROM dbo.Filmes AS f
INNER JOIN dbo.FilmesGenero AS fg ON fg.IdFilme = f.Id
INNER JOIN dbo.Generos AS g ON g.Id = fg.IdGenero
WHERE g.Genero = N'Mistério';
GO

-- 12. Nome dos filmes, atores e papeis
SELECT f.Nome, a.PrimeiroNome, a.UltimoNome, ef.Papel
FROM dbo.Filmes AS f
INNER JOIN dbo.ElencoFilme AS ef ON ef.IdFilme = f.Id
INNER JOIN dbo.Atores AS a ON a.Id = ef.IdAtor;
GO
