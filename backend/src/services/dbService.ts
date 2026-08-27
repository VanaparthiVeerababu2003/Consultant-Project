import {
  TenantMaster,
  RawDocumentIngestion,
  ValidationPreCheckRecord,
  SpendCategorySummary,
  CategoryYearDetail,
  VendorYearDetail,
  LineItemMapping,
  VendorPriceRank,
  SavingsOpportunity,
  ConversionFunnelPhase,
  SchemaEntity
} from '../types/index.js';

class DatabaseService {
  private tenant: TenantMaster = {
    tenant_id: 'TNT-GLOBAL-8902',
    enterprise_name: 'Apex Industrial Dynamics (Fortune 500)',
    region: 'GLOBAL',
    base_currency: 'INR',
    status: 'ACTIVE',
    total_spend_evaluated: 87400000,
    total_spend_evaluated_inr: 732.41
  };

  private ingestionQueue: RawDocumentIngestion[] = [
    {
      doc_id: 'DOC-9041',
      tenant_id: 'TNT-GLOBAL-8902',
      file_name: 'Purchase_History_2023_2026.xlsx',
      file_type: 'XLSX',
      file_size_mb: 48.2,
      ocr_status: 'Completed',
      progress: 100,
      uploaded_at: '2026-08-24 09:14:22',
      records_count: 44530,
      detected_currencies: ['USD', 'EUR', 'GBP', 'INR', 'AED'],
      converted_inr_crores: 732.41
    }
  ];

  private validationRecords: ValidationPreCheckRecord[] = [
    {
      record_id: 'REC-8841',
      po_number: 'PO-2024-99812',
      vendor_name: 'Continental Polymer S.A.',
      raw_desc: 'High Density Polyethylene Granules (25kg Bags)',
      order_quantity: 1000,
      net_price: 145.0,
      subtotal_raw: 145000,
      amount: 145000,
      raw_currency: 'EUR',
      amount_inr: 13166000,
      inr_crores: 1.32,
      fx_rate_applied: 90.80,
      spend_year: 2024,
      column_l_code: '13101502',
      core_category: 'Direct Materials',
      issue_flag: 'Missing Currency Code',
      action_status: 'Fix (INR)',
      resolved: false
    },
    {
      record_id: 'REC-8842',
      po_number: 'PO-2025-11029',
      vendor_name: 'DHL Logistics GmbH / DHL Express US',
      raw_desc: 'Cross-Border Air Express & Customs Clearance Fee',
      order_quantity: 320,
      net_price: 120.0,
      subtotal_raw: 38400,
      amount: 38400,
      raw_currency: 'USD',
      amount_inr: 3256320,
      inr_crores: 0.33,
      fx_rate_applied: 84.80,
      spend_year: 2025,
      column_l_code: '78101801',
      core_category: 'Logistics & Freight',
      issue_flag: 'Unmapped Supplier Name',
      action_status: 'Merge Vendor',
      resolved: false
    },
    {
      record_id: 'REC-8843',
      po_number: 'PO-2025-44910',
      vendor_name: 'Amcor Packaging Group',
      raw_desc: 'Double Wall Corrugated Pallet Container 48x40x36',
      order_quantity: 2000,
      net_price: 44.6,
      subtotal_raw: 89200,
      amount: 89200,
      raw_currency: 'USD',
      amount_inr: 7564160,
      inr_crores: 0.76,
      fx_rate_applied: 84.80,
      spend_year: 2025,
      column_l_code: '14121506',
      core_category: 'Packaging Materials',
      issue_flag: 'Passed Clean',
      action_status: 'Ready',
      resolved: true
    },
    {
      record_id: 'REC-8844',
      po_number: 'PO-2023-77123',
      vendor_name: 'Acme Chemical Co. LLC',
      raw_desc: 'Hydrochloric Acid 37% Tech Grade Bulk Tanker',
      order_quantity: 650,
      net_price: 300.0,
      subtotal_raw: 195000,
      amount: 195000,
      raw_currency: 'GBP',
      amount_inr: 20046000,
      inr_crores: 2.00,
      fx_rate_applied: 102.80,
      spend_year: 2023,
      column_l_code: '12352204',
      core_category: 'Direct Materials',
      issue_flag: 'Tax Discrepancy',
      action_status: 'Reviewed',
      resolved: false
    },
    {
      record_id: 'REC-8845',
      po_number: 'PO-2023-33901',
      vendor_name: 'Flowserve Industrial Services',
      raw_desc: 'Emergency Centrifugal Pump Impeller Re-machining',
      order_quantity: 50,
      net_price: 850.0,
      subtotal_raw: 42500,
      amount: 42500,
      raw_currency: 'AED',
      amount_inr: 956250,
      inr_crores: 0.10,
      fx_rate_applied: 22.50,
      spend_year: 2023,
      column_l_code: '40151501',
      core_category: 'Indirect & MRO',
      issue_flag: 'Passed Clean',
      action_status: 'Ready',
      resolved: true
    },
    {
      record_id: 'REC-8846',
      po_number: 'PO-2026-10022',
      vendor_name: 'Crown Paper Box Corp',
      raw_desc: 'Reinforced Shipping Cartons Heavy Duty 32ECT',
      order_quantity: 10000,
      net_price: 6.73,
      subtotal_raw: 67300,
      amount: 67300,
      raw_currency: 'USD',
      amount_inr: 5821450,
      inr_crores: 0.58,
      fx_rate_applied: 86.50,
      spend_year: 2026,
      column_l_code: '14121506',
      core_category: 'Packaging Materials',
      issue_flag: 'Passed Clean',
      action_status: 'Ready',
      resolved: true
    }
  ];

