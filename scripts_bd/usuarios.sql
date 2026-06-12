--======================================================
--Tablas adicionales 3: Usuarios y chats 
--======================================================

-- Nutriólogos
CREATE TABLE nutriologos (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    email VARCHAR(200) UNIQUE NOT NULL,
    nombre VARCHAR(100),
    apellidos VARCHAR(100),
    especialidad VARCHAR(100),
    anos_experiencia INTEGER,
    activo BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    last_login TIMESTAMP
);

-- Pacientes
CREATE TABLE pacientes (
    id SERIAL PRIMARY KEY,
    nutriologo_id INTEGER NOT NULL REFERENCES nutriologos(id) ON DELETE CASCADE,
    nombre VARCHAR(100) NOT NULL,
    identificador VARCHAR(100),
    edad INTEGER,
    sexo VARCHAR(10),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Conversaciones
CREATE TABLE conversaciones (
    id SERIAL PRIMARY KEY,
    paciente_id INTEGER NOT NULL REFERENCES pacientes(id) ON DELETE CASCADE,
    fecha_inicio TIMESTAMP DEFAULT NOW(),
    fecha_ultimo_mensaje TIMESTAMP,
    estado VARCHAR(50) DEFAULT 'activa',
    diagnostico_final_id INTEGER,
    diagnostico_nivel VARCHAR(20)
);

-- Mensajes
CREATE TABLE mensajes (
    id SERIAL PRIMARY KEY,
    conversacion_id INTEGER NOT NULL REFERENCES conversaciones(id) ON DELETE CASCADE,
    rol VARCHAR(20) NOT NULL,
    texto TEXT NOT NULL,
    palabras_extraidas TEXT[],
    timestamp TIMESTAMP DEFAULT NOW()
);

-- Consultas históricas
CREATE TABLE consultas_historicas (
    id SERIAL PRIMARY KEY,
    nutriologo_id INTEGER REFERENCES nutriologos(id),
    paciente_id INTEGER REFERENCES pacientes(id),
    fecha TIMESTAMP DEFAULT NOW(),
    etiologia_ingresada TEXT,
    palabras_extraidas TEXT[],
    resultados_sugeridos JSONB,
    caso_confirmado_id INTEGER REFERENCES casos(id),
    subcaso_confirmado_id INTEGER REFERENCES subcasos(id),
    punto_confirmado_id INTEGER REFERENCES puntos(id),
    feedback_util BOOLEAN,
    tiempo_procesamiento_ms INTEGER,
    created_at TIMESTAMP DEFAULT NOW()
);