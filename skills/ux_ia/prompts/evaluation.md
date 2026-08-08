# Metodos de Evaluacion UX

## Filosofia

> Evaluar no es juzgar: es descubrir oportunidades de mejora con evidencia.
> La combinacion de evaluacion experta (heuristicas) con evaluacion empirica
> (testing con usuarios) y evaluacion analitica (metricas) produce la
> comprension mas completa de la experiencia del usuario.

---

## 1. Heuristicas de Usabilidad de Jakob Nielsen

Las 10 heuristicas de usabilidad de Jakob Nielsen (1994, actualizadas) son el
marco mas utilizado para evaluacion experta de interfaces:

### H1: Visibilidad del Estado del Sistema

**Principio**: El sistema siempre debe mantener informados a los usuarios sobre
lo que esta ocurriendo, a traves de retroalimentacion apropiada en un tiempo razonable.

**Ejemplos de cumplimiento**:
- Barra de progreso durante cargas largas
- Indicador de "guardando..." al editar
- Badge de notificaciones no leidas
- Estado actual en proceso multi-paso ("Paso 2 de 4")
- Confirmacion visual tras una accion exitosa

**Ejemplos de violacion**:
- Boton que no da feedback al clickear
- Carga sin indicador de progreso
- No saber si un formulario se envio correctamente

**Severidad cuando se viola**: Alta (genera ansiedad e incertidumbre)

---

### H2: Relacion entre el Sistema y el Mundo Real

**Principio**: El sistema debe hablar el lenguaje del usuario, con palabras,
frases y conceptos familiares, en lugar de terminos orientados al sistema.
Seguir convenciones del mundo real, haciendo que la informacion aparezca en
un orden natural y logico.

**Ejemplos de cumplimiento**:
- Icono de papelera para eliminar (metafora fisica)
- "Carrito de compras" en e-commerce
- Calendario con formato familiar (dias, semanas)
- Vocabulario del dominio del usuario, no del desarrollador

**Ejemplos de violacion**:
- Mensajes de error con codigos tecnicos ("Error 500: Internal Server Exception")
- Menus con terminologia interna del equipo
- Iconos abstractos sin significado claro

**Severidad cuando se viola**: Media-Alta (barrera de comprension)

---

### H3: Control y Libertad del Usuario

**Principio**: Los usuarios a menudo eligen funciones por error y necesitaran
una "salida de emergencia" claramente marcada para dejar el estado no deseado
sin tener que pasar por un dialogo extenso.

**Ejemplos de cumplimiento**:
- Boton "Deshacer" tras acciones destructivas
- "Cancelar" visible en todo formulario/wizard
- Poder editar mensajes enviados
- Navegacion "atras" que funciona predeciblemente
- Draft automatico para no perder trabajo

**Ejemplos de violacion**:
- Eliminacion sin confirmacion ni recuperacion
- Wizard sin opcion de volver al paso anterior
- Pop-ups sin boton de cierre claro

**Severidad cuando se viola**: Alta (frustracion, perdida de datos)

---

### H4: Consistencia y Estandares

**Principio**: Los usuarios no deberian tener que preguntarse si diferentes
palabras, situaciones, o acciones significan lo mismo. Seguir convenciones
de plataforma y producto.

**Ejemplos de cumplimiento**:
- Mismo patron de interaccion para acciones similares en toda la app
- Terminologia uniforme (no alternar "Guardar"/"Salvar"/"Grabar")
- Ubicacion consistente de navegacion y acciones primarias
- Design system con componentes estandarizados

**Ejemplos de violacion**:
- Botones primarios que cambian de color entre pantallas
- Diferentes formas de editar segun la seccion
- Links que a veces abren en tab nueva y a veces no

**Severidad cuando se viola**: Media (confusion, curva de aprendizaje mayor)

---

### H5: Prevencion de Errores

**Principio**: Mejor que buenos mensajes de error es un diseno cuidadoso que
prevenga que el problema ocurra en primer lugar. Eliminar condiciones propensas
a error o verificar con confirmaciones antes de la accion.

**Ejemplos de cumplimiento**:
- Validacion en tiempo real de formularios
- Confirmacion antes de acciones irreversibles ("Eliminar 5 archivos?")
- Desabilitar boton de envio hasta que el formulario sea valido
- Sugerencias/autocompletado para evitar errores de escritura
- Formateo automatico (telefono, fecha, moneda)

**Ejemplos de violacion**:
- Permitir fechas imposibles (30 de febrero)
- No validar email antes de enviar
- Boton "Eliminar" junto a "Guardar" sin distincion visual

