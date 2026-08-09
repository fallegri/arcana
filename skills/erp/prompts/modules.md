# Modulos ERP - Estandar Oracle (10 Modulos)

## Filosofia

> Un sistema ERP es tan fuerte como la integracion entre sus modulos.
> Cada modulo resuelve un dominio funcional, pero el valor real esta
> en el flujo de datos entre ellos: una orden de venta dispara produccion,
> que consume inventario, que genera compras, que impacta contabilidad.

---

## 1. Finanzas / Contabilidad (Oracle Financials)

### Descripcion
Modulo central que registra TODAS las transacciones economicas de la empresa.
Incluye contabilidad general, cuentas por cobrar, cuentas por pagar, activos fijos,
gestion de tesoreria y presupuestos.

### Entidades Principales
- **Cuenta Contable**: codigo, nombre, tipo (activo/pasivo/patrimonio/ingreso/gasto), nivel, cuenta padre
- **Asiento Contable**: fecha, numero, descripcion, estado (borrador/aprobado/anulado)
- **Linea de Asiento**: cuenta_id, debe, haber, centro_costo, dimension_analitica
- **Periodo Contable**: anio, mes, estado (abierto/cerrado), fecha_cierre
- **Factura**: numero, tipo (venta/compra), cliente/proveedor, lineas, impuestos, total, estado
- **Pago/Cobro**: factura_id, metodo, monto, fecha, referencia_bancaria
- **Presupuesto**: centro_costo, periodo, monto_asignado, monto_ejecutado
- **Activo Fijo**: codigo, descripcion, fecha_adquisicion, valor_original, depreciacion_acumulada

### Operaciones Clave
1. Registro de asientos contables (manual y automatico)
2. Conciliacion bancaria automatica
3. Cierre mensual y anual
4. Calculo de depreciacion de activos fijos
5. Generacion de estados financieros (Balance, Resultados, Flujo de Efectivo)
6. Gestion de impuestos (IVA, retenciones, percepciones)
7. Control presupuestario (alerta cuando se excede el presupuesto)
8. Gestion de divisas y diferencias de cambio

### Reglas de Negocio Tipicas
- Partida doble: toda linea de asiento DEBE balancear (suma debe = suma haber)
- No se puede contabilizar en periodo cerrado
- Facturas requieren aprobacion antes de contabilizar
- Depreciacion se calcula automaticamente segun metodo configurado (lineal, acelerada)
- Retenciones de impuestos se aplican segun condicion fiscal del tercero
- Presupuesto puede ser indicativo o restrictivo (bloquea si se excede)

### Puntos de Integracion
- **Ventas**: genera facturas de venta y asientos de ingreso
- **Compras**: genera facturas de compra y asientos de gasto
- **Inventario**: valuacion de stock afecta cuentas contables
- **RRHH**: liquidacion de sueldos genera asientos de gasto
- **Produccion**: costos de fabricacion se imputan a centros de costo
- **BI**: reportes financieros consolidados

---

## 2. Compras / Procurement (Oracle Purchasing)

### Descripcion
Gestiona el ciclo completo de adquisiciones: desde la solicitud interna de compra
hasta la recepcion de mercaderia y el pago al proveedor. Incluye evaluacion y
calificacion de proveedores.

### Entidades Principales
- **Proveedor**: razon_social, CUIT/NIF, condicion_fiscal, contactos, cuentas_bancarias, calificacion
- **Solicitud de Compra**: solicitante, departamento, lineas (producto, cantidad, urgencia), estado
- **Orden de Compra**: proveedor, condiciones_pago, fecha_entrega, lineas, aprobaciones, estado
- **Cotizacion**: proveedor, solicitud_ref, precios, condiciones, vigencia
- **Recepcion**: orden_compra_id, fecha, lineas_recibidas, control_calidad, discrepancias
- **Evaluacion Proveedor**: criterios (precio, calidad, cumplimiento, servicio), puntaje

