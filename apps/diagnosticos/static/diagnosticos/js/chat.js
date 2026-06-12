// apps/diagnosticos/static/diagnosticos/js/chat.js

// VARIABLES GLOBALES

let currentPatient             = null;
let currentConversacionId      = null;
let currentPacienteId          = null;
let isWaitingResponse          = false;
let lastDiagnosticos           = [];
let lastMensajePendiente        = null;
let lastMensajeUsuario         = '';
let cardPrincipalElement        = null;
let mensajeAlternativasElement  = null;
let tarjetasAlternativas        = [];
let cancelAlternativesContainer = null;
let lastDiagnosticosTentativos  = [];
let activeDiagnosisId           = null;

// ELEMENTOS DOM

const menuBtn           = document.getElementById('menuBtn');
const sidebar           = document.getElementById('sidebar');
const closeSidebarBtn   = document.getElementById('closeSidebarBtn');
const sidebarOverlay    = document.getElementById('sidebarOverlay');
const welcomeScreen     = document.getElementById('welcomeScreen');
const messagesContainer = document.getElementById('messagesContainer');
const chatInputArea     = document.getElementById('chatInputArea');
const headerPatientName = document.getElementById('headerPatientName');
const patientNameInput  = document.getElementById('patientName');
const startChatBtn      = document.getElementById('startChatBtn');
const newChatBtn        = document.getElementById('newChatBtn');
const messageInput      = document.getElementById('messageInput');
const sendBtn           = document.getElementById('sendBtn');
const searchPatient     = document.getElementById('searchPatient');
const patientList       = document.getElementById('patientList');

// FUNCIÓN DE SCROLL UNIFICADA Y GARANTIZADA

function scrollToBottom() {
    console.log("scrollToBottom llamado - scrollHeight:", messagesContainer.scrollHeight, "clientHeight:", messagesContainer.clientHeight);
    
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
    console.log("scrollTop después de intento 1:", messagesContainer.scrollTop);
    
    setTimeout(() => {
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
        console.log("scrollTop después de setTimeout 50ms:", messagesContainer.scrollTop);
    }, 50);
    
    setTimeout(() => {
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
        console.log("scrollTop después de setTimeout 150ms:", messagesContainer.scrollTop);
    }, 150);
}

// FUNCIÓN PARA GENERAR ID ÚNICO

function generateUniqueId(prefix) {
    return `${prefix}-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`;
}

// GESTIÓN DE SESIÓN Y RECARGA

function esRecargaDePagina() {
    if (sessionStorage.getItem('recarga') === null) {
        sessionStorage.setItem('recarga', 'true');
        return false;
    }
    return true;
}

function limpiarEstadoSesion() {
    sessionStorage.removeItem('recarga');
    limpiarConversacionActiva();
}

// PERSISTENCIA DE CONVERSACIONES

function guardarConversacionActiva(conversacionId, pacienteId, pacienteNombre) {
    localStorage.setItem('pan_conversacion_id',  String(conversacionId));
    localStorage.setItem('pan_paciente_id',      String(pacienteId));
    localStorage.setItem('pan_paciente_nombre',  pacienteNombre);
}

function limpiarConversacionActiva() {
    localStorage.removeItem('pan_conversacion_id');
    localStorage.removeItem('pan_paciente_id');
    localStorage.removeItem('pan_paciente_nombre');
}

function obtenerConversacionGuardada() {
    const id     = localStorage.getItem('pan_conversacion_id');
    const pid    = localStorage.getItem('pan_paciente_id');
    const nombre = localStorage.getItem('pan_paciente_nombre');
    if (id && pid && nombre) {
        return { conversacionId: parseInt(id), pacienteId: parseInt(pid), nombre };
    }
    return null;
}

// CARGAR CONVERSACIONES DESDE EL SERVIDOR

async function cargarMisConversaciones() {
    try {
        const response = await fetch('/api/mis-conversaciones/', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            }
        });

        const data = await response.json();

        if (data.exito && data.conversaciones.length > 0) {
            actualizarListaPacientes(data.conversaciones);
        }

        return data.conversaciones || [];

    } catch (error) {
        console.error('Error cargando conversaciones:', error);
        return [];
    }
}

function actualizarListaPacientes(conversaciones) {
    if (!patientList) return;

    patientList.querySelectorAll('.patient-item').forEach(item => item.remove());

    conversaciones.forEach(conv => {
        const patientItem = document.createElement('div');
        patientItem.className = 'patient-item';
        patientItem.setAttribute('data-patient',      conv.paciente_nombre);
        patientItem.setAttribute('data-conversacion', conv.conversacion_id);

        const fechaFormateada = formatFecha(new Date(conv.fecha_ultimo_mensaje));

        patientItem.innerHTML = `
            <span class="status online"></span>
            <div class="patient-details">
                <span class="name">${escapeHtml(conv.paciente_nombre)}</span>
                <span class="date">${fechaFormateada}</span>
            </div>
            <button class="delete-chat-btn"
                onclick="eliminarConversacion(${conv.conversacion_id}, '${escapeHtml(conv.paciente_nombre)}', event)">
                <i class="fas fa-trash-alt"></i>
            </button>
        `;

        patientItem.addEventListener('click', (e) => {
            if (e.target.closest('.delete-chat-btn')) return;
            restaurarConversacion(conv.paciente_nombre, conv.conversacion_id);
            closeSidebar();
        });

        patientList.appendChild(patientItem);
    });
}