  private categories: SpendCategorySummary[] = [
    {
      id: 'direct',
      name: 'Direct Materials',
      spend: 42800000,
      spend_inr: 3586600000,
      spend_inr_crores: 358.66,
      targetReductionPct: 18.5,
      lineItemsCount: 14220,
      color: '#0284c7',
      column_l_code: '12352204, 13101502',
      spend_2023: 13400000,
      spend_2024: 14200000,
      spend_2025_26: 15200000,
      spend_inr_2023: 1106800000,
      spend_inr_2024: 1185700000,
      spend_inr_2025_26: 1294100000
    },
    {
      id: 'packaging',
      name: 'Packaging Materials',
      spend: 18200000,
      spend_inr: 1525200000,
      spend_inr_crores: 152.52,
      targetReductionPct: 16.1,
      lineItemsCount: 5110,
      color: '#2563eb',
      column_l_code: '14121506, 31201501',
      spend_2023: 5800000,
      spend_2024: 6100000,
      spend_2025_26: 6300000,
      spend_inr_2023: 479100000,
      spend_inr_2024: 509300000,
      spend_inr_2025_26: 536800000
    },
    {
      id: 'indirect',
      name: 'Indirect & MRO',
      spend: 15400000,
      spend_inr: 1290500000,
      spend_inr_crores: 129.05,
      targetReductionPct: 14.2,
      lineItemsCount: 11200,
      color: '#7c3aed',
      column_l_code: '40151501, 31171501',
      spend_2023: 4900000,
      spend_2024: 5200000,
      spend_2025_26: 5300000,
      spend_inr_2023: 404700000,
      spend_inr_2024: 434200000,
      spend_inr_2025_26: 451600000
    },
    {
      id: 'logistics',
      name: 'Logistics & Freight',
      spend: 11000000,
      spend_inr: 921800000,
      spend_inr_crores: 92.18,
      targetReductionPct: 12.0,
      lineItemsCount: 7700,
      color: '#059669',
      column_l_code: '78101801, 78141501',
      spend_2023: 3500000,
      spend_2024: 3700000,
      spend_2025_26: 3800000,
      spend_inr_2023: 289100000,
      spend_inr_2024: 308900000,
      spend_inr_2025_26: 323800000
    }
  ];

