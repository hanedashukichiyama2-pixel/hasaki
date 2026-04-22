import { Request, Response, NextFunction } from 'express';

export class AppError extends Error {
    public statusCode: number;
    public errorCode: string;

    constructor(message: string, statusCode: number, errorCode: string = 'ERR_INTERNAL') {
        super(message);
        this.statusCode = statusCode;
        this.errorCode = errorCode;
        // Capture the stack trace but we won't expose it to the client
        Error.captureStackTrace(this, this.constructor);
    }
}

export const globalErrorHandler = (
    err: any,
    req: Request,
    res: Response,
    next: NextFunction
) => {
    const statusCode = err.statusCode || 500;
    const errorCode = err.errorCode || 'ERR_UNKNOWN';

    // Log error internally for monitoring without exposing to client
    console.error(`[${errorCode}] ${err.message}`, { path: req.path, method: req.method });

    // Strictly enforce NOT exposing stack trace per user requirements
    res.status(statusCode).json({
        success: false,
        error: {
            code: errorCode,
            message: err.isOperational || statusCode < 500 ? err.message : 'Internal Server Error'
        }
    });
};