function formatFecha(fecha) {
    const ahora   = new Date();
    const diffMs  = ahora - fecha;
    const diffMin = Math.floor(diffMs / 60000);
    const diffH   = Math.floor(diffMs / 3600000);
    const diffD   = Math.floor(diffMs / 86400000);

    if (diffMin < 1)  return 'Ahora';
    if (diffMin < 60) return `Hace ${diffMin} min`;
    if (diffH < 24)   return `Hace ${diffH} h`;
    if (diffD === 1)  return 'Ayer';
    if (diffD < 7)    return `Hace ${diffD} días`;
    return fecha.toLocaleDateString();
}

function escapeHtml(texto) {
    const div = document.createElement('div');
    div.textContent = texto;
    return div.innerHTML;
}

function agregarPacienteAlSidebar(nombre, conversacionId, fecha = null) {
    const existe = patientList.querySelector(`[data-conversacion="${conversacionId}"]`);
    if (existe) return;

    const item = document.createElement('div');
    item.className = 'patient-item';
    item.setAttribute('data-patient',      nombre);
    item.setAttribute('data-conversacion', conversacionId);

    const fechaFormateada = formatFecha(fecha ? new Date(fecha) : new Date());

    item.innerHTML = `
        <span class="status online"></span>
        <div class="patient-details">
            <span class="name">${escapeHtml(nombre)}</span>
            <span class="date">${fechaFormateada}</span>
        </div>
        <button class="delete-chat-btn"
            onclick="eliminarConversacion(${conversacionId}, '${escapeHtml(nombre)}', event)">
            <i class="fas fa-trash-alt"></i>
        </button>
    `;

    item.addEventListener('click', () => {
        restaurarConversacion(nombre, conversacionId);
        closeSidebar();
    });

    patientList.insertBefore(item, patientList.firstChild);
}

// RESTAURAR CONVERSACIÓN

async function restaurarConversacion(nombre, conversacionId) {
    try {
        const response = await fetch(`/api/conversacion/${conversacionId}/`, {
            headers: { 'X-CSRFToken': getCookie('csrftoken') }
        });
        const data = await response.json();
        if (!data.exito) throw new Error(data.error);

        currentPatient        = nombre;
        currentConversacionId = data.conversacion_id;
        currentPacienteId     = data.paciente_id;
        headerPatientName.textContent = nombre;

        messagesContainer.innerHTML = '';
        showChatActive();

        cardPrincipalElement        = null;
        activeDiagnosisId           = null;
        lastDiagnosticos            = [];
        tarjetasAlternativas        = [];
        cancelAlternativesContainer = null;

        if (data.historial && data.historial.length > 0) {
            for (const msg of data.historial) {
                const rol = msg.rol === 'nutriologo' ? 'user' : 'assistant';

                // Verificar si es un diagnóstico válido
                const esDiagnosticoValido = rol === 'assistant' &&
                    Array.isArray(msg.palabras_extraidas) &&
                    msg.palabras_extraidas.length > 0 &&
                    typeof msg.palabras_extraidas[0] === 'object' &&
                    msg.palabras_extraidas[0] !== null &&
                    'clave' in msg.palabras_extraidas[0];

                if (esDiagnosticoValido) {
                    const diagnosticosPrevios = msg.palabras_extraidas;
                    lastDiagnosticos = diagnosticosPrevios;

                    diagnosticosPrevios.forEach((diag, i) => {
                        const esPrincipal = (i === 0);
                        addDiagnosisCard(diag, i, diag.fuente || 'motor', esPrincipal);
                    });

                    if (cardPrincipalElement) {
                        cardPrincipalElement.style.opacity = '0.6';
                        cardPrincipalElement.querySelectorAll('.diagnosis-actions button')
                            .forEach(btn => btn.disabled = true);
                    }
                    cardPrincipalElement = null;
                    activeDiagnosisId = null;
                } else {
                    // Mensaje normal (sin diagnóstico válido)
                    addMessage(rol, msg.texto, true);
                }
            }
        }

        guardarConversacionActiva(conversacionId, data.paciente_id, nombre);
        scrollToBottom();

    } catch (error) {
        addMessage('assistant', 'Error al cargar la conversación.');
        console.error(error);
    }
}

// FUNCIONES DE UI

function getGreeting() {
    const hour     = new Date().getHours();
    const username = document.body.getAttribute('data-username') || 'Nutriólogo';
    const greeting = hour >= 5  && hour < 12 ? 'Buenos días'
                   : hour >= 12 && hour < 19 ? 'Buenas tardes'
                   : 'Buenas noches';
    return `${greeting}, ${username}`;
}

function openSidebar() {
    sidebar.classList.add('open');
    if (sidebarOverlay) sidebarOverlay.classList.add('active');
}

