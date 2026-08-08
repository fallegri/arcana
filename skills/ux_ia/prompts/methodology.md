# Metodologia UX + Inteligencia Artificial

## Filosofia

> El diseno centrado en el usuario no es una fase del proyecto: es la
> perspectiva que atraviesa todo el ciclo de desarrollo. La IA amplifica
> nuestra capacidad de entender, predecir y adaptarnos a las necesidades
> del usuario, pero nunca sustituye la empatia humana como punto de partida.

---

## 1. Diseno Centrado en el Usuario (DCU)

### Marco Normativo: ISO 9241-210:2019

La norma ISO 9241-210:2019 define los principios y actividades del diseno
centrado en el ser humano para sistemas interactivos.

### Principios Fundamentales

1. **El diseno se basa en una comprension explicita de usuarios, tareas y entornos**
2. **Los usuarios participan durante todo el diseno y desarrollo**
3. **El diseno es dirigido y refinado por evaluacion centrada en el usuario**
4. **El proceso es iterativo**
5. **El diseno aborda la experiencia completa del usuario**
6. **El equipo de diseno incluye competencias y perspectivas multidisciplinarias**

### Fases del Proceso DCU

```
[Comprender Contexto] --> [Especificar Requisitos] --> [Producir Soluciones]
         ^                                                      |
         |                                                      v
         +-------------- [Evaluar Diseno] <---------------------+
```

#### Fase 1: Comprension del Contexto de Uso
- Identificar usuarios y stakeholders
- Caracterizar tareas y objetivos
- Analizar el entorno tecnico, fisico y organizacional
- Documentar limitaciones y restricciones

#### Fase 2: Especificacion de Requisitos de Usuario
- Traducir hallazgos de investigacion en requisitos
- Priorizar necesidades vs deseos vs restricciones
- Establecer criterios de aceptacion medibles
- Alinear con objetivos de negocio

#### Fase 3: Produccion de Soluciones de Diseno
- Generar alternativas de diseno (divergencia)
- Evaluar y seleccionar propuestas (convergencia)
- Desarrollar prototipos de fidelidad creciente
- Especificar la interaccion y el flujo

#### Fase 4: Evaluacion del Diseno
- Evaluar contra requisitos de usuario
- Testear con usuarios representativos
- Identificar problemas de usabilidad
- Iterar hasta alcanzar criterios de aceptacion

---

## 2. Principios de Interaccion (ISO 9241-110:2020)

La norma ISO 9241-110:2020 define 7 principios de dialogo para sistemas interactivos:

| # | Principio | Descripcion | Ejemplo |
|---|-----------|-------------|---------|
| 1 | Adecuacion a la tarea | El sistema soporta la tarea sin pasos innecesarios | Formulario con solo campos requeridos para la accion |
| 2 | Auto-descripcion | El sistema informa su estado y lo que espera del usuario | Mensajes de progreso claros, indicadores de campos obligatorios |
| 3 | Conformidad con expectativas | Comportamiento consistente y predecible | Mismo patron de navegacion en todas las secciones |
| 4 | Adecuacion al aprendizaje | Facilita el aprendizaje progresivo | Onboarding gradual, tooltips contextuales |
| 5 | Controlabilidad | El usuario puede iniciar, detener y revertir acciones | Boton deshacer, confirmacion antes de acciones destructivas |
| 6 | Robustez ante errores | Previene errores y facilita recuperacion | Validacion en tiempo real, mensajes de error accionables |
| 7 | Individualizacion | Se adapta a las preferencias y capacidades del usuario | Modo oscuro, tamano de texto ajustable, atajos personalizables |

---

## 3. Tecnicas de Investigacion UX

### 3.1 Investigacion Cualitativa

#### Entrevistas en Profundidad
- **Cuando usar**: Explorar motivaciones, frustraciones y modelos mentales
- **Participantes**: 5-8 por segmento de usuario
- **Duracion**: 45-60 minutos
- **Estructura**:
  1. Rapport y contexto (5 min)
  2. Comportamiento actual (15 min)
  3. Pain points y necesidades (15 min)
  4. Reacciones a conceptos (15 min)
  5. Cierre y preguntas abiertas (10 min)
