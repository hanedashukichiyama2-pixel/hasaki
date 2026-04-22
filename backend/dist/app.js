"use strict";
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
const express_1 = __importDefault(require("express"));
const cors_1 = __importDefault(require("cors"));
require("express-async-errors"); // Pass async errors to global errorHandler
const errorHandler_1 = require("./utils/errorHandler");
const authMiddleware_1 = require("./middlewares/authMiddleware");
const app = (0, express_1.default)();
// Global Middlewares
app.use((0, cors_1.default)());
app.use(express_1.default.json()); // Body parser
const campaignRoutes_1 = __importDefault(require("./routes/campaignRoutes"));
// Root endpoint just to verify the backend is running
app.get('/api/v1/health', (req, res) => {
    res.status(200).json({ success: true, message: 'Hasaki KOL API Server is alive' });
});
// Resources
app.use('/api/v1/campaigns', campaignRoutes_1.default);
// Example of a Protected Route (Requirement: Auth Check on Every Endpoint)
app.get('/api/v1/protected-test', authMiddleware_1.requireAuth, (req, res) => {
    res.status(200).json({
        success: true,
        message: 'Authorized',
        user: req.user
    });
});
// 404 Route Handler
app.all('*', (req, res, next) => {
    next(new errorHandler_1.AppError(`Route ${req.originalUrl} not found`, 404, 'ERR_NOT_FOUND'));
});
// Global Error Handler (NO Stack trace per strict guidelines)
app.use(errorHandler_1.globalErrorHandler);
// Start server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`[🚀] Server running on port ${PORT}`);
});
exports.default = app;
