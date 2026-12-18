-- Atividade 2 · Parte 2: escreva uma consulta (SELECT) embaixo de cada marcador.
-- Não apague nem renomeie as linhas "-- Q1", "-- Q2"... os testes usam elas para achar cada resposta.
-- Selecione exatamente as colunas pedidas, na ordem pedida.

-- Q1 · Título e data de todos os eventos, do mais cedo para o mais tarde.
SELECT title, date FROM events ORDER BY date ASC;

-- Q2 · Títulos dos eventos com capacidade de pelo menos 30 pessoas, em ordem alfabética.
SELECT title FROM events WHERE capacity >= 30 ORDER BY title ASC;

-- Q3 · Nomes de quem está inscrito na "Oficina de Python", em ordem alfabética.
SELECT users.name FROM users JOIN registrations ON users.id = registrations.user_id JOIN events ON events.id = registrations.event_id WHERE events.title = 'Oficina de Python' ORDER BY users.name ASC;

-- Q4 · Títulos dos eventos em que a Carla está inscrita, em ordem alfabética.
SELECT events.title FROM events JOIN registrations ON events.id = registrations.event_id JOIN users ON users.id = registrations.user_id WHERE users.name = 'Carla' ORDER BY events.title ASC; 


-- Q5 · Para cada evento com inscrições: o título e o número de inscritos,
--      do mais cheio para o mais vazio (empate: ordem alfabética do título).
SELECT events.title, COUNT(registrations.id) AS inscritos FROM events JOIN registrations ON events.id = registrations.event_id GROUP BY events.id, events.title ORDER BY inscritos DESC, events.title ASC;