### Operaciones Clave
1. Solicitud de compra con workflow de aprobacion
2. Proceso de cotizacion (RFQ - Request for Quotation)
3. Comparativo de cotizaciones automatico
4. Generacion de orden de compra
5. Recepcion parcial/total con control de calidad
6. Matching 3-way (OC vs Recepcion vs Factura)
7. Evaluacion periodica de proveedores
8. Gestion de contratos marco y acuerdos de precio

### Reglas de Negocio Tipicas
- Compras superiores a umbral X requieren 3 cotizaciones minimo
- Aprobacion jerarquica segun monto (jefe, gerente, directorio)
- Lead time minimo por categoria de producto
- Proveedor con calificacion < 60% queda en observacion
- Factura no se paga si no hay matching aprobado
- Recepcion parcial genera nueva OC por el resto

### Puntos de Integracion
- **Inventario**: recepcion incrementa stock
- **Finanzas**: facturas de compra generan cuentas por pagar
- **Produccion**: MRP genera solicitudes de compra automaticas
- **SCM**: planificacion de abastecimiento
- **Proyectos**: compras imputadas a proyectos especificos

---

## 3. Ventas / Order Management (Oracle Order Management)

### Descripcion
Gestiona el ciclo de venta: desde la oportunidad comercial hasta la facturacion
y cobranza. Incluye gestion de precios, descuentos, comisiones y canales de venta.

### Entidades Principales
- **Cliente**: razon_social, CUIT/NIF, condicion_fiscal, limite_credito, condicion_pago, lista_precio
- **Oportunidad**: cliente, productos_interesados, probabilidad, valor_estimado, etapa
- **Pedido de Venta**: cliente, lineas (producto, cantidad, precio, descuento), condiciones, estado
- **Lista de Precios**: nombre, moneda, vigencia, lineas (producto, precio_unitario)
- **Nota de Credito**: factura_original, motivo, lineas, monto
- **Comision**: vendedor, pedido, porcentaje, monto_calculado, estado_pago

### Operaciones Clave
1. Registro de oportunidades y pipeline comercial
2. Configuracion de listas de precios por segmento/canal
3. Generacion de pedidos con validacion de credito
4. Aplicacion de descuentos (por volumen, por cliente, promocionales)
5. Despacho y generacion de remito/albaran
6. Facturacion automatica post-despacho
7. Gestion de devoluciones y notas de credito
8. Calculo de comisiones por vendedor

### Reglas de Negocio Tipicas
- No se puede vender si cliente excede limite de credito
- Descuento maximo sin aprobacion gerencial: X%
- Pedidos de exportacion requieren documentacion adicional
- Precio no puede ser menor al costo + margen minimo
- Devoluciones solo dentro de los N dias post-entrega
- Comision se liquida solo cuando el cliente paga

### Puntos de Integracion
- **Inventario**: reserva stock al confirmar pedido, deduce al despachar
- **Finanzas**: facturacion genera cuentas por cobrar e ingresos
- **Produccion**: pedidos de productos no stocados disparan fabricacion
- **CRM**: oportunidades alimentan pipeline de ventas
- **SCM**: planificacion de despacho y transporte

---

## 4. Inventario / Warehouse (Oracle Inventory)

### Descripcion
Control completo del stock: ubicaciones, movimientos, valuacion, conteos ciclicos,
reabastecimiento automatico. Incluye gestion de almacenes multiples y lotes/series.

### Entidades Principales
- **Producto/Articulo**: SKU, nombre, categoria, unidad_medida, tipo (stockeable/servicio/consumible)
- **Almacen**: codigo, nombre, ubicacion_fisica, tipo (materia_prima/producto_terminado/transito)
- **Ubicacion**: almacen, pasillo, estante, posicion, capacidad
- **Lote**: producto, numero_lote, fecha_produccion, fecha_vencimiento, estado
- **Movimiento**: producto, origen, destino, cantidad, tipo (entrada/salida/transferencia/ajuste)
- **Conteo Ciclico**: almacen, fecha, productos_contados, discrepancias, ajustes