**Severidad cuando se viola**: Alta (errores frecuentes, datos corruptos)

---

### H6: Reconocimiento antes que Recuerdo

**Principio**: Minimizar la carga de memoria del usuario haciendo que los
objetos, acciones y opciones sean visibles. El usuario no deberia tener que
recordar informacion de una parte del dialogo a otra.

**Ejemplos de cumplimiento**:
- Busquedas recientes visibles
- Preview del item seleccionado
- Breadcrumbs para orientacion
- Tooltips con informacion contextual
- Autocompletado con opciones visibles

**Ejemplos de violacion**:
- Codigos de producto que el usuario debe memorizar
- Referencia a informacion de pantallas anteriores sin mostrarla
- Menus con items ocultos que requieren conocimiento previo

**Severidad cuando se viola**: Media (ineficiencia, errores por olvido)

---

### H7: Flexibilidad y Eficiencia de Uso

**Principio**: Los aceleradores (invisibles para el usuario novato) pueden
acelerar la interaccion para el usuario experto, de tal forma que el sistema
pueda satisfacer tanto a usuarios inexpertos como experimentados.

**Ejemplos de cumplimiento**:
- Atajos de teclado (Ctrl+S, Ctrl+Z)
- Acciones rapidas / command palette
- Personalizacion de dashboard
- Templates y presets
- Macros o automatizaciones del usuario

**Ejemplos de violacion**:
- No hay forma rapida de hacer tareas frecuentes
- Proceso de 5 pasos para algo que expertos harian en 1
- No se pueden personalizar workflows

**Severidad cuando se viola**: Baja-Media (ineficiencia para power users)

---

### H8: Diseno Estetico y Minimalista

**Principio**: Los dialogos no deben contener informacion irrelevante o
raramente necesaria. Cada unidad extra de informacion compite con las
unidades relevantes y disminuye su visibilidad relativa.

**Ejemplos de cumplimiento**:
- Jerarquia visual clara (lo importante destaca)
- Whitespace generoso que da "respiro"
- Progressive disclosure (mostrar solo lo necesario)
- Interfaz limpia sin decoracion superflua

**Ejemplos de violacion**:
- Dashboards saturados de datos sin jerarquia
- Formularios con 30 campos cuando 10 bastan
- Sidebars con decenas de opciones sin agrupar

**Severidad cuando se viola**: Media (sobrecarga cognitiva)

---

### H9: Ayudar a los Usuarios a Reconocer, Diagnosticar y Recuperarse de Errores

**Principio**: Los mensajes de error deben expresarse en lenguaje sencillo
(sin codigos), indicar el problema con precision, y sugerir una solucion
constructivamente.

**Ejemplos de cumplimiento**:
- "La contrasena debe tener al menos 8 caracteres" (vs "Error de validacion")
- "No encontramos resultados. Intenta con menos filtros o revisa la ortografia"
- Link directo a la solucion dentro del mensaje de error
- Codigo de error para soporte + explicacion humana

**Ejemplos de violacion**:
- "Error 403" sin explicacion
- "Algo salio mal" sin indicar que ni como resolver
- Mensajes tecnicos: "NullPointerException at line 247"

**Severidad cuando se viola**: Alta (bloquea al usuario, genera frustacion)

---

### H10: Ayuda y Documentacion

**Principio**: Aunque es mejor que el sistema pueda usarse sin documentacion,
puede ser necesario proporcionar ayuda. La informacion debe ser facil de buscar,
enfocada en la tarea del usuario, listar pasos concretos, y no ser demasiado extensa.

**Ejemplos de cumplimiento**:
- Centro de ayuda con busqueda
- Tooltips contextuales in-app
- Onboarding guiado para nuevos usuarios
- FAQ accesible desde cada seccion
- Chatbot de ayuda con respuestas rapidas

**Ejemplos de violacion**:
- Sin seccion de ayuda
- Documentacion solo en PDF externo de 200 paginas
- Tooltips con informacion obvia ("Nombre: ingrese su nombre")

**Severidad cuando se viola**: Baja-Media (impacto principalmente en nuevos usuarios)


---

## 2. Heuristicas de Hassan Montero y Martin Fernandez (Yusef)

Marco heuristico alternativo desarrollado para contextos hispanohablantes,
con enfasis en la experiencia global y la arquitectura de informacion.
Particularmente relevante para sitios web y portales de contenido.

### Heuristicas del Modelo Hassan-Montero/Yusef

