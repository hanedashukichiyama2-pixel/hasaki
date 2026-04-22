"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.createCampaign = exports.getAllCampaigns = void 0;
const client_1 = require("@prisma/client");
const prisma = new client_1.PrismaClient();
const getAllCampaigns = async (req, res) => {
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
    const mapped = campaigns.map((c) => {
        let totalCost = c.budgetAllocated;
        let totalRev = c.targetRevenue; // Dùng làm mock if no metrics
        // Sum thực tế từ db
        let actualRev = 0;
        let actualCost = 0;
        let kolsCount = c.kols.length;
        c.kols.forEach((k) => {
            k.transactions.forEach((t) => actualCost += t.amount);
            k.metrics.forEach((m) => actualRev += m.gmvGenerated);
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
exports.getAllCampaigns = getAllCampaigns;
const createCampaign = async (req, res) => {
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
exports.createCampaign = createCampaign;