  private lineItems: LineItemMapping[] = [
    {
      mapping_id: 'MAP-10491',
      line_item_id: 'LIT-88401',
      raw_desc: 'High Density Polyethylene Granules (25kg Bags)',
      vendor_identified: 'Continental Polymer S.A.',
      master_supplier_id: 'VND-CP-901',
      unspsc_code: '13101502',
      unspsc_category_name: 'Polyethylene plastics',
      core_bucket: 'Direct Materials',
      ai_confidence: 98.4,
      status: 'Confirmed',
      unit_price: 145.0,
      qty: 1000,
      total_spend: 145000,
      raw_currency: 'EUR',
      amount_inr: 13166000,
      inr_crores: 1.32,
      fx_rate_applied: 90.80,
      invoice_date: '2024-03-12',
      spend_year: 2024,
      po_number: 'PO-2024-99812'
    },
    {
      mapping_id: 'MAP-10492',
      line_item_id: 'LIT-88402',
      raw_desc: 'Cross-Border Air Express & Customs Clearance Fee',
      vendor_identified: 'DHL Express Global Forwarding',
      master_supplier_id: 'VND-DHL-404',
      unspsc_code: '78101801',
      unspsc_category_name: 'Air cargo transport services',
      core_bucket: 'Logistics & Freight',
      ai_confidence: 96.7,
      status: 'Confirmed',
      unit_price: 120.0,
      qty: 320,
      total_spend: 38400,
      raw_currency: 'USD',
      amount_inr: 3256320,
      inr_crores: 0.33,
      fx_rate_applied: 84.80,
      invoice_date: '2025-05-18',
      spend_year: 2025,
      po_number: 'PO-2025-11029'
    },
    {
      mapping_id: 'MAP-10493',
      line_item_id: 'LIT-88403',
      raw_desc: 'Double Wall Corrugated Pallet Container 48x40x36',
      vendor_identified: 'Amcor Packaging Group',
      master_supplier_id: 'VND-AMC-771',
      unspsc_code: '14121506',
      unspsc_category_name: 'Corrugated boxes',
      core_bucket: 'Packaging Materials',
      ai_confidence: 99.2,
      status: 'Confirmed',
      unit_price: 44.6,
      qty: 2000,
      total_spend: 89200,
      raw_currency: 'USD',
      amount_inr: 7564160,
      inr_crores: 0.76,
      fx_rate_applied: 84.80,
      invoice_date: '2025-06-20',
      spend_year: 2025,
      po_number: 'PO-2025-44910'
    },
    {
      mapping_id: 'MAP-10494',
      line_item_id: 'LIT-88404',
      raw_desc: 'Hydrochloric Acid 37% Tech Grade Bulk Tanker',
      vendor_identified: 'Acme Chemical Co. LLC',
      master_supplier_id: 'VND-ACM-101',
      unspsc_code: '12352204',
      unspsc_category_name: 'Inorganic acids & derivatives',
      core_bucket: 'Direct Materials',
      ai_confidence: 91.5,
      status: 'Pending Review',
      unit_price: 300.0,
      qty: 650,
      total_spend: 195000,
      raw_currency: 'GBP',
      amount_inr: 20046000,
      inr_crores: 2.00,
      fx_rate_applied: 102.80,
      invoice_date: '2023-11-04',
      spend_year: 2023,
      po_number: 'PO-2023-77123'
    },
    {
      mapping_id: 'MAP-10495',
      line_item_id: 'LIT-88405',
      raw_desc: 'Emergency Centrifugal Pump Impeller Re-machining',
      vendor_identified: 'Flowserve Industrial Services',
      master_supplier_id: 'VND-FLW-502',
      unspsc_code: '40151501',
      unspsc_category_name: 'Centrifugal pumps and parts',
      core_bucket: 'Indirect & MRO',
      ai_confidence: 97.9,
      status: 'Confirmed',
      unit_price: 850.0,
      qty: 50,
      total_spend: 42500,
      raw_currency: 'AED',
      amount_inr: 956250,
      inr_crores: 0.10,
      fx_rate_applied: 22.50,
      invoice_date: '2023-09-15',
      spend_year: 2023,
      po_number: 'PO-2023-33901'
    }
  ];