function closeSidebar() {
    sidebar.classList.remove('open');
    if (sidebarOverlay) sidebarOverlay.classList.remove('active');
}

function showChatActive() {
    welcomeScreen.style.display     = 'none';
    messagesContainer.style.display = 'flex';
    chatInputArea.style.display     = 'block';
    headerPatientName.style.display = 'inline';
}

function showWelcomeScreen() {
    welcomeScreen.style.display     = 'flex';
    messagesContainer.style.display = 'none';
    chatInputArea.style.display     = 'none';
    headerPatientName.style.display = 'none';
    currentPatient              = null;
    currentConversacionId       = null;
    currentPacienteId           = null;
    lastDiagnosticos            = [];
    lastMensajePendiente        = null;
    lastMensajeUsuario          = '';
    lastDiagnosticosTentativos  = [];
    cardPrincipalElement        = null;
    mensajeAlternativasElement  = null;
    tarjetasAlternativas        = [];
    cancelAlternativesContainer = null;
    activeDiagnosisId           = null;
}

function addMessage(role, content, isHtml = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message-${role}`;

    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';
    bubble.innerHTML = isHtml ? content : content.replace(/\n/g, '<br>');

    messageDiv.appendChild(bubble);
    messagesContainer.appendChild(messageDiv);
    scrollToBottom();
}

function buildDiagnosisDescription(diagnostico) {
    const nivel   = diagnostico.nivel   || 'caso';
    const detalle = diagnostico.detalle || {};

    if (nivel === 'subtema') {
        const coinc = detalle.coincidencias_subtema ?? '—';
        const total = detalle.total_subtema          ?? '—';
        const bonus = detalle.bonus_titulo !== undefined
            ? ` | Coincidencia con título: ${Math.round(detalle.bonus_titulo * 100)}%`
            : '';
        return `Nivel: subtema | Coincidencias: ${coinc}/${total} palabras clave${bonus}`;
    }
    if (nivel === 'tema') {
        const coinc = detalle.coincidencias_tema ?? '—';
        const total = detalle.total_tema          ?? '—';
        return `Nivel: tema | Coincidencias: ${coinc}/${total} palabras clave`;
    }
    const coinc = detalle.coincidencias_caso ?? '—';
    const total = detalle.total_caso         ?? '—';
    return `Nivel: caso | Coincidencias: ${coinc}/${total} palabras clave`;
}

// TARJETA DE DIAGNÓSTICO (SIN VERIFICACIÓN DE DUPLICADOS)

function addDiagnosisCard(diagnostico, index, fuente = 'motor', esPrincipal = false) {
    // Generar ID único garantizado
    const diagnosisId = diagnostico.id || `diag-${Date.now()}-${Math.random().toString(36).substr(2, 9)}-${index}`;
    const clave = diagnostico.clave || '';
    const titulo = diagnostico.titulo || 'Sin título';
    const tituloCompleto = clave ? `${clave} — ${titulo}` : titulo;
    
    // Deshabilitar tarjeta principal anterior si existe
    if (esPrincipal && cardPrincipalElement) {
        cardPrincipalElement.style.opacity = '0.5';
        cardPrincipalElement.querySelectorAll('.diagnosis-actions button')
            .forEach(btn => btn.disabled = true);
    }

    const messageDiv = document.createElement('div');
    messageDiv.className = 'message-assistant';
    messageDiv.id = `diagnosis-${diagnosisId}`;

    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';

    const confidencePercent = diagnostico.puntuacion_ui
        ?? diagnostico.confianza_ui
        ?? Math.round((diagnostico.puntuacion || diagnostico.confianza || 0) * 100);

    const descripcion = buildDiagnosisDescription(diagnostico);
    const nivel = diagnostico.nivel || 'caso';
    const nivelLabel = nivel === 'subtema' ? '📂 Subtema'
                     : nivel === 'tema'    ? '📁 Tema'
                     :                       '📋 Caso';

    let fuenteBadge;
    if (fuente === 'red_neuronal') {
        fuenteBadge = `<span class="fuente-badge red-neuronal">🧠 Red neuronal</span>`;
    } else if (fuente === 'alternativo') {
        fuenteBadge = `<span class="fuente-badge alternativo">🔄 Alternativo seleccionado</span>`;
    } else {
        fuenteBadge = `<span class="fuente-badge motor">⚙️ Motor de reglas</span>`;
    }

    const contexto = diagnostico.contexto_jerarquico;
    let contextoHtml = '';
    if (contexto && contexto.subtema_titulo) {
        contextoHtml = `
            <div class="diagnosis-context">
                📁 ${contexto.tema_titulo || ''}
                ${contexto.subtema_titulo ? ` › 📂 ${contexto.subtema_titulo}` : ''}
            </div>`;
    }

    // Solo el diagnóstico principal tiene botones interactivos
    let accionesHtml = '';
    if (esPrincipal) {
        accionesHtml = `
            <div class="diagnosis-actions">
                <button class="btn-confirm"
                    onclick="confirmDiagnosis('${diagnosisId}', '${clave}', '${escapeHtml(titulo).replace(/'/g, "\\'")}')">
                    ✓ Confirmar
                </button>
                <button class="btn-reject"
                    onclick="rejectDiagnosis('${diagnosisId}', '${clave}')">
                    ✗ Descartar
                </button>
                <button class="btn-alternative" id="btn-ver-otros-${diagnosisId}">
                    ↻ Ver otros
                </button>
            </div>
        `;
    } else {
        accionesHtml = `
            <div class="diagnosis-actions">
                <span class="badge-alternativa" style="font-size:0.7rem; color:#666;">🔍 Diagnóstico alternativo</span>
            </div>
        `;
    }

    bubble.innerHTML = `
        <div class="diagnosis-card ${!esPrincipal ? 'alternativa-card' : ''}">
            <h4><i class="fas fa-stethoscope"></i> Diagnóstico sugerido ${fuenteBadge}</h4>
            <div class="diagnosis-nivel">${nivelLabel}</div>
            ${contextoHtml}
            <div class="diagnosis-title">${escapeHtml(tituloCompleto)}</div>
            <div class="confidence">
                <span>🔬 Confianza:</span>
                <div class="confidence-bar">
                    <div class="confidence-fill" style="width: ${confidencePercent}%"></div>
                </div>
                <span>${confidencePercent}%</span>
            </div>
            <p class="diagnosis-description">${descripcion}</p>
            ${accionesHtml}
        </div>
    `;

    messageDiv.appendChild(bubble);
    messagesContainer.appendChild(messageDiv);
    scrollToBottom();

    // Agregar event listener al botón "Ver otros" solo si es principal
    if (esPrincipal) {
        const btnVerOtros = messageDiv.querySelector(`#btn-ver-otros-${diagnosisId}`);
        if (btnVerOtros) {
            btnVerOtros.addEventListener('click', function(e) {
                e.preventDefault();
                e.stopPropagation();
                showAlternatives();
            });
        }
    }

    if (esPrincipal) {
        cardPrincipalElement = messageDiv;
        activeDiagnosisId = String(diagnosisId);
        console.log("=== addDiagnosisCard ===");
        console.log("Nueva tarjeta creada - ID:", diagnosisId);
        console.log("Clave:", clave);
        console.log("activeDiagnosisId establecido a:", activeDiagnosisId);
        console.log("cardPrincipalElement:", cardPrincipalElement);
    }

    return messageDiv;
}
// TARJETA DE AMBIGÜEDAD

