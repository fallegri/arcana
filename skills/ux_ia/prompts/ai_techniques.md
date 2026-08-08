# Tecnicas de IA Aplicadas a la Experiencia de Usuario

## Filosofia

> La IA en UX debe ser invisible para el usuario y poderosa para el equipo
> de diseno. Su proposito no es reemplazar la creatividad humana sino
> amplificar la capacidad de comprender, anticipar y adaptarse a las
> necesidades del usuario en tiempo real.

---

## 1. Motores de Personalizacion

### Descripcion
Sistemas que adaptan contenido, layout, navegacion y recomendaciones
en funcion del comportamiento, preferencias y contexto del usuario individual.

### Tipos de Personalizacion

| Tipo | Descripcion | Ejemplo | Datos Requeridos |
|------|-------------|---------|------------------|
| Contenido | Mostrar informacion relevante | News feed personalizado | Historial de lectura, intereses |
| Layout | Adaptar estructura visual | Dashboard con widgets priorizados | Patrones de uso, clicks |
| Producto | Recomendar items | "Tambien te puede interesar..." | Compras, vistas, ratings |
| Navegacion | Adaptar menus y atajos | Accesos directos a features frecuentes | Frecuencia de uso por feature |
| Comunicacion | Personalizar mensajes | Emails con contenido adaptado | Engagement previo, preferencias |

### Algoritmos Principales

#### Filtrado Colaborativo
- **User-based**: Usuarios similares recomiendan items mutuamente
- **Item-based**: Items similares (por patrones de consumo) se recomiendan juntos
- **Matrix Factorization (SVD, ALS)**: Descompone la matriz user-item en factores latentes
- **Ventajas**: No necesita metadata del contenido
- **Limitaciones**: Cold-start problem, necesita volumen de datos

#### Filtrado Basado en Contenido
- Analiza atributos de items que el usuario ha consumido
- TF-IDF, Word2Vec, o embeddings para similitud de contenido
- **Ventajas**: Funciona con pocos usuarios, explicable
- **Limitaciones**: Burbuja de filtro (no descubre cosas nuevas)

#### Sistemas Hibridos
- Combinan colaborativo + contenido + reglas de negocio
- Pesos adaptativos segun disponibilidad de datos
- Resuelven cold-start con content-based, luego transicionan a colaborativo

### Complejidad de Implementacion
**Alta** - Requiere infraestructura de datos en tiempo real, pipeline de ML,
A/B testing continuo. Tiempo: 3-6 meses para v1 funcional.

### Consideraciones Eticas
- **Burbuja de filtro**: Limitar la exposicion a solo contenido "seguro" empobrece la experiencia
- **Transparencia**: El usuario debe saber que el contenido esta personalizado
- **Control**: Ofrecer opciones para ajustar o desactivar personalizacion
- **Sesgo**: Los modelos pueden amplificar sesgos existentes en los datos
- **Privacidad**: Minimizar datos recolectados, anonimizar cuando sea posible

---

## 2. A/B Testing Automatizado y Multi-Armed Bandits

### Descripcion
Evolucion del A/B testing clasico que usa algoritmos de IA para optimizar
automaticamente la asignacion de trafico, reduciendo el costo de oportunidad
de mostrar variantes perdedoras.

### A/B Testing Clasico vs Bandits

| Aspecto | A/B Test Clasico | Multi-Armed Bandit |
|---------|------------------|-------------------|
| Asignacion de trafico | 50/50 fija | Dinamica (favorece ganador) |
| Duracion | Fija (2-4 semanas) | Continua o auto-terminacion |
| Costo de oportunidad | Alto (50% ve variante inferior) | Bajo (converge al mejor) |
| Validez estadistica | Alta (p-value, intervalos) | Bayesiana (probabilidad de ser mejor) |
| Mejor para | Decisiones grandes, irreversibles | Optimizacion continua |

### Algoritmos de Bandits

#### Epsilon-Greedy
- Explota la mejor variante (1-epsilon)% del tiempo
- Explora aleatoriamente epsilon% del tiempo
- Tipico: epsilon = 0.1 (10% exploracion)
- **Pros**: Simple de implementar
- **Contras**: Exploracion no inteligente, epsilon fijo

#### Thompson Sampling
- Asigna probabilidad Bayesiana a cada variante
- Samplea de la distribucion posterior para decidir
- Naturalmente balancea exploracion/explotacion
- **Pros**: Optimo en practica, converge rapido
- **Contras**: Mas complejo de implementar, requiere priors