  private vendorRankings: VendorPriceRank[] = [
    {
      vendor_name: 'Acme Chemical Global LLC',
      master_id: 'VND-ACM-101',
      category: 'Direct Mat.',
      price_creep_pct: 34.8,
      total_spend: 14800000,
      total_spend_inr_cr: 124.02,
      risk_status: 'HIGH CREEP',
      variance_leakage_usd: 3820000,
      variance_leakage_inr_cr: 32.01,
      benchmark_index: 'ICIS Chemical Benchmark',
      last_36mo_trend: [100, 104, 109, 116, 122, 128, 134.8]
    },
    {
      vendor_name: 'Apex Precision Tools Inc.',
      master_id: 'VND-APX-882',
      category: 'Indirect / MRO',
      price_creep_pct: 28.2,
      total_spend: 9200000,
      total_spend_inr_cr: 77.10,
      risk_status: 'HIGH CREEP',
      variance_leakage_usd: 2150000,
      variance_leakage_inr_cr: 18.02,
      benchmark_index: 'PPI Cutting Tools Index',
      last_36mo_trend: [100, 103, 108, 114, 121, 125, 128.2]
    },
    {
      vendor_name: 'Amcor Packaging Group',
      master_id: 'VND-AMC-771',
      category: 'Packaging',
      price_creep_pct: 19.4,
      total_spend: 18200000,
      total_spend_inr_cr: 152.52,
      risk_status: 'REVIEW',
      variance_leakage_usd: 1940000,
      variance_leakage_inr_cr: 16.26,
      benchmark_index: 'Fastmarkets RISI Paper Index',
      last_36mo_trend: [100, 102, 106, 111, 115, 117, 119.4]
    },
    {
      vendor_name: 'DHL Global Forwarding',
      master_id: 'VND-DHL-404',
      category: 'Freight',
      price_creep_pct: 14.6,
      total_spend: 11000000,
      total_spend_inr_cr: 92.18,
      risk_status: 'REVIEW',
      variance_leakage_usd: 980000,
      variance_leakage_inr_cr: 8.21,
      benchmark_index: 'Drewry World Container Index',
      last_36mo_trend: [100, 106, 112, 118, 114, 112, 114.6]
    },
    {
      vendor_name: 'Continental Polymer S.A.',
      master_id: 'VND-CP-901',
      category: 'Direct Mat.',
      price_creep_pct: 4.2,
      total_spend: 28000000,
      total_spend_inr_cr: 234.64,
      risk_status: 'ALIGNED',
      variance_leakage_usd: 210000,
      variance_leakage_inr_cr: 1.76,
      benchmark_index: 'Platts Polymer Benchmark',
      last_36mo_trend: [100, 101, 103, 102, 104, 103, 104.2]
    }
  ];

