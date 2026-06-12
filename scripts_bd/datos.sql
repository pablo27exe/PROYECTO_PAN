-- =====================================================
-- DATOS INICIALES
-- =====================================================

INSERT INTO pesos_heuristica (nombre, peso_tema, peso_subtema, peso_caso, peso_subcaso, peso_punto, umbral_minimo) VALUES 
('default', 0.08, 0.12, 0.15, 0.25, 0.40, 0.15);

INSERT INTO umbrales_diagnostico (nivel, umbral) VALUES 
('tema', 0.10),
('subtema', 0.12),
('caso', 0.15),
('subcaso', 0.20),
('punto', 0.25);

INSERT INTO factores_descarte (categoria, justificacion) VALUES 
('economicas', 'No se consideran factores economicos'),
('psicologicas', 'No se consideran factores psicologicos');

INSERT INTO terminos_descarte (factor_id, termino) VALUES 
(1, 'costo'), (1, 'recurso'), (1, 'accesible'), (1, 'gasto'), (1, 'limitacion'),
(1, 'alcance'), (1, 'precio'), (1, 'presupuesto'), (1, 'barato'), (1, 'asequible'),
(1, 'economico'), (1, 'inversion'),
(2, 'psicologico'), (2, 'miedo'), (2, 'culpa'), (2, 'emocion'), (2, 'sentimiento'),
(2, 'conducta'), (2, 'transtorno'), (2, 'ansiedad'), (2, 'estres'), (2, 'felicidad'),
(2, 'tristeza'), (2, 'motivacion'), (2, 'confianza'), (2, 'preocupacion'), (2, 'satisfaccion'),
(2, 'frustacion'), (2, 'mental'), (2, 'cognitivo'), (2, 'percepcion'), (2, 'personalidad'),
(2, 'comportamiento'), (2, 'gusto'), (2, 'depresion');

SELECT 
    fd.categoria,
    fd.justificacion,
    COUNT(td.termino) as cantidad_terminos,
    STRING_AGG(td.termino, ', ' ORDER BY td.termino) as lista_terminos
FROM 
    factores_descarte fd
INNER JOIN 
    terminos_descarte td ON fd.id = td.factor_id
GROUP BY 
    fd.categoria, fd.justificacion;