- **Tecnica**: Preguntas abiertas, "cuentame sobre la ultima vez que...", evitar preguntas sugestivas
- **Output**: Transcripcion, codificacion tematica, insights priorizados

#### Observacion Contextual (Contextual Inquiry)
- **Cuando usar**: Entender el flujo real de trabajo en su ambiente natural
- **Principios**: Maestro-aprendiz, el usuario es el experto
- **Duracion**: 2-4 horas por sesion
- **Registro**: Notas + fotos/video con consentimiento
- **Output**: Modelos de flujo, modelos de secuencia, artefactos fisicos

#### Card Sorting
- **Cuando usar**: Definir la arquitectura de informacion
- **Tipos**:
  - **Abierto**: Usuarios crean sus propias categorias (exploratorio)
  - **Cerrado**: Usuarios asignan items a categorias predefinidas (validacion)
  - **Hibrido**: Categorias predefinidas pero pueden crear nuevas
- **Participantes**: 15-30 para resultados estadisticamente significativos
- **Herramientas**: OptimalSort, Maze, UserZoom, o tarjetas fisicas
- **Analisis**: Dendrogramas, matrices de similitud, popularidad de categorias

#### Focus Groups
- **Cuando usar**: Explorar actitudes, percepciones y vocabulario del dominio
- **Participantes**: 6-8 por grupo, 3-5 grupos
- **No usar para**: Evaluar usabilidad (dinamica de grupo sesga resultados)
- **Output**: Temas emergentes, vocabulario del usuario, prioridades percibidas

### 3.2 Investigacion Cuantitativa

#### Encuestas
- **Cuando usar**: Validar hallazgos cualitativos a escala, medir satisfaccion
- **Tamano de muestra**: Minimo 100 para significancia estadistica
- **Tipos de preguntas**:
  - Likert (1-5 o 1-7) para actitudes
  - Net Promoter Score (NPS) para lealtad
  - System Usability Scale (SUS) para usabilidad percibida
  - Customer Effort Score (CES) para facilidad de uso
- **Distribucion**: En el producto, por email, intercept post-tarea
- **Analisis**: Estadistica descriptiva, correlaciones, segmentacion

#### Analisis de Logs y Telemetria
- **Metricas de comportamiento**: Pages/session, tiempo en pagina, tasa de rebote
- **Embudos**: Conversion paso a paso, puntos de abandono
- **Patrones de uso**: Features mas/menos usadas, paths mas comunes
- **Herramientas**: Google Analytics, Mixpanel, Amplitude, Hotjar

### 3.3 Test de Usabilidad

#### Test Moderado (Presencial o Remoto)
- **Participantes**: 5 por ronda (detecta 80%+ de problemas criticos)
- **Tareas**: 4-6 tareas representativas con escenarios realistas
- **Metricas por tarea**:
  - Tasa de completitud (exito/fallo/parcial)
  - Tiempo en tarea
  - Numero de errores
  - Pedidos de ayuda
  - Satisfaccion post-tarea (escala 1-7)
- **Protocolo thinking-aloud**: El usuario verbaliza mientras interactua
- **Output**: Video + notas del observador + hallazgos priorizados por severidad

#### Test No Moderado (Remoto)
- **Cuando usar**: Validar a escala, testing rapido entre iteraciones
- **Participantes**: 20-50 para resultados estadisticos
- **Herramientas**: UserTesting, Maze, Lookback, UsabilityHub
- **Limitaciones**: Menos profundidad, imposible hacer follow-up en tiempo real

#### Test con Eye Tracking
- **Cuando usar**: Evaluar jerarquia visual, atencion en landing pages, lectura de contenido
- **Metricas**: Fixations, saccades, heatmaps, areas de interes (AOI), time to first fixation
- **Herramientas**: Tobii, EyeQuant (IA predictiva), Attention Insight