function addAmbiguedadCard(ambiguedad) {
    const cardId   = `ambiguedad-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`;
    const tentativos = ambiguedad.diagnosticos_tentativos || [];

    const messageDiv = document.createElement('div');
    messageDiv.className = 'message-assistant';
    messageDiv.id = cardId;

    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';

    let tentativosHtml = '';
    if (tentativos.length > 0) {
        tentativosHtml += `<br><em>Diagnósticos tentativos si el contexto es nutricional:</em><br>`;
        tentativos.forEach(d => {
            const pct    = d.puntuacion_ui ?? Math.round((d.puntuacion || 0) * 100);
            const titulo = d.clave ? `${d.clave} — ${d.titulo}` : d.titulo;
            tentativosHtml += `• ${titulo} (${pct}%)<br>`;
        });
    }

    bubble.innerHTML = `
        <div class="diagnosis-card ambiguedad-card">
            <h4>⚠️ Posible ambigüedad detectada</h4>
            <p>${ambiguedad.mensaje}</p>
            ${tentativosHtml}
            <br>
            <p>¿Confirmas que el contexto es nutricional?</p>
            <div class="diagnosis-actions">
                <button class="btn-confirm" onclick="confirmarAmbiguedad('${cardId}')">
                    ✓ Sí, es nutricional
                </button>
                <button class="btn-reject" onclick="descartarAmbiguedad('${cardId}')">
                    ✗ No, es otro contexto
                </button>
            </div>
        </div>
    `;

    messageDiv.appendChild(bubble);
    messagesContainer.appendChild(messageDiv);
    scrollToBottom();
}

function showTypingIndicator() {
    const typingDiv = document.createElement('div');
    typingDiv.className = 'message-assistant';
    typingDiv.id = 'typingIndicator';
    typingDiv.innerHTML = `
        <div class="message-bubble typing-indicator">
            <div class="typing-dots">
                <span></span><span></span><span></span>
            </div>
            <span class="typing-text">Pensando...</span>
        </div>
    `;
    messagesContainer.appendChild(typingDiv);
    scrollToBottom();
}

function hideTypingIndicator() {
    const indicator = document.getElementById('typingIndicator');
    if (indicator) indicator.remove();
}

// CONFIRMAR / DESCARTAR

