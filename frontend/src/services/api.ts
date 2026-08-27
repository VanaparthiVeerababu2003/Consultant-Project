import {
  TenantMaster,
  RawDocumentIngestion,
  ValidationPreCheckRecord,
  SpendCategorySummary,
  LineItemMapping,
  VendorPriceRank,
  SavingsOpportunity,
  ConversionFunnelPhase,
  CategoryYearDetail,
  VendorYearDetail
} from '../types';

const API_BASE = (import.meta.env.VITE_API_URL as string) || '/api';

class ApiClient {
  private async request<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
    const url = `${API_BASE}${endpoint}`;
    const headers = {
      'Content-Type': 'application/json',
      ...(options.headers || {})
    };

    try {
      const response = await fetch(url, {
        ...options,
        headers
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({ message: response.statusText }));
        throw new Error(errorData.message || `HTTP error! status: ${response.status}`);
      }

      const json = await response.json();
      return json.data !== undefined ? json.data : json;
    } catch (err: any) {
      console.warn(`[API] Request to ${url} failed:`, err.message);
      throw err;
    }
  }

  // Health check
  async checkHealth(): Promise<{ status: string; platform: string }> {
    const res = await fetch(`${API_BASE}/health`);
    return res.json();
  }

  // Tenant APIs
  async getTenant(): Promise<TenantMaster> {
    return this.request<TenantMaster>('/tenant');
  }

  async updateTenant(updates: Partial<TenantMaster>): Promise<TenantMaster> {
    return this.request<TenantMaster>('/tenant', {
      method: 'PUT',
      body: JSON.stringify(updates)
    });
  }

  // Ingestion APIs
  async getIngestionQueue(): Promise<RawDocumentIngestion[]> {
    return this.request<RawDocumentIngestion[]>('/ingestion/queue');
  }

  async getCategoryBreakdowns(): Promise<CategoryYearDetail[]> {
    return this.request<CategoryYearDetail[]>('/ingestion/category-breakdowns');
  }

  async getVendorBreakdowns(): Promise<VendorYearDetail[]> {
    return this.request<VendorYearDetail[]>('/ingestion/vendor-breakdowns');
  }

  async uploadDocument(
    file: File,
    tenantId?: string
  ): Promise<{
    doc: RawDocumentIngestion;
    records_count: number;
    total_spend_inr_cr: number;
    detected_currencies?: string[];
    sample_validation_records: ValidationPreCheckRecord[];
    category_year_details?: CategoryYearDetail[];
    vendor_year_details?: VendorYearDetail[];
    categories?: SpendCategorySummary[];
    line_items?: LineItemMapping[];
  }> {
    const formData = new FormData();
    formData.append('file', file);
    if (tenantId) formData.append('tenant_id', tenantId);

    const response = await fetch(`${API_BASE}/ingestion/upload`, {
      method: 'POST',
      body: formData
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ message: response.statusText }));
      throw new Error(errorData.message || `Upload failed: ${response.status}`);
    }

    const json = await response.json();
    return json.data;
  }


  async deleteDocument(docId: string): Promise<boolean> {
    const res = await this.request<{ success: boolean }>(`/ingestion/${docId}`, {
      method: 'DELETE'
    });
    return !!res;
  }

  // Validation Pre-Check APIs
  async getValidationRecords(): Promise<ValidationPreCheckRecord[]> {
    return this.request<ValidationPreCheckRecord[]>('/validation/records');
  }

  async fixCurrency(
    recordId: string,
    selectedCurrency: string,
    convertedAmount: number
  ): Promise<ValidationPreCheckRecord> {
    return this.request<ValidationPreCheckRecord>('/validation/fix-currency', {
      method: 'POST',
      body: JSON.stringify({
        record_id: recordId,
        selected_currency: selectedCurrency,
        converted_amount: convertedAmount
      })
    });
  }

  async mergeVendor(
    recordId: string,
    masterVendorId: string,
    masterVendorName: string
  ): Promise<ValidationPreCheckRecord> {
    return this.request<ValidationPreCheckRecord>('/validation/merge-vendor', {
      method: 'POST',
      body: JSON.stringify({
        record_id: recordId,
        master_vendor_id: masterVendorId,
        master_vendor_name: masterVendorName
      })
    });
  }

  async applyBlanketFixes(): Promise<ValidationPreCheckRecord[]> {
    return this.request<ValidationPreCheckRecord[]>('/validation/blanket-fix', {
      method: 'POST'
    });
  }

  async resetValidationRecords(): Promise<ValidationPreCheckRecord[]> {
    return this.request<ValidationPreCheckRecord[]>('/validation/reset', {
      method: 'POST'
    });
  }

  // Categorization APIs
  async getCategories(): Promise<SpendCategorySummary[]> {
    return this.request<SpendCategorySummary[]>('/categorization/categories');
  }

  async getLineItems(): Promise<LineItemMapping[]> {
    return this.request<LineItemMapping[]>('/categorization/line-items');
  }

  async confirmLineItem(mappingId: string): Promise<LineItemMapping> {
    return this.request<LineItemMapping>(`/categorization/confirm/${mappingId}`, {
      method: 'POST'
    });
  }

  async reassignLineItem(
    mappingId: string,
    unspscCode: string,
    unspscName: string,
    coreBucket: string
  ): Promise<LineItemMapping> {
    return this.request<LineItemMapping>('/categorization/reassign', {
      method: 'POST',
      body: JSON.stringify({
        mapping_id: mappingId,
        unspsc_code: unspscCode,
        unspsc_category_name: unspscName,
        core_bucket: coreBucket
      })
    });
  }

  async runAICategorization(): Promise<LineItemMapping[]> {
    return this.request<LineItemMapping[]>('/categorization/run-ai', {
      method: 'POST'
    });
  }

  // Analytics APIs
  async getVendorRankings(): Promise<VendorPriceRank[]> {
    return this.request<VendorPriceRank[]>('/analytics/vendor-rankings');
  }

  // Savings Engine APIs
  async getOpportunities(): Promise<SavingsOpportunity[]> {
    return this.request<SavingsOpportunity[]>('/savings/opportunities');
  }

  async pushToProCPX(oppId: string, rfqTitle?: string): Promise<any> {
    return this.request<any>('/savings/push-procpx', {
      method: 'POST',
      body: JSON.stringify({ opp_id: oppId, rfq_title: rfqTitle })
    });
  }

  async pushToDPSNXT(oppId: string, rules?: string): Promise<any> {
    return this.request<any>('/savings/push-dpsnxt', {
      method: 'POST',
      body: JSON.stringify({ opp_id: oppId, rate_card_rules: rules })
    });
  }

  // SaaS Conversion Funnel APIs
  async getFunnelStages(): Promise<ConversionFunnelPhase[]> {
    return this.request<ConversionFunnelPhase[]>('/conversion/stages');
  }

  async updateFunnelStage(phaseNum: number, updates: Partial<ConversionFunnelPhase>): Promise<ConversionFunnelPhase> {
    return this.request<ConversionFunnelPhase>(`/conversion/stages/${phaseNum}`, {
      method: 'PUT',
      body: JSON.stringify(updates)
    });
  }

  // UNSPSC Lookup
  async searchUnspsc(query: string, limit = 25): Promise<Array<{ code: string; title: string }>> {
    return this.request<Array<{ code: string; title: string }>>(`/unspsc/search?q=${encodeURIComponent(query)}&limit=${limit}`);
  }

  // Executive Diagnostic Report
  async getExecutiveSummaryReport(): Promise<any> {
    return this.request<any>('/reports/executive-summary');
  }

  // Schema Entities
  async getSchemaEntities(): Promise<any[]> {
    return this.request<any[]>('/schema/entities');
  }
}

export const api = new ApiClient();