---

## 4. Entregables UX

### 4.1 Mapa de Empatia

Herramienta para sintetizar lo que sabemos del usuario en 6 cuadrantes:

```
+----------------------------+----------------------------+
|         PIENSA             |          SIENTE            |
| Que le preocupa?           | Que emociones experimenta? |
| Que le importa realmente?  | Que le frustra?            |
| Cuales son sus aspiraciones?| Que le genera satisfaccion?|
+----------------------------+----------------------------+
|           DICE             |           HACE             |
| Que expresa verbalmente?   | Que comportamientos        |
| Que le dice a otros?       | observamos?                |
| Como describe sus problemas?| Que acciones toma?         |
+----------------------------+----------------------------+
|          ESCUCHA           |            VE              |
| Que le dicen colegas?      | Que ve en su entorno?      |
| Que influencers sigue?     | Que hacen sus competidores?|
| Que medios consume?        | Que ofertas recibe?        |
+----------------------------+----------------------------+

PAIN POINTS (dolores):           GAINS (ganancias deseadas):
- ...                            - ...
- ...                            - ...
```

### 4.2 Buyer Persona

Representacion semi-ficticia del usuario ideal basada en datos reales:

**Estructura de un Buyer Persona:**
- **Nombre y foto** (humanizar, no estereotipar)
- **Demografia**: Edad, ubicacion, educacion, ocupacion, ingreso
- **Biografia**: Contexto vital, un dia tipico
- **Objetivos**: Que quiere lograr (funcionales y emocionales)
- **Frustraciones**: Que obstaculos enfrenta actualmente
- **Motivaciones**: Que lo impulsa a buscar una solucion
- **Canales**: Donde busca informacion, que redes usa
- **Cita representativa**: Una frase que capture su esencia
- **Escenario de uso**: Como usaria el producto en un dia tipico
- **Criterios de decision**: Que factores lo harian elegir una solucion

**Cantidad recomendada**: 3-5 personas por producto (primaria, secundaria, complementarias)

### 4.3 User Journey Map

Visualizacion del recorrido completo del usuario a traves del producto/servicio:

| Fase | Acciones | Pensamientos | Emociones | Pain Points | Oportunidades |
|------|----------|--------------|-----------|-------------|---------------|
| Descubrimiento | Busca en Google, lee reviews | "Necesito resolver X" | Curiosidad, esperanza | Mucha info, poco tiempo | SEO, contenido comparativo |
| Consideracion | Compara opciones, prueba demo | "Cual se adapta mejor?" | Confusion, analisis | Demasiadas opciones | Free trial, comparador |
| Adquisicion | Se registra, configura | "Espero que funcione" | Ansiedad, expectativa | Proceso largo, datos | Onboarding guiado |
| Uso | Usa features principales | "Esto si me funciona?" | Satisfaccion/frustracion | Bugs, curva de aprendizaje | Tooltips, tutoriales |
| Advocacy | Recomienda, deja review | "Otros deberian saber" | Orgullo, lealtad | No hay canal facil | Referral program |

**Elementos adicionales**:
- Linea emocional (positivo/negativo a lo largo del journey)
- Touchpoints (puntos de contacto entre usuario y marca)
- Backstage (acciones del equipo no visibles para el usuario)
- Metricas por fase (conversion, abandono, NPS)

### 4.4 Arquitectura de Informacion

Organizacion y estructura del contenido del producto:

- **Site map**: Estructura jerarquica de paginas/secciones
- **Flujos de navegacion**: Paths principales y secundarios
- **Taxonomia**: Sistema de categorizacion del contenido
- **Sistemas de busqueda**: Filtros, facetas, busqueda predictiva
- **Rotulado**: Nomenclatura consistente y comprensible

