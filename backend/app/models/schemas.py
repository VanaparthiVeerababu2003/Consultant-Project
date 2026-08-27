from typing import List, Optional, Literal, Any, Dict
from pydantic import BaseModel, Field

class TenantMaster(BaseModel):
    tenant_id: str
    enterprise_name: str
    region: Literal['NA', 'EU', 'APAC', 'GLOBAL'] = 'GLOBAL'
    base_currency: Literal['INR', 'USD', 'EUR', 'GBP'] = 'INR'
    status: Literal['ACTIVE', 'ONBOARDING', 'DIAGNOSTIC'] = 'ACTIVE'
    total_spend_evaluated: float = 87400000.0
    total_spend_evaluated_inr: Optional[float] = 732.41

class RawDocumentIngestion(BaseModel):
    doc_id: str
    tenant_id: str
    file_name: str
    file_type: Literal['PDF', 'XLSX', 'CSV', 'XML', 'ZIP'] = 'XLSX'
    file_size_mb: float
    ocr_status: Literal['Completed', 'Parsing OCR', 'Pending', 'Error'] = 'Completed'
    progress: int = 100
    uploaded_at: str
    records_count: int
    detected_currencies: Optional[List[str]] = ['USD', 'EUR', 'GBP', 'INR', 'AED']
    converted_inr_crores: Optional[float] = 732.41

class ValidationPreCheckRecord(BaseModel):
    record_id: str
    po_number: str
    vendor_name: str
    raw_desc: str
    order_quantity: Optional[float] = 1.0
    net_price: Optional[float] = 100.0
    subtotal_raw: Optional[float] = 100.0
    amount: float
    raw_currency: Optional[str] = 'USD'
    amount_inr: Optional[float] = None
    inr_crores: Optional[float] = None
    fx_rate_applied: Optional[float] = 83.80
    yahoo_ticker: Optional[str] = None
    spend_year: Optional[int] = 2024
    column_l_code: Optional[str] = None
    core_category: Optional[Literal['Direct Materials', 'Packaging Materials', 'Indirect & MRO', 'Logistics & Freight']] = None
    issue_flag: Literal['Missing Currency Code', 'Unmapped Supplier Name', 'Passed Clean', 'Duplicate PO', 'Tax Discrepancy'] = 'Passed Clean'
    action_status: Literal['Fix (INR)', 'Merge Vendor', 'Ready', 'Resolved', 'Reviewed'] = 'Ready'
    resolved: bool = True

class SpendCategorySummary(BaseModel):
    id: str
    name: str
    spend: float
    spend_inr: Optional[float] = None
    spend_inr_crores: Optional[float] = None
    targetReductionPct: float
    lineItemsCount: int
    color: str
    column_l_code: Optional[str] = None
    spend_2023: Optional[float] = None
    spend_2024: Optional[float] = None
    spend_2025_26: Optional[float] = None
    spend_inr_2023: Optional[float] = None
    spend_inr_2024: Optional[float] = None
    spend_inr_2025_26: Optional[float] = None

class LineItemMapping(BaseModel):
    mapping_id: str
    line_item_id: str
    raw_desc: str
    vendor_identified: str
    master_supplier_id: Optional[str] = None
    unspsc_code: str
    unspsc_category_name: str
    core_bucket: Literal['Direct Materials', 'Packaging Materials', 'Indirect & MRO', 'Logistics & Freight']
    ai_confidence: float
    status: Literal['Confirmed', 'Pending Review', 'Re-Assigned'] = 'Confirmed'
    unit_price: float
    qty: float
    total_spend: float
    raw_currency: Optional[str] = 'USD'
    amount_inr: Optional[float] = None
    inr_crores: Optional[float] = None
    fx_rate_applied: Optional[float] = 83.80
    invoice_date: str
    spend_year: Optional[int] = 2024
    po_number: str

class VendorPriceRank(BaseModel):
    vendor_name: str
    master_id: str
    category: Literal['Direct Mat.', 'Packaging', 'Freight', 'Indirect / MRO']
    price_creep_pct: float
    total_spend: float
    total_spend_inr_cr: Optional[float] = None
    risk_status: Literal['HIGH CREEP', 'REVIEW', 'ALIGNED', 'FAVORABLE']
    variance_leakage_usd: float
    variance_leakage_inr_cr: Optional[float] = None
    benchmark_index: str
    last_36mo_trend: List[float]