| # | Heuristica | Descripcion | Foco |
|---|-----------|-------------|------|
| 1 | **Generales** | Objetivos del sitio claros, look & feel coherente, actualizacion | Vision global |
| 2 | **Identidad e Informacion** | Identidad de la organizacion clara, datos de contacto, proteccion de datos | Confianza |
| 3 | **Lenguaje y Redaccion** | Lenguaje claro, conciso, familiar, sin errores | Comunicacion |
| 4 | **Rotulado** | Labels significativos, estandar, sin ambiguedad | Nomenclatura |
| 5 | **Estructura y Navegacion** | Estructura logica, navegacion eficiente, orientacion | Arquitectura |
| 6 | **Layout de la Pagina** | Distribucion clara, zonas de informacion diferenciadas | Visual |
| 7 | **Busqueda** | Motor de busqueda visible, efectivo, con ayudas | Encontrabilidad |
| 8 | **Elementos Multimedia** | Uso adecuado de imagenes, video, animaciones | Media |
| 9 | **Ayuda** | FAQ, mapa del sitio, ayuda contextual | Soporte |
| 10 | **Accesibilidad** | Cumplimiento WCAG, tamano de fuente, contraste, alt text | Inclusion |
| 11 | **Control y Retroalimentacion** | Usuario en control, feedback de acciones | Interaccion |

### Detalle de Heuristicas Clave

#### H-HM1: Aspectos Generales
- Los objetivos del sitio web son concretos y bien definidos?
- La estructura general esta orientada al usuario?
- El look & feel es coherente en todas las paginas?
- El sitio se actualiza periodicamente?

#### H-HM2: Identidad e Informacion
- Se muestra claramente la identidad de la organizacion en todas las paginas?
- Hay informacion de contacto visible (direccion, email, telefono)?
- Se informa sobre la politica de proteccion de datos?
- Hay mecanismos para contactar con la organizacion?

#### H-HM3: Lenguaje y Redaccion
- El lenguaje es claro, conciso y familiar para el usuario?
- Se evitan tecnicismos innecesarios?
- La redaccion esta libre de errores gramaticales y ortograficos?
- El tono es apropiado para la audiencia?

#### H-HM4: Rotulado
- Los labels de navegacion son significativos y descriptivos?
- Se usa un sistema de rotulado consistente?
- Los encabezados de pagina son informativos y claros?
- Se evitan rotulos ambiguos o excesivamente genericos?

#### H-HM5: Estructura y Navegacion
- La estructura de navegacion es clara y facilita al usuario moverse?
- Los enlaces estan claramente caracterizados como tales?
- Existe un mapa del sitio?
- Se informa al usuario de su ubicacion actual? (breadcrumbs)
- Los menus de navegacion son consistentes en todo el sitio?
- El usuario puede volver a la pagina de inicio facilmente?

#### H-HM6: Layout de la Pagina
- La distribucion de la pagina es clara y logica?
- Se diferencian claramente las zonas de navegacion, contenido y acciones?
- El peso visual corresponde a la importancia del contenido?
- Hay suficiente espacio en blanco para facilitar la lectura?

#### H-HM7: Busqueda
- Existe un motor de busqueda accesible desde todas las paginas?
- El sistema de busqueda es efectivo y muestra resultados relevantes?
- Se ofrecen sugerencias o ayudas para refinar busquedas?
- Los resultados se presentan de forma clara y util?

#### H-HM10: Accesibilidad
- El tamano de fuente es adecuado y modificable?
- El contraste entre texto y fondo es suficiente?
- Las imagenes tienen texto alternativo?
- El sitio funciona sin JavaScript?
- Se pueden usar todas las funciones con solo teclado?

### Diferencias con Nielsen

| Aspecto | Nielsen | Hassan-Montero/Yusef |
|---------|---------|---------------------|
| Enfoque | Principios universales de usabilidad | Evaluacion concreta de sitios web |
| Formato | 10 principios abstractos | 11 categorias con preguntas concretas |
| Evaluacion | Experto identifica violaciones | Checklist estructurado si/no |
| Contexto | Todo tipo de interfaz | Sitios web y portales |
| Nivel de detalle | Alto nivel, requiere interpretacion | Preguntas especificas, menos subjetivo |
| Accesibilidad | Mencion general | Categoria dedicada con criterios concretos |

### Cuando Usar Cada Uno

- **Nielsen**: Evaluacion de aplicaciones (web apps, mobile apps, desktop software)
- **Hassan-Montero**: Evaluacion de sitios web informativos, portales, e-commerce
- **Combinados**: Para productos hibridos (app + sitio marketing)