window.confirmDiagnosis = async function(diagnosisId, clave, titulo) {
    console.log("=== confirmDiagnosis ===");
    console.log("diagnosisId recibido:", diagnosisId);
    console.log("activeDiagnosisId actual:", activeDiagnosisId);
    
    if (String(diagnosisId) !== String(activeDiagnosisId)) {
        addMessage('assistant', '⚠️ Solo puedes confirmar el diagnóstico más reciente.', true);
        return;
    }
    
    if (cardPrincipalElement) {
        cardPrincipalElement.style.opacity = '0.5';
        cardPrincipalElement.querySelectorAll('.diagnosis-actions button').forEach(btn => btn.disabled = true);
    }

    if (clave) {
        try {
            await fetch('/api/confirmar-diagnostico/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCookie('csrftoken')
                },
                body: JSON.stringify({
                    texto_original:    lastMensajeUsuario,
                    clave_diagnostico: clave,
                    conversacion_id:   currentConversacionId,
                    paciente_id:       currentPacienteId
                })
            });
        } catch(e) { console.error('Error al confirmar:', e); }
    }

    activeDiagnosisId = null;
    cardPrincipalElement = null;

    addMessage('assistant', `✅ Diagnóstico <strong>${titulo || clave}</strong> confirmado y registrado.`, true);
};

window.rejectDiagnosis = async function(diagnosisId, clave) {
    console.log("=== rejectDiagnosis ===");
    console.log("diagnosisId recibido:", diagnosisId);
    console.log("activeDiagnosisId actual:", activeDiagnosisId);
    
    if (String(diagnosisId) !== String(activeDiagnosisId)) {
        addMessage('assistant', '⚠️ Solo puedes descartar el diagnóstico más reciente.', true);
        return;
    }
    
    if (cardPrincipalElement) {
        cardPrincipalElement.style.opacity = '0.5';
        cardPrincipalElement.querySelectorAll('.diagnosis-actions button').forEach(btn => btn.disabled = true);
        cardPrincipalElement.style.borderLeft = '4px solid #F44336';
    }

    if (clave) {
        try {
            await fetch('/api/rechazar-diagnostico/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCookie('csrftoken')
                },
                body: JSON.stringify({
                    texto_original:    lastMensajeUsuario,
                    clave_diagnostico: clave,
                    conversacion_id:   currentConversacionId
                })
            });
        } catch(e) { console.error('Error al rechazar:', e); }
    }

    activeDiagnosisId = null;
    cardPrincipalElement = null;

    addMessage('assistant', '❌ Diagnóstico descartado. Proporciona más información para refinar el resultado.');
};

// ALTERNATIVAS

window.showAlternatives = function() {
    if (!activeDiagnosisId) {
        addMessage('assistant', 'No hay un diagnóstico activo para ver alternativas.');
        return;
    }
    if (!lastDiagnosticos || lastDiagnosticos.length <= 1) {
        addMessage('assistant', 'No hay diagnósticos alternativos disponibles para esta consulta.');
        return;
    }

    if (cardPrincipalElement) {
        cardPrincipalElement.style.opacity = '0.5';
        cardPrincipalElement.querySelectorAll('.diagnosis-actions button').forEach(btn => btn.disabled = true);
    }

    const alternativas = lastDiagnosticos.slice(1);

    alternativas.forEach((diagnostico, idx) => {
        const tarjetaDiv = document.createElement('div');
        tarjetaDiv.className = 'message-assistant';
        tarjetaDiv.setAttribute('data-alternativa', 'true');
        tarjetaDiv.setAttribute('data-alternativa-index', idx);

        const bubble = document.createElement('div');
        bubble.className = 'message-bubble';

        const confidencePercent = diagnostico.puntuacion_ui ?? Math.round((diagnostico.puntuacion || 0) * 100);
        const tituloCompleto = diagnostico.clave ? `${diagnostico.clave} — ${diagnostico.titulo}` : diagnostico.titulo;
        const descripcion = buildDiagnosisDescription(diagnostico);
        const nivel = diagnostico.nivel || 'caso';
        const nivelLabel = nivel === 'subtema' ? '📂 Subtema' : nivel === 'tema' ? '📁 Tema' : '📋 Caso';

        bubble.innerHTML = `
            <div class="diagnosis-card alternativa-card">
                <h4><i class="fas fa-stethoscope"></i> Diagnóstico alternativo</h4>
                <div class="diagnosis-nivel">${nivelLabel}</div>
                <div class="diagnosis-title">${escapeHtml(tituloCompleto)}</div>
                <div class="confidence">
                    <span>🔬 Confianza:</span>
                    <div class="confidence-bar">
                        <div class="confidence-fill" style="width: ${confidencePercent}%"></div>
                    </div>
                    <span>${confidencePercent}%</span>
                </div>
                <p class="diagnosis-description">${descripcion}</p>
                <div class="diagnosis-actions">
                    <button class="btn-select-as-primary" onclick="seleccionarAlternativaComoPrincipal(${idx + 1})">
                        ✓ Seleccionar como principal
                    </button>
                </div>
            </div>
        `;

        tarjetaDiv.appendChild(bubble);
        messagesContainer.appendChild(tarjetaDiv);
        scrollToBottom();
        tarjetasAlternativas.push(tarjetaDiv);
    });

    const cancelDiv = document.createElement('div');
    cancelDiv.className = 'message-assistant';
    cancelDiv.id = 'cancel-alternatives-container';
    const cancelBubble = document.createElement('div');
    cancelBubble.className = 'message-bubble';
    cancelBubble.innerHTML = `
        <button class="btn-cancel-alternatives" onclick="cancelarAlternativas()"
                style="background:#999;color:white;border:none;border-radius:20px;padding:8px 16px;cursor:pointer;">
            ✗ Cancelar y volver al diagnóstico principal
        </button>
    `;
    cancelDiv.appendChild(cancelBubble);
    messagesContainer.appendChild(cancelDiv);
    scrollToBottom();
    cancelAlternativesContainer = cancelDiv;
};