class SavingsOpportunity(BaseModel):
    opp_id: str
    category: Literal['Direct Materials', 'Packaging Materials', 'Indirect & MRO', 'Logistics & Freight']
    title: str
    current_spend: float
    current_spend_inr_cr: Optional[float] = None
    target_savings_pct: float
    est_savings: float
    est_savings_inr_cr: Optional[float] = None
    recommended_action: str
    push_to_module: Literal['proCPX', 'DPS NXT']
    status: Literal['Identified', 'Pushed to proCPX', 'Pushed to DPS NXT', 'Executed'] = 'Identified'
    risk_level: Literal['Low', 'Medium', 'High'] = 'Low'
    contract_leak_type: str

class MarketIndexRecord(BaseModel):
    index_id: str
    index_code: str
    commodity_name: str
    price_date: str
    benchmark_value: float
    unit: str = 'USD/MT'
    change_pct_36mo: float = 0.0

class CategoryTopItem(BaseModel):

    item_id: str
    item_desc: str
    column_l_code: str
    vendor_name: str
    po_number: str
    unit_of_measure: str = 'EA'
    raw_currency: str = 'USD'
    order_qty_annual: float = 1000
    price_fy24: float = 100.0
    price_fy25: float = 105.0
    price_fy26: float = 110.0
    fx_rate_applied: float = 83.80
    total_spend_inr_cr: float = 1.0
    price_change_pct: float = 10.0
    trend_direction: Literal['INCREASING', 'DECREASING', 'STABLE'] = 'INCREASING'
    leakage_flag: Optional[str] = None
    opportunity_potential_inr_lakhs: Optional[float] = None

class BalanceCategoryItem(BaseModel):
    name: str
    column_l_code: str
    spend_inr_cr: float
    share_pct: float

class CategoryYearDetail(BaseModel):
    id: Optional[str] = None
    rank: Optional[int] = None
    category: str
    core_bucket: Optional[str] = 'Direct Materials'
    sample_column_l_code: str
    sample_column_l_title: str
    spend_fy24_cr: float = 0.0
    spend_fy25_cr: float = 0.0
    spend_fy26_cr: float = 0.0
    spend_inr_2023_cr: float = 0.0
    spend_inr_2024_cr: float = 0.0
    spend_inr_2025_26_cr: float = 0.0
    total_3yr_spend_inr_cr: float = 0.0
    yoy_growth_pct: float = 0.0
    line_items_count: int = 100
    color: str = '#0284c7'
    is_balance_category: Optional[bool] = False
    balance_items: Optional[List[BalanceCategoryItem]] = None
    top_items: Optional[List[CategoryTopItem]] = None

class BalanceVendorItem(BaseModel):
    vendor_name: str
    category: str
    column_l_code: str
    spend_inr_cr: float
    share_pct: float
    line_items_count: int = 10

class VendorYearDetail(BaseModel):
    id: str
    rank: Optional[int] = None
    vendor_name: str
    master_vendor_id: str
    primary_category: str
    sample_column_l_code: str
    sample_column_l_title: str
    spend_fy24_cr: float = 0.0
    spend_fy25_cr: float = 0.0
    spend_fy26_cr: float = 0.0
    total_3yr_spend_inr_cr: float = 0.0
    yoy_growth_pct: float = 0.0
    line_items_count: int = 100
    color: str = '#0284c7'
    is_balance_vendor: Optional[bool] = False
    balance_vendors: Optional[List[BalanceVendorItem]] = None
    top_items: Optional[List[CategoryTopItem]] = None

class ConversionFunnelPhase(BaseModel):
    phase_num: int
    phase_name: str
    platform_actionable_focus: str
    value_outcome_delivered: str
    commercial_lock_in_metric: str
    completion_pct: int
    status: Literal['Completed', 'In Progress', 'Upcoming']

class SchemaEntity(BaseModel):
    entity_name: str
    system_usage: str
    primary_attributes: str
    sample_records: List[Dict[str, Any]]

# Request payloads
class FixCurrencyRequest(BaseModel):
    record_id: str
    selected_currency: str
    converted_amount: Optional[float] = None

class MergeVendorRequest(BaseModel):
    record_id: str
    master_vendor_id: str
    master_vendor_name: Optional[str] = None

class ReassignRequest(BaseModel):
    mapping_id: str
    unspsc_code: str
    unspsc_category_name: str
    core_bucket: str

class PushProCPXRequest(BaseModel):
    opp_id: str
    rfq_title: Optional[str] = None
    target_suppliers: Optional[List[str]] = None
    auction_type: Optional[str] = None

class PushDPSNXTRequest(BaseModel):
    opp_id: str
    rate_card_rules: Optional[str] = None
    index_pegging_code: Optional[str] = None