  private opportunities: SavingsOpportunity[] = [
    {
      opp_id: 'SAV-OPP-901',
      category: 'Direct Materials',
      title: 'Acme Chemical Index-Pegged Price Renegotiation',
      current_spend: 14800000,
      current_spend_inr_cr: 124.02,
      target_savings_pct: 22.5,
      est_savings: 3330000,
      est_savings_inr_cr: 27.91,
      recommended_action: 'Lock formula-based price tied to ICIS Polymer Index with quarterly retrospective true-ups.',
      push_to_module: 'proCPX',
      status: 'Identified',
      risk_level: 'Low',
      contract_leak_type: 'Formula Index Decoupling'
    },
    {
      opp_id: 'SAV-OPP-902',
      category: 'Indirect & MRO',
      title: 'MRO Catalog Tail Consolidation & Master Rate Card',
      current_spend: 9200000,
      current_spend_inr_cr: 77.10,
      target_savings_pct: 18.0,
      est_savings: 1656000,
      est_savings_inr_cr: 13.88,
      recommended_action: 'Execute automated reverse e-Auction across top 3 industrial tooling distributors via proCPX.',
      push_to_module: 'proCPX',
      status: 'Identified',
      risk_level: 'Medium',
      contract_leak_type: 'Maverick Off-Contract Spend'
    },
    {
      opp_id: 'SAV-OPP-903',
      category: 'Packaging Materials',
      title: 'Corrugated Packaging Specification Standardization',
      current_spend: 18200000,
      current_spend_inr_cr: 152.52,
      target_savings_pct: 14.5,
      est_savings: 2639000,
      est_savings_inr_cr: 22.12,
      recommended_action: 'Harmonize 48 custom carton box SKUs into 9 universal master cartons; push rate cards to DPS NXT.',
      push_to_module: 'DPS NXT',
      status: 'Identified',
      risk_level: 'Low',
      contract_leak_type: 'SKU Proliferation & Price Creep'
    },
    {
      opp_id: 'SAV-OPP-904',
      category: 'Logistics & Freight',
      title: 'Global Air Freight Spot vs Contract Arbitrage',
      current_spend: 11000000,
      current_spend_inr_cr: 92.18,
      target_savings_pct: 12.0,
      est_savings: 1320000,
      est_savings_inr_cr: 11.06,
      recommended_action: 'Enforce real-time lane benchmark rate limits on DHL & Kuehne+Nagel lanes via DPS NXT integration.',
      push_to_module: 'DPS NXT',
      status: 'Identified',
      risk_level: 'Low',
      contract_leak_type: 'Spot Lane Surcharge Premium'
    }
  ];

  private funnelStages: ConversionFunnelPhase[] = [
    {
      phase_num: 1,
      phase_name: 'Diagnostic & Opportunity Unveiling',
      platform_actionable_focus: 'Consulting Advisory, ETL Ingestion & Anomaly Pre-Check',
      value_outcome_delivered: 'Quantified $9.8M (₹82.1 Cr) verified savings leakages across 4 categories',
      commercial_lock_in_metric: 'Diagnostic Delivered — 100% Diagnostic Milestone Completed',
      completion_pct: 100,
      status: 'Completed'
    },
    {
      phase_num: 2,
      phase_name: 'Strategic Execution & Sourcing Sprints',
      platform_actionable_focus: 'Push to proCPX e-Sourcing Engine & Competitive RFQ Negotiation',
      value_outcome_delivered: 'Contracted $4.98M immediate realized savings with top chemical and MRO suppliers',
      commercial_lock_in_metric: 'Active proCPX Sourcing Sprints — 65% Phase Realized',
      completion_pct: 65,
      status: 'In Progress'
    },
    {
      phase_num: 3,
      phase_name: 'Continuous Rate Enforcement & DPS NXT Lock-in',
      platform_actionable_focus: 'Deploy Index Pegging & Automated Rate Card Auditing in DPS NXT',
      value_outcome_delivered: 'Multi-year SaaS recurring enterprise subscription with zero spend creep',
      commercial_lock_in_metric: 'Annual Enterprise SaaS Contract ($240k ARR)',
      completion_pct: 25,
      status: 'Upcoming'
    }
  ];

