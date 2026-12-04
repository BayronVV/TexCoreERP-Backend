# Diagrama de clases de análisis (H07)

Los diagramas de casos de uso, de secuencia del flujo crítico y de despliegue están en [Diagramas UML](diagramas-uml.md).

Modelo de análisis **Interfaz (`<<boundary>>`) – Control (`<<control>>`) – Entidad (`<<entity>>`)** para todos los módulos de negocio de TexCore ERP, con su correspondencia verificada frente a las clases reales en React (Frontend) y Django / DRF (Backend).

Las clases «control» (por ejemplo, `ProductionController`) y los grupos de pantallas (por ejemplo, `EntryAdjustmentPages`) son nombres del modelo de análisis, no clases del código. La vista, el servicio o el modelo real que realiza cada una está en la [sección 4](#4-correspondencia-exacta-con-el-codigo-del-sistema).

---

## 1. Seguridad, Inventario y Compras

```mermaid
classDiagram
    class Login {
        <<boundary>>
    }
    class UsersPage {
        <<boundary>>
    }
    class InventoryPage {
        <<boundary>>
    }
    class OrdersPage {
        <<boundary>>
    }

    class AuthController {
        <<control>>
        +obtainToken()
        +refreshToken()
        +requestPasswordReset()
    }
    class SecurityController {
        <<control>>
        +hasPermission()
        +recordAccess()
        +logAudit()
    }
    class InventoryService {
        <<control>>
        +registerEntry()
        +createOutputOrder()
        +cancelOutputOrder()
    }
    class PurchasingService {
        <<control>>
        +createPurchaseOrder()
        +approvePurchaseOrder()
        +receiveMerchandise()
    }

    class CustomUser {
        <<entity>>
        +email
        +is_active
        +failed_login_attempts
    }
    class Role {
        <<entity>>
        +code
        +name
    }
    class Producto {
        <<entity>>
        +codigo
        +stock_actual
        +costo_promedio
    }
    class Movimiento {
        <<entity>>
        +tipo
        +cantidad
        +saldo_antes
        +saldo_despues
    }
    class OrdenCompra {
        <<entity>>
        +codigo
        +estado
    }

    Login --> AuthController
    UsersPage --> SecurityController
    InventoryPage --> InventoryService
    OrdersPage --> PurchasingService

    AuthController --> CustomUser
    SecurityController --> CustomUser
    SecurityController --> Role
    InventoryService --> Producto
    InventoryService --> Movimiento
    PurchasingService --> OrdenCompra
    PurchasingService --> InventoryService
```

---

## 2. Referencias, Producción y Lavandería

```mermaid
classDiagram
    class ReferencesPage {
        <<boundary>>
    }
    class LotsMasterPage {
        <<boundary>>
    }
    class MonitorPage {
        <<boundary>>
    }
    class OrderSettlementPage {
        <<boundary>>
    }
    class LaundryRemissionPage {
        <<boundary>>
    }
    class LaundryReceptionPage {
        <<boundary>>
    }

    class FichaService {
        <<control>>
        +saveTechnicalSheet()
        +simulateMaterial()
    }
    class ProductionController {
        <<control>>
        +createOrder()
        +transitionStage()
        +assignResource()
        +calculateOrderCosts()
    }
    class LaundryController {
        <<control>>
        +createRemission()
        +createReception()
    }

    class Referencia {
        <<entity>>
        +codigo
        +estado
    }
    class Variante {
        <<entity>>
        +talla
        +color
    }
    class OrdenProduccion {
        <<entity>>
        +codigo
        +cantidad
    }
    class Lote {
        <<entity>>
        +codigo
        +cantidad
        +estado_inventario
    }
    class EtapaLote {
        <<entity>>
        +etapa
        +estado
        +tiempo_acumulado_seg
    }
    class TarifaManoObra {
        <<entity>>
        +etapa
        +costo_minuto
        +vigente_desde
    }
    class RemisionLavanderia {
        <<entity>>
        +codigo
        +estado
    }
    class RecepcionLavanderia {
        <<entity>>
        +codigo
        +factura_remision_externa
    }

    ReferencesPage --> FichaService
    LotsMasterPage --> ProductionController
    MonitorPage --> ProductionController
    OrderSettlementPage --> ProductionController
    LaundryRemissionPage --> LaundryController
    LaundryReceptionPage --> LaundryController

    FichaService --> Referencia
    FichaService --> Variante
    ProductionController --> OrdenProduccion
    ProductionController --> Lote
    ProductionController --> EtapaLote
    ProductionController --> TarifaManoObra
    LaundryController --> RemisionLavanderia
    LaundryController --> RecepcionLavanderia
    LaundryController --> Lote
```

---

## 3. Calidad, Producto Terminado, Ventas, Envíos y Reportes

```mermaid
classDiagram
    class InspectionsPage {
        <<boundary>>
    }
    class EntryAdjustmentPages {
        <<boundary>>
    }
    class SaleCarteraPages {
        <<boundary>>
    }
    class GuidesDispatchPages {
        <<boundary>>
    }
    class ReportsPage {
        <<boundary>>
    }
    class LiquidationReworkPages {
        <<boundary>>
    }

    class QualityService {
        <<control>>
        +registerInspection()
        +valueInspection()
        +annulInspection()
    }
    class MarrasLiquidationService {
        <<control>>
        +registerMarrasEntry()
        +createRework()
        +closeRework()
        +lockMarraStock()
    }
    class FinishedStockService {
        <<control>>
        +registerEntry()
        +registerAdjustment()
        +lockStock()
    }
    class SalesInvoicingService {
        <<control>>
        +issueInvoice()
        +confirmPayment()
        +registerReturn()
        +calculateFactoryCost()
    }
    class ShippingTrackingService {
        <<control>>
        +assignGuide()
        +createDispatchRelation()
        +refreshTracking()
    }
    class ReportsAnalyticsService {
        <<control>>
        +buildManagementReport()
        +refreshMaterializedViews()
    }

    class Inspeccion {
        <<entity>>
        +codigo
        +aptas
        +marras
    }
    class StockTerminado {
        <<entity>>
        +cantidad
    }
    class StockMarra {
        <<entity>>
        +cantidad
    }
    class OrdenReproceso {
        <<entity>>
        +codigo
        +estado
        +enviadas
        +reparadas
    }
    class MovimientoMarra {
        <<entity>>
        +tipo
        +cantidad
        +saldo_antes
        +saldo_despues
    }
    class MovimientoTerminado {
        <<entity>>
        +tipo
        +cantidad
        +saldo_antes
        +saldo_despues
    }
    class FacturaVenta {
        <<entity>>
        +numero
        +estado
        +estado_cobro
        +total
    }
    class SaldoFinanciero {
        <<entity>>
        +nombre
        +saldo_actual
    }
    class Guia {
        <<entity>>
        +numero_guia
        +estado
        +valor_flete
    }

    InspectionsPage --> QualityService
    EntryAdjustmentPages --> FinishedStockService
    SaleCarteraPages --> SalesInvoicingService
    GuidesDispatchPages --> ShippingTrackingService
    ReportsPage --> ReportsAnalyticsService
    LiquidationReworkPages --> MarrasLiquidationService

    QualityService --> Inspeccion
    MarrasLiquidationService --> Inspeccion
    MarrasLiquidationService --> StockMarra
    MarrasLiquidationService --> MovimientoMarra
    MarrasLiquidationService --> OrdenReproceso
    MarrasLiquidationService --> FinishedStockService
    SalesInvoicingService --> MarrasLiquidationService
    FinishedStockService --> StockTerminado
    FinishedStockService --> MovimientoTerminado
    SalesInvoicingService --> FacturaVenta
    SalesInvoicingService --> SaldoFinanciero
    SalesInvoicingService --> FinishedStockService
    ShippingTrackingService --> Guia
    ShippingTrackingService --> SalesInvoicingService
    ReportsAnalyticsService --> FacturaVenta
    ReportsAnalyticsService --> Guia
```

---

## 4. Correspondencia exacta con el código del sistema

| Módulo | Clases Interfaz (`frontend/src/components/`) | Clases Control (`backend/apps/*/views.py`, `services.py`) | Clases Entidad (`backend/apps/*/models.py`) |
|---|---|---|---|
| **Seguridad (`users`)** | `Login.jsx`, `UsersPage.jsx`, `RolesPage.jsx`, `AccessLogPage.jsx`, `AuditPage.jsx` | `CustomTokenObtainPairView`, `UserListCreateView`, `HasPermission`, `password_reset` | `CustomUser`, `Role`, `ModulePermission`, `RolePermission`, `PasswordResetToken`, `AccessLog`, `AuditRecord` |
| **Inventario (`inventory`)** | `InventoryPage.jsx`, `CatalogPage.jsx`, `SuppliersPage.jsx` | `IngresoCreateView`, `OrdenListCreateView`, `inventory.services` | `Proveedor`, `Producto`, `Movimiento`, `OrdenSalida`, `OrdenLinea`, `Evidencia`, `Consecutivo` |
| **Compras (`purchasing`)** | `Purchasing/OrdersPage.jsx`, `ReceptionPage.jsx` | `OrdenCompraListCreateView`, `OrdenCompraAprobarView`, `purchasing.services` | `OrdenCompra`, `LineaCompra`, `Recepcion`, `RecepcionLinea` |
| **Referencias (`references`)** | `ReferencesPage.jsx`, `FichaForm.jsx` | `ReferenciaListCreateView`, `FichaView`, `fichas.py` | `Referencia`, `Variante`, `ImagenReferencia`, `FichaTecnica`, `FichaLinea` |
| **Producción (`production`)** | `LotsMasterPage.jsx`, `MonitorPage.jsx`, `ResourcesPage.jsx`, `OrderSettlementPage.jsx` | `OrdenProduccionListCreateView`, `LoteAccionView`, `OrdenProduccionCostosView`, `tracking.py`, `costing.py`, `monitor.py`, `resources.py` | `OrdenProduccion`, `Lote`, `LoteTalla`, `EtapaLote`, `EventoEtapa`, `Operario`, `Maquina`, `AsignacionEtapa`, `TarifaManoObra` |
| **Lavandería (`production`)** | `LaundryRemissionPage.jsx`, `LaundryReceptionPage.jsx` | `RemisionLavanderiaListCreateView`, `RecepcionLavanderiaListCreateView`, `remisiones_services.py`, `recepcion_services.py` | `RecetaLavado`, `RemisionLavanderia`, `RemisionLote`, `RecepcionLavanderia`, `RecepcionLote` |
| **Calidad (`quality`)** | `DefectsPage.jsx`, `InspectionsPage.jsx` | `DefectoListCreateView`, `InspeccionListCreateView`, `InspeccionAnularView`, `quality.services`, `valuation.py` | `TipoDefecto`, `Inspeccion`, `MarraDetalle` |
| **Producto Terminado (`finished`)** | `EntryPage.jsx`, `StockPage.jsx`, `AdjustmentPage.jsx`, `MovementsPage.jsx`, `LiquidationPage.jsx`, `Production/ReworkPage.jsx` | `IngresoListCreateView`, `AjusteListCreateView`, `LiquidacionIngresoListCreateView`, `ReprocesoListCreateView`, `ReprocesoCerrarView`, `finished.services`, `adjustments.py`, `liquidation.py` | `IngresoTerminado`, `IngresoLinea`, `StockTerminado`, `MovimientoTerminado`, `AjusteTerminado`, `AjusteLinea`, `StockMarra`, `IngresoMarra`, `OrdenReproceso`, `ReprocesoLinea`, `MovimientoMarra` |
| **Ventas y Cartera (`sales`)** | `SalesPanel.jsx`, `SalePage.jsx`, `InvoicesPage.jsx`, `CarteraPage.jsx`, `PricesPage.jsx`, `ClientsPage.jsx` | `FacturaListCreateView`, `FacturaConciliarView`, `PrecioAplicarCostoView`, `sales.invoicing`, `sales.pricing` | `Cliente`, `PrecioReferencia`, `HistorialPrecioReferencia`, `FacturaVenta`, `DetalleVenta`, `SaldoFinanciero`, `MovimientoCartera` |
| **Envíos (`shipping`)** | `ShippingPanel.jsx`, `GuidesPage.jsx`, `PendingPage.jsx`, `DispatchPage.jsx` | `GuiaRastrearView`, `RelacionListCreateView`, `shipping.services`, `tracking.py`, `track123.py` | `RelacionDespacho`, `Guia`, `EventoGuia` |
| **Reportes y trazabilidad (`reports`)** | `ReportsPage.jsx`, `Traceability/TracePage.jsx` | `ReporteGerencialView`, `ReporteRefrescarVistasView`, `TrazabilidadBuscarView`, `TrazabilidadLoteView`, `TrazabilidadFacturaView`, `reports.services`, `trazabilidad.py` | `VistaProduccionOrden`, `VistaVentasReferencia` *(vistas SQL `managed = False`)* |
