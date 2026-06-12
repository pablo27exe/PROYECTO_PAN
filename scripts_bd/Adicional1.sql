--==================================================
--Tablas adicionales 1 : Palabras clave y descartes 
--==================================================

--Palabras clave para puntos
CREATE TABLE puntos_palabras_clave(
	id SERIAL PRIMARY KEY,
	punto_id INTEGER NOT NULL REFERENCES puntos(id) ON DELETE CASCADE,
	termino VARCHAR(100) NOT NULL,
	created_at TIMESTAMP DEFAULT NOW(),
	UNIQUE(punto_id, termino)
);


--Factores de descarte
CREATE TABLE factores_descarte (
    id SERIAL PRIMARY KEY,
    categoria VARCHAR(50) UNIQUE NOT NULL,
    justificacion TEXT NOT NULL,
    activo BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Términos de descarte
CREATE TABLE terminos_descarte (
    id SERIAL PRIMARY KEY,
    factor_id INTEGER NOT NULL REFERENCES factores_descarte(id) ON DELETE CASCADE,
    termino VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    UNIQUE(factor_id, termino)
);