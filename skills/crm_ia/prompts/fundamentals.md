# CRM - Fundamentos y Evolucion

## Filosofia

> Un CRM no es solo software: es una estrategia empresarial centrada en el cliente.
> La tecnologia habilita la estrategia, pero sin cultura customer-centric, el mejor
> CRM del mundo fracasa. El objetivo final es maximizar el valor de vida del cliente
> (CLV) a traves de relaciones personalizadas y sostenibles.

---

## 1. Definicion y Evolucion del CRM

### Que es CRM

Customer Relationship Management (Gestion de Relaciones con Clientes) es un enfoque
estrategico que combina procesos de negocio, tecnologia y personas para:
- Adquirir nuevos clientes de forma eficiente
- Retener y desarrollar clientes existentes
- Recuperar clientes perdidos
- Maximizar la rentabilidad de cada relacion comercial

### Generaciones del CRM

#### CRM I - Operacional (1990s)
- **Enfoque**: Automatizacion de procesos de ventas y servicio
- **Tecnologia**: Bases de datos relacionales, cliente-servidor
- **Funcionalidad**: Registro de contactos, seguimiento de oportunidades, helpdesk
- **Limitacion**: Datos aislados, sin capacidad analitica real
- **Ejemplos**: ACT!, GoldMine, primeros Siebel

#### CRM II - Analitico (2000s)
- **Enfoque**: Inteligencia de negocio sobre datos de clientes
- **Tecnologia**: Data warehousing, OLAP, reportes avanzados
- **Funcionalidad**: Segmentacion, analisis de rentabilidad, prediccion basica
- **Avance**: Uso de datos historicos para decisiones estrategicas
- **Ejemplos**: SAP CRM, Oracle CRM, Salesforce classic

#### CRM III - Colaborativo + IA (2015+)
- **Enfoque**: Experiencia omnicanal potenciada con inteligencia artificial
- **Tecnologia**: Cloud, ML, NLP, APIs abiertas, microservicios
- **Funcionalidad**: Prediccion de churn, lead scoring automatico, chatbots, personalizacion en tiempo real
- **Avance**: El sistema aprende y se adapta autonomamente
- **Ejemplos**: Salesforce Einstein, HubSpot AI, Zoho Zia, Microsoft Dynamics 365 AI

---

## 2. Modulos Core del CRM

### 2.1 Gestion de Ventas (Sales Force Automation - SFA)

**Objetivo**: Automatizar y optimizar el ciclo completo de ventas.

**Funcionalidades**:
- Pipeline de ventas con etapas configurables
- Scoring y priorizacion de leads
- Gestion de oportunidades con probabilidad de cierre
- Cotizaciones y propuestas comerciales
- Forecast de ventas (mensual, trimestral, anual)
- Asignacion automatica de territorios y cuentas
- Seguimiento de actividades (llamadas, emails, reuniones)

**Metricas Clave**:
- Tasa de conversion por etapa del pipeline
- Tiempo promedio de ciclo de venta
- Ticket promedio (average deal size)
- Win rate (tasa de cierre)
- Sales velocity (velocidad de ventas)

### 2.2 Automatizacion de Marketing

**Objetivo**: Gestionar campanas, nurturing de leads y atribucion de resultados.

**Funcionalidades**:
- Campanas multicanal (email, SMS, social, web)
- Lead nurturing con workflows automatizados
- Landing pages y formularios dinamicos
- A/B testing de contenidos y asuntos
- Atribucion multi-touch de conversiones
- Marketing por eventos y webinars
- Integracion con plataformas de ads (Google, Meta, LinkedIn)

**Metricas Clave**:
- Cost per Lead (CPL) y Cost per Acquisition (CPA)
- Marketing Qualified Leads (MQLs) generados
- Tasa de apertura y click (email)
- ROI por campana y canal
- Pipeline influenciado por marketing

### 2.3 Servicio al Cliente (Customer Service)

**Objetivo**: Gestionar incidencias, soporte y satisfaccion post-venta.

**Funcionalidades**:
- Sistema de tickets con SLAs configurables
- Base de conocimientos (knowledge base)
- Portal de autoservicio para clientes
- Routing inteligente de casos
- Escalamiento automatico por prioridad/tiempo
- Encuestas de satisfaccion (CSAT, NPS)
- Gestion de contratos de servicio y garantias