  private schemaEntities: SchemaEntity[] = [
    {
      entity_name: 'Tenant_Master',
      system_usage: 'Multi-tenant enterprise partition, subscription tier, and spend baseline.',
      primary_attributes: 'tenant_id, enterprise_name, region, base_currency, status, created_at',
      sample_records: [
        {
          tenant_id: 'TNT-GLOBAL-8902',
          enterprise_name: 'Apex Industrial Dynamics (Fortune 500)',
          region: 'GLOBAL',
          base_currency: 'INR',
          status: 'ACTIVE',
          total_spend_evaluated_inr: 732.41
        }
      ]
    },
    {
      entity_name: 'Raw_Document_Ingestion',
      system_usage: 'Tracks uploaded ERP files, OCR parsing stages, and batch spend calculations.',
      primary_attributes: 'doc_id, tenant_id, file_name, file_type, file_size_mb, ocr_status, uploaded_at',
      sample_records: [
        {
          doc_id: 'DOC-9041',
          tenant_id: 'TNT-GLOBAL-8902',
          file_name: 'Purchase_History_2023_2026.xlsx',
          file_type: 'XLSX',
          file_size_mb: 48.2,
          records_count: 44530
        }
      ]
    },
    {
      entity_name: 'Spend_Line_Items',
      system_usage: 'Stores normalized line-item PO and invoice transaction details.',
      primary_attributes: 'line_item_id, doc_id, tenant_id, po_number, invoice_date, vendor_id, raw_desc, unit_price, qty, total_spend',
      sample_records: [
        {
          line_item_id: 'LIT-88401',
          po_number: 'PO-2024-99812',
          raw_desc: 'High Density Polyethylene Granules',
          total_spend: 145000,
          amount_inr: 13166000
        }
      ]
    },
    {
      entity_name: 'AI_Taxonomy_Mapping',
      system_usage: 'Maps raw descriptions to UNSPSC codes, core buckets, and confidence metrics.',
      primary_attributes: 'mapping_id, line_item_id, unspsc_code, core_category, confidence_score, verified_by_user, mapped_at',
      sample_records: [
        {
          mapping_id: 'MAP-10491',
          unspsc_code: '13101502',
          core_category: 'Direct Materials',
          confidence_score: 98.4,
          status: 'Confirmed'
        }
      ]
    },
    {
      entity_name: 'Market_Indices',
      system_usage: 'Maintains historical 36-month commodity and benchmark index pricing series.',
      primary_attributes: 'index_id, index_code, commodity_name, price_date, benchmark_value',
      sample_records: [
        {
          index_code: 'ICIS_POLYMER',
          commodity_name: 'High Density Polyethylene',
          benchmark_value: 124.50
        }
      ]
    },
    {
      entity_name: 'Savings_Opportunities',
      system_usage: 'Tracks identified procurement leakages and dispatch to proCPX / DPS NXT.',
      primary_attributes: 'opp_id, tenant_id, category, current_spend, target_savings_pct, savings_usd, status, pushed_to_module',
      sample_records: [
        {
          opp_id: 'SAV-OPP-901',
          title: 'Acme Chemical Index-Pegged Price Renegotiation',
          current_spend_inr_cr: 124.02,
          est_savings_inr_cr: 27.91,
          status: 'Identified'
        }
      ]
    }
  ];

  // Tenant methods
  getTenant(): TenantMaster {
    return this.tenant;
  }

  updateTenant(updates: Partial<TenantMaster>): TenantMaster {
    this.tenant = { ...this.tenant, ...updates };
    return this.tenant;
  }

  // Ingestion methods
  getIngestionQueue(): RawDocumentIngestion[] {
    return this.ingestionQueue;
  }

  addIngestionDoc(doc: RawDocumentIngestion, replaceAll = true): RawDocumentIngestion[] {
    if (replaceAll) {
      this.ingestionQueue = [doc];
    } else {
      this.ingestionQueue = [doc, ...this.ingestionQueue];
    }
    return this.ingestionQueue;
  }

  deleteIngestionDoc(docId: string): boolean {
    const prevLen = this.ingestionQueue.length;
    this.ingestionQueue = this.ingestionQueue.filter((d) => d.doc_id !== docId);
    return this.ingestionQueue.length < prevLen;
  }

  // Validation records methods
  getValidationRecords(): ValidationPreCheckRecord[] {
    return this.validationRecords;
  }