### Operaciones Clave
1. Gestion de entradas (compras, produccion, devoluciones de clientes)
2. Gestion de salidas (ventas, consumo produccion, mermas)
3. Transferencias entre almacenes
4. Ajustes de inventario por diferencias
5. Conteos ciclicos planificados (ABC)
6. Calculo de punto de reorden y stock de seguridad
7. Valuacion de inventario (FIFO, LIFO, promedio ponderado, especifico)
8. Trazabilidad por lote y numero de serie

### Reglas de Negocio Tipicas
- No se puede despachar producto con stock insuficiente (salvo configuracion)
- Productos con vencimiento siguen FEFO (First Expired, First Out)
- Ajustes de inventario requieren aprobacion si superan umbral
- Stock minimo dispara solicitud de compra automatica
- Productos peligrosos tienen restricciones de ubicacion
- Transferencias entre almacenes generan documentacion de transito

### Puntos de Integracion
- **Compras**: recepciones incrementan stock
- **Ventas**: despachos decrementan stock, reservas bloquean disponibilidad
- **Produccion**: consumo de materias primas, ingreso de producto terminado
- **Finanzas**: valuacion de inventario impacta balance
- **SCM**: niveles de stock alimentan planificacion de abastecimiento

---

## 5. Produccion / Manufacturing (Oracle Manufacturing)

### Descripcion
Planificacion y control de la produccion: listas de materiales (BOM), rutas de fabricacion,
ordenes de produccion, MRP (Material Requirements Planning), control de piso de planta.

### Entidades Principales
- **Lista de Materiales (BOM)**: producto_terminado, version, lineas (componente, cantidad, merma)
- **Ruta de Fabricacion**: producto, operaciones ordenadas (centro_trabajo, tiempo_setup, tiempo_ciclo)
- **Centro de Trabajo**: nombre, capacidad_diaria, eficiencia, costo_hora
- **Orden de Produccion**: producto, cantidad, fecha_inicio, fecha_fin, estado, prioridad
- **Parte de Produccion**: orden, fecha, cantidad_buena, cantidad_defectuosa, tiempos_reales
- **Plan MRP**: producto, demanda_proyectada, stock_actual, ordenes_planificadas

### Operaciones Clave
1. Definicion de BOM multinivel (sub-ensambles)
2. Definicion de rutas de fabricacion con tiempos estandar
3. Explosion MRP (calculo de necesidades netas de materiales)
4. Programacion de produccion (scheduling)
5. Lanzamiento de ordenes de produccion
6. Reporte de avance en piso de planta (SFC - Shop Floor Control)
7. Control de calidad en proceso
8. Calculo de costos de produccion (materiales + MOD + CIF)

### Reglas de Negocio Tipicas
- MRP se ejecuta con horizonte de N semanas segun lead time
- Orden de produccion no se lanza sin disponibilidad de materiales
- Merma estandar se aplica al calcular necesidades (ej: 2% desperdicio)
- Centro de trabajo no puede exceder capacidad disponible (finita/infinita)
- Producto terminado no ingresa a stock sin control de calidad aprobado
- Costo de produccion = materiales directos + mano de obra directa + costos indirectos

### Puntos de Integracion
- **Inventario**: consumo de materias primas, ingreso de producto terminado
- **Compras**: MRP genera solicitudes de compra por materiales faltantes
- **Ventas**: pedidos de productos fabricados disparan ordenes de produccion
- **Finanzas**: costos de produccion se imputan a centros de costo
- **RRHH**: horas de mano de obra directa se registran para liquidacion
- **SCM**: planificacion de produccion se alinea con plan de abastecimiento

---

## 6. Recursos Humanos / RRHH (Oracle Human Resources)

### Descripcion
Gestion integral del capital humano: estructura organizacional, legajos de empleados,
liquidacion de sueldos, control de asistencia, capacitacion, evaluacion de desempeno.

### Entidades Principales
- **Empleado**: legajo, nombre, puesto, departamento, fecha_ingreso, estado (activo/licencia/baja)
- **Puesto**: nombre, nivel, banda_salarial, competencias_requeridas, departamento
- **Estructura Organizacional**: departamentos, areas, gerencias, jerarquia
- **Novedad de Nomina**: empleado, tipo (hora_extra, ausencia, bonificacion, descuento), periodo
- **Liquidacion**: empleado, periodo, conceptos (basico, antiguedad, extras, deducciones), neto
- **Evaluacion Desempeno**: empleado, periodo, objetivos, calificacion, plan_desarrollo

