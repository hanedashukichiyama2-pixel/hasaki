"use strict";
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
exports.restrictTo = exports.requireAuth = void 0;
const jsonwebtoken_1 = __importDefault(require("jsonwebtoken"));
const errorHandler_1 = require("../utils/errorHandler");
const requireAuth = (req, res, next) => {
    const authHeader = req.headers.authorization;
    if (!authHeader || !authHeader.startsWith('Bearer ')) {
        return next(new errorHandler_1.AppError('No token provided or invalid format', 401, 'ERR_AUTH_MISSING'));
    }
    const token = authHeader.split(' ')[1];
    try {
        // Requires JWT_SECRET to be defined in .env
        const secret = process.env.JWT_SECRET || 'fallback_super_secret_for_dev_only';
        const decoded = jsonwebtoken_1.default.verify(token, secret);
        // Attach decoded token payload to req.user
        req.user = decoded;
        next();
    }
    catch (error) {
        return next(new errorHandler_1.AppError('Expired or invalid token', 401, 'ERR_AUTH_INVALID'));
    }
};
exports.requireAuth = requireAuth;
// Optional middleware for RBAC (Role-Based Access Control)
const restrictTo = (...roles) => {
    return (req, res, next) => {
        if (!req.user || !roles.includes(req.user.role)) {
            return next(new errorHandler_1.AppError('You do not have permission to perform this action', 403, 'ERR_FORBIDDEN'));
        }
        next();
    };
};
exports.restrictTo = restrictTo;