window.seleccionarAlternativaComoPrincipal = function(index) {
    const diagnostico = lastDiagnosticos[index];
    if (!diagnostico) return;

    // 1 Deshabilitar la tarjeta principal anterior
    if (cardPrincipalElement) {
        cardPrincipalElement.style.opacity = '0.5';
        cardPrincipalElement.querySelectorAll('.diagnosis-actions button')
            .forEach(btn => btn.disabled = true);
        cardPrincipalElement = null;
    }
    
    // 2 Eliminar todas las tarjetas alternativas
    tarjetasAlternativas.forEach(t => { if (t && t.parentNode) t.remove(); });
    tarjetasAlternativas = [];
    if (cancelAlternativesContainer && cancelAlternativesContainer.parentNode) {
        cancelAlternativesContainer.remove();
        cancelAlternativesContainer = null;
    }
    
    // 3 Crear NUEVA tarjeta principal con el diagnóstico seleccionado (UNA SOLA VEZ)
    addDiagnosisCard(diagnostico, 0, 'alternativo', true);
    
    // 4 Scroll al final
    scrollToBottom();
    
    // 5 Mensaje informativo
    addMessage('assistant', `✅ Se ha seleccionado: <strong>${diagnostico.clave} — ${diagnostico.titulo}</strong> como diagnóstico principal. Ahora puedes confirmarlo o descartarlo.`, true);
    scrollToBottom();
};

window.cancelarAlternativas = function() {
    if (cardPrincipalElement) {
        cardPrincipalElement.style.opacity = '1';
        cardPrincipalElement.querySelectorAll('.diagnosis-actions button').forEach(btn => btn.disabled = false);
        activeDiagnosisId = String(cardPrincipalElement.id.replace('diagnosis-', ''));
    }

    tarjetasAlternativas.forEach(t => { if (t && t.parentNode) t.remove(); });
    tarjetasAlternativas = [];
    if (cancelAlternativesContainer && cancelAlternativesContainer.parentNode) {
        cancelAlternativesContainer.remove();
        cancelAlternativesContainer = null;
    }
    addMessage('assistant', 'Selección de alternativas cancelada. El diagnóstico principal permanece.');
};

window.seleccionarAlternativa = function(index) {
    const diagnostico = lastDiagnosticos[index];
    if (!diagnostico) return;

    if (cardPrincipalElement && cardPrincipalElement.parentNode) cardPrincipalElement.remove();
    if (mensajeAlternativasElement && mensajeAlternativasElement.parentNode) mensajeAlternativasElement.remove();

    addDiagnosisCard(diagnostico, 0, 'alternativo', true);
    addMessage('assistant', `Se seleccionó: <strong>${escapeHtml(diagnostico.clave || '')} — ${escapeHtml(diagnostico.titulo || '')}</strong>. ¿Confirmas este diagnóstico?`, true);
};

// AMBIGÜEDAD

window.confirmarAmbiguedad = async function(cardId) {
    const card = document.getElementById(cardId);
    if (card) {
        card.style.opacity = '0.6';
        card.querySelectorAll('.diagnosis-actions button').forEach(btn => btn.disabled = true);
    }

    if (!lastMensajePendiente) {
        addMessage('assistant', 'No hay mensaje pendiente para procesar.');
        return;
    }

    addMessage('user', `✓ Confirmado: contexto nutricional — "${lastMensajePendiente}"`);
    showTypingIndicator();

    const mensajeAProcesar = lastMensajePendiente;
    lastMensajePendiente = null;
    activeDiagnosisId = null;
    cardPrincipalElement = null;

    try {
        const response = await fetch('/api/procesar-mensaje/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCookie('csrftoken') },
            body: JSON.stringify({
                mensaje: mensajeAProcesar,
                paciente_id: currentPacienteId,
                conversacion_id: currentConversacionId,
                confirmar_ambiguedad: true,
                tentativos_confirmados: lastDiagnosticosTentativos
            })
        });
        const data = await response.json();
        hideTypingIndicator();
        lastDiagnosticosTentativos = [];

        if (data.diagnosticos && data.diagnosticos.length > 0) {
            lastDiagnosticos = data.diagnosticos;
            addDiagnosisCard(data.diagnosticos[0], 0, data.fuente || 'motor', true);
            if (data.diagnosticos[0].requiere_detalle && data.diagnosticos[0].mensaje_detalle) {
                addMessage('assistant', `ℹ️ ${data.diagnosticos[0].mensaje_detalle}`);
            }
        } else if (data.prediccion_red) {
            addMessage('assistant', '🧠 El motor de reglas no encontró coincidencia suficiente. La red neuronal sugiere:');
            addDiagnosisCard(data.prediccion_red, 99, 'red_neuronal', true);
        } else {
            addMessage('assistant', 'No se encontraron diagnósticos con la información proporcionada.\n\nIntenta describir síntomas específicos, laboratorios o tipo de ingesta.');
        }
    } catch (error) {
        hideTypingIndicator();
        addMessage('assistant', `Error: ${error.message}`);
        console.error(error);
    }
};