  setValidationRecords(records: ValidationPreCheckRecord[]): ValidationPreCheckRecord[] {
    this.validationRecords = records;
    return this.validationRecords;
  }

  updateValidationRecord(recordId: string, updates: Partial<ValidationPreCheckRecord>): ValidationPreCheckRecord | null {
    const idx = this.validationRecords.findIndex((r) => r.record_id === recordId);
    if (idx === -1) return null;
    this.validationRecords[idx] = { ...this.validationRecords[idx], ...updates };
    return this.validationRecords[idx];
  }

  applyBlanketValidationFixes(): ValidationPreCheckRecord[] {
    this.validationRecords = this.validationRecords.map((r) => {
      let vendorName = r.vendor_name;
      let fxRate = r.fx_rate_applied || 83.8;
      let inrCrores = r.inr_crores;

      if (r.record_id === 'REC-8842') {
        vendorName = 'DHL Global Forwarding (VND-DHL-404)';
        fxRate = 84.80;
      }
      if (r.record_id === 'REC-8844') {
        vendorName = 'Acme Chemical Global LLC (VND-ACM-101)';
        fxRate = 106.50;
        inrCrores = 2.08;
      }
      if (r.record_id === 'REC-8841') {
        fxRate = 91.40;
        inrCrores = 1.33;
      }

      return {
        ...r,
        vendor_name: vendorName,
        issue_flag: 'Passed Clean',
        action_status: 'Ready',
        resolved: true,
        fx_rate_applied: fxRate,
        inr_crores: inrCrores
      };
    });
    return this.validationRecords;
  }

  resetValidationRecords(): ValidationPreCheckRecord[] {
    this.validationRecords = [
      {
        record_id: 'REC-8841',
        po_number: 'PO-2024-99812',
        vendor_name: 'Continental Polymer S.A.',
        raw_desc: 'High Density Polyethylene Granules (25kg Bags)',
        order_quantity: 1000,
        net_price: 145.0,
        subtotal_raw: 145000,
        amount: 145000,
        raw_currency: 'EUR',
        amount_inr: 13166000,
        inr_crores: 1.32,
        fx_rate_applied: 90.80,
        spend_year: 2024,
        column_l_code: '13101502',
        core_category: 'Direct Materials',
        issue_flag: 'Missing Currency Code',
        action_status: 'Fix (INR)',
        resolved: false
      },
      {
        record_id: 'REC-8842',
        po_number: 'PO-2025-11029',
        vendor_name: 'DHL Logistics GmbH / DHL Express US',
        raw_desc: 'Cross-Border Air Express & Customs Clearance Fee',
        order_quantity: 320,
        net_price: 120.0,
        subtotal_raw: 38400,
        amount: 38400,
        raw_currency: 'USD',
        amount_inr: 3256320,
        inr_crores: 0.33,
        fx_rate_applied: 84.80,
        spend_year: 2025,
        column_l_code: '78101801',
        core_category: 'Logistics & Freight',
        issue_flag: 'Unmapped Supplier Name',
        action_status: 'Merge Vendor',
        resolved: false
      },
      {
        record_id: 'REC-8843',
        po_number: 'PO-2025-44910',
        vendor_name: 'Amcor Packaging Group',
        raw_desc: 'Double Wall Corrugated Pallet Container 48x40x36',
        order_quantity: 2000,
        net_price: 44.6,
        subtotal_raw: 89200,
        amount: 89200,
        raw_currency: 'USD',
        amount_inr: 7564160,
        inr_crores: 0.76,
        fx_rate_applied: 84.80,
        spend_year: 2025,
        column_l_code: '14121506',
        core_category: 'Packaging Materials',
        issue_flag: 'Passed Clean',
        action_status: 'Ready',
        resolved: true
      },
      {
        record_id: 'REC-8844',
        po_number: 'PO-2023-77123',
        vendor_name: 'Acme Chemical Co. LLC',
        raw_desc: 'Hydrochloric Acid 37% Tech Grade Bulk Tanker',
        order_quantity: 650,
        net_price: 300.0,
        subtotal_raw: 195000,
        amount: 195000,
        raw_currency: 'GBP',
        amount_inr: 20046000,
        inr_crores: 2.00,
        fx_rate_applied: 102.80,
        spend_year: 2023,
        column_l_code: '12352204',
        core_category: 'Direct Materials',
        issue_flag: 'Tax Discrepancy',
        action_status: 'Reviewed',
        resolved: false
      },
      {
        record_id: 'REC-8845',
        po_number: 'PO-2023-33901',
        vendor_name: 'Flowserve Industrial Services',
        raw_desc: 'Emergency Centrifugal Pump Impeller Re-machining',
        order_quantity: 50,
        net_price: 850.0,
        subtotal_raw: 42500,
        amount: 42500,
        raw_currency: 'AED',
        amount_inr: 956250,
        inr_crores: 0.10,
        fx_rate_applied: 22.50,
        spend_year: 2023,
        column_l_code: '40151501',
        core_category: 'Indirect & MRO',
        issue_flag: 'Passed Clean',
        action_status: 'Ready',
        resolved: true
      },
      {
        record_id: 'REC-8846',
        po_number: 'PO-2026-10022',
        vendor_name: 'Crown Paper Box Corp',
        raw_desc: 'Reinforced Shipping Cartons Heavy Duty 32ECT',
        order_quantity: 10000,
        net_price: 6.73,
        subtotal_raw: 67300,
        amount: 67300,
        raw_currency: 'USD',
        amount_inr: 5821450,
        inr_crores: 0.58,
        fx_rate_applied: 86.50,
        spend_year: 2026,
        column_l_code: '14121506',
        core_category: 'Packaging Materials',
        issue_flag: 'Passed Clean',
        action_status: 'Ready',
        resolved: true
      }
    ];
    return this.validationRecords;
  }

