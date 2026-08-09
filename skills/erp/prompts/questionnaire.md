# Cuestionario de Elicitacion ERP - Por Modulo

## Instrucciones de Uso

> Este cuestionario se activa cuando el usuario menciona un modulo ERP especifico.
> El Requirements Engineer debe hacer estas preguntas ANTES de generar cualquier
> especificacion. Las respuestas definen el alcance, las reglas de negocio,
> y las integraciones necesarias para ese modulo.

---

## 1. Finanzas / Contabilidad

### Preguntas Obligatorias
1. ¿En que pais/jurisdiccion opera la empresa? (determina plan de cuentas, impuestos, normativa)
2. ¿Cual es el regimen fiscal de la empresa? (monotributo, responsable inscripto, regimen general)
3. ¿Manejan multiples monedas? ¿Cuales? ¿Como gestionan las diferencias de cambio?
4. ¿Tienen centros de costo o contabilidad analitica? ¿Cual es la estructura?
5. ¿Cual es el proceso actual de cierre mensual? ¿Cuanto demora? ¿Que problemas tiene?
6. ¿Necesitan presupuesto por area/departamento? ¿Es indicativo o restrictivo?
7. ¿Que impuestos aplican? (IVA, retenciones, percepciones, ingresos brutos, ISR, etc.)
8. ¿Tienen obligaciones de facturacion electronica? ¿Con que organismo? (AFIP, SAT, SII, SUNAT)

### Preguntas de Integracion
- ¿Usan algun sistema contable actualmente? ¿Cual? ¿Hay datos historicos a migrar?
- ¿Se integran con bancos para conciliacion automatica?
- ¿Tienen auditorias externas periodicas? ¿Que informacion requieren?

---

## 2. Compras / Procurement

### Preguntas Obligatorias
1. ¿Cuantos proveedores activos tienen? ¿Que categorias de compra manejan?
2. ¿Tienen un proceso formal de aprobacion de compras? ¿Quien aprueba y hasta que monto?
3. ¿Hacen licitaciones o pedidos de cotizacion formales? ¿A partir de que monto?
4. ¿Manejan contratos marco o acuerdos de precio con proveedores?
5. ¿Como se reciben las mercancias? ¿Hay control de calidad en recepcion?
6. ¿Cual es el proceso de matching entre OC, recepcion y factura del proveedor?
7. ¿Evaluan proveedores periodicamente? ¿Con que criterios?
8. ¿Tienen compras recurrentes automatizables? (insumos de oficina, materias primas)

### Preguntas de Integracion
- ¿Las solicitudes de compra vienen de produccion (MRP), de usuarios, o ambos?
- ¿Los proveedores tienen portal para ver OC y subir facturas?
- ¿Hay integracion con marketplace de proveedores?

---

## 3. Ventas / Order Management

### Preguntas Obligatorias
1. ¿Cuales son sus canales de venta? (directa, distribuidores, e-commerce, telefonica)
2. ¿Manejan listas de precios diferenciadas? ¿Por que criterio? (volumen, cliente, region)
3. ¿Como gestionan los descuentos? ¿Quien puede autorizar descuentos y hasta cuanto?
4. ¿Tienen limite de credito por cliente? ¿Que pasa si se excede?
5. ¿Cual es el flujo de un pedido? (cotizacion -> pedido -> despacho -> factura -> cobro)
6. ¿Manejan devoluciones? ¿Cual es la politica? ¿Generan notas de credito?
7. ¿Tienen vendedores con comisiones? ¿Como se calculan?
8. ¿Venden productos, servicios, o ambos? ¿Hay productos configurables?

### Preguntas de Integracion
- ¿Tienen tienda online que deba integrarse?
- ¿Usan un CRM actualmente? ¿Cual?
- ¿Necesitan integracion con pasarelas de pago?

---

## 4. Inventario / Warehouse