```python
import numpy as np

class ThompsonSampling:
    def __init__(self, n_variants):
        # Beta(1,1) = prior uniforme
        self.alpha = np.ones(n_variants)  # exitos + 1
        self.beta = np.ones(n_variants)   # fracasos + 1
    
    def select_variant(self):
        """Samplea de posterior Beta para cada variante."""
        samples = [np.random.beta(a, b) for a, b in zip(self.alpha, self.beta)]
        return np.argmax(samples)
    
    def update(self, variant, reward):
        """Actualiza posterior con resultado observado."""
        if reward:
            self.alpha[variant] += 1
        else:
            self.beta[variant] += 1
    
    def get_probabilities(self):
        """Probabilidad de ser la mejor variante (via simulacion)."""
        n_simulations = 10000
        wins = np.zeros(len(self.alpha))
        for _ in range(n_simulations):
            samples = [np.random.beta(a, b) for a, b in zip(self.alpha, self.beta)]
            wins[np.argmax(samples)] += 1
        return wins / n_simulations
```

#### Upper Confidence Bound (UCB)
- Selecciona la variante con mayor limite superior de confianza
- UCB = media_observada + sqrt(2 * ln(N) / n_i)
- Favorece variantes poco exploradas (alta incertidumbre)
- **Pros**: Determinista, garantias teoricas
- **Contras**: Menos adaptable que Thompson

### Complejidad de Implementacion
**Media** - Requiere tracking de eventos en tiempo real y un servicio de asignacion.
Librerias: Vowpal Wabbit, MOABandit, implementacion custom con Redis.

### Consideraciones Eticas
- **Sesgo de supervivencia**: Variantes para minorias pueden perder por volumen
- **Transparencia**: Informar que se estan probando variantes
- **Equidad**: No personalizar precios ni condiciones discriminatoriamente
- **Consentimiento**: GDPR requiere consentimiento para algunos tipos de testing

---

## 3. Interfaces Predictivas

### Descripcion
Interfaces que anticipan las acciones o necesidades del usuario antes de
que las exprese, reduciendo friccion y acelerando la interaccion.

### 3.1 Autocompletado Inteligente

| Nivel | Tecnica | Ejemplo |
|-------|---------|---------|
| Basico | Prefijo matching | Buscar "cam" muestra "camisa", "camiseta" |
| Intermedio | Fuzzy matching + frecuencia | Tolera errores, prioriza populares |
| Avanzado | Contextual (historial + perfil) | Muestra resultados relevantes al usuario |
| IA | Generativo (LLM-based) | Completa frases, sugiere queries completas |

**Implementacion**:
- Trie o inverted index para baja latencia (<50ms)
- Elasticsearch/Algolia para busqueda avanzada
- Modelo de lenguaje fino-tuneado para sugerencias contextuales
- Metricas: CTR en sugerencias, keystroke savings ratio

### 3.2 Smart Defaults

Valores predeterminados basados en contexto:
- **Geolocalizacion**: Pais, idioma, moneda, zona horaria
- **Dispositivo**: Layout mobile vs desktop, input methods
- **Historial**: Ultima seleccion, preferencia mas frecuente
- **Perfil**: Rol, plan, configuracion previa
- **Temporal**: Rango de fechas logico, hora del dia

### 3.3 Busqueda Predictiva

- Query suggestions basadas en tendencias y perfil
- Search-as-you-type con resultados en tiempo real
- Zero-state search: resultados antes de escribir (recientes, populares, recomendados)
- Correccion ortografica: "Did you mean...?"
- Busqueda por voz con NLU (Natural Language Understanding)

### Complejidad de Implementacion
**Media-Baja** para autocompletado basico, **Alta** para sistemas generativos
con contexto de usuario. Latencia critica: <100ms para percepcion instantanea.

### Consideraciones Eticas
- **Sesgo en sugerencias**: Pueden reforzar estereotipos
- **Privacidad**: Autocompletado basado en historial expone datos sensibles
- **Autonomia**: No forzar al usuario hacia opciones "predichas"
- **Transparencia**: Indicar cuando una sugerencia es personalizada

---

## 4. Herramientas de Prototipado con IA

### Descripcion
Herramientas que generan interfaces visuales (wireframes, mockups, prototipos)
a partir de descripciones textuales, sketches, o parametros de diseno,
acelerando dramaticamente la fase de ideacion.

### Herramientas Evaluadas (segun bibliografia)

