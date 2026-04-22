import express from 'express';
import cors from 'cors';
import 'express-async-errors'; // Pass async errors to global errorHandler
import { globalErrorHandler, AppError } from './utils/errorHandler';
import { requireAuth } from './middlewares/authMiddleware';

const app = express();

// Global Middlewares
app.use(cors());
app.use(express.json()); // Body parser

import campaignRoutes from './routes/campaignRoutes';

// Root endpoint just to verify the backend is running
app.get('/api/v1/health', (req, res) => {
    res.status(200).json({ success: true, message: 'Hasaki KOL API Server is alive' });
});

// Resources
app.use('/api/v1/campaigns', campaignRoutes);

// Example of a Protected Route (Requirement: Auth Check on Every Endpoint)
app.get('/api/v1/protected-test', requireAuth, (req, res) => {
    res.status(200).json({
        success: true,
        message: 'Authorized',
        user: req.user
    });
});

// 404 Route Handler
app.all('*', (req, res, next) => {
    next(new AppError(`Route ${req.originalUrl} not found`, 404, 'ERR_NOT_FOUND'));
});

// Global Error Handler (NO Stack trace per strict guidelines)
app.use(globalErrorHandler);

// Start server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`[🚀] Server running on port ${PORT}`);
});

export default app;