### Preguntas Obligatorias
1. ¿Cuantos almacenes/depositos tienen? ¿Donde estan ubicados?
2. ¿Cuantos SKUs (productos) manejan? ¿En que rango de movimiento diario?
3. ¿Gestionan lotes, numeros de serie, o fechas de vencimiento?
4. ¿Cual es el metodo de valuacion de inventario? (FIFO, promedio ponderado, especifico)
5. ¿Tienen problemas de diferencias de inventario? ¿Hacen conteos ciclicos?
6. ¿Manejan productos con condiciones especiales? (frio, peligroso, voluminoso)
7. ¿Tienen proceso de picking y packing para despacho?
8. ¿Como determinan el punto de reorden y stock de seguridad actualmente?

### Preguntas de Integracion
- ¿Usan lectoras de codigo de barras o RFID?
- ¿El almacen tiene WMS (Warehouse Management System) independiente?
- ¿Hay transferencias entre almacenes? ¿Que documentacion requieren?

---

## 5. Produccion / Manufacturing

### Preguntas Obligatorias
1. ¿Que tipo de produccion realizan? (continua, por lotes, por pedido, mixta)
2. ¿Tienen listas de materiales (BOM) definidas? ¿Cuantos niveles de sub-ensamble?
3. ¿Cuantos productos terminados fabrican? ¿Cuantas materias primas gestionan?
4. ¿Tienen rutas de fabricacion con centros de trabajo definidos?
5. ¿Como planifican la produccion actualmente? ¿Usan MRP?
6. ¿Cuales son los principales cuellos de botella en produccion?
7. ¿Tienen control de calidad en proceso? ¿Que puntos de inspeccion?
8. ¿Como calculan el costo de produccion? (materiales, mano de obra, CIF)

### Preguntas de Integracion
- ¿Tienen maquinaria con sensores/IoT que reporten datos?
- ¿Manejan subcontratacion de operaciones (maquilas)?
- ¿Necesitan trazabilidad del producto terminado hasta las materias primas?

---

## 6. Recursos Humanos / RRHH

### Preguntas Obligatorias
1. ¿Cuantos empleados tiene la empresa? ¿En cuantas sedes/paises?
2. ¿Cual es la legislacion laboral aplicable? (pais, convenio colectivo)
3. ¿Como liquidan sueldos actualmente? ¿Con que frecuencia? (mensual, quincenal)
4. ¿Que tipos de novedad de nomina manejan? (horas extra, ausencias, bonificaciones)
5. ¿Tienen control de asistencia? ¿Con que tecnologia? (biometrico, tarjeta, app)
6. ¿Gestionan vacaciones, licencias y permisos? ¿Como es el proceso de aprobacion?
7. ¿Hacen evaluaciones de desempeno? ¿Con que metodologia? (OKR, 360, MBO)
8. ¿Tienen programas de capacitacion? ¿Necesitan trackear certificaciones?

### Preguntas de Integracion
- ¿Se integran con sistemas de la seguridad social / hacienda para aportes?
- ¿Tienen portal del empleado (autoservicio)?
- ¿Necesitan integracion con plataformas de reclutamiento (LinkedIn, portales)?

---

## 7. CRM (Customer Relationship Management)

### Preguntas Obligatorias
1. ¿Cuantos clientes activos tienen? ¿Como los segmentan?
2. ¿Cual es su proceso de venta? ¿Cuantas etapas tiene el pipeline?
3. ¿Tienen equipo de marketing? ¿Que tipo de campanas hacen? (email, eventos, digital)
4. ¿Brindan servicio post-venta? ¿Tienen SLAs de atencion definidos?
5. ¿Miden satisfaccion del cliente? ¿Con que metodologia? (NPS, CSAT, CES)
6. ¿Que informacion necesitan ver de cada cliente? (360 view)
7. ¿Tienen flujos de lead scoring o calificacion automatica de leads?
8. ¿Necesitan automatizacion de marketing? (nurturing, triggers, workflows)

### Preguntas de Integracion
- ¿Usan redes sociales como canal de atencion? ¿Cuales?
- ¿Necesitan integracion con telefonia (CTI) o chat?
- ¿Tienen un sitio web con formularios que generen leads?

---

## 8. Proyectos / Project Management