| Herramienta | Tipo | Fortalezas | Limitaciones |
|-------------|------|------------|--------------|
| **Visily** | Prompt-to-design | Genera mockups realistas desde texto, buena fidelidad visual | Opciones de personalizacion limitadas, puede no respetar brand |
| **Uizard** | Multi-modal (texto, sketch, screenshot) | Convierte sketches a wireframes, genera desde screenshots | Componentes genericos, poco control fino |
| **Mockflow** | Template-based + IA | Gran libreria de componentes, colaboracion | IA limitada a sugerencias, menos generativo |
| **Websim.ai** | Generacion completa de sitios | Genera HTML/CSS/JS funcional desde prompts | Calidad variable, no produce design systems |

### Capacidades Comunes
- Text-to-wireframe: Descripcion textual genera layout
- Image-to-code: Captura de pantalla o sketch genera codigo
- Component suggestion: IA sugiere componentes apropiados
- Layout optimization: Reorganiza elementos segun best practices
- Content generation: Texto, imagenes y datos placeholder contextuales

### Proceso Recomendado con IA

```
1. Brief textual detallado
   (tipo de app, audiencia, funcionalidad principal, referentes visuales)
   
2. Generacion de multiples variantes (3-5)
   (explorar diferentes layouts y enfoques)

3. Evaluacion humana de variantes
   (criterios: fidelidad al brief, claridad, usabilidad percibida)
   
4. Refinamiento iterativo del mejor candidato
   (ajustes manuales + regeneracion parcial)
   
5. Adaptacion al design system existente
   (reemplazar componentes genericos por propios)
   
6. Validacion con usuarios
   (test de usabilidad sobre el prototipo refinado)
```

### Rubrica de Evaluacion para Prototipos Generados por IA

| Criterio | Peso | 1 (Deficiente) | 3 (Aceptable) | 5 (Excelente) |
|----------|------|-----------------|----------------|----------------|
| Fidelidad al prompt | 25% | No refleja la descripcion | Refleja parcialmente | Captura todos los requisitos |
| Consistencia visual | 20% | Estilos inconsistentes | Mayormente consistente | Sistema visual coherente |
| Claridad funcional | 20% | Proposito confuso | Funcionalidad entendible | Flujo intuitivo |
| Accesibilidad | 15% | No considera | Contraste basico ok | WCAG AA compliant |
| Adaptabilidad | 10% | Solo un breakpoint | Responsive basico | Multi-dispositivo completo |
| Innovacion | 10% | Copia generica | Approach estandar | Solucion creativa al problema |

### Complejidad de Implementacion
**Baja** - Son herramientas SaaS listas para usar. La complejidad esta en
integrar sus outputs al workflow de diseno existente y mantener consistencia
con el design system del proyecto.

### Consideraciones Eticas
- **Propiedad intelectual**: Outputs pueden parecerse a disenos existentes
- **Homogenizacion**: Riesgo de que todos los disenos "se vean iguales"
- **Sesgo cultural**: Modelos entrenados mayoritariamente con disenos occidentales
- **Transparencia**: Comunicar al cliente que se uso IA en la generacion
- **Calidad**: No entregar output de IA sin revision y refinamiento humano

---

## 5. Analisis de Sentimiento para Feedback de Usuarios

### Descripcion
Procesamiento automatico de texto no estructurado (reviews, tickets, encuestas
NPS, redes sociales) para extraer sentimiento, temas y urgencia, permitiendo
priorizar mejoras UX basadas en datos cualitativos a escala.

### Fuentes de Feedback Analizables

| Fuente | Volumen Tipico | Riqueza | Sesgo Comun |
|--------|----------------|---------|-------------|
| App store reviews | Alto | Media | Extremos (1 y 5 estrellas) |
| Tickets de soporte | Medio-Alto | Alta | Negatividad (solo problemas) |
| Comentarios NPS | Medio | Media-Alta | Dependiente de la pregunta |
| Redes sociales | Alto | Baja-Media | Ruido, sarcasmo, trolls |
| Encuestas abiertas | Bajo-Medio | Alta | Sesgo de respuesta |
| User interviews (transcripcion) | Bajo | Muy Alta | Caro de generar |

### Pipeline de Analisis