**Principios (Morville):**
1. Findability: Los usuarios pueden encontrar lo que buscan
2. Accessibility: El contenido es accesible para todos
3. Desirability: La estructura es atractiva e invita a explorar
4. Usability: La navegacion es eficiente y satisfactoria
5. Credibility: La organizacion transmite confianza
6. Usefulness: El contenido resuelve necesidades reales
7. Valuability: Genera valor para el usuario y el negocio

### 4.5 Wireframes y Prototipos

Niveles de fidelidad progresivos:

| Nivel | Fidelidad | Tiempo | Uso Principal | Herramientas |
|-------|-----------|--------|---------------|--------------|
| 1 | Sketch (papel) | 5-15 min por pantalla | Ideacion rapida, exploracion | Papel, pizarra, Miro |
| 2 | Wireframe baja fidelidad | 30-60 min por pantalla | Estructura y layout | Balsamiq, Whimsical, Excalidraw |
| 3 | Wireframe media fidelidad | 1-2 horas por pantalla | Flujos completos, testing temprano | Figma, Sketch, Adobe XD |
| 4 | Prototipo alta fidelidad | 3-8 horas por pantalla | Test de usabilidad realista | Figma, Framer, ProtoPie |
| 5 | Prototipo funcional | Variable | Validacion tecnica, micro-interacciones | HTML/CSS, React, Flutter |

### 4.6 Design System

Sistema de componentes reutilizables que garantiza consistencia:

- **Tokens de diseno**: Colores, tipografia, espaciado, radios, sombras
- **Componentes atomicos**: Botones, inputs, iconos, badges
- **Componentes moleculares**: Cards, forms, navbars, modales
- **Componentes organismo**: Headers, footers, sidebars, dashboards
- **Patrones**: Flujos de autenticacion, navegacion, feedback, carga
- **Guias de contenido**: Tono de voz, microcopy, mensajes de error

---

## 5. Metricas UX

### 5.1 System Usability Scale (SUS)

Cuestionario estandarizado de 10 items (escala 1-5) para medir usabilidad percibida:

1. Creo que me gustaria utilizar este sistema con frecuencia
2. Encontre el sistema innecesariamente complejo
3. Pense que el sistema era facil de usar
4. Creo que necesitaria el apoyo de un tecnico para usar este sistema
5. Encontre que las diversas funciones del sistema estaban bien integradas
6. Pense que habia demasiada inconsistencia en este sistema
7. Imagino que la mayoria de las personas aprenderian a usar este sistema muy rapidamente
8. Encontre el sistema muy complicado de usar
9. Me senti muy confiado usando el sistema
10. Necesite aprender muchas cosas antes de poder empezar con este sistema

**Calculo**: Score 0-100 (promedio global ~68, >80 = excelente, <50 = inaceptable)

**Interpretacion**:
| Score | Grado | Adjetivo | Percentil |
|-------|--------|----------|-----------|
| >80.3 | A | Excelente | Top 10% |
| 68-80.3 | B | Bueno | Top 30% |
| 68 | C | OK | Promedio |
| 51-68 | D | Pobre | Bottom 30% |
| <51 | F | Terrible | Bottom 10% |

### 5.2 Metricas de Tarea

| Metrica | Descripcion | Formula | Objetivo Tipico |
|---------|-------------|---------|-----------------|
| Tasa de completitud | % de usuarios que completan la tarea | Exitos / Total intentos x 100 | >78% (benchmark industry) |
| Tiempo en tarea | Segundos/minutos para completar | Promedio o mediana del grupo | Depende de la tarea |
| Tasa de error | Errores por tarea | Errores / Total acciones x 100 | <5% para tareas criticas |
| Eficiencia | Pasos reales vs pasos optimos | Pasos optimos / Pasos reales x 100 | >80% |
| Learnability | Mejora entre primer uso y usos posteriores | Tiempo tarea N / Tiempo tarea 1 | Curva descendente pronunciada |
| Satisfaccion | Percepcion subjetiva post-tarea | Single Ease Question (SEQ) 1-7 | >5.5 |

### 5.3 Metricas de Producto

