import express from 'express';
import { getAllCampaigns, createCampaign } from '../controllers/campaignController';

const router = express.Router();

router.route('/')
    .get(getAllCampaigns)
    .post(createCampaign); // Ideally, we attach requireAuth middleware here.

export default router;