```
[Recoleccion] -> [Preprocesamiento] -> [Clasificacion] -> [Extraccion] -> [Accion]

1. Recoleccion: APIs de app stores, integracion con Zendesk/Intercom, scraping
2. Preprocesamiento: Limpieza, idioma, deduplicacion, anonimizacion
3. Clasificacion: Sentimiento (pos/neg/neutro), urgencia, categoria UX
4. Extraccion: Temas, features mencionadas, pain points, sugerencias
5. Accion: Dashboard, alertas, priorizacion de backlog, respuestas automaticas
```

### Algoritmos y Herramientas

- **Reglas basicas**: Lexicon-based (VADER, AFINN) - rapido, baseline
- **ML clasico**: SVM, Naive Bayes con TF-IDF - buen balance
- **Deep Learning**: BERT, RoBERTa fine-tuned - mejor precision
- **LLMs**: GPT-4, Claude para analisis complejo y contexto
- **Topic modeling**: LDA, BERTopic para descubrir temas emergentes

### Metricas de Salida para UX

- Sentiment score por feature/area del producto
- Trending topics (positivos y negativos)
- Feature requests mas frecuentes
- Pain points por severidad e impacto
- Comparacion temporal (mejora/deterioro por release)

### Complejidad de Implementacion
**Media** - El analisis basico (lexicon) se implementa en dias. Fine-tuning
de modelos y pipeline completo requiere 1-2 meses. Herramientas SaaS
(MonkeyLearn, Brandwatch) aceleran el proceso.

### Consideraciones Eticas
- **Privacidad**: Anonimizar feedback antes de analizar, cumplir GDPR
- **Representatividad**: No todos los usuarios dejan feedback (silent majority)
- **Sesgo de negatividad**: El feedback negativo es mas facil de expresar
- **Contexto cultural**: Sarcasmo, ironia y expresiones locales afectan precision
- **Uso responsable**: No usar para identificar o penalizar usuarios individuales

---

## 6. IA para Accesibilidad

### Descripcion
Herramientas y tecnicas de IA que mejoran automaticamente la accesibilidad
de productos digitales, ayudando a cumplir estandares WCAG y a crear
experiencias inclusivas sin depender exclusivamente de auditoria manual.

### 6.1 Generacion Automatica de Alt-Text

**Tecnicas**:
- Image captioning (modelos vision-language: BLIP-2, GPT-4V, Claude Vision)
- Object detection + template: "Imagen de [objetos detectados] en [contexto]"
- Context-aware: Considera el contexto de la pagina para describir relevancia

**Calidad del alt-text generado**:
- Debe ser descriptivo, no decorativo ("Logo de la empresa" vs "imagen.png")
- Debe transmitir la funcion, no solo el contenido visual
- Longitud ideal: 1-2 oraciones para imagenes informativas
- Verificacion humana recomendada para contenido critico

### 6.2 Verificacion Automatica de Contraste

- **Herramientas**: axe-core, Pa11y, Lighthouse (integradas en CI/CD)
- **IA avanzada**: Sugerir paletas alternativas que mantengan branding y cumplan AA
- **Deteccion de texto sobre imagen**: IA identifica areas de bajo contraste
- **Auto-fix**: Ajuste automatico de opacidad de overlays

### 6.3 Analisis de Nivel de Lectura

- **Formulas clasicas**: Flesch-Kincaid, Gunning Fog, SMOG
- **IA**: Simplificacion automatica de textos complejos
- **Objetivo WCAG AAA**: Contenido comprensible para nivel de secundaria
- **Aplicacion**: Textos legales, instrucciones, mensajes de error

### 6.4 Optimizacion para Screen Reader

- **Testing automatizado**: Verificar que todos los elementos tienen labels
- **IA para ARIA**: Sugerir roles y propiedades ARIA faltantes
- **Orden de lectura**: Validar que el DOM order tiene sentido sin visual
- **Live regions**: Identificar contenido dinamico que necesita aria-live

### 6.5 Deteccion de Patrones Inaccesibles

| Patron Problematico | Deteccion IA | Solucion Sugerida |
|---------------------|-------------|-------------------|
| Click targets <44px | Computer vision | Aumentar area clickeable |
| Color como unico indicador | Analisis de paleta | Agregar iconos/texto |
| Videos sin subtitulos | Media analysis | Transcripcion automatica (Whisper) |
| Formularios sin labels | DOM analysis | Generar labels descriptivos |
| Timeouts sin aviso | Flow analysis | Agregar controles de tiempo |
| Animaciones excesivas | Motion detection | Respetar prefers-reduced-motion |