| Metrica | Descripcion | Fuente |
|---------|-------------|--------|
| NPS (Net Promoter Score) | Probabilidad de recomendar (0-10) | Encuesta periodica |
| CSAT (Customer Satisfaction) | Satisfaccion general (1-5) | Post-interaccion |
| CES (Customer Effort Score) | Esfuerzo percibido (1-7) | Post-tarea |
| DAU/MAU | Usuarios activos diarios/mensuales | Analytics |
| Tasa de retencion | % usuarios que regresan | Analytics (cohortes) |
| Feature adoption | % usuarios usando una feature | Analytics (eventos) |
| Time to value | Tiempo hasta primer exito | Onboarding tracking |

---

## 6. Accesibilidad

### 6.1 WCAG 2.1 (Web Content Accessibility Guidelines)

Niveles de conformidad:
- **Nivel A**: Requisitos minimos (obligatorio)
- **Nivel AA**: Requisitos intermedios (estandar recomendado, exigido legalmente en muchos paises)
- **Nivel AAA**: Requisitos avanzados (maximo nivel, no siempre alcanzable para todo el contenido)

### Principios POUR:

#### Perceptible
- Alternativas de texto para contenido no textual (alt text)
- Subtitulos y alternativas para multimedia
- Contenido adaptable (se puede presentar de diferentes formas)
- Distinguible (contraste minimo 4.5:1 para texto normal, 3:1 para grande)

#### Operable
- Accesible por teclado (todas las funciones sin raton)
- Tiempo suficiente para leer y usar contenido
- No causar convulsiones (no flashes >3/segundo)
- Navegable (mecanismos claros de orientacion y navegacion)

#### Comprensible
- Legible (idioma identificable, vocabulario claro)
- Predecible (comportamiento consistente)
- Asistencia en la entrada (prevencion y correccion de errores)

#### Robusto
- Compatible con tecnologias asistivas actuales y futuras
- Markup valido y semantico
- Nombre, rol y valor accesibles para todos los componentes de UI

### 6.2 ISO 9241-171: Accesibilidad del Software

Complementa WCAG con requisitos especificos para aplicaciones:
- Personalizacion de la interfaz (tamano, colores, contraste)
- Compatibilidad con lectores de pantalla (ARIA roles)
- Navegacion por teclado completa con focus visible
- Alternativas para interacciones complejas (drag & drop, gestos)
- Timeouts configurables o eliminables
- Soporte para magnificadores de pantalla

### 6.3 Herramientas de Evaluacion de Accesibilidad

| Herramienta | Tipo | Uso Principal |
|-------------|------|---------------|
| axe DevTools | Automatizada | Testing en desarrollo |
| WAVE | Automatizada | Evaluacion rapida de paginas |
| Lighthouse | Automatizada | Auditoria general (incluye accesibilidad) |
| NVDA/JAWS | Lector de pantalla | Testing manual con asistive tech |
| VoiceOver | Lector de pantalla | Testing en iOS/macOS |
| Contrast Checker | Especifica | Verificar ratios de contraste |
| Pa11y | CI/CD | Testing automatizado en pipeline |
| Accessibility Insights | Mixta | Testing guiado + automatizado |

### 6.4 ARIA (Accessible Rich Internet Applications)

Roles, estados y propiedades para hacer accesibles componentes dinamicos:

```html
<!-- Ejemplo: Tab panel accesible -->
<div role="tablist" aria-label="Secciones del perfil">
  <button role="tab" aria-selected="true" aria-controls="panel-1" id="tab-1">
    Datos Personales
  </button>
  <button role="tab" aria-selected="false" aria-controls="panel-2" id="tab-2">
    Preferencias
  </button>
</div>
<div role="tabpanel" id="panel-1" aria-labelledby="tab-1">
  <!-- Contenido del panel -->
</div>
```