### Operaciones Clave
1. Gestion de legajos y documentacion laboral
2. Control de asistencia y ausentismo
3. Liquidacion de sueldos (mensual, quincenal)
4. Gestion de licencias (vacaciones, enfermedad, maternidad)
5. Evaluacion de desempeno periodica
6. Plan de capacitacion y desarrollo
7. Gestion de reclutamiento y seleccion
8. Calculo de costos laborales por centro de costo

### Reglas de Negocio Tipicas
- Jornada maxima segun legislacion laboral del pais
- Horas extra se pagan con recargo (50% dias habiles, 100% feriados)
- Vacaciones se calculan segun antiguedad
- Liquidacion incluye aportes obligatorios (jubilacion, obra social, sindicato)
- Evaluacion de desempeno condiciona aumentos y promociones
- Baja del empleado genera liquidacion final con indemnizacion si corresponde

### Puntos de Integracion
- **Finanzas**: liquidacion genera asientos contables de gasto
- **Produccion**: horas de MOD reportadas por centro de trabajo
- **Proyectos**: horas imputadas a proyectos especificos
- **BI**: indicadores de gestion de talento (rotacion, ausentismo, costo per capita)

---

## 7. CRM - Customer Relationship Management (Oracle CRM)

### Descripcion
Gestion de la relacion con clientes: pipeline de ventas, actividades comerciales,
servicio post-venta, campanas de marketing, satisfaccion del cliente.

### Entidades Principales
- **Contacto**: nombre, empresa, cargo, email, telefono, origen (web, referido, evento)
- **Cuenta**: empresa, industria, tamano, facturacion_anual, segmento
- **Oportunidad**: cuenta, contacto, valor, probabilidad, etapa, fecha_cierre_estimada
- **Actividad**: tipo (llamada, reunion, email, tarea), contacto, fecha, notas, resultado
- **Caso/Ticket**: cliente, asunto, prioridad, estado, SLA, resolucion
- **Campana**: nombre, tipo (email, evento, digital), audiencia, presupuesto, resultados

### Operaciones Clave
1. Gestion de contactos y cuentas (360 view del cliente)
2. Pipeline de oportunidades con etapas configurables
3. Registro de actividades comerciales
4. Servicio post-venta y gestion de tickets/casos
5. Automatizacion de campanas de marketing
6. Segmentacion de clientes (RFM, por valor, por industria)
7. Medicion de satisfaccion (NPS, CSAT, CES)
8. Forecasting de ventas basado en pipeline

### Reglas de Negocio Tipicas
- Oportunidad sin actividad en N dias se marca como "en riesgo"
- SLA de respuesta segun prioridad del caso (critico: 2h, alto: 8h, normal: 24h)
- Lead scoring automatico basado en interacciones
- Escalamiento automatico si SLA se va a incumplir
- Cliente con NPS < 7 requiere plan de retencion
- Oportunidad > USD X requiere aprobacion de gerencia comercial

### Puntos de Integracion
- **Ventas**: oportunidades cerradas se convierten en pedidos
- **Marketing**: campanas generan leads que entran al pipeline
- **Servicio**: tickets de post-venta vinculados al historial del cliente
- **BI**: dashboards de pipeline, conversion, satisfaccion
- **Finanzas**: valor de cliente (LTV) calculado con datos de facturacion

---

## 8. Proyectos / Project Management (Oracle Projects)

### Descripcion
Planificacion, ejecucion y control de proyectos: WBS (estructura de desglose),
cronogramas, asignacion de recursos, control de costos y facturacion por proyecto.