window.descartarAmbiguedad = function(cardId) {
    const card = document.getElementById(cardId);
    if (card) {
        card.style.opacity = '0.5';
        card.style.borderLeft = '4px solid #F44336';
        card.querySelectorAll('.diagnosis-actions button').forEach(btn => btn.disabled = true);
    }
    addMessage('assistant', '✗ Contexto no nutricional confirmado. El mensaje ha sido descartado.<br><br>Por favor, describe los síntomas o parámetros nutricionales del paciente.', true);
    lastMensajePendiente = null;
};

// FUNCIONES DE API

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        for (let cookie of document.cookie.split(';')) {
            cookie = cookie.trim();
            if (cookie.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

async function iniciarConversacion(patientName) {
    const response = await fetch('/api/iniciar-conversacion/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCookie('csrftoken') },
        body: JSON.stringify({ paciente_nombre: patientName })
    });
    const data = await response.json();
    if (!data.exito) throw new Error(data.error || 'Error al iniciar conversación');
    return data;
}

async function procesarMensaje(mensaje, ignorarAmbiguedad = false) {
    if (!currentConversacionId) throw new Error('No hay una conversación activa');

    const response = await fetch('/api/procesar-mensaje/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCookie('csrftoken') },
        body: JSON.stringify({
            mensaje: mensaje,
            paciente_id: currentPacienteId,
            conversacion_id: currentConversacionId,
            ignorar_ambiguedad: ignorarAmbiguedad
        })
    });
    const data = await response.json();
    if (!data.exito) throw new Error(data.error || 'Error al procesar mensaje');
    return data;
}

// LÓGICA PRINCIPAL

async function startChat(patientName) {
    currentPatient = patientName;
    headerPatientName.textContent = patientName;
    messagesContainer.innerHTML = '';
    showChatActive();

    try {
        const data = await iniciarConversacion(patientName);
        currentConversacionId = data.conversacion_id;
        currentPacienteId = data.paciente_id;

        guardarConversacionActiva(data.conversacion_id, data.paciente_id, patientName);
        agregarPacienteAlSidebar(patientName, data.conversacion_id, new Date());

        addMessage('assistant', data.mensaje_bienvenida || `👋 ¡Hola! He iniciado la consulta para ${patientName}.\n\nCuéntame sobre los síntomas, hábitos o resultados de laboratorio del paciente.`, true);

        scrollToBottom();

        await cargarMisConversaciones();
    } catch (error) {
        console.error('Error en startChat:', error);
        addMessage('assistant', 'Error al iniciar la conversación. Por favor, intenta nuevamente.');
    }
}

function resetToWelcome() {
    showWelcomeScreen();
    limpiarConversacionActiva();
    patientNameInput.value = '';
    messageInput.value = '';
    messagesContainer.innerHTML = '';
}

async function sendMessage() {
    const message = messageInput.value.trim();
    console.log("sendMessage llamado - message:", message, "isWaitingResponse:", isWaitingResponse);
    if (!message || isWaitingResponse) {console.log("sendMessage BLOQUEADO - isWaitingResponse:", isWaitingResponse);
        return;}

    console.log(" sendMessage PROcede - iniciando procesamiento");    
    activeDiagnosisId = null;
    cardPrincipalElement = null;

    addMessage('user', message);
    scrollToBottom();
    lastMensajeUsuario = message;
    messageInput.value = '';
    messageInput.style.height = 'auto';
    isWaitingResponse = true;
    showTypingIndicator();

    try {
        const data = await procesarMensaje(message);
        hideTypingIndicator();

        const parametros = data.datos_extraidos?.parametros || {};
        const sintomas = data.datos_extraidos?.sintomas || [];

        if (Object.keys(parametros).length > 0 || sintomas.length > 0) {
            let texto = '📊 Datos extraídos:\n';
            for (const [nombre, param] of Object.entries(parametros)) {
                texto += `• ${nombre}: ${param.valor} ${param.unidad} (${param.contexto})\n`;
            }
            if (sintomas.length > 0) {
                texto += `• Síntomas: ${sintomas.map(s => s.termino).join(', ')}\n`;
            }
            addMessage('assistant', texto);
            scrollToBottom();
        }

        if (data.descarte) {
            addMessage('assistant', `⚠️ <strong>Factor no nutricional detectado</strong><br><br>El término "<em>${data.descarte.termino}</em>" corresponde a un factor fuera del alcance del proceso PES nutricional.<br><br>${data.descarte.justificacion}<br><br>Por favor, describe los síntomas o parámetros nutricionales del paciente.`, true);
            scrollToBottom();
            return;
        }

        if (data.ambiguedad) {
            lastMensajePendiente = message;
            lastDiagnosticosTentativos = data.ambiguedad.diagnosticos_tentativos || [];
            addAmbiguedadCard(data.ambiguedad);
            scrollToBottom();
            return;
        }

        if (data.diagnosticos && data.diagnosticos.length > 0) {
            lastDiagnosticos = data.diagnosticos;
            console.log("=== sendMessage ===");
            console.log("Creando tarjeta principal para:", data.diagnosticos[0].clave);
            console.log("activeDiagnosisId ANTES de crear tarjeta:", activeDiagnosisId);
            addDiagnosisCard(data.diagnosticos[0], 0, data.diagnosticos[0].fuente || 'motor', true);
            scrollToBottom();
            console.log("activeDiagnosisId DESPUES de crear tarjeta:", activeDiagnosisId);
        }

        if (data.prediccion_red) {
            addMessage('assistant', '🧠 El motor de reglas no encontró coincidencia suficiente. La red neuronal sugiere:');
            addDiagnosisCard(data.prediccion_red, 99, 'red_neuronal', true);
            scrollToBottom();
        }

        if (!data.diagnosticos?.length && !data.prediccion_red && data.pedir_mas_info) {
            addMessage('assistant', 'No se encontraron diagnósticos con la información proporcionada.\n\nIntenta describir: balance energético, tipo de ingesta, síntomas específicos o resultados de laboratorio del paciente.');
        }

    } catch (error) {
        hideTypingIndicator();
        addMessage('assistant', `Error: ${error.message || 'No se pudo procesar el mensaje'}`);
        console.error(error);
        scrollToBottom();
    } finally {
        isWaitingResponse = false;
    }
}