### Complejidad de Implementacion
**Baja-Media** - Herramientas automatizadas cubren 30-40% de issues WCAG.
La IA puede elevar al 50-60%. El restante requiere juicio humano experto.

### Consideraciones Eticas
- **No reemplaza testing con usuarios con discapacidad**: IA es complemento
- **Falsos positivos**: La automatizacion puede marcar cosas correctas como error
- **Falsos negativos**: No detecta problemas de comprension o contexto
- **Cumplimiento legal**: La automatizacion no garantiza compliance completo
- **Inclusion desde el diseno**: Accesibilidad no es un "fix" posterior

---

## 7. Diseno Conversacional (Chatbots y Asistentes Virtuales)

### Descripcion
Diseno de experiencias de usuario para interfaces conversacionales, incluyendo
chatbots de servicio, asistentes virtuales, y co-pilotos de IA integrados
en productos. Segun la bibliografia del sector bancario, los chatbots con IA
pueden reducir tiempos de respuesta en 60-80% y mejorar NPS en 15-25 puntos.

### Componentes del Diseno Conversacional

#### 7.1 Flujo de Dialogo

```
[Saludo/Trigger] -> [Clasificacion de Intent] -> [Extraccion de Entidades]
       |                      |                           |
       v                      v                           v
[Respuesta inicial]   [Routing a skill]          [Slot filling]
       |                      |                           |
       v                      v                           v
[Confirmacion]        [Ejecucion de accion]      [Aclaracion si ambiguo]
       |                      |                           |
       v                      v                           v
[Follow-up/Cierre]    [Respuesta + CTA]          [Re-pregunta]
```

#### 7.2 Clasificacion de Intents

- Modelo de NLU para mapear input del usuario a intenciones
- Jerarquia: Intent principal > Sub-intent > Entidades
- Manejo de ambiguedad: Preguntas de desambiguacion
- Fallback: Escalacion a humano cuando confidence < threshold

#### 7.3 Personalidad del Bot

| Dimension | Opciones | Impacto en UX |
|-----------|----------|---------------|
| Tono | Formal / Casual / Amigable | Matching con brand voice |
| Verbosidad | Conciso / Explicativo / Adaptativo | Depende del contexto |
| Proactividad | Reactivo / Sugerente / Anticipatorio | Balance info vs intrusividad |
| Empatia | Funcional / Empatico / Neutral | Depende del dominio (salud vs retail) |
| Humor | Sin humor / Sutil / Jugueton | Riesgo cultural, mejor ser cauto |

#### 7.4 Principios de Diseno Conversacional

1. **Transparencia**: El usuario siempre debe saber que habla con un bot
2. **Escalacion clara**: Path facil hacia un humano cuando el bot no puede resolver
3. **Persistencia de contexto**: Recordar lo dicho previamente en la conversacion
4. **Reparacion elegante**: Manejar malentendidos sin frustrar al usuario
5. **Brevedad**: Respuestas cortas y accionables (mensajes <60 palabras)
6. **Opciones explicitas**: Ofrecer botones/sugerencias ademas de texto libre
7. **Feedback de progreso**: Indicar que el bot esta "pensando" o "buscando"
8. **Cierre definido**: Confirmar que el problema se resolvio antes de cerrar

### Metricas de UX Conversacional

| Metrica | Descripcion | Objetivo |
|---------|-------------|----------|
| Tasa de resolucion | % conversaciones resueltas sin humano | >70% |
| CSAT conversacional | Satisfaccion post-chat (1-5) | >4.0 |
| Escalaciones | % que requiere agente humano | <30% |
| Tiempo de resolucion | Minutos promedio hasta solucion | <5 min |
| Tasa de abandono | % que deja la conversacion sin resolver | <20% |
| Intent coverage | % de intents cubiertos del total posible | >85% |
| Utterance coverage | % de inputs que el NLU clasifica correctamente | >90% |

### Complejidad de Implementacion
**Alta** - Un chatbot basico toma 2-4 semanas. Uno con NLU robusto, 
personalizacion y multi-idioma requiere 3-6 meses. Frameworks: Rasa, 
Dialogflow, Amazon Lex, o LLM-based (OpenAI, Claude).

### Consideraciones Eticas
- **Transparencia**: Nunca simular ser humano (regulacion EU AI Act)
- **Sesgo linguistico**: Entrenar con diversidad dialectal y cultural
- **Privacidad**: No almacenar datos sensibles de conversaciones
- **Accesibilidad**: Soporte screen reader, alternativa no-conversacional
- **Manipulacion**: No usar tecnicas de persuasion oscura (dark patterns)
- **Alucinaciones**: Los LLMs pueden generar informacion incorrecta con confianza