---

## 3. Cognitive Walkthrough (Recorrido Cognitivo)

### Descripcion
Metodo de evaluacion donde expertos recorren una secuencia de acciones que
un usuario tipico realizaria, evaluando si el diseno comunica adecuadamente
como proceder en cada paso.

### Preparacion

1. **Definir persona**: Quien es el usuario (experiencia, conocimiento)
2. **Definir tarea**: Que quiere lograr el usuario (objetivo concreto)
3. **Definir secuencia optima**: Los pasos "correctos" para completar la tarea
4. **Definir estado inicial**: Que sabe el usuario antes de empezar

### Preguntas por Paso

Para cada paso de la secuencia, el evaluador responde:

| # | Pregunta | Evalua |
|---|----------|--------|
| 1 | El usuario intentara lograr el efecto correcto? | Motivacion/Objetivo |
| 2 | El usuario notara que la accion correcta esta disponible? | Visibilidad |
| 3 | El usuario asociara la accion correcta con el efecto deseado? | Affordance |
| 4 | Si se realiza la accion correcta, el usuario vera que se hizo progreso? | Feedback |

### Documentacion de Hallazgos



### Ventajas y Limitaciones

| Ventajas | Limitaciones |
|----------|-------------|
| No requiere usuarios reales | Solo evalua tareas predefinidas |
| Rapido (2-4 horas por tarea) | No detecta problemas de satisfaccion |
| Encuentra problemas de learnability | Depende de la experticia del evaluador |
| Bueno para evaluar flujos nuevos | No evalua eficiencia (solo primer uso) |

---

## 4. A/B Testing Metodologico

### Proceso Completo

#### Paso 1: Formular Hipotesis


#### Paso 2: Calcular Tamano de Muestra

Formula para proporciones (tasa de conversion):



**Reglas rapidas**:
| Efecto Minimo Detectable | Conversion Base 5% | Conversion Base 10% |
|--------------------------|-------------------|---------------------|
| 10% relativo | ~30,000/variante | ~15,000/variante |
| 20% relativo | ~8,000/variante | ~4,000/variante |
| 50% relativo | ~1,500/variante | ~700/variante |

#### Paso 3: Configurar el Experimento

- **Control (A)**: Version actual sin cambios
- **Tratamiento (B)**: Version con el cambio hipotesis
- **Asignacion**: Aleatoria por usuario (no por sesion)
- **Segmentacion**: Misma distribucion demografica en ambos grupos
- **Duracion**: Minimo 2 ciclos completos de negocio (generalmente 2-4 semanas)
- **Guardrails**: Metricas que NO deben empeorar (ej: tasa de error, load time)

#### Paso 4: Analizar Resultados

| Resultado | Accion |
|-----------|--------|
| p-value < 0.05 y efecto positivo | Implementar variante ganadora |
| p-value < 0.05 y efecto negativo | Mantener control, aprender |
| p-value > 0.05 | No concluyente, extender o redisenar |
| Guardrail violado | Detener, investigar |

#### Errores Comunes (Pitfalls)

1. **Peeking**: Mirar resultados antes de alcanzar la muestra (infla falsos positivos)
2. **Multiple testing**: Probar muchas metricas sin correccion (Bonferroni)
3. **Simpson paradox**: Tendencia global vs segmentos (siempre segmentar)
4. **Novedad/Primacia**: Efecto temporal de lo "nuevo" que se desvanece
5. **Interaccion entre tests**: Correr tests simultaneos que interfieren
6. **Survivorship bias**: Solo medir usuarios que completan (no los que abandonan)


---

## 5. Evaluacion Basada en Analitica

### 5.1 Analisis de Embudos (Funnel Analysis)

Seguimiento paso a paso de un flujo critico:

```
Visita homepage     100% (10,000 usuarios)
      |
      v
Ve pagina producto   45% (4,500) --- 55% abandono: revisar CTA homepage
      |
      v
Agrega al carrito    12% (1,200) --- 73% abandono: revisar pagina producto
      |
      v
Inicia checkout       8% (800)   --- 33% abandono: revisar friccion carrito
      |
      v
Completa compra       4% (400)   --- 50% abandono: revisar checkout
```

**Accion**: Priorizar mejoras donde el drop-off es mayor Y mas facil de mejorar.

### 5.2 Heatmaps

