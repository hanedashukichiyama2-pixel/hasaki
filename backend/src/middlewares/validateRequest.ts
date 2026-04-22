import { Request, Response, NextFunction } from 'express';
import { ZodTypeAny, ZodError } from 'zod';

export const validateRequest = (schema: ZodTypeAny) => {
    return async (req: Request, res: Response, next: NextFunction) => {
        try {
            await schema.parseAsync({
                body: req.body,
                query: req.query,
                params: req.params,
            });
            return next();
        } catch (error) {
            if (error instanceof ZodError) {
                // Only return formatted validation errors
                const zodErr = error as any;
                return res.status(400).json({
                    success: false,
                    error: {
                        code: 'ERR_VALIDATION',
                        message: 'Invalid input data',
                        details: zodErr.errors.map((e: any) => ({
                            path: e.path.join('.'),
                            message: e.message
                        }))
                    }
                });
            }
            return next(error);
        }
    };
};