---

## 8. UI Generativa (Interfaces Adaptativas con IA)

### Descripcion
Interfaces que se generan o adaptan dinamicamente usando IA, personalizando
layout, contenido y funcionalidad segun el usuario, contexto y objetivos.
Representa la convergencia entre personalizacion y generacion automatica de UI.

### Niveles de Adaptatividad

| Nivel | Descripcion | Ejemplo | Complejidad |
|-------|-------------|---------|-------------|
| 1. Configuracion | El usuario elige preferencias | Tema oscuro, idioma | Baja |
| 2. Responsivo | Se adapta al dispositivo | Breakpoints CSS | Baja |
| 3. Contextual | Se adapta al momento/lugar | Dashboard matutino vs vespertino | Media |
| 4. Comportamental | Se adapta al uso | Features frecuentes en primer plano | Media-Alta |
| 5. Predictivo | Anticipa necesidades | Pre-carga contenido probable | Alta |
| 6. Generativo | Genera UI nueva para el contexto | Layout unico por sesion | Muy Alta |

### Tecnicas de Generacion

- **Layout optimization**: Algoritmos geneticos o RL para optimizar disposicion
- **Component selection**: ML para elegir que componentes mostrar
- **Content prioritization**: Ranking de contenido por relevancia personal
- **Adaptive navigation**: Menus que se reorganizan por frecuencia de uso
- **Generative design**: LLMs que generan interfaces desde especificaciones

### Arquitectura de UI Adaptativa

```
[User Context] --> [Feature Store] --> [Ranking Model] --> [Layout Engine]
     |                                       |                    |
     v                                       v                    v
[Behavior logs]                     [Priority scores]    [Rendered UI]
[Device info]                       [Component list]     [A/B variant]
[Preferences]                       [Content ranked]     [Personalized]
[Time/Location]
```

### Complejidad de Implementacion
**Muy Alta** - Requiere arquitectura event-driven, feature store en tiempo real,
modelos de ranking, y sistema de rendering dinamico. Reservar para productos
con millones de usuarios donde la inversion se justifica.

### Consideraciones Eticas
- **Autonomia del usuario**: Siempre poder volver al layout "estandar"
- **Transparencia**: Indicar que la interfaz esta personalizada
- **Equidad**: No degradar experiencia para segmentos "menos valiosos"
- **Predecibilidad**: Cambios demasiado frecuentes generan desorientacion
- **Testing**: Mas dificil testear infinitas variantes, riesgo de bugs
- **Dark patterns**: No usar adaptatividad para manipular decisiones

---

## Matriz Resumen de Tecnicas IA-UX

| Tecnica | Complejidad | Impacto UX | Riesgo Etico | Madurez |
|---------|-------------|------------|--------------|---------|
| Personalizacion de contenido | Alta | Alto | Medio (burbuja) | Madura |
| A/B testing con bandits | Media | Medio | Bajo | Madura |
| Autocompletado predictivo | Media-Baja | Alto | Bajo | Madura |
| Prototipado con IA | Baja | Medio | Bajo | Emergente |
| Analisis de sentimiento | Media | Medio | Medio (privacidad) | Madura |
| Accesibilidad con IA | Baja-Media | Alto | Bajo | En crecimiento |
| Chatbots conversacionales | Alta | Alto | Alto (transparencia) | Madura |
| UI generativa | Muy Alta | Alto | Alto (autonomia) | Experimental |

---

## Recomendaciones de Adopcion por Madurez del Equipo

### Equipo sin experiencia en IA-UX (0-6 meses)
1. Implementar analytics y heatmaps (fundamentar decisiones con datos)
2. Usar herramientas de prototipado con IA (Visily/Uizard) para ideacion
3. Integrar testing de accesibilidad automatizado en CI/CD
4. A/B testing clasico para decisiones clave de diseno

### Equipo con experiencia intermedia (6-18 meses)
1. Personalización basica (contenido por segmento)
2. Analisis de sentimiento sobre feedback existente
3. Multi-armed bandits para optimizacion continua
4. Chatbot basico para FAQ y soporte nivel 1

### Equipo avanzado (18+ meses)
1. Personalizacion 1:1 con modelos propios
2. Interfaces adaptativas
3. NLU avanzado para chatbots multi-dominio
4. UI generativa para segmentos especificos