// EVENT LISTENERS

function initEventListeners() {
    const logoutBtn = document.querySelector('.logout-btn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', (e) => {
            e.preventDefault();
            limpiarEstadoSesion();
            window.location.href = logoutBtn.getAttribute('href');
        });
    }

    if (menuBtn) menuBtn.addEventListener('click', openSidebar);
    if (closeSidebarBtn) closeSidebarBtn.addEventListener('click', closeSidebar);
    if (sidebarOverlay) sidebarOverlay.addEventListener('click', closeSidebar);

    if (startChatBtn) {
        startChatBtn.addEventListener('click', () => {
            const name = patientNameInput.value.trim();
            if (name) { startChat(name); closeSidebar(); }
            else alert('Por favor ingresa el nombre del paciente');
        });
    }

    if (newChatBtn) {
        newChatBtn.addEventListener('click', () => {
            resetToWelcome();
            closeSidebar();
        });
    }

    if (sendBtn) sendBtn.addEventListener('click', sendMessage);

    if (messageInput) {
        messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });
        messageInput.addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = Math.min(this.scrollHeight, 100) + 'px';
        });
    }

    if (patientNameInput) {
        patientNameInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                const name = patientNameInput.value.trim();
                if (name) { startChat(name); closeSidebar(); }
            }
        });
    }

    if (searchPatient) {
        searchPatient.addEventListener('input', (e) => {
            const term = e.target.value.toLowerCase();
            document.querySelectorAll('.patient-item').forEach(item => {
                const name = item.getAttribute('data-patient')?.toLowerCase() || '';
                item.style.display = name.includes(term) ? 'flex' : 'none';
            });
        });
    }
}

// DOMContentLoaded - CARGA INICIAL

document.addEventListener('DOMContentLoaded', async () => {
    const greetingEl = document.getElementById('greetingMessage');
    if (greetingEl) greetingEl.textContent = getGreeting();

    initEventListeners();

    const conversaciones = await cargarMisConversaciones();
    const esRecarga = esRecargaDePagina();
    const conversacionGuardada = obtenerConversacionGuardada();

    if (esRecarga && conversacionGuardada) {
        const existeEnServidor = conversaciones.some(c => c.conversacion_id === conversacionGuardada.conversacionId);
        if (existeEnServidor) {
            await restaurarConversacion(conversacionGuardada.nombre, conversacionGuardada.conversacionId);
        } else {
            limpiarConversacionActiva();
            showWelcomeScreen();
        }
    } else {
        limpiarConversacionActiva();
        showWelcomeScreen();
    }
});

// ELIMINAR CONVERSACIÓN

async function eliminarConversacion(conversacionId, pacienteNombre, event) {
    if (event) event.stopPropagation();

    if (!confirm(`¿Eliminar la conversación con "${pacienteNombre}"?`)) return;

    try {
        const response = await fetch(`/api/conversacion/${conversacionId}/eliminar/`, {
            method: 'DELETE',
            headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCookie('csrftoken') }
        });

        const data = await response.json();

        if (data.exito) {
            const elemento = document.querySelector(`.patient-item[data-conversacion="${conversacionId}"]`);
            if (elemento) elemento.remove();

            if (currentConversacionId === conversacionId) {
                resetToWelcome();
                limpiarConversacionActiva();
            }
        } else {
            alert(data.error || 'Error al eliminar la conversación');
        }
    } catch (error) {
        console.error('Error eliminando conversación:', error);
        alert('Error al eliminar la conversación');
    }
}