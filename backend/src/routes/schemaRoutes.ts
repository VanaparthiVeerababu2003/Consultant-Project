import { Router, Request, Response } from 'express';
import { dbService } from '../services/dbService.js';

export const schemaRouter = Router();

const DDL_MAP: Record<string, string> = {
  Tenant_Master: `CREATE TABLE Tenant_Master (
    tenant_id VARCHAR(64) PRIMARY KEY,
    enterprise_name VARCHAR(255) NOT NULL,
    region VARCHAR(32) NOT NULL CHECK (region IN ('NA', 'EU', 'APAC', 'GLOBAL')),
    base_currency VARCHAR(8) DEFAULT 'USD',
    status VARCHAR(32) DEFAULT 'ACTIVE',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_tenant_status ON Tenant_Master(status);`,

  Raw_Document_Ingestion: `CREATE TABLE Raw_Document_Ingestion (
    doc_id VARCHAR(64) PRIMARY KEY,
    tenant_id VARCHAR(64) REFERENCES Tenant_Master(tenant_id),
    file_name VARCHAR(255) NOT NULL,
    file_type VARCHAR(16) NOT NULL,
    file_size_mb NUMERIC(10, 2),
    ocr_status VARCHAR(32) DEFAULT 'Pending',
    uploaded_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_ingestion_tenant ON Raw_Document_Ingestion(tenant_id, uploaded_at);`,

  Spend_Line_Items: `CREATE TABLE Spend_Line_Items (
    line_item_id VARCHAR(64) PRIMARY KEY,
    doc_id VARCHAR(64) REFERENCES Raw_Document_Ingestion(doc_id),
    tenant_id VARCHAR(64) REFERENCES Tenant_Master(tenant_id),
    po_number VARCHAR(128),
    invoice_date DATE NOT NULL,
    vendor_id VARCHAR(64),
    raw_desc TEXT NOT NULL,
    unit_price NUMERIC(14, 4),
    qty NUMERIC(14, 4),
    total_spend NUMERIC(16, 2) NOT NULL
);
CREATE INDEX idx_spend_items ON Spend_Line_Items(tenant_id, po_number, invoice_date);`,

  AI_Taxonomy_Mapping: `CREATE TABLE AI_Taxonomy_Mapping (
    mapping_id VARCHAR(64) PRIMARY KEY,
    line_item_id VARCHAR(64) REFERENCES Spend_Line_Items(line_item_id),
    unspsc_code VARCHAR(16) NOT NULL,
    core_category VARCHAR(64) NOT NULL,
    confidence_score NUMERIC(5, 2) NOT NULL,
    verified_by_user BOOLEAN DEFAULT FALSE,
    mapped_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_taxonomy_unspsc ON AI_Taxonomy_Mapping(unspsc_code, core_category);`,

  Market_Indices: `CREATE TABLE Market_Indices (
    index_id VARCHAR(64) PRIMARY KEY,
    index_code VARCHAR(32) NOT NULL,
    commodity_name VARCHAR(128) NOT NULL,
    price_date DATE NOT NULL,
    benchmark_value NUMERIC(14, 4) NOT NULL
);
CREATE INDEX idx_commodity_date ON Market_Indices(index_code, price_date);`,

  Savings_Opportunities: `CREATE TABLE Savings_Opportunities (
    opp_id VARCHAR(64) PRIMARY KEY,
    tenant_id VARCHAR(64) REFERENCES Tenant_Master(tenant_id),
    category VARCHAR(64) NOT NULL,
    current_spend NUMERIC(16, 2) NOT NULL,
    target_savings_pct NUMERIC(5, 2) NOT NULL,
    savings_usd NUMERIC(16, 2) NOT NULL,
    status VARCHAR(32) DEFAULT 'Identified',
    pushed_to_module VARCHAR(32) CHECK (pushed_to_module IN ('proCPX', 'DPS NXT', NULL)),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_savings_status ON Savings_Opportunities(tenant_id, status);`
};

// GET /api/schema/entities
schemaRouter.get('/entities', (req: Request, res: Response) => {
  try {
    const entities = dbService.getSchemaEntities();
    res.json({ success: true, data: entities });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});

// GET /api/schema/ddl/:entityName
schemaRouter.get('/ddl/:entityName', (req: Request, res: Response): any => {
  try {
    const { entityName } = req.params;
    const ddl = DDL_MAP[entityName];
    if (!ddl) {
      return res.status(404).json({ success: false, message: `No DDL found for ${entityName}` });
    }
    return res.json({ success: true, entity_name: entityName, ddl });
  } catch (error: any) {
    return res.status(500).json({ success: false, message: error.message });
  }
});