### Entidades Principales
- **Proyecto**: codigo, nombre, cliente, tipo (interno/externo), estado, presupuesto
- **WBS (Work Breakdown Structure)**: proyecto, tareas jerarquicas, responsables, fechas
- **Tarea**: nombre, WBS_padre, duracion_estimada, esfuerzo, estado, porcentaje_avance
- **Asignacion Recurso**: tarea, recurso (empleado/equipo), horas_asignadas, tarifa
- **Parte de Horas**: empleado, proyecto, tarea, fecha, horas, descripcion
- **Hito**: proyecto, nombre, fecha_planificada, fecha_real, entregable

### Operaciones Clave
1. Definicion de WBS y cronograma (Gantt)
2. Asignacion de recursos con control de disponibilidad
3. Registro de horas trabajadas (timesheets)
4. Control de costos vs presupuesto (EVM - Earned Value Management)
5. Seguimiento de hitos y entregables
6. Facturacion por proyecto (tiempo y materiales, precio fijo, hitos)
7. Gestion de riesgos del proyecto
8. Reportes de avance y desviaciones

### Reglas de Negocio Tipicas
- Recurso no puede asignarse a mas del 100% de su capacidad
- Horas se imputan al proyecto/tarea especifica para costeo
- Presupuesto tiene alerta al 80% y bloqueo al 100% (configurable)
- Facturacion segun tipo de contrato (T&M, fixed price, milestones)
- Proyecto no se cierra sin aprobacion de todos los hitos
- Desviacion de cronograma > 20% requiere re-planificacion formal

### Puntos de Integracion
- **RRHH**: disponibilidad de recursos, costo hora por rol
- **Finanzas**: costos de proyecto impactan contabilidad analitica
- **Compras**: adquisiciones imputadas a proyectos
- **CRM**: proyectos vinculados a oportunidades/contratos de clientes
- **BI**: indicadores de gestion de proyectos (SPI, CPI, EAC)

---

## 9. Supply Chain Management / SCM (Oracle SCM)

### Descripcion
Planificacion y gestion de la cadena de suministro de extremo a extremo:
demand planning, procurement planning, logistics, distribution, transportation.

### Entidades Principales
- **Plan de Demanda**: producto, periodo, demanda_pronosticada, metodo_forecast
- **Plan de Abastecimiento**: producto, proveedor, cantidad, fecha_necesidad, lead_time
- **Ruta de Distribucion**: origen, destino, transportista, tiempo_transito, costo
- **Envio/Embarque**: pedido, origen, destino, transportista, tracking, estado
- **Centro de Distribucion**: ubicacion, capacidad, cobertura_geografica
- **Acuerdo Logistico**: transportista, tarifas, SLA, penalidades

### Operaciones Clave
1. Forecast de demanda (series temporales, ML, consenso)
2. Planificacion de abastecimiento (DRP - Distribution Requirements Planning)
3. Optimizacion de rutas de distribucion
4. Gestion de transporte y fletes
5. Tracking de envios en tiempo real
6. Gestion de importaciones/exportaciones (comercio exterior)
7. Cross-docking y consolidacion de cargas
8. KPIs de cadena de suministro (fill rate, OTIF, lead time)

### Reglas de Negocio Tipicas
- Reabastecimiento automatico cuando stock < punto de reorden
- Lead time de proveedor se actualiza con promedio de ultimas N entregas
- Envio internacional requiere documentacion aduanera completa
- Transportista con OTIF < 90% se penaliza segun contrato
- Consolidacion de cargas cuando volumen < 80% del camion
- Forecast se ajusta mensualmente con datos reales (bias correction)

### Puntos de Integracion
- **Inventario**: niveles de stock alimentan planificacion
- **Compras**: plan de abastecimiento genera ordenes de compra
- **Ventas**: pedidos alimentan plan de distribucion
- **Produccion**: plan de produccion se alinea con forecast de demanda
- **Finanzas**: costos logisticos impactan margen por producto/cliente

---

## 10. Business Intelligence / Analytics (Oracle BI)

### Descripcion
Capa analitica transversal: extrae datos de todos los modulos, los transforma
y presenta en dashboards, reportes y alertas para la toma de decisiones.

