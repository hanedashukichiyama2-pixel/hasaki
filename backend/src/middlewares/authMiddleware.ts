import { Request, Response, NextFunction } from 'express';
import jwt from 'jsonwebtoken';
import { AppError } from '../utils/errorHandler';

// Extend Express Request type to include the decoded user info
declare global {
    namespace Express {
        interface Request {
            user?: any;
        }
    }
}

export const requireAuth = (req: Request, res: Response, next: NextFunction) => {
    const authHeader = req.headers.authorization;

    if (!authHeader || !authHeader.startsWith('Bearer ')) {
        return next(new AppError('No token provided or invalid format', 401, 'ERR_AUTH_MISSING'));
    }

    const token = authHeader.split(' ')[1];

    try {
        // Requires JWT_SECRET to be defined in .env
        const secret = process.env.JWT_SECRET || 'fallback_super_secret_for_dev_only';
        const decoded = jwt.verify(token, secret);

        // Attach decoded token payload to req.user
        req.user = decoded;
        next();
    } catch (error) {
        return next(new AppError('Expired or invalid token', 401, 'ERR_AUTH_INVALID'));
    }
};

// Optional middleware for RBAC (Role-Based Access Control)
export const restrictTo = (...roles: string[]) => {
    return (req: Request, res: Response, next: NextFunction) => {
        if (!req.user || !roles.includes(req.user.role)) {
            return next(new AppError('You do not have permission to perform this action', 403, 'ERR_FORBIDDEN'));
        }
        next();
    };
};
