import { Request, Response } from 'express';
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

export const getAllCampaigns = async (req: Request, res: Response) => {
    // Lấy chiến dịch kèm thống kê chi phí, doanh thu
    const campaigns = await prisma.campaign.findMany({
        include: {
            creator: {
                select: { username: true }
            },
            kols: {
                include: {
                    transactions: true,
                    metrics: true
                }
            }
        },
        orderBy: { createdAt: 'desc' }
    });

    // Tính toán giả lập các trường FE cần
    const mapped = campaigns.map((c: any) => {
        let totalCost = c.budgetAllocated;
        let totalRev = c.targetRevenue; // Dùng làm mock if no metrics

        // Sum thực tế từ db
        let actualRev = 0;
        let actualCost = 0;
        let kolsCount = c.kols.length;

        c.kols.forEach((k: any) => {
            k.transactions.forEach((t: any) => actualCost += t.amount);
            k.metrics.forEach((m: any) => actualRev += m.gmvGenerated);
        });

        return {
            id: c.id,
            name: c.name,
            time: `${c.timeStart.toLocaleDateString('vi-VN')} - ${c.timeEnd.toLocaleDateString('vi-VN')}`,
            count: kolsCount,
            cost: actualCost > 0 ? actualCost : totalCost, // millions
            rev: actualRev > 0 ? actualRev : totalRev,
            status: c.status,
            creator: c.creator.username,
            createdDate: c.createdAt.toLocaleDateString('vi-VN')
        };
    });

    res.status(200).json({
        success: true,
        data: mapped
    });
};

export const createCampaign = async (req: Request, res: Response) => {
    const { name, timeStart, timeEnd, budgetAllocated, targetRevenue } = req.body;

    const newCam = await prisma.campaign.create({
        data: {
            name,
            timeStart: new Date(timeStart),
            timeEnd: new Date(timeEnd),
            budgetAllocated: Number(budgetAllocated) || 0,
            targetRevenue: Number(targetRevenue) || 0,
            creatorId: req.user?.id || 'dummymyid-todo',
            status: 'Sắp tới'
        }
    });

    res.status(201).json({
        success: true,
        data: newCam
    });
};