**Metricas Clave**:
- First Response Time (FRT)
- First Contact Resolution (FCR)
- Customer Satisfaction Score (CSAT)
- Net Promoter Score (NPS)
- Ticket backlog y tiempo medio de resolucion

### 2.4 Analitica y Business Intelligence

**Objetivo**: Transformar datos de clientes en insights accionables.

**Funcionalidades**:
- Dashboards ejecutivos en tiempo real
- Reportes ad-hoc con drill-down
- Analisis de cohortes de clientes
- Prediccion de tendencias (forecasting)
- Analisis de rentabilidad por cliente/segmento
- Customer journey mapping
- Alertas inteligentes sobre anomalias

**Metricas Clave**:
- Customer Lifetime Value (CLV)
- Customer Acquisition Cost (CAC)
- Ratio CLV/CAC (debe ser > 3:1)
- Tasa de retencion y churn rate
- Revenue por segmento

---

## 3. Modelo de Datos CRM

### 3.1 Entidades Principales

#### Contacto (Contact)
```
- id: UUID
- nombre: string
- apellido: string
- email: string (unico)
- telefono: string
- empresa_id: FK -> Cuenta
- cargo: string
- fuente_origen: enum (web, referido, evento, cold_call, social)
- estado: enum (nuevo, calificado, descalificado, cliente)
- fecha_creacion: datetime
- propietario_id: FK -> Usuario
- tags: list[string]
- campos_custom: JSON
```

#### Cuenta / Empresa (Account)
```
- id: UUID
- nombre: string
- industria: enum
- tamano: enum (startup, pyme, mediana, enterprise)
- ingresos_anuales: decimal
- numero_empleados: int
- sitio_web: string
- direccion: JSON (calle, ciudad, pais, cp)
- estado: enum (prospect, cliente, churned, partner)
- propietario_id: FK -> Usuario
- cuenta_padre_id: FK -> Cuenta (jerarquia corporativa)
```

#### Oportunidad (Opportunity)
```
- id: UUID
- nombre: string
- cuenta_id: FK -> Cuenta
- contacto_principal_id: FK -> Contacto
- monto: decimal
- moneda: string
- etapa: enum (prospecto, calificacion, propuesta, negociacion, cerrada_ganada, cerrada_perdida)
- probabilidad: int (0-100)
- fecha_cierre_estimada: date
- fuente: string
- competidores: list[string]
- motivo_perdida: string (nullable)
- propietario_id: FK -> Usuario
```

#### Campana (Campaign)
```
- id: UUID
- nombre: string
- tipo: enum (email, evento, webinar, ads, contenido, social)
- estado: enum (planificada, activa, pausada, completada)
- fecha_inicio: date
- fecha_fin: date
- presupuesto: decimal
- costo_real: decimal
- objetivo_leads: int
- leads_generados: int
- ingresos_atribuidos: decimal
```

#### Interaccion / Actividad (Activity)
```
- id: UUID
- tipo: enum (llamada, email, reunion, nota, tarea, evento)
- asunto: string
- descripcion: text
- fecha: datetime
- duracion_minutos: int
- contacto_id: FK -> Contacto
- oportunidad_id: FK -> Oportunidad (nullable)
- usuario_id: FK -> Usuario
- resultado: string
- proxima_accion: string
```

#### Nota (Note)
```
- id: UUID
- entidad_tipo: enum (contacto, cuenta, oportunidad)
- entidad_id: UUID
- contenido: text
- autor_id: FK -> Usuario
- fecha_creacion: datetime
- es_privada: bool
```

### 3.2 Relaciones Clave

```
Cuenta 1---N Contactos
Cuenta 1---N Oportunidades
Contacto N---N Oportunidades (roles: decisor, influencer, usuario, evaluador)
Campana 1---N Leads (miembros de campana)
Oportunidad 1---N Actividades
Contacto 1---N Actividades
Usuario 1---N Cuentas (propiedad/territorio)
```

---

## 4. KPIs Fundamentales del CRM

