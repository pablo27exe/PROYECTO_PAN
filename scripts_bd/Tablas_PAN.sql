--=========================================
--CREAR TABLAS
--=========================================

--Nivel 1: Temas
CREATE TABLE temas(
	id SERIAL PRIMARY KEY,
	clave VARCHAR(10) UNIQUE NOT NULL,
	titulo VARCHAR(100) NOT NULL,
	descripcion TEXT,
	palabras_clave JSONB DEFAULT '[]':: jsonb,
	orden INTEGER DEFAULT 0,
	activo BOOLEAN DEFAULT TRUE,
	created_at TIMESTAMP DEFAULT NOW(),
	updated_at TIMESTAMP DEFAULT NOW()
);

--Nivel 2: Subtemas
CREATE TABLE subtemas(
	id SERIAL PRIMARY KEY,
	tema_id INTEGER NOT NULL REFERENCES temas(id) ON DELETE CASCADE,
	clave VARCHAR(20) NOT NULL,
	titulo VARCHAR(200) NOT NULL,
	descripcion TEXT,
	palabras_clave JSONB DEFAULT '[]':: jsonb,
	orden INTEGER DEFAULT 0,
	activo BOOLEAN DEFAULT TRUE,
	created_at TIMESTAMP DEFAULT NOW(),
	updated_at TIMESTAMP DEFAULT NOW(),
	UNIQUE(tema_id, clave)
 );

--Nivel 3: Casos
CREATE TABLE casos(
	id SERIAL PRIMARY KEY,
	subtema_id INTEGER NOT NULL REFERENCES subtemas(id) ON DELETE CASCADE,
	clave VARCHAR(20) NOT NULL,
	titulo VARCHAR(200) NOT NULL,
	descripcion TEXT,
	palabras_clave JSONB DEFAULT '[]':: jsonb,
	tiene_subcasos BOOLEAN DEFAULT FALSE,
	orden INTEGER DEFAULT 0,
	activo BOOLEAN DEFAULT TRUE,
	created_at TIMESTAMP DEFAULT NOW(),
	updated_at TIMESTAMP DEFAULT NOW(),
	UNIQUE(subtema_id, clave)
 );

--Nivel 4: Subcasos
CREATE TABLE subcasos(
	id SERIAL PRIMARY KEY,
	caso_id INTEGER NOT NULL REFERENCES casos(id) ON DELETE CASCADE,
	clave VARCHAR(20) NOT NULL,
	titulo VARCHAR(200) NOT NULL,
	descripcion TEXT,
	palabras_clave JSONB DEFAULT '[]':: jsonb,
	tiene_puntos BOOLEAN DEFAULT FALSE,
	orden INTEGER DEFAULT 0,
	activo BOOLEAN DEFAULT TRUE,
	created_at TIMESTAMP DEFAULT NOW(),
	updated_at TIMESTAMP DEFAULT NOW(),
	UNIQUE(caso_id, clave)
 );

--Nivel 5: Puntos
CREATE TABLE puntos(
	id SERIAL PRIMARY KEY,
	subcaso_id INTEGER NOT NULL REFERENCES subcasos(id) ON DELETE CASCADE,
	clave VARCHAR(20) NOT NULL,
	titulo VARCHAR(200) NOT NULL,
	descripcion TEXT,
	orden INTEGER DEFAULT 0,
	activo BOOLEAN DEFAULT TRUE,
	created_at TIMESTAMP DEFAULT NOW(),
	updated_at TIMESTAMP DEFAULT NOW(),
	UNIQUE(subcaso_id, clave)
 );

 
SELECT table_name, column_name, udt_name, character_maximum_length 
FROM information_schema.columns 
WHERE table_name = 'puntos';   