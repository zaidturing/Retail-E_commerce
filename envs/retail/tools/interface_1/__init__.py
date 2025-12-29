"""
Retail E-Commerce Database Tools - Interface 1

This module contains all 23 tools for interacting with the retail e-commerce database:
- 6 Discovery tools for querying and filtering entities
- 6 Management tools for CRUD operations
- 11 Operational tools for specialized business logic
"""

# Discovery Tools (6)
from .discover_supplier_entities import DiscoverSupplierEntities
from .discover_product_entities import DiscoverProductEntities
from .discover_user_entities import DiscoverUserEntities
from .discover_purchase_order_entities import DiscoverPurchaseOrderEntities
from .discover_sales_order_entities import DiscoverSalesOrderEntities
from .discover_shipping_entities import DiscoverShippingEntities

# Management Tools (6)
from .manage_user import ManageUser
from .manage_supplier import ManageSupplier
from .manage_product import ManageProduct
from .manage_purchase_order import ManagePurchaseOrder
from .manage_sales_order import ManageSalesOrder
from .manage_shipping import ManageShipping

# Operational Tools (11)
from .create_communication_log import CreateCommunicationLog
from .log_audit_records import LogAuditRecords
from .create_inventory_record import CreateInventoryRecord
from .create_financial_record import CreateFinancialRecord
from .create_inventory_reservation import CreateInventoryReservation
from .create_inventory_allocation import CreateInventoryAllocation
from .create_payment_transaction import CreatePaymentTransaction
from .update_inventory_allocation import UpdateInventoryAllocation
from .create_refund_transaction import CreateRefundTransaction
from .update_inventory_stock import UpdateInventoryStock
from .create_survey_request import CreateSurveyRequest

# Export all tools
ALL_TOOLS_INTERFACE_1 = [
    # Discovery Tools
    DiscoverSupplierEntities,
    DiscoverProductEntities,
    DiscoverUserEntities,
    DiscoverPurchaseOrderEntities,
    DiscoverSalesOrderEntities,
    DiscoverShippingEntities,
    
    # Management Tools
    ManageUser,
    ManageSupplier,
    ManageProduct,
    ManagePurchaseOrder,
    ManageSalesOrder,
    ManageShipping,
    
    # Operational Tools
    CreateCommunicationLog,
    LogAuditRecords,
    CreateInventoryRecord,
    CreateFinancialRecord,
    CreateInventoryReservation,
    CreateInventoryAllocation,
    CreatePaymentTransaction,
    UpdateInventoryAllocation,
    CreateRefundTransaction,
    UpdateInventoryStock,
    CreateSurveyRequest,
]

__all__ = [
    "ALL_TOOLS_INTERFACE_1",
    # Discovery Tools
    "DiscoverSupplierEntities",
    "DiscoverProductEntities",
    "DiscoverUserEntities",
    "DiscoverPurchaseOrderEntities",
    "DiscoverSalesOrderEntities",
    "DiscoverShippingEntities",
    # Management Tools
    "ManageUser",
    "ManageSupplier",
    "ManageProduct",
    "ManagePurchaseOrder",
    "ManageSalesOrder",
    "ManageShipping",
    # Operational Tools
    "CreateCommunicationLog",
    "LogAuditRecords",
    "CreateInventoryRecord",
    "CreateFinancialRecord",
    "CreateInventoryReservation",
    "CreateInventoryAllocation",
    "CreatePaymentTransaction",
    "UpdateInventoryAllocation",
    "CreateRefundTransaction",
    "UpdateInventoryStock",
    "CreateSurveyRequest",
]
