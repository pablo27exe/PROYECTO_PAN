SELECT 
    t.clave AS tema_clave,
    t.titulo AS tema_titulo,
    s.clave AS subtema_clave,
    s.titulo AS subtema_titulo,
    s.palabras_clave
FROM subtemas s
JOIN temas t ON t.id = s.tema_id
ORDER BY t.clave, s.clave;