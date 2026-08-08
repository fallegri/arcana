# Cuestionario de Elicitacion - CRM + Inteligencia Artificial

## Instrucciones de Uso

> Este cuestionario guia la conversacion con stakeholders para entender
> los requisitos de un proyecto CRM+IA. No es un formulario rigido:
> las respuestas a cada pregunta deben guiar cuales preguntas hacer despues.
> Priorizar profundidad sobre amplitud en las areas mas relevantes.

---

## 1. Gestion Actual de Clientes

### Objetivo
Entender el estado actual (AS-IS) de la gestion de relaciones con clientes.

### Preguntas

1. **Herramientas actuales**: Que herramientas usan hoy para gestionar clientes y ventas?
   (Excel, ERP, CRM anterior, email, cuadernos, WhatsApp, otro)

2. **Procesos de venta**: Como es su proceso de venta actual paso a paso, desde que
   identifican un posible cliente hasta que cierran la venta?

3. **Seguimiento de leads**: Como registran y hacen seguimiento de nuevos interesados?
   Quien es responsable? Con que frecuencia?

4. **Pain points principales**: Cuales son los 3 mayores problemas que enfrentan hoy
   en la gestion de clientes? (perdida de leads, falta de seguimiento, datos dispersos,
   falta de visibilidad, etc.)

5. **Equipo comercial**: Cuantas personas trabajan en ventas, marketing y servicio al
   cliente? Como se coordinan entre si?

6. **Ciclo de venta**: Cual es la duracion promedio de su ciclo de venta (desde primer
   contacto hasta cierre)? Cuantos clientes nuevos consiguen por mes?

---

## 2. Preparacion de Datos

### Objetivo
Evaluar la calidad, volumen y disponibilidad de datos para alimentar modelos de IA.

### Preguntas

1. **Volumen de datos**: Cuantos contactos/clientes tienen en su base actual?
   Cuantas interacciones (emails, llamadas, reuniones) registran por mes?

2. **Calidad percibida**: Del 1 al 10, que tan completos y actualizados consideran sus
   datos de clientes? Que campos suelen estar vacios o desactualizados?

3. **Fuentes de datos**: De donde provienen sus datos de clientes?
   (formularios web, eventos, referidos, compras directas, redes sociales, importaciones)

4. **Datos historicos**: Tienen datos historicos de ventas cerradas y perdidas?
   De cuantos meses/anos? Estan en formato digital accesible?

5. **Duplicados y consistencia**: Saben si tienen registros duplicados? Usan formatos
   consistentes para telefonos, emails, nombres de empresas?

6. **Datos de comportamiento**: Registran interacciones digitales? (visitas web,
   apertura de emails, descargas, uso de producto/servicio)

---

## 3. Objetivos de Negocio

### Objetivo
Identificar las metas estrategicas que el CRM+IA debe ayudar a alcanzar.

### Preguntas

1. **Prioridad principal**: Si el sistema pudiera resolver UN solo problema, cual seria?
   (adquirir mas clientes, retener los existentes, vender mas a los actuales, reducir
   costos de servicio, entender mejor al cliente)

2. **Metricas actuales**: Conocen su tasa de conversion actual? Su tasa de churn?
   Su Customer Lifetime Value? Su costo de adquisicion?

3. **Objetivos cuantificables**: Que mejora porcentual esperan en sus KPIs principales?
   En que plazo? (Ej: "aumentar conversion 20% en 12 meses")

4. **Crecimiento esperado**: Cual es su plan de crecimiento para los proximos 2-3 anos?
   (duplicar clientes, expandir mercados, nuevos productos/servicios)

5. **Retencion vs Adquisicion**: Que es mas importante ahora: conseguir clientes nuevos
   o retener y desarrollar los actuales? Por que?

6. **Competencia**: Que hacen sus competidores en gestion de clientes que ustedes no?
   Que ventaja competitiva buscan con este proyecto?

---

## 4. Expectativas y Alcance de IA

### Objetivo
Alinear expectativas sobre lo que la IA puede y no puede hacer en su contexto.

### Preguntas

1. **Conocimiento previo**: Que entienden por "inteligencia artificial aplicada a CRM"?
   Han visto demos o casos de uso que les interesen?

2. **Capacidades deseadas**: De las siguientes capacidades, cuales priorizan?
   - [ ] Lead scoring automatico (predecir que leads van a comprar)
   - [ ] Segmentacion inteligente de clientes
   - [ ] Prediccion de abandono (churn)
   - [ ] Recomendaciones de productos/servicios
   - [ ] Chatbot para atencion al cliente
   - [ ] Analisis de sentimiento (social media, tickets)
   - [ ] Optimizacion de campanas de marketing
   - [ ] Prediccion de demanda/forecast de ventas

3. **Nivel de automatizacion**: Prefieren que la IA sugiera y el humano decida,
   o que la IA ejecute automaticamente? Para que procesos?

