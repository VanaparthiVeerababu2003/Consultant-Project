import express, { Request, Response, NextFunction } from 'express';
import cors from 'cors';
import { config } from './config.js';

// Import route modules
import { tenantRouter } from './routes/tenantRoutes.js';
import { ingestionRouter } from './routes/ingestionRoutes.js';
import { validationRouter } from './routes/validationRoutes.js';
import { categorizationRouter } from './routes/categorizationRoutes.js';
import { analyticsRouter } from './routes/analyticsRoutes.js';
import { savingsRouter } from './routes/savingsRoutes.js';
import { conversionRouter } from './routes/conversionRoutes.js';
import { unspscRouter } from './routes/unspscRoutes.js';
import { reportRouter } from './routes/reportRoutes.js';
import { schemaRouter } from './routes/schemaRoutes.js';

const app = express();

// Global Middlewares
app.use(cors({ origin: '*' }));
app.use(express.json({ limit: '50mb' }));
app.use(express.urlencoded({ extended: true, limit: '50mb' }));

// Request Logging
app.use((req: Request, res: Response, next: NextFunction) => {
  const start = Date.now();
  res.on('finish', () => {
    const duration = Date.now() - start;
    console.log(`[${new Date().toISOString()}] ${req.method} ${req.originalUrl} - ${res.statusCode} (${duration}ms)`);
  });
  next();
});

// Health check endpoint
app.get('/api/health', (req: Request, res: Response) => {
  res.json({
    status: 'online',
    platform: 'PROCUCEV AI Procurement Advisory Engine Backend',
    timestamp: new Date().toISOString(),
    port: config.port
  });
});

// Mount Routes
app.use('/api/tenant', tenantRouter);
app.use('/api/ingestion', ingestionRouter);
app.use('/api/validation', validationRouter);
app.use('/api/categorization', categorizationRouter);
app.use('/api/analytics', analyticsRouter);
app.use('/api/savings', savingsRouter);
app.use('/api/conversion', conversionRouter);
app.use('/api/unspsc', unspscRouter);
app.use('/api/reports', reportRouter);
app.use('/api/schema', schemaRouter);

// 404 Catch-all
app.use((req: Request, res: Response) => {
  res.status(404).json({ success: false, message: `Route not found: ${req.method} ${req.originalUrl}` });
});

// Global Error Handler
app.use((err: any, req: Request, res: Response, next: NextFunction) => {
  console.error('Unhandled Server Error:', err);
  res.status(500).json({
    success: false,
    message: err.message || 'Internal Server Error',
    error: process.env.NODE_ENV === 'development' ? err : undefined
  });
});

// Start Server
app.listen(config.port, () => {
  console.log(`=======================================================`);
  console.log(`🚀 PROCUCEV Backend API Server running on port ${config.port}`);
  console.log(`👉 Health Check: http://localhost:${config.port}/api/health`);
  console.log(`👉 API Endpoints: http://localhost:${config.port}/api/...`);
  console.log(`=======================================================`);
});

export default app;
