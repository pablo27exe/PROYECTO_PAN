SELECT 
    t.clave AS tema_clave,
    s.clave AS subtema_clave,
    c.clave AS caso_clave,
    sc.clave AS subcaso_clave,
    p.clave AS punto_clave,
    p.titulo AS punto_nombre
FROM puntos p
JOIN subcasos sc ON sc.id = p.subcaso_id
JOIN casos c ON c.id = sc.caso_id
JOIN subtemas s ON s.id = c.subtema_id
JOIN temas t ON t.id = s.tema_id
ORDER BY t.clave, s.clave, c.clave, sc.clave, p.clave;