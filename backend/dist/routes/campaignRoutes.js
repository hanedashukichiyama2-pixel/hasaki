"use strict";
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
const express_1 = __importDefault(require("express"));
const campaignController_1 = require("../controllers/campaignController");
const router = express_1.default.Router();
router.route('/')
    .get(campaignController_1.getAllCampaigns)
    .post(campaignController_1.createCampaign); // Ideally, we attach requireAuth middleware here.
exports.default = router;
