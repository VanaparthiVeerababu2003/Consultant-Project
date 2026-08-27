from typing import List, Optional, Dict, Any
from app.models.schemas import (
    TenantMaster,
    RawDocumentIngestion,
    ValidationPreCheckRecord,
    SpendCategorySummary,
    LineItemMapping,
    VendorPriceRank,
    SavingsOpportunity,
    ConversionFunnelPhase,
    SchemaEntity,
    CategoryYearDetail,
    VendorYearDetail,
    CategoryTopItem,
    BalanceCategoryItem,
    BalanceVendorItem,
    MarketIndexRecord
)



class DatabaseService:
    def __init__(self):
        self.tenant = TenantMaster(
            tenant_id='TNT-GLOBAL-8902',
            enterprise_name='Apex Industrial Dynamics (Fortune 500)',
            region='GLOBAL',
            base_currency='INR',
            status='ACTIVE',
            total_spend_evaluated=87400000.0,
            total_spend_evaluated_inr=732.41
        )

        self.category_year_details: List[CategoryYearDetail] = [
            CategoryYearDetail(
                id='cat-1', rank=1, category='Chemicals, Catalysts & Bio-Chemical Materials', core_bucket='Direct Materials',
                sample_column_l_code='12352204', sample_column_l_title='Chemical Catalysts & Neutralizing Agents',
                spend_fy24_cr=59.40, spend_fy25_cr=63.70, spend_fy26_cr=69.50,
                spend_inr_2023_cr=59.40, spend_inr_2024_cr=63.70, spend_inr_2025_26_cr=69.50,
                total_3yr_spend_inr_cr=192.60, yoy_growth_pct=7.2, line_items_count=8420, color='#0284c7', is_balance_category=False
            ),
            CategoryYearDetail(
                id='cat-2', rank=2, category='Resins, Polymers & Bulk Elastomeric Compounds', core_bucket='Direct Materials',
                sample_column_l_code='13101502', sample_column_l_title='HDPE, Polypropylene & Raw Polymer Granules',
                spend_fy24_cr=51.28, spend_fy25_cr=54.87, spend_fy26_cr=59.91,
                spend_inr_2023_cr=51.28, spend_inr_2024_cr=54.87, spend_inr_2025_26_cr=59.91,
                total_3yr_spend_inr_cr=166.06, yoy_growth_pct=6.8, line_items_count=5800, color='#0369a1', is_balance_category=False
            ),
            CategoryYearDetail(
                id='cat-3', rank=3, category='Corrugated Paper, Packaging & Heavy Pallet Boxes', core_bucket='Packaging Materials',
                sample_column_l_code='14121506', sample_column_l_title='Double Wall Corrugated Pallet Containers',
                spend_fy24_cr=34.50, spend_fy25_cr=36.80, spend_fy26_cr=38.80,
                spend_inr_2023_cr=34.50, spend_inr_2024_cr=36.80, spend_inr_2025_26_cr=38.80,
                total_3yr_spend_inr_cr=110.10, yoy_growth_pct=5.8, line_items_count=5110, color='#2563eb', is_balance_category=False
            ),
            CategoryYearDetail(
                id='cat-4', rank=4, category='Road Truckload Freight & Ocean Container Shipping', core_bucket='Logistics & Freight',
                sample_column_l_code='78101801', sample_column_l_title='Full Truckload Transport & Intermodal Freight',
                spend_fy24_cr=28.90, spend_fy25_cr=30.90, spend_fy26_cr=32.38,
                spend_inr_2023_cr=28.90, spend_inr_2024_cr=30.90, spend_inr_2025_26_cr=32.38,
                total_3yr_spend_inr_cr=92.18, yoy_growth_pct=5.7, line_items_count=7700, color='#059669', is_balance_category=False
            ),
            CategoryYearDetail(
                id='cat-5', rank=5, category='Pumps, Compressors & Fluid Distribution Systems', core_bucket='Indirect & MRO',
                sample_column_l_code='40151501', sample_column_l_title='Centrifugal Process Pumps & Fluid Systems',
                spend_fy24_cr=18.20, spend_fy25_cr=19.50, spend_fy26_cr=20.30,
                spend_inr_2023_cr=18.20, spend_inr_2024_cr=19.50, spend_inr_2025_26_cr=20.30,
                total_3yr_spend_inr_cr=58.00, yoy_growth_pct=5.4, line_items_count=3200, color='#7c3aed', is_balance_category=False
            ),
            CategoryYearDetail(
                id='cat-6', rank=6, category='Industrial Adhesives, Sealants & Protective Coatings', core_bucket='Direct Materials',
                sample_column_l_code='31201501', sample_column_l_title='Epoxy Adhesives & Polymer Sealants',
                spend_fy24_cr=13.20, spend_fy25_cr=14.10, spend_fy26_cr=15.18,
                spend_inr_2023_cr=13.20, spend_inr_2024_cr=14.10, spend_inr_2025_26_cr=15.18,
                total_3yr_spend_inr_cr=42.48, yoy_growth_pct=6.9, line_items_count=2100, color='#0891b2', is_balance_category=False
            ),
            CategoryYearDetail(
                id='cat-7', rank=7, category='High-Pressure Hydraulic Seals, Gaskets & O-Rings', core_bucket='Indirect & MRO',
                sample_column_l_code='31171501', sample_column_l_title='Viton & EPDM Hydraulic Seals',
                spend_fy24_cr=8.10, spend_fy25_cr=8.80, spend_fy26_cr=9.47,
                spend_inr_2023_cr=8.10, spend_inr_2024_cr=8.80, spend_inr_2025_26_cr=9.47,
                total_3yr_spend_inr_cr=26.37, yoy_growth_pct=7.8, line_items_count=1850, color='#6366f1', is_balance_category=False
            ),
            CategoryYearDetail(
                id='cat-8', rank=8, category='Electrical Switchgear, Transformers & Motors', core_bucket='Indirect & MRO',
                sample_column_l_code='39121501', sample_column_l_title='Low Voltage Switchgear & Motors',
                spend_fy24_cr=4.10, spend_fy25_cr=4.40, spend_fy26_cr=4.68,
                spend_inr_2023_cr=4.10, spend_inr_2024_cr=4.40, spend_inr_2025_26_cr=4.68,
                total_3yr_spend_inr_cr=13.18, yoy_growth_pct=6.5, line_items_count=980, color='#8b5cf6', is_balance_category=False
            ),
            CategoryYearDetail(
                id='cat-9', rank=9, category='Third-Party Logistics (3PL) & Ambient Warehousing', core_bucket='Logistics & Freight',
                sample_column_l_code='78141501', sample_column_l_title='Contract Warehousing & Fulfillment',
                spend_fy24_cr=2.50, spend_fy25_cr=2.70, spend_fy26_cr=2.86,
                spend_inr_2023_cr=2.50, spend_inr_2024_cr=2.70, spend_inr_2025_26_cr=2.86,
                total_3yr_spend_inr_cr=8.06, yoy_growth_pct=6.7, line_items_count=640, color='#10b981', is_balance_category=False
            ),
            CategoryYearDetail(
                id='cat-10', rank=10, category='Industrial Lubricants, Greases & Metalworking Fluids', core_bucket='Indirect & MRO',
                sample_column_l_code='15121501', sample_column_l_title='Synthetic Turbine Lubricants & Greases',
                spend_fy24_cr=1.80, spend_fy25_cr=1.95, spend_fy26_cr=2.11,
                spend_inr_2023_cr=1.80, spend_inr_2024_cr=1.95, spend_inr_2025_26_cr=2.11,
                total_3yr_spend_inr_cr=5.86, yoy_growth_pct=7.9, line_items_count=420, color='#a855f7', is_balance_category=False
            ),
            CategoryYearDetail(
                id='cat-balance', rank=11, category='Itemized Balance Tail Spend (7 Categories)', core_bucket='Other Balance',
                sample_column_l_code='46181501+', sample_column_l_title='Tail Spend Consolidation Segments',
                spend_fy24_cr=5.10, spend_fy25_cr=5.40, spend_fy26_cr=6.98,
                spend_inr_2023_cr=5.10, spend_inr_2024_cr=5.40, spend_inr_2025_26_cr=6.98,
                total_3yr_spend_inr_cr=17.48, yoy_growth_pct=5.4, line_items_count=8520, color='#64748b', is_balance_category=True,
                balance_items=[
                    BalanceCategoryItem(name='Industrial Safety & Personal Protection (PPE)', column_l_code='46181501', spend_inr_cr=5.13, share_pct=0.7),
                    BalanceCategoryItem(name='Welding Gases & Compressed Industrial Air', column_l_code='12142001', spend_inr_cr=4.39, share_pct=0.6),
                    BalanceCategoryItem(name='Machined Fasteners, Bolts & Stainless Hardware', column_l_code='31161501', spend_inr_cr=3.66, share_pct=0.5),
                    BalanceCategoryItem(name='Facilities Janitorial & Plant Sanitation Services', column_l_code='47131801', spend_inr_cr=2.93, share_pct=0.4),
                    BalanceCategoryItem(name='Material Handling Forklift Spares & Conveyor Belts', column_l_code='24101601', spend_inr_cr=2.20, share_pct=0.3),
                    BalanceCategoryItem(name='Plant HVAC Filtration & Cleanroom Consumables', column_l_code='40161501', spend_inr_cr=2.20, share_pct=0.3),
                    BalanceCategoryItem(name='Miscellaneous Minor Tail Spend & Sundry Purchases', column_l_code='99000000', spend_inr_cr=1.46, share_pct=0.2)
                ]
            )
        ]

        self.vendor_year_details: List[VendorYearDetail] = [
            VendorYearDetail(id='vnd-1', rank=1, vendor_name='Continental Polymer S.A.', master_vendor_id='VND-CP-901', primary_category='Resins & Polymers', sample_column_l_code='13101502', sample_column_l_title='Resins & Polymers Master Contract', spend_fy24_cr=38.60, spend_fy25_cr=41.20, spend_fy26_cr=44.71, total_3yr_spend_inr_cr=124.51, yoy_growth_pct=7.4, line_items_count=1850, color='#0369a1', is_balance_vendor=False),
            VendorYearDetail(id='vnd-2', rank=2, vendor_name='Acme Chemical Global LLC', master_vendor_id='VND-ACM-101', primary_category='Chemicals & Catalysts', sample_column_l_code='12352204', sample_column_l_title='Chemical Catalysts Supply Contract', spend_fy24_cr=32.90, spend_fy25_cr=35.10, spend_fy26_cr=38.20, total_3yr_spend_inr_cr=106.20, yoy_growth_pct=7.6, line_items_count=1640, color='#0284c7', is_balance_vendor=False),
            VendorYearDetail(id='vnd-3', rank=3, vendor_name='Amcor Packaging Group', master_vendor_id='VND-AMC-771', primary_category='Corrugated & Packaging', sample_column_l_code='14121506', sample_column_l_title='Corrugated & Rigid Packaging Agreement', spend_fy24_cr=28.40, spend_fy25_cr=30.30, spend_fy26_cr=32.85, total_3yr_spend_inr_cr=91.55, yoy_growth_pct=7.3, line_items_count=1420, color='#2563eb', is_balance_vendor=False),
            VendorYearDetail(id='vnd-4', rank=4, vendor_name='DHL Global Forwarding', master_vendor_id='VND-DHL-404', primary_category='Freight & Logistics', sample_column_l_code='78101801', sample_column_l_title='Global Air & Ocean Freight Master Services', spend_fy24_cr=21.60, spend_fy25_cr=23.00, spend_fy26_cr=25.00, total_3yr_spend_inr_cr=69.60, yoy_growth_pct=7.4, line_items_count=1980, color='#059669', is_balance_vendor=False),
            VendorYearDetail(id='vnd-5', rank=5, vendor_name='Apex Precision Tools Inc.', master_vendor_id='VND-APX-882', primary_category='MRO & Fluid Systems', sample_column_l_code='40151501', sample_column_l_title='MRO Tooling & Fluid Systems Spares', spend_fy24_cr=14.80, spend_fy25_cr=15.70, spend_fy26_cr=17.11, total_3yr_spend_inr_cr=47.61, yoy_growth_pct=7.3, line_items_count=890, color='#7c3aed', is_balance_vendor=False),
            VendorYearDetail(id='vnd-6', rank=6, vendor_name='BASF SE Germany', master_vendor_id='VND-BASF-301', primary_category='Chemicals & Reagents', sample_column_l_code='12352202', sample_column_l_title='Specialty Acids & Process Chemicals', spend_fy24_cr=12.50, spend_fy25_cr=13.30, spend_fy26_cr=14.48, total_3yr_spend_inr_cr=40.28, yoy_growth_pct=7.5, line_items_count=780, color='#0891b2', is_balance_vendor=False),
            VendorYearDetail(id='vnd-7', rank=7, vendor_name='Dow Chemical Company', master_vendor_id='VND-DOW-202', primary_category='Industrial Polymers', sample_column_l_code='13101505', sample_column_l_title='Polyethylene Glycols & Specialized Monomers', spend_fy24_cr=10.20, spend_fy25_cr=10.90, spend_fy26_cr=11.86, total_3yr_spend_inr_cr=32.96, yoy_growth_pct=7.6, line_items_count=650, color='#0284c7', is_balance_vendor=False),
            VendorYearDetail(id='vnd-8', rank=8, vendor_name='Flowserve Industrial Services', master_vendor_id='VND-FLW-502', primary_category='Pumps & Compressors', sample_column_l_code='40151501', sample_column_l_title='Centrifugal Pumps Maintenance & Overhauls', spend_fy24_cr=7.90, spend_fy25_cr=8.40, spend_fy26_cr=9.33, total_3yr_spend_inr_cr=25.63, yoy_growth_pct=8.4, line_items_count=490, color='#8b5cf6', is_balance_vendor=False),
            VendorYearDetail(id='vnd-9', rank=9, vendor_name='Crown Paper Box Corp', master_vendor_id='VND-CPB-601', primary_category='Shipping Cartons', sample_column_l_code='14121506', sample_column_l_title='Heavy Duty Corrugated Shipping Boxes', spend_fy24_cr=5.70, spend_fy25_cr=6.10, spend_fy26_cr=6.51, total_3yr_spend_inr_cr=18.31, yoy_growth_pct=6.7, line_items_count=520, color='#3b82f6', is_balance_vendor=False),
            VendorYearDetail(id='vnd-10', rank=10, vendor_name='Calgon Carbon Corporation', master_vendor_id='VND-CCC-110', primary_category='Filter Media & Adsorbents', sample_column_l_code='12352230', sample_column_l_title='Activated Carbon & Demineralizing Resins', spend_fy24_cr=4.10, spend_fy25_cr=4.35, spend_fy26_cr=4.73, total_3yr_spend_inr_cr=13.18, yoy_growth_pct=7.2, line_items_count=310, color='#059669', is_balance_vendor=False),
            VendorYearDetail(
                id='vnd-balance', rank=11, vendor_name='Consolidated Balance Tail Suppliers (300+ Vendors)', master_vendor_id='VND-TAIL-POOL', primary_category='Itemized Balance Tail', sample_column_l_code='99000000', sample_column_l_title='Long-tail unmanaged vendor spend pool',
                spend_fy24_cr=38.60, spend_fy25_cr=41.10, spend_fy26_cr=82.88, total_3yr_spend_inr_cr=162.58, yoy_growth_pct=4.8, line_items_count=32370, color='#64748b', is_balance_vendor=True,
                balance_vendors=[
                    BalanceVendorItem(vendor_name='3M Industrial Solutions', category='Adhesives & Abrasives', column_l_code='31201501', spend_inr_cr=11.00, share_pct=1.5, line_items_count=340),
                    BalanceVendorItem(vendor_name='SKF Industrial Bearings', category='Bearings & Rotating Eq.', column_l_code='31171501', spend_inr_cr=8.79, share_pct=1.2, line_items_count=280),
                    BalanceVendorItem(vendor_name='Grainger MRO Supply', category='Tail MRO Hardware', column_l_code='40151501', spend_inr_cr=7.32, share_pct=1.0, line_items_count=450),
                    BalanceVendorItem(vendor_name='Schneider Electric Spares', category='Electrical Switchgear', column_l_code='39121501', spend_inr_cr=5.86, share_pct=0.8, line_items_count=190),
                    BalanceVendorItem(vendor_name='Kuehne+Nagel Logistics', category='Ocean Forwarding', column_l_code='78101801', spend_inr_cr=5.13, share_pct=0.7, line_items_count=160),
                    BalanceVendorItem(vendor_name='All Other Tail Vendors (300+)', category='Consolidated Tail', column_l_code='99000000', spend_inr_cr=124.48, share_pct=17.0, line_items_count=30950)
                ]
            )
        ]


        self.ingestion_queue: List[RawDocumentIngestion] = [
            RawDocumentIngestion(
                doc_id='DOC-9041',
                tenant_id='TNT-GLOBAL-8902',
                file_name='Purchase_History_2023_2026.xlsx',
                file_type='XLSX',
                file_size_mb=48.2,
                ocr_status='Completed',
                progress=100,
                uploaded_at='2026-08-24 09:14:22',
                records_count=44530,
                detected_currencies=['USD', 'EUR', 'GBP', 'INR', 'AED'],
                converted_inr_crores=732.41
            )
        ]

        self.validation_records: List[ValidationPreCheckRecord] = [
            ValidationPreCheckRecord(
                record_id='REC-8841',
                po_number='PO-2024-99812',
                vendor_name='Continental Polymer S.A.',
                raw_desc='High Density Polyethylene Granules (25kg Bags)',
                order_quantity=1000,
                net_price=145.0,
                subtotal_raw=145000,
                amount=145000,
                raw_currency='EUR',
                amount_inr=13166000,
                inr_crores=1.32,
                fx_rate_applied=90.80,
                spend_year=2024,
                column_l_code='13101502',
                core_category='Direct Materials',
                issue_flag='Missing Currency Code',
                action_status='Fix (INR)',
                resolved=False
            ),
            ValidationPreCheckRecord(
                record_id='REC-8842',
                po_number='PO-2025-11029',
                vendor_name='DHL Logistics GmbH / DHL Express US',
                raw_desc='Cross-Border Air Express & Customs Clearance Fee',
                order_quantity=320,
                net_price=120.0,
                subtotal_raw=38400,
                amount=38400,
                raw_currency='USD',
                amount_inr=3256320,
                inr_crores=0.33,
                fx_rate_applied=84.80,
                spend_year=2025,
                column_l_code='78101801',
                core_category='Logistics & Freight',
                issue_flag='Unmapped Supplier Name',
                action_status='Merge Vendor',
                resolved=False
            ),
            ValidationPreCheckRecord(
                record_id='REC-8843',
                po_number='PO-2025-44910',
                vendor_name='Amcor Packaging Group',
                raw_desc='Double Wall Corrugated Pallet Container 48x40x36',
                order_quantity=2000,
                net_price=44.6,
                subtotal_raw=89200,
                amount=89200,
                raw_currency='USD',
                amount_inr=7564160,
                inr_crores=0.76,
                fx_rate_applied=84.80,
                spend_year=2025,
                column_l_code='14121506',
                core_category='Packaging Materials',
                issue_flag='Passed Clean',
                action_status='Ready',
                resolved=True
            ),
            ValidationPreCheckRecord(
                record_id='REC-8844',
                po_number='PO-2023-77123',
                vendor_name='Acme Chemical Co. LLC',
                raw_desc='Hydrochloric Acid 37% Tech Grade Bulk Tanker',
                order_quantity=650,
                net_price=300.0,
                subtotal_raw=195000,
                amount=195000,
                raw_currency='GBP',
                amount_inr=20046000,
                inr_crores=2.00,
                fx_rate_applied=102.80,
                spend_year=2023,
                column_l_code='12352204',
                core_category='Direct Materials',
                issue_flag='Tax Discrepancy',
                action_status='Reviewed',
                resolved=False
            ),
            ValidationPreCheckRecord(
                record_id='REC-8845',
                po_number='PO-2023-33901',
                vendor_name='Flowserve Industrial Services',
                raw_desc='Emergency Centrifugal Pump Impeller Re-machining',
                order_quantity=50,
                net_price=850.0,
                subtotal_raw=42500,
                amount=42500,
                raw_currency='AED',
                amount_inr=956250,
                inr_crores=0.10,
                fx_rate_applied=22.50,
                spend_year=2023,
                column_l_code='40151501',
                core_category='Indirect & MRO',
                issue_flag='Passed Clean',
                action_status='Ready',
                resolved=True
            ),
            ValidationPreCheckRecord(
                record_id='REC-8846',
                po_number='PO-2026-10022',
                vendor_name='Crown Paper Box Corp',
                raw_desc='Reinforced Shipping Cartons Heavy Duty 32ECT',
                order_quantity=10000,
                net_price=6.73,
                subtotal_raw=67300,
                amount=67300,
                raw_currency='USD',
                amount_inr=5821450,
                inr_crores=0.58,
                fx_rate_applied=86.50,
                spend_year=2026,
                column_l_code='14121506',
                core_category='Packaging Materials',
                issue_flag='Passed Clean',
                action_status='Ready',
                resolved=True
            )
        ]

        self.categories: List[SpendCategorySummary] = [
            SpendCategorySummary(
                id='direct',
                name='Direct Materials',
                spend=42800000,
                spend_inr=3586600000,
                spend_inr_crores=358.66,
                targetReductionPct=18.5,
                lineItemsCount=14220,
                color='#0284c7',
                column_l_code='12352204, 13101502',
                spend_2023=13400000,
                spend_2024=14200000,
                spend_2025_26=15200000,
                spend_inr_2023=1106800000,
                spend_inr_2024=1185700000,
                spend_inr_2025_26=1294100000
            ),
            SpendCategorySummary(
                id='packaging',
                name='Packaging Materials',
                spend=18200000,
                spend_inr=1525200000,
                spend_inr_crores=152.52,
                targetReductionPct=16.1,
                lineItemsCount=5110,
                color='#2563eb',
                column_l_code='14121506, 31201501',
                spend_2023=5800000,
                spend_2024=6100000,
                spend_2025_26=6300000,
                spend_inr_2023=479100000,
                spend_inr_2024=509300000,
                spend_inr_2025_26=536800000
            ),
            SpendCategorySummary(
                id='indirect',
                name='Indirect & MRO',
                spend=15400000,
                spend_inr=1290500000,
                spend_inr_crores=129.05,
                targetReductionPct=14.2,
                lineItemsCount=11200,
                color='#7c3aed',
                column_l_code='40151501, 31171501',
                spend_2023=4900000,
                spend_2024=5200000,
                spend_2025_26=5300000,
                spend_inr_2023=404700000,
                spend_inr_2024=434200000,
                spend_inr_2025_26=451600000
            ),
            SpendCategorySummary(
                id='logistics',
                name='Logistics & Freight',
                spend=11000000,
                spend_inr=921800000,
                spend_inr_crores=92.18,
                targetReductionPct=12.0,
                lineItemsCount=7700,
                color='#059669',
                column_l_code='78101801, 78141501',
                spend_2023=3500000,
                spend_2024=3700000,
                spend_2025_26=3800000,
                spend_inr_2023=289100000,
                spend_inr_2024=308900000,
                spend_inr_2025_26=323800000
            )
        ]

        self.line_items: List[LineItemMapping] = [
            LineItemMapping(
                mapping_id='MAP-10491',
                line_item_id='LIT-88401',
                raw_desc='High Density Polyethylene Granules (25kg Bags)',
                vendor_identified='Continental Polymer S.A.',
                master_supplier_id='VND-CP-901',
                unspsc_code='13101502',
                unspsc_category_name='Polyethylene plastics',
                core_bucket='Direct Materials',
                ai_confidence=98.4,
                status='Confirmed',
                unit_price=145.0,
                qty=1000,
                total_spend=145000,
                raw_currency='EUR',
                amount_inr=13166000,
                inr_crores=1.32,
                fx_rate_applied=90.80,
                invoice_date='2024-03-12',
                spend_year=2024,
                po_number='PO-2024-99812'
            ),
            LineItemMapping(
                mapping_id='MAP-10492',
                line_item_id='LIT-88402',
                raw_desc='Cross-Border Air Express & Customs Clearance Fee',
                vendor_identified='DHL Express Global Forwarding',
                master_supplier_id='VND-DHL-404',
                unspsc_code='78101801',
                unspsc_category_name='Air cargo transport services',
                core_bucket='Logistics & Freight',
                ai_confidence=96.7,
                status='Confirmed',
                unit_price=120.0,
                qty=320,
                total_spend=38400,
                raw_currency='USD',
                amount_inr=3256320,
                inr_crores=0.33,
                fx_rate_applied=84.80,
                invoice_date='2025-05-18',
                spend_year=2025,
                po_number='PO-2025-11029'
            ),
            LineItemMapping(
                mapping_id='MAP-10493',
                line_item_id='LIT-88403',
                raw_desc='Double Wall Corrugated Pallet Container 48x40x36',
                vendor_identified='Amcor Packaging Group',
                master_supplier_id='VND-AMC-771',
                unspsc_code='14121506',
                unspsc_category_name='Corrugated boxes',
                core_bucket='Packaging Materials',
                ai_confidence=99.2,
                status='Confirmed',
                unit_price=44.6,
                qty=2000,
                total_spend=89200,
                raw_currency='USD',
                amount_inr=7564160,
                inr_crores=0.76,
                fx_rate_applied=84.80,
                invoice_date='2025-06-20',
                spend_year=2025,
                po_number='PO-2025-44910'
            ),
            LineItemMapping(
                mapping_id='MAP-10494',
                line_item_id='LIT-88404',
                raw_desc='Hydrochloric Acid 37% Tech Grade Bulk Tanker',
                vendor_identified='Acme Chemical Co. LLC',
                master_supplier_id='VND-ACM-101',
                unspsc_code='12352204',
                unspsc_category_name='Inorganic acids & derivatives',
                core_bucket='Direct Materials',
                ai_confidence=91.5,
                status='Pending Review',
                unit_price=300.0,
                qty=650,
                total_spend=195000,
                raw_currency='GBP',
                amount_inr=20046000,
                inr_crores=2.00,
                fx_rate_applied=102.80,
                invoice_date='2023-11-04',
                spend_year=2023,
                po_number='PO-2023-77123'
            ),
            LineItemMapping(
                mapping_id='MAP-10495',
                line_item_id='LIT-88405',
                raw_desc='Emergency Centrifugal Pump Impeller Re-machining',
                vendor_identified='Flowserve Industrial Services',
                master_supplier_id='VND-FLW-502',
                unspsc_code='40151501',
                unspsc_category_name='Centrifugal pumps and parts',
                core_bucket='Indirect & MRO',
                ai_confidence=97.9,
                status='Confirmed',
                unit_price=850.0,
                qty=50,
                total_spend=42500,
                raw_currency='AED',
                amount_inr=956250,
                inr_crores=0.10,
                fx_rate_applied=22.50,
                invoice_date='2023-09-15',
                spend_year=2023,
                po_number='PO-2023-33901'
            )
        ]

        self.vendor_rankings: List[VendorPriceRank] = [
            VendorPriceRank(
                vendor_name='Acme Chemical Global LLC',
                master_id='VND-ACM-101',
                category='Direct Mat.',
                price_creep_pct=34.8,
                total_spend=14800000,
                total_spend_inr_cr=124.02,
                risk_status='HIGH CREEP',
                variance_leakage_usd=3820000,
                variance_leakage_inr_cr=32.01,
                benchmark_index='ICIS Chemical Benchmark',
                last_36mo_trend=[100, 104, 109, 116, 122, 128, 134.8]
            ),
            VendorPriceRank(
                vendor_name='Apex Precision Tools Inc.',
                master_id='VND-APX-882',
                category='Indirect / MRO',
                price_creep_pct=28.2,
                total_spend=9200000,
                total_spend_inr_cr=77.10,
                risk_status='HIGH CREEP',
                variance_leakage_usd=2150000,
                variance_leakage_inr_cr=18.02,
                benchmark_index='PPI Cutting Tools Index',
                last_36mo_trend=[100, 103, 108, 114, 121, 125, 128.2]
            ),
            VendorPriceRank(
                vendor_name='Amcor Packaging Group',
                master_id='VND-AMC-771',
                category='Packaging',
                price_creep_pct=19.4,
                total_spend=18200000,
                total_spend_inr_cr=152.52,
                risk_status='REVIEW',
                variance_leakage_usd=1940000,
                variance_leakage_inr_cr=16.26,
                benchmark_index='Fastmarkets RISI Paper Index',
                last_36mo_trend=[100, 102, 106, 111, 115, 117, 119.4]
            ),
            VendorPriceRank(
                vendor_name='DHL Global Forwarding',
                master_id='VND-DHL-404',
                category='Freight',
                price_creep_pct=14.6,
                total_spend=11000000,
                total_spend_inr_cr=92.18,
                risk_status='REVIEW',
                variance_leakage_usd=980000,
                variance_leakage_inr_cr=8.21,
                benchmark_index='Drewry World Container Index',
                last_36mo_trend=[100, 106, 112, 118, 114, 112, 114.6]
            ),
            VendorPriceRank(
                vendor_name='Continental Polymer S.A.',
                master_id='VND-CP-901',
                category='Direct Mat.',
                price_creep_pct=4.2,
                total_spend=28000000,
                total_spend_inr_cr=234.64,
                risk_status='ALIGNED',
                variance_leakage_usd=210000,
                variance_leakage_inr_cr=1.76,
                benchmark_index='Platts Polymer Benchmark',
                last_36mo_trend=[100, 101, 103, 102, 104, 103, 104.2]
            )
        ]

        self.opportunities: List[SavingsOpportunity] = [
            SavingsOpportunity(
                opp_id='SAV-OPP-901',
                category='Direct Materials',
                title='Acme Chemical Index-Pegged Price Renegotiation',
                current_spend=14800000,
                current_spend_inr_cr=124.02,
                target_savings_pct=22.5,
                est_savings=3330000,
                est_savings_inr_cr=27.91,
                recommended_action='Lock formula-based price tied to ICIS Polymer Index with quarterly retrospective true-ups.',
                push_to_module='proCPX',
                status='Identified',
                risk_level='Low',
                contract_leak_type='Formula Index Decoupling'
            ),
            SavingsOpportunity(
                opp_id='SAV-OPP-902',
                category='Indirect & MRO',
                title='MRO Catalog Tail Consolidation & Master Rate Card',
                current_spend=9200000,
                current_spend_inr_cr=77.10,
                target_savings_pct=18.0,
                est_savings=1656000,
                est_savings_inr_cr=13.88,
                recommended_action='Execute automated reverse e-Auction across top 3 industrial tooling distributors via proCPX.',
                push_to_module='proCPX',
                status='Identified',
                risk_level='Medium',
                contract_leak_type='Maverick Off-Contract Spend'
            ),
            SavingsOpportunity(
                opp_id='SAV-OPP-903',
                category='Packaging Materials',
                title='Corrugated Packaging Specification Standardization',
                current_spend=18200000,
                current_spend_inr_cr=152.52,
                target_savings_pct=14.5,
                est_savings=2639000,
                est_savings_inr_cr=22.12,
                recommended_action='Harmonize 48 custom carton box SKUs into 9 universal master cartons; push rate cards to DPS NXT.',
                push_to_module='DPS NXT',
                status='Identified',
                risk_level='Low',
                contract_leak_type='SKU Proliferation & Price Creep'
            ),
            SavingsOpportunity(
                opp_id='SAV-OPP-904',
                category='Logistics & Freight',
                title='Global Air Freight Spot vs Contract Arbitrage',
                current_spend=11000000,
                current_spend_inr_cr=92.18,
                target_savings_pct=12.0,
                est_savings=1320000,
                est_savings_inr_cr=11.06,
                recommended_action='Enforce real-time lane benchmark rate limits on DHL & Kuehne+Nagel lanes via DPS NXT integration.',
                push_to_module='DPS NXT',
                status='Identified',
                risk_level='Low',
                contract_leak_type='Spot Lane Surcharge Premium'
            )
        ]

        self.funnel_stages: List[ConversionFunnelPhase] = [
            ConversionFunnelPhase(
                phase_num=1,
                phase_name='Diagnostic & Opportunity Unveiling',
                platform_actionable_focus='Consulting Advisory, ETL Ingestion & Anomaly Pre-Check',
                value_outcome_delivered='Quantified $9.8M (₹82.1 Cr) verified savings leakages across 4 categories',
                commercial_lock_in_metric='Diagnostic Delivered — 100% Diagnostic Milestone Completed',
                completion_pct=100,
                status='Completed'
            ),
            ConversionFunnelPhase(
                phase_num=2,
                phase_name='Strategic Execution & Sourcing Sprints',
                platform_actionable_focus='Push to proCPX e-Sourcing Engine & Competitive RFQ Negotiation',
                value_outcome_delivered='Contracted $4.98M immediate realized savings with top chemical and MRO suppliers',
                commercial_lock_in_metric='Active proCPX Sourcing Sprints — 65% Phase Realized',
                completion_pct=65,
                status='In Progress'
            ),
            ConversionFunnelPhase(
                phase_num=3,
                phase_name='Continuous Rate Enforcement & DPS NXT Lock-in',
                platform_actionable_focus='Deploy Index Pegging & Automated Rate Card Auditing in DPS NXT',
                value_outcome_delivered='Multi-year SaaS recurring enterprise subscription with zero spend creep',
                commercial_lock_in_metric='Annual Enterprise SaaS Contract ($240k ARR)',
                completion_pct=25,
                status='Upcoming'
            )
        ]

        self.schema_entities: List[SchemaEntity] = [
            SchemaEntity(
                entity_name='Tenant_Master',
                system_usage='Multi-tenant enterprise partition, subscription tier, and spend baseline.',
                primary_attributes='tenant_id, enterprise_name, region, base_currency, status, created_at',
                sample_records=[{
                    'tenant_id': 'TNT-GLOBAL-8902',
                    'enterprise_name': 'Apex Industrial Dynamics (Fortune 500)',
                    'region': 'GLOBAL',
                    'base_currency': 'INR',
                    'status': 'ACTIVE',
                    'total_spend_evaluated_inr': 732.41
                }]
            ),
            SchemaEntity(
                entity_name='Raw_Document_Ingestion',
                system_usage='Tracks uploaded ERP files, OCR parsing stages, and batch spend calculations.',
                primary_attributes='doc_id, tenant_id, file_name, file_type, file_size_mb, ocr_status, uploaded_at',
                sample_records=[{
                    'doc_id': 'DOC-9041',
                    'tenant_id': 'TNT-GLOBAL-8902',
                    'file_name': 'Purchase_History_2023_2026.xlsx',
                    'file_type': 'XLSX',
                    'records_count': 44530
                }]
            ),
            SchemaEntity(
                entity_name='Spend_Line_Items',
                system_usage='Stores normalized line-item PO and invoice transaction details.',
                primary_attributes='line_item_id, doc_id, tenant_id, po_number, invoice_date, vendor_id, raw_desc, unit_price, qty, total_spend',
                sample_records=[{
                    'line_item_id': 'LIT-88401',
                    'po_number': 'PO-2024-99812',
                    'raw_desc': 'High Density Polyethylene Granules',
                    'total_spend': 145000,
                    'amount_inr': 13166000
                }]
            ),
            SchemaEntity(
                entity_name='AI_Taxonomy_Mapping',
                system_usage='Maps raw descriptions to UNSPSC codes, core buckets, and confidence metrics.',
                primary_attributes='mapping_id, line_item_id, unspsc_code, core_category, confidence_score, verified_by_user, mapped_at',
                sample_records=[{
                    'mapping_id': 'MAP-10491',
                    'unspsc_code': '13101502',
                    'core_category': 'Direct Materials',
                    'confidence_score': 98.4,
                    'status': 'Confirmed'
                }]
            ),
            SchemaEntity(
                entity_name='Market_Indices',
                system_usage='Maintains historical 36-month commodity and benchmark index pricing series.',
                primary_attributes='index_id, index_code, commodity_name, price_date, benchmark_value',
                sample_records=[{
                    'index_code': 'ICIS_POLYMER',
                    'commodity_name': 'High Density Polyethylene',
                    'benchmark_value': 124.50
                }]
            ),
            SchemaEntity(
                entity_name='Savings_Opportunities',
                system_usage='Tracks identified procurement leakages and dispatch to proCPX / DPS NXT.',
                primary_attributes='opp_id, tenant_id, category, current_spend, target_savings_pct, savings_usd, status, pushed_to_module',
                sample_records=[{
                    'opp_id': 'SAV-OPP-901',
                    'title': 'Acme Chemical Index-Pegged Price Renegotiation',
                    'current_spend_inr_cr': 124.02,
                    'est_savings_inr_cr': 27.91,
                    'status': 'Identified'
                }]
            )
        ]

    # Tenant
    def get_tenant(self) -> TenantMaster:
        return self.tenant

    def update_tenant(self, updates: Dict[str, Any]) -> TenantMaster:
        current_dict = self.tenant.model_dump()
        current_dict.update({k: v for k, v in updates.items() if v is not None})
        self.tenant = TenantMaster(**current_dict)
        return self.tenant

    # Ingestion
    def get_ingestion_queue(self) -> List[RawDocumentIngestion]:
        return self.ingestion_queue

    def add_ingestion_doc(self, doc: RawDocumentIngestion, replace_all: bool = True) -> List[RawDocumentIngestion]:
        if replace_all:
            self.ingestion_queue = [doc]
        else:
            self.ingestion_queue.insert(0, doc)
        return self.ingestion_queue

    def delete_ingestion_doc(self, doc_id: str) -> bool:
        prev_len = len(self.ingestion_queue)
        self.ingestion_queue = [d for d in self.ingestion_queue if d.doc_id != doc_id]
        return len(self.ingestion_queue) < prev_len

    # Validation
    def get_validation_records(self) -> List[ValidationPreCheckRecord]:
        return self.validation_records

    def set_validation_records(self, records: List[ValidationPreCheckRecord]) -> List[ValidationPreCheckRecord]:
        self.validation_records = records
        return self.validation_records

    def update_validation_record(self, record_id: str, updates: Dict[str, Any]) -> Optional[ValidationPreCheckRecord]:
        for i, r in enumerate(self.validation_records):
            if r.record_id == record_id:
                r_dict = r.model_dump()
                r_dict.update(updates)
                self.validation_records[i] = ValidationPreCheckRecord(**r_dict)
                return self.validation_records[i]
        return None

    def apply_blanket_validation_fixes(self) -> List[ValidationPreCheckRecord]:
        updated: List[ValidationPreCheckRecord] = []
        for r in self.validation_records:
            vendor_name = r.vendor_name
            fx_rate = r.fx_rate_applied or 83.80
            inr_crores = r.inr_crores

            if r.record_id == 'REC-8842':
                vendor_name = 'DHL Global Forwarding (VND-DHL-404)'
                fx_rate = 84.80
            if r.record_id == 'REC-8844':
                vendor_name = 'Acme Chemical Global LLC (VND-ACM-101)'
                fx_rate = 106.50
                inr_crores = 2.08
            if r.record_id == 'REC-8841':
                fx_rate = 91.40
                inr_crores = 1.33

            updated.append(ValidationPreCheckRecord(
                **{
                    **r.model_dump(),
                    "vendor_name": vendor_name,
                    "issue_flag": 'Passed Clean',
                    "action_status": 'Ready',
                    "resolved": True,
                    "fx_rate_applied": fx_rate,
                    "inr_crores": inr_crores
                }
            ))
        self.validation_records = updated
        return self.validation_records

    def reset_validation_records(self) -> List[ValidationPreCheckRecord]:
        self.validation_records = [
            ValidationPreCheckRecord(
                record_id='REC-8841',
                po_number='PO-2024-99812',
                vendor_name='Continental Polymer S.A.',
                raw_desc='High Density Polyethylene Granules (25kg Bags)',
                order_quantity=1000,
                net_price=145.0,
                subtotal_raw=145000,
                amount=145000,
                raw_currency='EUR',
                amount_inr=13166000,
                inr_crores=1.32,
                fx_rate_applied=90.80,
                spend_year=2024,
                column_l_code='13101502',
                core_category='Direct Materials',
                issue_flag='Missing Currency Code',
                action_status='Fix (INR)',
                resolved=False
            ),
            ValidationPreCheckRecord(
                record_id='REC-8842',
                po_number='PO-2025-11029',
                vendor_name='DHL Logistics GmbH / DHL Express US',
                raw_desc='Cross-Border Air Express & Customs Clearance Fee',
                order_quantity=320,
                net_price=120.0,
                subtotal_raw=38400,
                amount=38400,
                raw_currency='USD',
                amount_inr=3256320,
                inr_crores=0.33,
                fx_rate_applied=84.80,
                spend_year=2025,
                column_l_code='78101801',
                core_category='Logistics & Freight',
                issue_flag='Unmapped Supplier Name',
                action_status='Merge Vendor',
                resolved=False
            ),
            ValidationPreCheckRecord(
                record_id='REC-8843',
                po_number='PO-2025-44910',
                vendor_name='Amcor Packaging Group',
                raw_desc='Double Wall Corrugated Pallet Container 48x40x36',
                order_quantity=2000,
                net_price=44.6,
                subtotal_raw=89200,
                amount=89200,
                raw_currency='USD',
                amount_inr=7564160,
                inr_crores=0.76,
                fx_rate_applied=84.80,
                spend_year=2025,
                column_l_code='14121506',
                core_category='Packaging Materials',
                issue_flag='Passed Clean',
                action_status='Ready',
                resolved=True
            ),
            ValidationPreCheckRecord(
                record_id='REC-8844',
                po_number='PO-2023-77123',
                vendor_name='Acme Chemical Co. LLC',
                raw_desc='Hydrochloric Acid 37% Tech Grade Bulk Tanker',
                order_quantity=650,
                net_price=300.0,
                subtotal_raw=195000,
                amount=195000,
                raw_currency='GBP',
                amount_inr=20046000,
                inr_crores=2.00,
                fx_rate_applied=102.80,
                spend_year=2023,
                column_l_code='12352204',
                core_category='Direct Materials',
                issue_flag='Tax Discrepancy',
                action_status='Reviewed',
                resolved=False
            ),
            ValidationPreCheckRecord(
                record_id='REC-8845',
                po_number='PO-2023-33901',
                vendor_name='Flowserve Industrial Services',
                raw_desc='Emergency Centrifugal Pump Impeller Re-machining',
                order_quantity=50,
                net_price=850.0,
                subtotal_raw=42500,
                amount=42500,
                raw_currency='AED',
                amount_inr=956250,
                inr_crores=0.10,
                fx_rate_applied=22.50,
                spend_year=2023,
                column_l_code='40151501',
                core_category='Indirect & MRO',
                issue_flag='Passed Clean',
                action_status='Ready',
                resolved=True
            ),
            ValidationPreCheckRecord(
                record_id='REC-8846',
                po_number='PO-2026-10022',
                vendor_name='Crown Paper Box Corp',
                raw_desc='Reinforced Shipping Cartons Heavy Duty 32ECT',
                order_quantity=10000,
                net_price=6.73,
                subtotal_raw=67300,
                amount=67300,
                raw_currency='USD',
                amount_inr=5821450,
                inr_crores=0.58,
                fx_rate_applied=86.50,
                spend_year=2026,
                column_l_code='14121506',
                core_category='Packaging Materials',
                issue_flag='Passed Clean',
                action_status='Ready',
                resolved=True
            )
        ]
        return self.validation_records

    # Categorization
    def get_categories(self) -> List[SpendCategorySummary]:
        return self.categories

    def get_line_items(self) -> List[LineItemMapping]:
        return self.line_items

    def confirm_line_item(self, mapping_id: str) -> Optional[LineItemMapping]:
        for i, item in enumerate(self.line_items):
            if item.mapping_id == mapping_id:
                item_dict = item.model_dump()
                item_dict['status'] = 'Confirmed'
                self.line_items[i] = LineItemMapping(**item_dict)
                return self.line_items[i]
        return None

    def reassign_line_item(self, mapping_id: str, code: str, name: str, bucket: str) -> Optional[LineItemMapping]:
        for i, item in enumerate(self.line_items):
            if item.mapping_id == mapping_id:
                item_dict = item.model_dump()
                item_dict.update({
                    'unspsc_code': code,
                    'unspsc_category_name': name,
                    'core_bucket': bucket,
                    'status': 'Confirmed',
                    'ai_confidence': 99.1
                })
                self.line_items[i] = LineItemMapping(**item_dict)
                return self.line_items[i]
        return None

    # Analytics
    def get_vendor_rankings(self) -> List[VendorPriceRank]:
        return self.vendor_rankings

    # Savings
    def get_opportunities(self) -> List[SavingsOpportunity]:
        return self.opportunities

    def update_opportunity_status(self, opp_id: str, status: str) -> Optional[SavingsOpportunity]:
        for i, opp in enumerate(self.opportunities):
            if opp.opp_id == opp_id:
                opp_dict = opp.model_dump()
                opp_dict['status'] = status
                self.opportunities[i] = SavingsOpportunity(**opp_dict)
                return self.opportunities[i]
        return None

    # Funnel
    def get_funnel_stages(self) -> List[ConversionFunnelPhase]:
        return self.funnel_stages

    def update_funnel_stage(self, phase_num: int, updates: Dict[str, Any]) -> Optional[ConversionFunnelPhase]:
        for i, p in enumerate(self.funnel_stages):
            if p.phase_num == phase_num:
                p_dict = p.model_dump()
                p_dict.update(updates)
                self.funnel_stages[i] = ConversionFunnelPhase(**p_dict)
                return self.funnel_stages[i]
        return None

    # Category & Vendor Breakdowns
    def get_category_year_details(self) -> List[CategoryYearDetail]:
        return self.category_year_details

    def set_category_year_details(self, details: List[CategoryYearDetail]):
        self.category_year_details = details

    def get_vendor_year_details(self) -> List[VendorYearDetail]:
        return self.vendor_year_details

    def set_vendor_year_details(self, details: List[VendorYearDetail]):
        self.vendor_year_details = details

    def set_categories(self, categories: List[SpendCategorySummary]):
        self.categories = categories

    def set_line_items(self, items: List[LineItemMapping]):
        self.line_items = items

    def set_validation_records(self, records: List[ValidationPreCheckRecord]):
        self.validation_records = records

    def set_vendor_rankings(self, rankings: List[VendorPriceRank]):
        self.vendor_rankings = rankings

    def set_opportunities(self, opportunities: List[SavingsOpportunity]):
        self.opportunities = opportunities

    # Market Indices
    def get_market_indices(self) -> List[MarketIndexRecord]:
        return [
            MarketIndexRecord(index_id='IDX-ICIS-01', index_code='ICIS-CHEM-BENCHMARK', commodity_name='ICIS Chemical Benchmark Index', price_date='2026-08-01', benchmark_value=104.2, change_pct_36mo=-4.2),
            MarketIndexRecord(index_id='IDX-LME-02', index_code='LME-METALS-INDEX', commodity_name='LME Base Metals Index', price_date='2026-08-01', benchmark_value=112.5, change_pct_36mo=+2.1),
            MarketIndexRecord(index_id='IDX-RISI-03', index_code='RISI-PAPER-INDEX', commodity_name='Fastmarkets RISI Containerboard Index', price_date='2026-08-01', benchmark_value=98.6, change_pct_36mo=-1.4),
            MarketIndexRecord(index_id='IDX-DREWRY-04', index_code='DREWRY-WCI-INDEX', commodity_name='Drewry World Container Freight Index', price_date='2026-08-01', benchmark_value=114.6, change_pct_36mo=+14.6),
            MarketIndexRecord(index_id='IDX-PLATTS-05', index_code='PLATTS-POLYMER-INDEX', commodity_name='Platts Global Polymer Index', price_date='2026-08-01', benchmark_value=103.8, change_pct_36mo=+3.8)
        ]

    # Schema
    def get_schema_entities(self) -> List[SchemaEntity]:
        return self.schema_entities

db_service = DatabaseService()