### Preguntas Obligatorias
1. ¿Que tipo de proyectos gestionan? (internos, para clientes, ambos)
2. ¿Cuantos proyectos simultaneos manejan tipicamente?
3. ¿Como facturan los proyectos? (precio fijo, tiempo y materiales, hitos)
4. ¿Necesitan control de horas por proyecto/tarea? (timesheets)
5. ¿Tienen metodologia de gestion? (PMI, Agile, hibrida)
6. ¿Necesitan gestion de recursos compartidos entre proyectos?
7. ¿Controlan presupuesto por proyecto? ¿Con que nivel de detalle?
8. ¿Necesitan reportes de rentabilidad por proyecto?

### Preguntas de Integracion
- ¿Usan alguna herramienta de proyectos actualmente? (Jira, MS Project, Asana)
- ¿Los costos de proyecto deben reflejarse en contabilidad analitica?
- ¿Tienen subcontratistas que imputen horas a sus proyectos?

---

## 9. Supply Chain Management (SCM)

### Preguntas Obligatorias
1. ¿Cual es la complejidad de su cadena de suministro? (local, nacional, internacional)
2. ¿Como pronostican la demanda actualmente? (experiencia, datos historicos, modelos)
3. ¿Gestionan su propia logistica o terciarizan? (operadores logisticos)
4. ¿Tienen problemas de desabastecimiento o sobrestock frecuentes?
5. ¿Manejan importaciones/exportaciones? ¿Con que regulaciones?
6. ¿Cuantos centros de distribucion tienen? ¿Como deciden desde donde despachar?
7. ¿Necesitan tracking de envios en tiempo real? ¿Para clientes o solo interno?
8. ¿Cuales son sus KPIs de cadena de suministro actuales? (OTIF, fill rate, lead time)

### Preguntas de Integracion
- ¿Tienen EDI con proveedores o clientes?
- ¿Necesitan integracion con operadores logisticos (APIs de tracking)?
- ¿Manejan cross-docking o consolidacion de cargas?

---

## 10. Business Intelligence / Analytics

### Preguntas Obligatorias
1. ¿Que reportes generan hoy manualmente que quisieran automatizar?
2. ¿Quienes son los consumidores de informacion? (directorio, gerentes, operativos)
3. ¿Que KPIs son criticos para su negocio? (los top 5)
4. ¿Necesitan informacion en tiempo real o basta con actualizacion diaria/semanal?
5. ¿Tienen requisitos de reportes regulatorios con fecha de vencimiento?
6. ¿Necesitan analisis predictivo o forecasting? ¿De que variables?
7. ¿Que herramientas de BI usan actualmente? (Excel, Power BI, Tableau, ninguna)
8. ¿Hay restricciones de visibilidad de informacion por rol? (sueldos, margen, etc.)

### Preguntas de Integracion
- ¿Necesitan consolidar datos de multiples fuentes (no solo el ERP)?
- ¿Hay un data warehouse existente o se construye desde cero?
- ¿Necesitan dashboards embebidos dentro del ERP o herramienta separada?

---

## Preguntas Transversales (Aplican a Todo Proyecto ERP)

### Migracion
1. ¿Que sistemas usan actualmente? ¿Cuantos anios de datos historicos hay?
2. ¿Los datos actuales estan limpios o hay duplicados/inconsistencias conocidas?
3. ¿Que datos son imprescindibles de migrar vs cuales se pueden dejar en el sistema viejo?

### Seguridad y Compliance
4. ¿Que normativas de proteccion de datos aplican? (GDPR, LGPD, habeas data local)
5. ¿Necesitan segregacion de funciones? (quien carga no aprueba, etc.)
6. ¿Hay requisitos de auditoria? ¿Necesitan log de todas las acciones?

### Integraciones Generales
7. ¿Con que sistemas externos necesitan integrarse? (bancos, gobierno, logistica, e-commerce)
8. ¿Tienen APIs existentes o todo es manual actualmente?

### Organizacional
9. ¿Cuantos usuarios tendria el sistema? ¿En cuantas sedes/paises?
10. ¿Cual es el nivel tecnico promedio de los usuarios? (alto, medio, bajo)
11. ¿Han tenido implementaciones de software fallidas antes? ¿Que salio mal?
12. ¿Quien seria el sponsor ejecutivo del proyecto? ¿Tiene disponibilidad real?