### Customer Lifetime Value (CLV)
```
CLV = (Valor Promedio de Compra) x (Frecuencia de Compra) x (Vida Media del Cliente)
CLV = Margen Bruto Promedio / Tasa de Churn
```
- **Benchmark**: CLV/CAC > 3:1 indica modelo sostenible
- **Uso**: Segmentacion de clientes, asignacion de presupuesto de retencion

### Churn Rate (Tasa de Abandono)
```
Churn Rate = (Clientes perdidos en periodo) / (Clientes al inicio del periodo) x 100
```
- **Benchmark SaaS B2B**: 5-7% anual es aceptable
- **Benchmark B2C**: 20-30% anual es comun en telecomunicaciones
- **Impacto**: Reducir churn 5% puede aumentar beneficios 25-95%

### Conversion Rate (Tasa de Conversion)
```
Conversion Rate = (Leads convertidos a clientes) / (Total leads) x 100
```
- **Por etapa**: Lead->MQL (15-25%), MQL->SQL (40-60%), SQL->Oportunidad (60-70%), Oportunidad->Cliente (20-35%)
- **Uso**: Identificar cuellos de botella en el pipeline

### Net Promoter Score (NPS)
```
NPS = % Promotores (9-10) - % Detractores (0-6)
```
- **Rango**: -100 a +100
- **Benchmark**: >50 es excelente, >70 es world-class
- **Frecuencia**: Medicion trimestral minimo

### Tasa de Retencion
```
Retencion = ((Clientes al final - Nuevos clientes) / Clientes al inicio) x 100
```
- **Relacion con churn**: Retencion = 100% - Churn Rate
- **Objetivo**: >90% para B2B, >70% para B2C

---

## 5. Tipos de CRM

### CRM Operacional
- **Foco**: Automatizacion de procesos front-office
- **Componentes**: SFA, Marketing Automation, Service Automation
- **Valor**: Eficiencia operativa, reduccion de tareas manuales
- **Usuarios principales**: Vendedores, agentes de servicio, marketers

### CRM Analitico
- **Foco**: Analisis de datos para decision estrategica
- **Componentes**: Data warehouse, OLAP, Data Mining, Reporting
- **Valor**: Segmentacion, prediccion, optimizacion de campanas
- **Usuarios principales**: Gerentes, analistas, C-level

### CRM Colaborativo
- **Foco**: Comunicacion y coordinacion multicanal
- **Componentes**: Portal de clientes, gestion de canales, social CRM
- **Valor**: Vision 360 del cliente, experiencia consistente
- **Usuarios principales**: Todos los puntos de contacto con el cliente

---

## 6. Integracion con Sistemas Empresariales

### CRM + ERP
- **Sincronizacion**: Clientes/cuentas, pedidos, facturas, inventario disponible
- **Beneficio**: Vendedor ve stock y precios en tiempo real
- **Patron**: Integracion bidireccional via API REST o middleware (MuleSoft, Dell Boomi)

### CRM + Email Marketing
- **Sincronizacion**: Contactos, listas, metricas de engagement
- **Beneficio**: Segmentacion basada en comportamiento de email
- **Herramientas**: Mailchimp, SendGrid, ActiveCampaign

### CRM + Social Media
- **Sincronizacion**: Perfiles sociales, menciones, interacciones
- **Beneficio**: Social selling, monitoreo de sentimiento, atencion en redes
- **Herramientas**: Hootsuite, Sprout Social, integraciones nativas

### CRM + Telefonia (CTI)
- **Sincronizacion**: Llamadas, grabaciones, disposiciones
- **Beneficio**: Screen pop con datos del cliente, click-to-call
- **Herramientas**: Twilio, RingCentral, Genesys

### CRM + Business Intelligence
- **Sincronizacion**: Datos historicos, metricas calculadas
- **Beneficio**: Dashboards ejecutivos con vision completa
- **Herramientas**: Power BI, Tableau, Looker

### CRM + E-commerce
- **Sincronizacion**: Ordenes, productos vistos, carritos abandonados
- **Beneficio**: Personalizacion, recovery campaigns, upsell automatizado
- **Herramientas**: Shopify, WooCommerce, Magento