| Tipo | Que Muestra | Uso Principal |
|------|-------------|---------------|
| Click heatmap | Donde hacen click | Identificar CTAs ignorados, clicks en no-clickeable |
| Scroll heatmap | Hasta donde scrollean | Priorizar contenido above-the-fold |
| Move heatmap | Donde mueven el mouse | Proxy de atencion visual (desktop) |
| Attention heatmap | Tiempo en cada zona | Identificar contenido que retiene atencion |

**Herramientas**: Hotjar, Microsoft Clarity (gratis), FullStory, Mouseflow

### 5.3 Session Replay

Grabaciones del comportamiento real del usuario:
- **Uso**: Entender por que los usuarios abandonan o se frustran
- **Senales de problemas**: Rage clicks, dead clicks, U-turns, exceso de scrolling
- **Muestra**: Revisar 20-30 sesiones por segmento/problema es suficiente
- **Privacidad**: Enmascarar datos personales, obtener consentimiento

### 5.4 Bounce Rate y Exit Pages

- **Bounce rate**: % que sale sin interactuar (landing pages: benchmark 40-60%)
- **Exit rate**: % que sale desde esa pagina (identifica "dead ends")
- **Time on page**: Complementar con scroll depth (mucho tiempo puede ser confusion)
- **Return rate**: Usuarios que vuelven = engagement positivo

### 5.5 Metricas de Engagement

| Metrica | Formula | Interpretacion |
|---------|---------|----------------|
| DAU/MAU ratio | Activos diarios / Activos mensuales | >20% = buen engagement |
| Stickiness | Dias de uso / Dias del periodo | >50% = producto "sticky" |
| Feature adoption | Usuarios usando feature / Total activos | >30% = feature exitosa |
| Depth of visit | Paginas/pantallas por sesion | Depende del tipo de producto |

---

## 6. Rubrica de Evaluacion para Prototipos Generados por IA

### Contexto
Con la emergencia de herramientas como Visily, Uizard, Mockflow y Websim.ai
(evaluadas en la bibliografia), se necesita un marco para evaluar la calidad
de los outputs generados por IA.

### Rubrica Completa

| Criterio | Peso | 1 (Deficiente) | 2 (Insuficiente) | 3 (Aceptable) | 4 (Bueno) | 5 (Excelente) |
|----------|------|-----------------|-------------------|----------------|------------|----------------|
| **Fidelidad al prompt** | 25% | No refleja el brief | Refleja menos del 50% | Refleja ideas principales | Captura >80% de requisitos | Interpreta y enriquece el brief |
| **Consistencia visual** | 20% | Sin coherencia de estilo | Parcialmente coherente | Estilo mayormente uniforme | Sistema visual claro | Design system completo y coherente |
| **Claridad funcional** | 20% | Proposito confuso | Algunas funciones entendibles | Funcionalidad principal clara | Flujo completo comprensible | Intuitivo sin explicacion |
| **Accesibilidad** | 15% | No considera | Solo texto legible | Contraste OK, labels basicos | WCAG A compliant | WCAG AA, responsive, inclusive |
| **Adaptabilidad** | 10% | Solo un tamano | 2 breakpoints | Responsive basico funcional | Multi-device completo | Adaptive + progressive enhancement |
| **Innovacion** | 10% | Copia generica | Approach convencional | Estandar bien ejecutado | Elementos creativos integrados | Solucion original y efectiva |

### Proceso de Evaluacion

1. **Evaluador**: Minimo 2 expertos UX evaluan independientemente
2. **Escenario**: Evaluar con un user story concreto en mente
3. **Interaccion**: Si es prototipo clickeable, recorrer el flujo principal
4. **Score**: Promedio ponderado, descartar si hay >2 puntos de diferencia entre evaluadores
5. **Accion**:
   - Score <2.5: Regenerar con prompt mejorado
   - Score 2.5-3.5: Refinar manualmente las areas debiles
   - Score 3.5-4.5: Ajustes menores, listo para testing con usuarios
   - Score >4.5: Excepcional, adaptar a design system y producir

---

## 7. Evaluacion de Accesibilidad

### 7.1 Proceso de Evaluacion WCAG

#### Fase 1: Testing Automatizado (cubre ~30-40% de criterios)
```bash
# Integrar en CI/CD
npx axe-core --include "main" --exclude ".decorative"
npx pa11y https://mi-sitio.com --standard WCAG2AA
lighthouse --accessibility --output json
```

#### Fase 2: Testing Manual con Checklist