### Entidades Principales
- **Data Warehouse**: tablas de hechos y dimensiones (star schema/snowflake)
- **ETL/Pipeline**: fuente, transformaciones, destino, frecuencia, estado
- **Dashboard**: nombre, audiencia, KPIs, visualizaciones, filtros
- **Reporte**: nombre, tipo (operativo/tactico/estrategico), periodicidad, destinatarios
- **Alerta/KPI**: metrica, umbral, condicion, destinatario, accion
- **Cubo OLAP**: dimensiones (tiempo, producto, cliente, region), medidas (ventas, costo, margen)

### Operaciones Clave
1. ETL desde modulos operacionales al data warehouse
2. Diseno de modelo dimensional (hechos y dimensiones)
3. Construccion de dashboards ejecutivos y operativos
4. Reportes automatizados con distribucion por email
5. Alertas por KPIs fuera de rango
6. Analisis ad-hoc (drill-down, slice & dice, pivot)
7. Forecasting y analisis predictivo
8. Self-service analytics para usuarios de negocio

### Reglas de Negocio Tipicas
- ETL se ejecuta en ventana nocturna para no impactar operaciones
- Datos sensibles (sueldos, datos personales) solo visibles segun rol
- Dashboards se refrescan cada N minutos segun criticidad
- KPIs tienen metas (target) definidas por la gerencia
- Reportes regulatorios se generan automaticamente en fecha de vencimiento
- Historial de datos se retiene por N anios segun normativa

### Puntos de Integracion
- **Todos los modulos**: BI extrae datos de Finanzas, Ventas, Compras, Inventario, Produccion, RRHH, CRM, Proyectos, SCM
- **Finanzas**: reportes financieros consolidados
- **Ventas**: analisis de pipeline, conversion, rentabilidad por cliente
- **Produccion**: OEE (Overall Equipment Effectiveness), eficiencia
- **RRHH**: indicadores de gestion de talento
- **SCM**: performance de cadena de suministro

---

## Mapa de Integracion entre Modulos

```
                    ┌─────────────┐
                    │     BI      │
                    │ (Analytics) │
                    └──────┬──────┘
                           │ extrae datos de todos
          ┌────────────────┼────────────────┐
          │                │                │
   ┌──────┴──────┐  ┌─────┴─────┐  ┌──────┴──────┐
   │  Finanzas   │  │   RRHH    │  │  Proyectos  │
   │(Contabilidad│  │(Nomina,   │  │(WBS, Costos)│
   │ AP/AR)      │  │Asistencia)│  │             │
   └──────┬──────┘  └─────┬─────┘  └──────┬──────┘
          │                │                │
   ┌──────┴──────┐  ┌─────┴─────┐  ┌──────┴──────┐
   │   Compras   │◄─┤Produccion │─►│ Inventario  │
   │(OC, Proveed)│  │(MRP, BOM) │  │(Stock, WMS) │
   └──────┬──────┘  └─────┬─────┘  └──────┬──────┘
          │                │                │
          │         ┌──────┴──────┐         │
          └────────►│   Ventas    │◄────────┘
                    │(Pedidos, Fx)│
                    └──────┬──────┘
                           │
                    ┌──────┴──────┐
                    │     CRM     │
                    │(Pipeline,   │
                    │ Servicio)   │
                    └──────┬──────┘
                           │
                    ┌──────┴──────┐
                    │     SCM     │
                    │(Logistica,  │
                    │ Transporte) │
                    └─────────────┘
```

## Flujos Criticos entre Modulos

### Procure-to-Pay (P2P)
Solicitud de Compra -> Cotizacion -> Orden de Compra -> Recepcion -> Factura Proveedor -> Pago

### Order-to-Cash (O2C)
Oportunidad -> Pedido de Venta -> Reserva Stock -> Despacho -> Factura Cliente -> Cobro

### Plan-to-Produce (P2P)
Forecast -> MRP -> Orden Produccion -> Consumo Materiales -> Producto Terminado -> Ingreso Stock

### Record-to-Report (R2R)
Transacciones Diarias -> Asientos Automaticos -> Cierre Mensual -> Estados Financieros -> Reportes BI
