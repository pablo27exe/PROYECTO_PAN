--======================================================
--Tablas adicionales 2 : I.A (red neuronal y heurística)  
--======================================================

-- Palabras clave aprendidas (red neuronal)
CREATE TABLE palabras_clave_aprendidas (
    id SERIAL PRIMARY KEY,
    caso_id INTEGER REFERENCES casos(id) ON DELETE CASCADE,
    subcaso_id INTEGER REFERENCES subcasos(id) ON DELETE CASCADE,
    punto_id INTEGER REFERENCES puntos(id) ON DELETE CASCADE,
    termino VARCHAR(100) NOT NULL,
    confianza DECIMAL(3,2) DEFAULT 0.50,
    fuente VARCHAR(50) DEFAULT 'neuronal',
    veces_confirmada INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    CHECK (
        (caso_id IS NOT NULL AND subcaso_id IS NULL AND punto_id IS NULL) OR
        (caso_id IS NULL AND subcaso_id IS NOT NULL AND punto_id IS NULL) OR
        (caso_id IS NULL AND subcaso_id IS NULL AND punto_id IS NOT NULL)
    )
);

-- Pesos de heurística
CREATE TABLE pesos_heuristica (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50) UNIQUE NOT NULL,
    peso_tema DECIMAL(3,2) DEFAULT 0.08,
    peso_subtema DECIMAL(3,2) DEFAULT 0.12,
    peso_caso DECIMAL(3,2) DEFAULT 0.15,
    peso_subcaso DECIMAL(3,2) DEFAULT 0.25,
    peso_punto DECIMAL(3,2) DEFAULT 0.40,
    umbral_minimo DECIMAL(3,2) DEFAULT 0.15,
    activo BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);

--Umbrales por nivel
CREATE TABLE umbrales_diagnostico (
    id SERIAL PRIMARY KEY,
    nivel VARCHAR(20) UNIQUE NOT NULL,
    umbral DECIMAL(3,2) NOT NULL,
    activo BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);

SELECT table_name, column_name, udt_name, character_maximum_length 
FROM information_schema.columns 
WHERE table_name = 'umbrales_diagnostico';   