  // Categories methods
  getCategories(): SpendCategorySummary[] {
    return this.categories;
  }

  // Line items methods
  getLineItems(): LineItemMapping[] {
    return this.lineItems;
  }

  confirmLineItem(mappingId: string): LineItemMapping | null {
    const item = this.lineItems.find((m) => m.mapping_id === mappingId);
    if (!item) return null;
    item.status = 'Confirmed';
    return item;
  }

  reassignLineItem(
    mappingId: string,
    unspscCode: string,
    unspscName: string,
    coreBucket: any
  ): LineItemMapping | null {
    const item = this.lineItems.find((m) => m.mapping_id === mappingId);
    if (!item) return null;
    item.unspsc_code = unspscCode;
    item.unspsc_category_name = unspscName;
    item.core_bucket = coreBucket;
    item.status = 'Confirmed';
    item.ai_confidence = 99.1;
    return item;
  }

  // Vendor rankings methods
  getVendorRankings(): VendorPriceRank[] {
    return this.vendorRankings;
  }

  // Opportunities methods
  getOpportunities(): SavingsOpportunity[] {
    return this.opportunities;
  }

  updateOpportunityStatus(oppId: string, status: SavingsOpportunity['status']): SavingsOpportunity | null {
    const opp = this.opportunities.find((o) => o.opp_id === oppId);
    if (!opp) return null;
    opp.status = status;
    return opp;
  }

  // Funnel stages methods
  getFunnelStages(): ConversionFunnelPhase[] {
    return this.funnelStages;
  }

  updateFunnelStage(phaseNum: number, updates: Partial<ConversionFunnelPhase>): ConversionFunnelPhase | null {
    const phase = this.funnelStages.find((f) => f.phase_num === phaseNum);
    if (!phase) return null;
    Object.assign(phase, updates);
    return phase;
  }

  // Schema entities methods
  getSchemaEntities(): SchemaEntity[] {
    return this.schemaEntities;
  }
}

export const dbService = new DatabaseService();