| Criterio WCAG | Test Manual | Herramienta |
|---------------|-------------|-------------|
| 1.1.1 Non-text Content | Verificar alt text de todas las imagenes | Inspeccion manual |
| 1.3.1 Info and Relationships | Verificar estructura semantica (headings) | HeadingsMap extension |
| 1.4.3 Contrast (Minimum) | Verificar ratio 4.5:1 para texto normal | Colour Contrast Analyser |
| 2.1.1 Keyboard | Navegar toda la app solo con teclado | Tab, Enter, Escape, Arrows |
| 2.4.3 Focus Order | Verificar orden logico del foco | Tab through all elements |
| 2.4.7 Focus Visible | Verificar indicador de foco visible | Observar outline/ring |
| 3.3.2 Labels or Instructions | Todos los inputs con label asociado | Form audit |
| 4.1.2 Name, Role, Value | Verificar con screen reader | NVDA, VoiceOver |

#### Fase 3: Testing con Usuarios con Discapacidad
- Incluir al menos 1-2 usuarios con discapacidad visual
- Incluir al menos 1 usuario con discapacidad motora
- Observar uso real con tecnologias asistivas
- Documentar barreras no detectadas por testing automatizado

### 7.2 Niveles de Conformidad

| Nivel | Criterios | Obligatoriedad | Ejemplo |
|-------|-----------|----------------|---------|
| A | 30 criterios | Minimo legal en muchos paises | Alt text, acceso por teclado |
| AA | 20 criterios adicionales | Estandar recomendado (EU, US Section 508) | Contraste 4.5:1, resize text |
| AAA | 28 criterios adicionales | Aspiracional, no siempre posible | Contraste 7:1, sign language |

### 7.3 Reporte de Conformidad (VPAT)

Estructura de un Voluntary Product Accessibility Template:
1. **Alcance**: Que se evaluo (paginas, funcionalidades, estados)
2. **Metodologia**: Herramientas y proceso de evaluacion
3. **Resultados por criterio**: Supports / Partially Supports / Does Not Support
4. **Observaciones**: Detalles de issues y workarounds
5. **Roadmap**: Plan de remediacion con prioridades y timeline

---

## 8. Escalas de Severidad para Hallazgos

### Escala de Nielsen (0-4)

| Severidad | Descripcion | Accion | Impacto |
|-----------|-------------|--------|---------|
| 0 | No es un problema de usabilidad | Ignorar | Ninguno |
| 1 | Problema cosmetico | Resolver si hay tiempo | Minimo |
| 2 | Problema menor | Prioridad baja de resolucion | Afecta eficiencia |
| 3 | Problema mayor | Prioridad alta de resolucion | Bloquea tareas |
| 4 | Catastrofe de usabilidad | Resolver antes de lanzar | Impide uso |

### Priorizacion por Impacto-Frecuencia

```
              FRECUENCIA
              Alta    Media    Baja
         +--------+--------+--------+
    Alto | CRITICO| ALTO   | MEDIO  |
IMPACTO  |        |        |        |
   Medio | ALTO   | MEDIO  | BAJO   |
         |        |        |        |
    Bajo | MEDIO  | BAJO   | TRIVIAL|
         +--------+--------+--------+
```

---

## 9. Template de Reporte de Evaluacion

### Estructura Recomendada

```markdown
# Reporte de Evaluacion UX - [Producto]

## Informacion General
- Fecha: [fecha]
- Evaluadores: [nombres]
- Metodo: [heuristica/cognitive walkthrough/test usabilidad]
- Version evaluada: [v1.2.3]
- Alcance: [paginas/flujos evaluados]

## Resumen Ejecutivo
- Total hallazgos: [N]
- Criticos: [n] | Mayores: [n] | Menores: [n] | Cosmeticos: [n]
- Areas mas problematicas: [lista]
- SUS Score (si aplica): [score]

## Hallazgos Detallados

### [ID-001] Titulo del hallazgo
- **Severidad**: [0-4]
- **Heuristica violada**: [H#]
- **Ubicacion**: [pantalla/flujo]
- **Descripcion**: [que ocurre]
- **Evidencia**: [screenshot, video, cita de usuario]
- **Impacto**: [a quien afecta y como]
- **Recomendacion**: [solucion propuesta]
- **Esfuerzo estimado**: [bajo/medio/alto]

## Aspectos Positivos
- [Que funciona bien y por que]

## Recomendaciones Priorizadas
1. [Critico] Descripcion - Impacto esperado
2. [Mayor] Descripcion - Impacto esperado
3. ...

## Proximos Pasos
- [Plan de accion]
```
