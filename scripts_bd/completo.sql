SELECT 
    t.clave || ' - ' || t.titulo AS tema,
    s.clave || ' - ' || s.titulo AS subtema,
    c.clave || ' - ' || c.titulo AS caso,
    COALESCE(sc.clave || ' - ' || sc.titulo, '---') AS subcaso,
    COALESCE(p.clave || ' - ' || p.titulo, '---') AS punto
FROM temas t
JOIN subtemas s ON s.tema_id = t.id
JOIN casos c ON c.subtema_id = s.id
LEFT JOIN subcasos sc ON sc.caso_id = c.id
LEFT JOIN puntos p ON p.subcaso_id = sc.id
ORDER BY t.clave, s.clave, c.clave, sc.clave, p.clave;