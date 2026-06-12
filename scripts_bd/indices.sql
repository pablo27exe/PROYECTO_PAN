-- =====================================================
-- CREAR ÍNDICES
-- =====================================================

CREATE INDEX idx_temas_clave ON temas(clave);
CREATE INDEX idx_subtemas_clave ON subtemas(clave);
CREATE INDEX idx_casos_clave ON casos(clave);
CREATE INDEX idx_subcasos_clave ON subcasos(clave);
CREATE INDEX idx_puntos_clave ON puntos(clave);

CREATE INDEX idx_temas_palabras_clave ON temas USING GIN(palabras_clave);
CREATE INDEX idx_subtemas_palabras_clave ON subtemas USING GIN(palabras_clave);
CREATE INDEX idx_casos_palabras_clave ON casos USING GIN(palabras_clave);
CREATE INDEX idx_subcasos_palabras_clave ON subcasos USING GIN(palabras_clave);

CREATE INDEX idx_terminos_descarte_termino ON terminos_descarte(termino);
CREATE INDEX idx_palabras_aprendidas_termino ON palabras_clave_aprendidas(termino);
CREATE INDEX idx_conversaciones_paciente ON conversaciones(paciente_id);
CREATE INDEX idx_mensajes_conversacion ON mensajes(conversacion_id);
CREATE INDEX idx_consultas_nutriologo ON consultas_historicas(nutriologo_id);
CREATE INDEX idx_consultas_fecha ON consultas_historicas(fecha);

-- =====================================================
-- FUNCIÓN PARA ACTUALIZAR TIMESTAMP
-- =====================================================

CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Triggers
CREATE TRIGGER update_temas_updated_at BEFORE UPDATE ON temas FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_subtemas_updated_at BEFORE UPDATE ON subtemas FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_casos_updated_at BEFORE UPDATE ON casos FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_subcasos_updated_at BEFORE UPDATE ON subcasos FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_puntos_updated_at BEFORE UPDATE ON puntos FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