**Reglas de ARIA**:
1. No usar ARIA si existe un elemento HTML semantico nativo
2. No cambiar la semantica nativa innecesariamente
3. Todos los controles ARIA interactivos deben ser operables por teclado
4. No usar `role="presentation"` o `aria-hidden="true"` en elementos focalizables
5. Todos los elementos interactivos deben tener un nombre accesible

---

## 7. Proceso Iterativo Integrado con IA

### Ciclo de Diseno UX+IA

```
[Investigacion]     --> IA: Analisis de sentimiento de feedback existente
                        IA: Clustering automatico de patrones de uso
                        
[Ideacion]          --> IA: Generacion de wireframes (Visily, Uizard)
                        IA: Sugerencias de layout basadas en best practices
                        
[Prototipado]       --> IA: Prototipado rapido desde prompts
                        IA: Generacion de contenido placeholder contextual

[Evaluacion]        --> IA: Evaluacion heuristica automatizada
                        IA: Prediccion de areas de atencion visual
                        IA: A/B testing con bandits multi-brazo

[Iteracion]         --> IA: Personalizacion adaptativa en produccion
                        IA: Deteccion de anomalias en metricas UX
```

### Cuando la IA Potencia el Proceso UX

| Fase | Sin IA | Con IA | Mejora |
|------|--------|--------|--------|
| Research | 3-4 semanas | 1-2 semanas | Analisis automatizado de feedback |
| Ideacion | 1-2 semanas | 2-3 dias | Generacion rapida de variantes |
| Prototipado | 2-4 semanas | 3-5 dias | Generacion desde prompts |
| Testing | 2-3 semanas | 1 semana | Testing predictivo + automatizado |
| Iteracion | Continuo manual | Adaptativo | Personalizacion en tiempo real |

---

## 8. Frameworks y Modelos Complementarios

### Design Thinking (5 fases)
1. **Empatizar**: Investigacion profunda del usuario
2. **Definir**: Sintesis del problema a resolver
3. **Idear**: Generacion divergente de soluciones
4. **Prototipar**: Construccion rapida de propuestas tangibles
5. **Testear**: Validacion con usuarios reales

### Double Diamond (British Design Council)
- **Diamante 1**: Explorar el problema correcto (divergir/converger)
- **Diamante 2**: Disenar la solucion correcta (divergir/converger)

### Lean UX (Jeff Gothelf)
- Hipotesis sobre resultados (no outputs)
- MVP: Minimo producto viable para aprender
- Build-Measure-Learn (ciclos cortos)
- Resultados sobre entregables

### Jobs to Be Done (JTBD)
- "Las personas no compran productos, contratan soluciones para un trabajo"
- Estructura: "Cuando [situacion], quiero [motivacion], para poder [resultado esperado]"
- Complementa personas con contexto de uso real

---

## 9. Entrega y Documentacion

### Documentacion para Desarrollo

Todo entregable UX debe incluir especificaciones suficientes para implementacion:

1. **Especificacion de componentes**: Estados, variantes, comportamiento interactivo
2. **Responsive breakpoints**: Como se adapta en mobile/tablet/desktop
3. **Micro-interacciones**: Animaciones, transiciones, feedback visual
4. **Contenido real o guia de contenido**: No lorem ipsum en specs finales
5. **Casos borde**: Que pasa con datos vacios, errores, listas largas, textos extensos
6. **Accesibilidad**: Orden de tabulacion, roles ARIA, textos alternativos

### Handoff Design-Development

| Aspecto | Herramienta/Metodo | Detalle |
|---------|-------------------|---------|
| Specs visuales | Figma Dev Mode, Zeplin | Medidas, colores, tipografia |
| Assets | Export desde Figma/Sketch | SVG para iconos, PNG/WebP para imagenes |
| Tokens | Design tokens (JSON/CSS vars) | Colores, spacing, shadows, radii |
| Animaciones | Lottie, CSS specs, videos | Timing, easing, trigger |
| Flujos | Prototipos interactivos | Happy path + edge cases |
| Anotaciones | Notas en el prototipo | Comportamientos no obvios |