4. **Timeline realista**: Cuando esperan ver resultados tangibles de la IA?
   (Referencia: modelos basicos 2-4 meses, avanzados 6-12 meses)

5. **Experiencia previa**: Han implementado alguna solucion de IA o ML antes?
   Cual fue el resultado? Que aprendieron?

6. **Confianza en la IA**: El equipo comercial confiaria en un score generado por
   IA para priorizar su tiempo? Que necesitarian para confiar?

---

## 5. Requisitos de Integracion

### Objetivo
Mapear el ecosistema tecnologico actual y las integraciones necesarias.

### Preguntas

1. **Sistemas actuales**: Que sistemas usan hoy que deben integrarse con el CRM?
   (ERP, contabilidad, email marketing, telefonia, e-commerce, helpdesk, BI)

2. **Flujos de datos criticos**: Que datos deben fluir entre el CRM y otros sistemas?
   En que direccion? Con que frecuencia? (tiempo real, diario, batch)

3. **Email y calendario**: Que proveedor de email usan? (Google Workspace, Microsoft 365,
   otro) Necesitan sincronizacion de calendario y contactos?

4. **Canales de comunicacion**: Por que canales se comunican con clientes?
   (email, telefono, WhatsApp, chat web, redes sociales, presencial)
   Cuales deben quedar registrados en el CRM?

5. **Sitio web/e-commerce**: Tienen sitio web con formularios? Tienda online?
   Necesitan tracking de comportamiento web vinculado al CRM?

6. **APIs y capacidad tecnica**: Tienen equipo tecnico interno que pueda mantener
   integraciones? O necesitan que todo sea low-code/nativo?

---

## 6. Cumplimiento y Privacidad

### Objetivo
Identificar requisitos regulatorios y de proteccion de datos.

### Preguntas

1. **Regulacion aplicable**: En que paises/regiones operan? Estan sujetos a GDPR,
   LGPD, CCPA, Habeas Data, u otra regulacion de proteccion de datos?

2. **Consentimiento**: Como obtienen y registran el consentimiento de clientes para
   uso de sus datos? Tienen mecanismos de opt-in/opt-out?

3. **Datos sensibles**: Manejan datos sensibles de clientes? (salud, financieros,
   menores de edad, orientacion politica/religiosa)

4. **Derecho al olvido**: Tienen procesos para atender solicitudes de eliminacion
   de datos personales? Como manejan la retencion de datos?

5. **Transferencia internacional**: Almacenan o procesan datos en otros paises?
   Tienen restricciones sobre donde pueden residir los datos?

6. **Seguridad**: Que medidas de seguridad tienen actualmente? (encriptacion,
   control de acceso, auditorias, backups, plan de respuesta a incidentes)

---

## 7. Presupuesto y Timeline

### Objetivo
Establecer restricciones financieras y temporales del proyecto.

### Preguntas

1. **Presupuesto disponible**: Cual es el rango de inversion que pueden comprometer?
   (incluir licencias, implementacion, training, y soporte anual)

2. **Modelo de pago preferido**: Prefieren pago mensual (SaaS/OpEx) o licencia
   perpetua con mantenimiento (CapEx)?

3. **Urgencia**: Hay alguna fecha limite o evento que marque cuando necesitan el
   sistema operativo? (lanzamiento de producto, temporada alta, cierre fiscal)

4. **ROI esperado**: En cuanto tiempo esperan recuperar la inversion?
   Que indicador usarian para medir el retorno?

5. **Fases vs Big Bang**: Prefieren implementar todo de una vez o en fases
   incrementales? Que funcionalidades serian la primera fase?

---

## Guia de Priorizacion de Preguntas

### Si el cliente es una STARTUP:
Priorizar: Seccion 1 (procesos actuales), Seccion 3 (objetivos), Seccion 7 (budget)
Simplificar: Seccion 2 (probablemente pocos datos), Seccion 6 (compliance basico)

### Si el cliente es una PYME en crecimiento:
Priorizar: Seccion 2 (datos), Seccion 4 (expectativas IA), Seccion 5 (integraciones)
Profundizar: Seccion 3 con metricas concretas

### Si el cliente es una EMPRESA GRANDE:
Priorizar: Seccion 5 (integraciones complejas), Seccion 6 (compliance critico), Seccion 2 (datos legacy)
Profundizar: Seccion 4 con equipo de data science involucrado

### Si el proyecto es de REEMPLAZO de CRM:
Agregar: Por que cambian? Que les falta? Migracion de datos e historicos?
Priorizar: Seccion 2 (migracion), Seccion 5 (replicar integraciones)

### Si el foco es RETENCION/CHURN:
Profundizar: Seccion 2 (datos historicos de bajas), Seccion 3 (metricas de churn)
Agregar: Razones de baja actuales? Procesos de retencion existentes?
