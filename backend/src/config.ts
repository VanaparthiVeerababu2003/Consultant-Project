import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

export const config = {
  port: process.env.PORT ? parseInt(process.env.PORT, 10) : 5000,
  uploadDir: path.join(__dirname, '..', 'uploads'),
  unspscPath: path.join(__dirname, '..', '..', 'src', 'data', 'unspscDictionary.json'),
  
  // Benchmark Yahoo Finance FX rates to INR
  yahooFinanceRates: {
    USD: { 2023: 82.60, 2024: 83.50, 2025: 84.80, 2026: 86.10, default: 83.80 },
    EUR: { 2023: 89.50, 2024: 90.80, 2025: 91.40, 2026: 92.80, default: 91.10 },
    GBP: { 2023: 102.80, 2024: 106.50, 2025: 108.20, 2026: 110.00, default: 106.50 },
    INR: { 2023: 1.00, 2024: 1.00, 2025: 1.00, 2026: 1.00, default: 1.00 },
    AED: { 2023: 22.50, 2024: 22.75, 2025: 23.10, 2026: 23.45, default: 22.80 },
    JPY: { 2023: 0.59, 2024: 0.54, 2025: 0.56, 2026: 0.58, default: 0.56 },
    SGD: { 2023: 61.50, 2024: 62.40, 2025: 63.80, 2026: 64.90, default: 62.70 },
    AUD: { 2023: 54.80, 2024: 55.20, 2025: 56.10, 2026: 57.00, default: 55.40 },
    CAD: { 2023: 61.20, 2024: 61.50, 2025: 62.10, 2026: 63.00, default: 61.60 },
    CHF: { 2023: 92.10, 2024: 94.30, 2025: 96.00, 2026: 97.50, default: 94.80 }
  } as Record<string, Record<string | number, number>>
};

export const getFxRateToINR = (currencyCode: string = 'USD', year: number = 2024): number => {
  const curr = currencyCode.toUpperCase().trim();
  const rates = config.yahooFinanceRates[curr];
  if (!rates) return config.yahooFinanceRates.USD.default;
  return rates[year] || rates.default || 83.80;
};
