"""
Mutual Fund Data Service - Comprehensive data for all research tools
"""
import httpx
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import asyncio
import math
import random

# Cache for AMC and scheme data
_nav_cache = {
    "data": None,
    "last_updated": None,
    "ttl_hours": 6
}

# AMC List (Asset Management Companies) - Complete list
AMC_LIST = [
    "360 ONE Mutual Fund",
    "Aditya Birla Sun Life Mutual Fund",
    "Axis Mutual Fund",
    "Bajaj Finserv Mutual Fund",
    "Bandhan Mutual Fund",
    "Bank of India Mutual Fund",
    "Baroda BNP Paribas Mutual Fund",
    "Canara Robeco Mutual Fund",
    "DSP Mutual Fund",
    "Edelweiss Mutual Fund",
    "Franklin Templeton Mutual Fund",
    "Groww Mutual Fund",
    "HDFC Mutual Fund",
    "Helios Mutual Fund",
    "HSBC Mutual Fund",
    "ICICI Prudential Mutual Fund",
    "IDBI Mutual Fund",
    "Invesco Mutual Fund",
    "ITI Mutual Fund",
    "JM Financial Mutual Fund",
    "Kotak Mahindra Mutual Fund",
    "LIC Mutual Fund",
    "Mahindra Manulife Mutual Fund",
    "Mirae Asset Mutual Fund",
    "Motilal Oswal Mutual Fund",
    "Navi Mutual Fund",
    "NJ Mutual Fund",
    "Nippon India Mutual Fund",
    "Old Bridge Mutual Fund",
    "PGIM India Mutual Fund",
    "PPFAS Mutual Fund",
    "Quantum Mutual Fund",
    "Quant Mutual Fund",
    "SBI Mutual Fund",
    "Samco Mutual Fund",
    "Shriram Mutual Fund",
    "Sundaram Mutual Fund",
    "Tata Mutual Fund",
    "Taurus Mutual Fund",
    "Trust Mutual Fund",
    "Union Mutual Fund",
    "UTI Mutual Fund",
    "WhiteOak Capital Mutual Fund",
    "Zerodha Mutual Fund"
]

# Scheme Categories - Complete list
SCHEME_CATEGORIES = [
    {"value": "all", "label": "All Categories"},
    {"value": "equity_large_cap", "label": "Equity - Large Cap Fund"},
    {"value": "equity_multi_cap", "label": "Equity - Multi Cap Fund"},
    {"value": "equity_large_mid_cap", "label": "Equity - Large & Mid Cap Fund"},
    {"value": "equity_mid_cap", "label": "Equity - Mid Cap Fund"},
    {"value": "equity_small_cap", "label": "Equity - Small Cap Fund"},
    {"value": "equity_dividend_yield", "label": "Equity - Dividend Yield Fund"},
    {"value": "equity_value", "label": "Equity - Value Fund"},
    {"value": "equity_contra", "label": "Equity - Contra Fund"},
    {"value": "equity_focused", "label": "Equity - Focused Fund"},
    {"value": "equity_sectoral", "label": "Equity - Sectoral/Thematic"},
    {"value": "equity_elss", "label": "Equity - ELSS Tax Saver"},
    {"value": "equity_flexi_cap", "label": "Equity - Flexi Cap Fund"},
    {"value": "debt_overnight", "label": "Debt - Overnight Fund"},
    {"value": "debt_liquid", "label": "Debt - Liquid Fund"},
    {"value": "debt_ultra_short", "label": "Debt - Ultra Short Duration"},
    {"value": "debt_low_duration", "label": "Debt - Low Duration Fund"},
    {"value": "debt_money_market", "label": "Debt - Money Market Fund"},
    {"value": "debt_short_duration", "label": "Debt - Short Duration Fund"},
    {"value": "debt_medium_duration", "label": "Debt - Medium Duration Fund"},
    {"value": "debt_long_duration", "label": "Debt - Long Duration Fund"},
    {"value": "debt_dynamic_bond", "label": "Debt - Dynamic Bond"},
    {"value": "debt_corporate_bond", "label": "Debt - Corporate Bond Fund"},
    {"value": "debt_credit_risk", "label": "Debt - Credit Risk Fund"},
    {"value": "debt_banking_psu", "label": "Debt - Banking and PSU Fund"},
    {"value": "debt_gilt", "label": "Debt - Gilt Fund"},
    {"value": "debt_floater", "label": "Debt - Floater Fund"},
    {"value": "hybrid_conservative", "label": "Hybrid - Conservative Hybrid"},
    {"value": "hybrid_balanced", "label": "Hybrid - Balanced Hybrid Fund"},
    {"value": "hybrid_aggressive", "label": "Hybrid - Aggressive Hybrid"},
    {"value": "hybrid_dynamic", "label": "Hybrid - Dynamic Asset Allocation"},
    {"value": "hybrid_multi_asset", "label": "Hybrid - Multi Asset Allocation"},
    {"value": "hybrid_arbitrage", "label": "Hybrid - Arbitrage Fund"},
    {"value": "hybrid_equity_savings", "label": "Hybrid - Equity Savings"},
    {"value": "solution_retirement", "label": "Solution - Retirement Fund"},
    {"value": "solution_children", "label": "Solution - Children's Fund"},
    {"value": "other_index", "label": "Other - Index Funds"},
    {"value": "other_gold_etf", "label": "Other - Gold ETF"},
    {"value": "other_etf", "label": "Other - Other ETFs"},
    {"value": "other_fof_overseas", "label": "Other - FoF Overseas"},
    {"value": "other_fof_domestic", "label": "Other - FoF Domestic"}
]

# COMPREHENSIVE SCHEME DATA - All categories covered
COMPREHENSIVE_SCHEMES = [
    # ============== EQUITY LARGE CAP ==============
    {"scheme_name": "Aditya Birla Sun Life Frontline Equity Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "equity_large_cap", "nav": 428.56, "aum": 28456.78},
    {"scheme_name": "Axis Bluechip Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "equity_large_cap", "nav": 56.89, "aum": 35678.90},
    {"scheme_name": "HDFC Top 100 Fund - Growth Option", "amc": "HDFC Mutual Fund", "category": "equity_large_cap", "nav": 982.45, "aum": 32145.67},
    {"scheme_name": "ICICI Prudential Bluechip Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_large_cap", "nav": 89.67, "aum": 45678.23},
    {"scheme_name": "SBI Blue Chip Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_large_cap", "nav": 78.45, "aum": 41234.56},
    {"scheme_name": "Kotak Bluechip Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "equity_large_cap", "nav": 512.34, "aum": 8234.56},
    {"scheme_name": "Mirae Asset Large Cap Fund - Growth", "amc": "Mirae Asset Mutual Fund", "category": "equity_large_cap", "nav": 98.76, "aum": 38456.78},
    {"scheme_name": "Nippon India Large Cap Fund - Growth", "amc": "Nippon India Mutual Fund", "category": "equity_large_cap", "nav": 72.34, "aum": 18234.56},
    {"scheme_name": "UTI Large Cap Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "equity_large_cap", "nav": 312.45, "aum": 12345.67},
    {"scheme_name": "Franklin India Bluechip Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "equity_large_cap", "nav": 845.67, "aum": 7890.12},
    {"scheme_name": "Canara Robeco Bluechip Equity Fund - Growth", "amc": "Canara Robeco Mutual Fund", "category": "equity_large_cap", "nav": 56.78, "aum": 12456.78},
    {"scheme_name": "Tata Large Cap Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "equity_large_cap", "nav": 423.56, "aum": 2345.67},
    {"scheme_name": "Invesco India Largecap Fund - Growth", "amc": "Invesco Mutual Fund", "category": "equity_large_cap", "nav": 62.34, "aum": 1234.56},
    {"scheme_name": "Edelweiss Large Cap Fund - Regular Plan - Growth", "amc": "Edelweiss Mutual Fund", "category": "equity_large_cap", "nav": 78.90, "aum": 2567.89},
    {"scheme_name": "HSBC Large Cap Fund - Growth", "amc": "HSBC Mutual Fund", "category": "equity_large_cap", "nav": 412.34, "aum": 3456.78},
    
    # ============== EQUITY MID CAP ==============
    {"scheme_name": "HDFC Mid-Cap Opportunities Fund - Growth", "amc": "HDFC Mutual Fund", "category": "equity_mid_cap", "nav": 145.67, "aum": 52345.67},
    {"scheme_name": "Kotak Emerging Equity Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "equity_mid_cap", "nav": 98.45, "aum": 38456.78},
    {"scheme_name": "Axis Midcap Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "equity_mid_cap", "nav": 89.23, "aum": 24567.89},
    {"scheme_name": "DSP Midcap Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "equity_mid_cap", "nav": 112.34, "aum": 18234.56},
    {"scheme_name": "SBI Magnum Midcap Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_mid_cap", "nav": 212.45, "aum": 15678.90},
    {"scheme_name": "Nippon India Growth Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_mid_cap", "nav": 3245.67, "aum": 23456.78},
    {"scheme_name": "UTI Mid Cap Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "equity_mid_cap", "nav": 289.45, "aum": 9876.54},
    {"scheme_name": "Franklin India Prima Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "equity_mid_cap", "nav": 1845.67, "aum": 8765.43},
    {"scheme_name": "ICICI Prudential Midcap Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_mid_cap", "nav": 234.56, "aum": 5678.90},
    {"scheme_name": "Tata Mid Cap Growth Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "equity_mid_cap", "nav": 345.67, "aum": 3456.78},
    {"scheme_name": "Invesco India Mid Cap Fund - Growth", "amc": "Invesco Mutual Fund", "category": "equity_mid_cap", "nav": 112.34, "aum": 4567.89},
    {"scheme_name": "Sundaram Mid Cap Fund - Growth", "amc": "Sundaram Mutual Fund", "category": "equity_mid_cap", "nav": 978.45, "aum": 6789.01},
    {"scheme_name": "Edelweiss Mid Cap Fund - Regular Plan - Growth", "amc": "Edelweiss Mutual Fund", "category": "equity_mid_cap", "nav": 78.90, "aum": 5678.90},
    {"scheme_name": "Baroda BNP Paribas Mid Cap Fund - Growth", "amc": "Baroda BNP Paribas Mutual Fund", "category": "equity_mid_cap", "nav": 89.12, "aum": 2345.67},
    {"scheme_name": "Motilal Oswal Midcap Fund - Regular Plan - Growth", "amc": "Motilal Oswal Mutual Fund", "category": "equity_mid_cap", "nav": 78.56, "aum": 8901.23},
    
    # ============== EQUITY SMALL CAP ==============
    {"scheme_name": "SBI Small Cap Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_small_cap", "nav": 156.78, "aum": 28456.78},
    {"scheme_name": "Nippon India Small Cap Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_small_cap", "nav": 145.67, "aum": 45678.90},
    {"scheme_name": "HDFC Small Cap Fund - Growth", "amc": "HDFC Mutual Fund", "category": "equity_small_cap", "nav": 98.45, "aum": 25678.90},
    {"scheme_name": "Axis Small Cap Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "equity_small_cap", "nav": 89.23, "aum": 18234.56},
    {"scheme_name": "Kotak Small Cap Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "equity_small_cap", "nav": 234.56, "aum": 12345.67},
    {"scheme_name": "DSP Small Cap Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "equity_small_cap", "nav": 167.89, "aum": 11234.56},
    {"scheme_name": "Franklin India Smaller Companies Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "equity_small_cap", "nav": 134.56, "aum": 9876.54},
    {"scheme_name": "ICICI Prudential Smallcap Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_small_cap", "nav": 78.90, "aum": 6543.21},
    {"scheme_name": "Tata Small Cap Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "equity_small_cap", "nav": 35.67, "aum": 4567.89},
    {"scheme_name": "Canara Robeco Small Cap Fund - Regular Plan - Growth", "amc": "Canara Robeco Mutual Fund", "category": "equity_small_cap", "nav": 34.56, "aum": 7890.12},
    {"scheme_name": "Invesco India Smallcap Fund - Growth", "amc": "Invesco Mutual Fund", "category": "equity_small_cap", "nav": 28.90, "aum": 2345.67},
    {"scheme_name": "Edelweiss Small Cap Fund - Regular Plan - Growth", "amc": "Edelweiss Mutual Fund", "category": "equity_small_cap", "nav": 32.45, "aum": 3456.78},
    {"scheme_name": "Union Small Cap Fund - Regular Plan - Growth", "amc": "Union Mutual Fund", "category": "equity_small_cap", "nav": 45.67, "aum": 1234.56},
    {"scheme_name": "Quant Small Cap Fund - Growth Option", "amc": "Quant Mutual Fund", "category": "equity_small_cap", "nav": 234.56, "aum": 15678.90},
    {"scheme_name": "Bandhan Small Cap Fund - Regular Plan - Growth", "amc": "Bandhan Mutual Fund", "category": "equity_small_cap", "nav": 34.78, "aum": 4567.89},
    
    # ============== EQUITY FLEXI CAP ==============
    {"scheme_name": "Parag Parikh Flexi Cap Fund - Regular Plan - Growth", "amc": "PPFAS Mutual Fund", "category": "equity_flexi_cap", "nav": 72.34, "aum": 58234.56},
    {"scheme_name": "HDFC Flexi Cap Fund - Growth", "amc": "HDFC Mutual Fund", "category": "equity_flexi_cap", "nav": 1645.67, "aum": 42345.67},
    {"scheme_name": "Kotak Flexicap Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "equity_flexi_cap", "nav": 67.89, "aum": 38456.78},
    {"scheme_name": "UTI Flexi Cap Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "equity_flexi_cap", "nav": 312.45, "aum": 25678.90},
    {"scheme_name": "SBI Flexicap Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_flexi_cap", "nav": 89.23, "aum": 18234.56},
    {"scheme_name": "Aditya Birla Sun Life Flexi Cap Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "equity_flexi_cap", "nav": 1456.78, "aum": 16789.01},
    {"scheme_name": "DSP Flexi Cap Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "equity_flexi_cap", "nav": 89.12, "aum": 9876.54},
    {"scheme_name": "ICICI Prudential Flexi Cap Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_flexi_cap", "nav": 567.89, "aum": 8765.43},
    {"scheme_name": "Franklin India Flexi Cap Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "equity_flexi_cap", "nav": 1234.56, "aum": 7654.32},
    {"scheme_name": "Canara Robeco Flexi Cap Fund - Regular Plan - Growth", "amc": "Canara Robeco Mutual Fund", "category": "equity_flexi_cap", "nav": 289.45, "aum": 6543.21},
    {"scheme_name": "Tata Flexi Cap Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "equity_flexi_cap", "nav": 23.45, "aum": 4567.89},
    {"scheme_name": "Nippon India Flexi Cap Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_flexi_cap", "nav": 14.56, "aum": 3456.78},
    {"scheme_name": "Motilal Oswal Flexi Cap Fund - Regular Plan - Growth", "amc": "Motilal Oswal Mutual Fund", "category": "equity_flexi_cap", "nav": 45.67, "aum": 5678.90},
    {"scheme_name": "PGIM India Flexi Cap Fund - Regular Plan - Growth", "amc": "PGIM India Mutual Fund", "category": "equity_flexi_cap", "nav": 34.56, "aum": 8901.23},
    {"scheme_name": "JM Flexicap Fund - Regular Plan - Growth", "amc": "JM Financial Mutual Fund", "category": "equity_flexi_cap", "nav": 89.12, "aum": 2345.67},
    
    # ============== EQUITY MULTI CAP ==============
    {"scheme_name": "Quant Active Fund - Growth Option", "amc": "Quant Mutual Fund", "category": "equity_multi_cap", "nav": 592.45, "aum": 8901.23},
    {"scheme_name": "Nippon India Multi Cap Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_multi_cap", "nav": 245.67, "aum": 28456.78},
    {"scheme_name": "HDFC Multi Cap Fund - Growth", "amc": "HDFC Mutual Fund", "category": "equity_multi_cap", "nav": 15.67, "aum": 8234.56},
    {"scheme_name": "ICICI Prudential Multicap Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_multi_cap", "nav": 623.45, "aum": 12345.67},
    {"scheme_name": "Kotak Multicap Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "equity_multi_cap", "nav": 14.56, "aum": 5678.90},
    {"scheme_name": "SBI Multicap Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_multi_cap", "nav": 16.78, "aum": 4567.89},
    {"scheme_name": "Axis Multicap Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "equity_multi_cap", "nav": 15.23, "aum": 3456.78},
    {"scheme_name": "Invesco India Multicap Fund - Growth", "amc": "Invesco Mutual Fund", "category": "equity_multi_cap", "nav": 112.34, "aum": 6789.01},
    {"scheme_name": "UTI Multicap Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "equity_multi_cap", "nav": 456.78, "aum": 2345.67},
    {"scheme_name": "Sundaram Multi Cap Fund - Growth", "amc": "Sundaram Mutual Fund", "category": "equity_multi_cap", "nav": 289.34, "aum": 1234.56},
    {"scheme_name": "Baroda BNP Paribas Multi Cap Fund - Growth", "amc": "Baroda BNP Paribas Mutual Fund", "category": "equity_multi_cap", "nav": 234.56, "aum": 3456.78},
    {"scheme_name": "Edelweiss Multi Cap Fund - Regular Plan - Growth", "amc": "Edelweiss Mutual Fund", "category": "equity_multi_cap", "nav": 14.89, "aum": 2345.67},
    {"scheme_name": "Mahindra Manulife Multi Cap Fund - Regular Plan - Growth", "amc": "Mahindra Manulife Mutual Fund", "category": "equity_multi_cap", "nav": 27.45, "aum": 4567.89},
    
    # ============== EQUITY LARGE & MID CAP ==============
    {"scheme_name": "Mirae Asset Emerging Bluechip Fund - Growth", "amc": "Mirae Asset Mutual Fund", "category": "equity_large_mid_cap", "nav": 134.56, "aum": 32145.67},
    {"scheme_name": "SBI Large & Midcap Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_large_mid_cap", "nav": 567.89, "aum": 18234.56},
    {"scheme_name": "HDFC Large and Mid Cap Fund - Growth", "amc": "HDFC Mutual Fund", "category": "equity_large_mid_cap", "nav": 312.45, "aum": 12345.67},
    {"scheme_name": "Kotak Equity Opportunities Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "equity_large_mid_cap", "nav": 289.34, "aum": 18234.56},
    {"scheme_name": "ICICI Prudential Large & Mid Cap Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_large_mid_cap", "nav": 789.12, "aum": 8901.23},
    {"scheme_name": "Axis Growth Opportunities Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "equity_large_mid_cap", "nav": 28.45, "aum": 15678.90},
    {"scheme_name": "DSP Equity Opportunities Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "equity_large_mid_cap", "nav": 523.45, "aum": 9876.54},
    {"scheme_name": "Tata Large & Mid Cap Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "equity_large_mid_cap", "nav": 478.90, "aum": 5678.90},
    {"scheme_name": "Canara Robeco Emerging Equities - Regular Plan - Growth", "amc": "Canara Robeco Mutual Fund", "category": "equity_large_mid_cap", "nav": 212.34, "aum": 18901.23},
    {"scheme_name": "Nippon India Vision Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_large_mid_cap", "nav": 1123.45, "aum": 4567.89},
    {"scheme_name": "Edelweiss Large & Mid Cap Fund - Regular Plan - Growth", "amc": "Edelweiss Mutual Fund", "category": "equity_large_mid_cap", "nav": 78.90, "aum": 6789.01},
    {"scheme_name": "Invesco India Large & Mid Cap Fund - Growth", "amc": "Invesco Mutual Fund", "category": "equity_large_mid_cap", "nav": 67.89, "aum": 2345.67},
    
    # ============== EQUITY ELSS (TAX SAVER) ==============
    {"scheme_name": "Axis Long Term Equity Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "equity_elss", "nav": 89.45, "aum": 35678.90},
    {"scheme_name": "Mirae Asset Tax Saver Fund - Regular Plan - Growth", "amc": "Mirae Asset Mutual Fund", "category": "equity_elss", "nav": 45.67, "aum": 18234.56},
    {"scheme_name": "SBI Long Term Equity Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_elss", "nav": 312.45, "aum": 15678.90},
    {"scheme_name": "HDFC Tax Saver - Growth", "amc": "HDFC Mutual Fund", "category": "equity_elss", "nav": 1045.67, "aum": 12345.67},
    {"scheme_name": "Kotak Tax Saver Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "equity_elss", "nav": 98.45, "aum": 5678.90},
    {"scheme_name": "ICICI Prudential Long Term Equity Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_elss", "nav": 678.90, "aum": 8901.23},
    {"scheme_name": "DSP Tax Saver Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "equity_elss", "nav": 112.34, "aum": 9876.54},
    {"scheme_name": "Nippon India Tax Saver ELSS Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_elss", "nav": 112.45, "aum": 15678.90},
    {"scheme_name": "Canara Robeco Equity Tax Saver - Regular Plan - Growth", "amc": "Canara Robeco Mutual Fund", "category": "equity_elss", "nav": 156.78, "aum": 7890.12},
    {"scheme_name": "Tata India Tax Savings Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "equity_elss", "nav": 38.90, "aum": 4567.89},
    {"scheme_name": "UTI Long Term Equity Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "equity_elss", "nav": 178.90, "aum": 3456.78},
    {"scheme_name": "Franklin India Taxshield - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "equity_elss", "nav": 1123.45, "aum": 5678.90},
    {"scheme_name": "Quant Tax Plan - Growth Option", "amc": "Quant Mutual Fund", "category": "equity_elss", "nav": 356.78, "aum": 6789.01},
    {"scheme_name": "PGIM India ELSS Tax Saver Fund - Regular Plan - Growth", "amc": "PGIM India Mutual Fund", "category": "equity_elss", "nav": 32.45, "aum": 2345.67},
    {"scheme_name": "Motilal Oswal Long Term Equity Fund - Regular Plan - Growth", "amc": "Motilal Oswal Mutual Fund", "category": "equity_elss", "nav": 42.56, "aum": 1234.56},
    
    # ============== EQUITY SECTORAL/THEMATIC ==============
    {"scheme_name": "ICICI Prudential Technology Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_sectoral", "nav": 178.90, "aum": 12345.67},
    {"scheme_name": "SBI Technology Opportunities Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_sectoral", "nav": 189.45, "aum": 4567.89},
    {"scheme_name": "Tata Digital India Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "equity_sectoral", "nav": 45.67, "aum": 8901.23},
    {"scheme_name": "ICICI Prudential Banking and Financial Services Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_sectoral", "nav": 112.34, "aum": 8234.56},
    {"scheme_name": "SBI Banking & Financial Services Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_sectoral", "nav": 34.56, "aum": 5678.90},
    {"scheme_name": "Nippon India Banking & Financial Services Fund - Growth", "amc": "Nippon India Mutual Fund", "category": "equity_sectoral", "nav": 523.45, "aum": 6543.21},
    {"scheme_name": "ICICI Prudential Pharma Healthcare and Diagnostics Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_sectoral", "nav": 28.90, "aum": 4567.89},
    {"scheme_name": "SBI Healthcare Opportunities Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_sectoral", "nav": 312.45, "aum": 3456.78},
    {"scheme_name": "Nippon India Pharma Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_sectoral", "nav": 412.34, "aum": 5678.90},
    {"scheme_name": "Tata Infrastructure Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "equity_sectoral", "nav": 162.61, "aum": 2345.67},
    {"scheme_name": "ICICI Prudential Infrastructure Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_sectoral", "nav": 178.90, "aum": 6789.01},
    {"scheme_name": "SBI Infrastructure Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_sectoral", "nav": 34.56, "aum": 1234.56},
    {"scheme_name": "Quant Infrastructure Fund - Growth Option", "amc": "Quant Mutual Fund", "category": "equity_sectoral", "nav": 36.17, "aum": 3456.78},
    {"scheme_name": "Bandhan Infrastructure Fund - Regular Plan - Growth", "amc": "Bandhan Mutual Fund", "category": "equity_sectoral", "nav": 46.85, "aum": 2345.67},
    {"scheme_name": "Nippon India Power & Infra Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_sectoral", "nav": 312.45, "aum": 4567.89},
    {"scheme_name": "ICICI Prudential Commodities Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_sectoral", "nav": 34.56, "aum": 1234.56},
    {"scheme_name": "SBI Consumption Opportunities Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_sectoral", "nav": 245.67, "aum": 5678.90},
    {"scheme_name": "Nippon India Consumption Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_sectoral", "nav": 178.90, "aum": 3456.78},
    {"scheme_name": "ICICI Prudential India Opportunities Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_sectoral", "nav": 23.45, "aum": 2345.67},
    {"scheme_name": "Quant PSU Fund - Growth Option", "amc": "Quant Mutual Fund", "category": "equity_sectoral", "nav": 9.94, "aum": 1234.56},
    
    # ============== EQUITY DIVIDEND YIELD ==============
    {"scheme_name": "ICICI Prudential Dividend Yield Equity Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_dividend_yield", "nav": 45.67, "aum": 3456.78},
    {"scheme_name": "UTI Dividend Yield Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "equity_dividend_yield", "nav": 145.67, "aum": 4567.89},
    {"scheme_name": "Aditya Birla Sun Life Dividend Yield Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "equity_dividend_yield", "nav": 312.45, "aum": 2345.67},
    {"scheme_name": "Templeton India Equity Income Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "equity_dividend_yield", "nav": 89.12, "aum": 1234.56},
    {"scheme_name": "Sundaram Dividend Yield Fund - Growth", "amc": "Sundaram Mutual Fund", "category": "equity_dividend_yield", "nav": 134.56, "aum": 890.12},
    {"scheme_name": "HDFC Dividend Yield Fund - Growth", "amc": "HDFC Mutual Fund", "category": "equity_dividend_yield", "nav": 18.90, "aum": 2345.67},
    {"scheme_name": "Tata Dividend Yield Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "equity_dividend_yield", "nav": 15.67, "aum": 1234.56},
    
    # ============== EQUITY VALUE FUND ==============
    {"scheme_name": "ICICI Prudential Value Discovery Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_value", "nav": 389.45, "aum": 38456.78},
    {"scheme_name": "UTI Value Opportunities Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "equity_value", "nav": 134.56, "aum": 9876.54},
    {"scheme_name": "Tata Equity P/E Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "equity_value", "nav": 289.34, "aum": 7890.12},
    {"scheme_name": "HDFC Capital Builder Value Fund - Growth", "amc": "HDFC Mutual Fund", "category": "equity_value", "nav": 567.89, "aum": 6543.21},
    {"scheme_name": "Aditya Birla Sun Life Pure Value Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "equity_value", "nav": 89.45, "aum": 3456.78},
    {"scheme_name": "Nippon India Value Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_value", "nav": 178.90, "aum": 12345.67},
    {"scheme_name": "JM Value Fund - Growth Option", "amc": "JM Financial Mutual Fund", "category": "equity_value", "nav": 89.12, "aum": 2345.67},
    {"scheme_name": "Quantum Long Term Equity Value Fund - Growth", "amc": "Quantum Mutual Fund", "category": "equity_value", "nav": 112.34, "aum": 1234.56},
    {"scheme_name": "Templeton India Value Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "equity_value", "nav": 623.45, "aum": 1890.12},
    
    # ============== EQUITY CONTRA FUND ==============
    {"scheme_name": "SBI Contra Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_contra", "nav": 312.45, "aum": 25678.90},
    {"scheme_name": "Kotak India EQ Contra Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "equity_contra", "nav": 123.45, "aum": 2345.67},
    {"scheme_name": "Invesco India Contra Fund - Growth", "amc": "Invesco Mutual Fund", "category": "equity_contra", "nav": 112.34, "aum": 15678.90},
    
    # ============== EQUITY FOCUSED FUND ==============
    {"scheme_name": "Axis Focused 25 Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "equity_focused", "nav": 56.78, "aum": 18234.56},
    {"scheme_name": "SBI Focused Equity Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "equity_focused", "nav": 267.89, "aum": 32145.67},
    {"scheme_name": "HDFC Focused 30 Fund - Growth", "amc": "HDFC Mutual Fund", "category": "equity_focused", "nav": 178.90, "aum": 5678.90},
    {"scheme_name": "ICICI Prudential Focused Equity Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "equity_focused", "nav": 78.90, "aum": 6789.01},
    {"scheme_name": "Nippon India Focused Equity Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "equity_focused", "nav": 112.34, "aum": 4567.89},
    {"scheme_name": "DSP Focus Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "equity_focused", "nav": 45.67, "aum": 3456.78},
    {"scheme_name": "Mirae Asset Focused Fund - Regular Plan - Growth", "amc": "Mirae Asset Mutual Fund", "category": "equity_focused", "nav": 23.45, "aum": 2345.67},
    {"scheme_name": "Sundaram Focused Fund - Growth", "amc": "Sundaram Mutual Fund", "category": "equity_focused", "nav": 67.89, "aum": 1234.56},
    {"scheme_name": "Franklin India Focused Equity Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "equity_focused", "nav": 89.12, "aum": 2345.67},
    {"scheme_name": "Motilal Oswal Focused Fund - Regular Plan - Growth", "amc": "Motilal Oswal Mutual Fund", "category": "equity_focused", "nav": 45.67, "aum": 1234.56},
    
    # ============== DEBT LIQUID FUND ==============
    {"scheme_name": "HDFC Liquid Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_liquid", "nav": 4567.89, "aum": 58234.56},
    {"scheme_name": "ICICI Prudential Liquid Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_liquid", "nav": 356.78, "aum": 52345.67},
    {"scheme_name": "SBI Liquid Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_liquid", "nav": 3456.78, "aum": 68234.56},
    {"scheme_name": "Kotak Liquid Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_liquid", "nav": 4678.90, "aum": 38456.78},
    {"scheme_name": "Axis Liquid Fund - Growth", "amc": "Axis Mutual Fund", "category": "debt_liquid", "nav": 2567.89, "aum": 32145.67},
    {"scheme_name": "Aditya Birla Sun Life Liquid Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_liquid", "nav": 378.90, "aum": 42345.67},
    {"scheme_name": "Nippon India Liquid Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_liquid", "nav": 5678.90, "aum": 28456.78},
    {"scheme_name": "UTI Liquid Cash Plan - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_liquid", "nav": 3789.12, "aum": 22345.67},
    {"scheme_name": "DSP Liquidity Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "debt_liquid", "nav": 3234.56, "aum": 15678.90},
    {"scheme_name": "Tata Liquid Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "debt_liquid", "nav": 3567.89, "aum": 12345.67},
    {"scheme_name": "IDFC Cash Fund - Growth", "amc": "Bandhan Mutual Fund", "category": "debt_liquid", "nav": 2789.12, "aum": 18234.56},
    {"scheme_name": "Franklin India Liquid Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "debt_liquid", "nav": 3123.45, "aum": 8901.23},
    
    # ============== DEBT OVERNIGHT FUND ==============
    {"scheme_name": "HDFC Overnight Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_overnight", "nav": 3234.56, "aum": 12345.67},
    {"scheme_name": "SBI Overnight Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_overnight", "nav": 3567.89, "aum": 15678.90},
    {"scheme_name": "ICICI Prudential Overnight Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_overnight", "nav": 123.45, "aum": 18234.56},
    {"scheme_name": "Axis Overnight Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_overnight", "nav": 1234.56, "aum": 8901.23},
    {"scheme_name": "Kotak Overnight Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_overnight", "nav": 1189.45, "aum": 6543.21},
    {"scheme_name": "Aditya Birla Sun Life Overnight Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_overnight", "nav": 1256.78, "aum": 9876.54},
    {"scheme_name": "Nippon India Overnight Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_overnight", "nav": 123.45, "aum": 5678.90},
    {"scheme_name": "UTI Overnight Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_overnight", "nav": 3012.34, "aum": 4567.89},
    {"scheme_name": "DSP Overnight Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "debt_overnight", "nav": 1178.90, "aum": 3456.78},
    
    # ============== DEBT ULTRA SHORT DURATION ==============
    {"scheme_name": "HDFC Ultra Short Term Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_ultra_short", "nav": 14.56, "aum": 15678.90},
    {"scheme_name": "SBI Magnum Ultra Short Duration Fund - Growth", "amc": "SBI Mutual Fund", "category": "debt_ultra_short", "nav": 5234.56, "aum": 18234.56},
    {"scheme_name": "ICICI Prudential Ultra Short Term Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_ultra_short", "nav": 25.67, "aum": 22345.67},
    {"scheme_name": "Axis Ultra Short Term Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_ultra_short", "nav": 14.23, "aum": 8901.23},
    {"scheme_name": "Kotak Savings Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_ultra_short", "nav": 40.56, "aum": 12345.67},
    {"scheme_name": "Aditya Birla Sun Life Savings Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_ultra_short", "nav": 489.12, "aum": 25678.90},
    {"scheme_name": "Nippon India Ultra Short Duration Fund - Growth", "amc": "Nippon India Mutual Fund", "category": "debt_ultra_short", "nav": 3678.90, "aum": 8234.56},
    {"scheme_name": "UTI Ultra Short Term Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_ultra_short", "nav": 3845.67, "aum": 6543.21},
    
    # ============== DEBT SHORT DURATION ==============
    {"scheme_name": "HDFC Short Term Debt Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_short_duration", "nav": 28.45, "aum": 18234.56},
    {"scheme_name": "ICICI Prudential Short Term Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_short_duration", "nav": 52.67, "aum": 22345.67},
    {"scheme_name": "SBI Short Term Debt Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_short_duration", "nav": 28.90, "aum": 15678.90},
    {"scheme_name": "Kotak Bond Short Term Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_short_duration", "nav": 47.89, "aum": 8901.23},
    {"scheme_name": "Axis Short Term Fund - Growth", "amc": "Axis Mutual Fund", "category": "debt_short_duration", "nav": 27.45, "aum": 12345.67},
    {"scheme_name": "Aditya Birla Sun Life Short Term Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_short_duration", "nav": 42.34, "aum": 18234.56},
    {"scheme_name": "Nippon India Short Term Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_short_duration", "nav": 48.90, "aum": 6543.21},
    {"scheme_name": "UTI Short Term Income Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_short_duration", "nav": 28.12, "aum": 5678.90},
    {"scheme_name": "DSP Short Term Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "debt_short_duration", "nav": 42.56, "aum": 4567.89},
    {"scheme_name": "Franklin India Short Term Income Plan - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "debt_short_duration", "nav": 4789.12, "aum": 3456.78},
    
    # ============== DEBT LOW DURATION ==============
    {"scheme_name": "HDFC Low Duration Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_low_duration", "nav": 50.23, "aum": 18234.56},
    {"scheme_name": "SBI Magnum Low Duration Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_low_duration", "nav": 3234.56, "aum": 22345.67},
    {"scheme_name": "ICICI Prudential Savings Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_low_duration", "nav": 478.90, "aum": 42345.67},
    {"scheme_name": "Axis Treasury Advantage Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_low_duration", "nav": 2678.90, "aum": 8901.23},
    {"scheme_name": "Kotak Low Duration Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_low_duration", "nav": 2989.12, "aum": 15678.90},
    {"scheme_name": "Aditya Birla Sun Life Low Duration Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_low_duration", "nav": 612.34, "aum": 12345.67},
    {"scheme_name": "Nippon India Low Duration Fund - Growth", "amc": "Nippon India Mutual Fund", "category": "debt_low_duration", "nav": 3312.45, "aum": 8234.56},
    {"scheme_name": "UTI Treasury Advantage Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_low_duration", "nav": 3089.12, "aum": 6543.21},
    
    # ============== DEBT MONEY MARKET ==============
    {"scheme_name": "HDFC Money Market Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_money_market", "nav": 4789.12, "aum": 18234.56},
    {"scheme_name": "SBI Savings Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_money_market", "nav": 38.45, "aum": 25678.90},
    {"scheme_name": "ICICI Prudential Money Market Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_money_market", "nav": 334.56, "aum": 32145.67},
    {"scheme_name": "Axis Money Market Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_money_market", "nav": 1289.34, "aum": 12345.67},
    {"scheme_name": "Kotak Money Market Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_money_market", "nav": 3789.12, "aum": 8901.23},
    {"scheme_name": "Aditya Birla Sun Life Money Manager Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_money_market", "nav": 323.45, "aum": 15678.90},
    {"scheme_name": "Nippon India Money Market Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_money_market", "nav": 3534.56, "aum": 6543.21},
    {"scheme_name": "UTI Money Market Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_money_market", "nav": 2678.90, "aum": 5678.90},
    {"scheme_name": "Tata Money Market Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "debt_money_market", "nav": 3945.67, "aum": 4567.89},
    
    # ============== DEBT MEDIUM DURATION ==============
    {"scheme_name": "HDFC Medium Term Debt Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_medium_duration", "nav": 50.23, "aum": 8901.23},
    {"scheme_name": "SBI Magnum Medium Duration Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_medium_duration", "nav": 46.78, "aum": 6543.21},
    {"scheme_name": "ICICI Prudential Medium Term Bond Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_medium_duration", "nav": 41.23, "aum": 5678.90},
    {"scheme_name": "Axis Strategic Bond Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_medium_duration", "nav": 26.45, "aum": 4567.89},
    {"scheme_name": "Kotak Medium Term Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_medium_duration", "nav": 20.12, "aum": 3456.78},
    {"scheme_name": "Aditya Birla Sun Life Medium Term Plan - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_medium_duration", "nav": 35.67, "aum": 7890.12},
    {"scheme_name": "Nippon India Strategic Debt Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_medium_duration", "nav": 15.23, "aum": 2345.67},
    
    # ============== DEBT LONG DURATION ==============
    {"scheme_name": "ICICI Prudential Long Term Bond Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_long_duration", "nav": 78.90, "aum": 2345.67},
    {"scheme_name": "Nippon India Income Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_long_duration", "nav": 89.12, "aum": 3456.78},
    {"scheme_name": "SBI Magnum Income Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_long_duration", "nav": 67.45, "aum": 1234.56},
    {"scheme_name": "Axis Long Duration Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_long_duration", "nav": 12.34, "aum": 890.12},
    {"scheme_name": "UTI Bond Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_long_duration", "nav": 67.89, "aum": 2345.67},
    
    # ============== DEBT DYNAMIC BOND ==============
    {"scheme_name": "ICICI Prudential All Seasons Bond Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_dynamic_bond", "nav": 34.56, "aum": 8901.23},
    {"scheme_name": "SBI Dynamic Bond Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_dynamic_bond", "nav": 34.12, "aum": 6543.21},
    {"scheme_name": "HDFC Dynamic Debt Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_dynamic_bond", "nav": 78.90, "aum": 5678.90},
    {"scheme_name": "Kotak Dynamic Bond Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_dynamic_bond", "nav": 34.56, "aum": 4567.89},
    {"scheme_name": "Axis Dynamic Bond Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_dynamic_bond", "nav": 27.89, "aum": 3456.78},
    {"scheme_name": "Aditya Birla Sun Life Dynamic Bond Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_dynamic_bond", "nav": 42.34, "aum": 6789.01},
    {"scheme_name": "Nippon India Dynamic Bond Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_dynamic_bond", "nav": 34.56, "aum": 2345.67},
    {"scheme_name": "UTI Dynamic Bond Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_dynamic_bond", "nav": 28.90, "aum": 1234.56},
    
    # ============== DEBT CORPORATE BOND ==============
    {"scheme_name": "HDFC Corporate Bond Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_corporate_bond", "nav": 28.90, "aum": 28456.78},
    {"scheme_name": "ICICI Prudential Corporate Bond Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_corporate_bond", "nav": 26.78, "aum": 25678.90},
    {"scheme_name": "SBI Corporate Bond Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_corporate_bond", "nav": 14.56, "aum": 18234.56},
    {"scheme_name": "Kotak Corporate Bond Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_corporate_bond", "nav": 3345.67, "aum": 15678.90},
    {"scheme_name": "Axis Corporate Debt Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_corporate_bond", "nav": 15.67, "aum": 12345.67},
    {"scheme_name": "Aditya Birla Sun Life Corporate Bond Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_corporate_bond", "nav": 99.12, "aum": 22345.67},
    {"scheme_name": "Nippon India Prime Debt Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_corporate_bond", "nav": 54.56, "aum": 8901.23},
    {"scheme_name": "UTI Corporate Bond Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_corporate_bond", "nav": 14.23, "aum": 6543.21},
    
    # ============== DEBT CREDIT RISK ==============
    {"scheme_name": "HDFC Credit Risk Debt Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_credit_risk", "nav": 21.23, "aum": 8901.23},
    {"scheme_name": "ICICI Prudential Credit Risk Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_credit_risk", "nav": 28.45, "aum": 12345.67},
    {"scheme_name": "SBI Credit Risk Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_credit_risk", "nav": 42.67, "aum": 6543.21},
    {"scheme_name": "Kotak Credit Risk Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_credit_risk", "nav": 27.89, "aum": 3456.78},
    {"scheme_name": "Axis Credit Risk Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_credit_risk", "nav": 19.12, "aum": 2345.67},
    {"scheme_name": "Aditya Birla Sun Life Credit Risk Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_credit_risk", "nav": 18.45, "aum": 5678.90},
    {"scheme_name": "Nippon India Credit Risk Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_credit_risk", "nav": 17.34, "aum": 4567.89},
    
    # ============== DEBT BANKING AND PSU ==============
    {"scheme_name": "HDFC Banking and PSU Debt Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_banking_psu", "nav": 21.45, "aum": 8901.23},
    {"scheme_name": "ICICI Prudential Banking & PSU Debt Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_banking_psu", "nav": 29.67, "aum": 32145.67},
    {"scheme_name": "SBI Banking and PSU Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_banking_psu", "nav": 2789.12, "aum": 15678.90},
    {"scheme_name": "Kotak Banking and PSU Debt Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_banking_psu", "nav": 57.89, "aum": 18234.56},
    {"scheme_name": "Axis Banking & PSU Debt Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_banking_psu", "nav": 2312.34, "aum": 12345.67},
    {"scheme_name": "Aditya Birla Sun Life Banking & PSU Debt Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_banking_psu", "nav": 312.45, "aum": 22345.67},
    {"scheme_name": "Nippon India Banking & PSU Debt Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_banking_psu", "nav": 19.23, "aum": 6543.21},
    {"scheme_name": "UTI Banking & PSU Debt Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_banking_psu", "nav": 19.45, "aum": 5678.90},
    {"scheme_name": "DSP Banking & PSU Debt Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "debt_banking_psu", "nav": 22.56, "aum": 4567.89},
    
    # ============== DEBT GILT FUND ==============
    {"scheme_name": "HDFC Gilt Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_gilt", "nav": 52.34, "aum": 3456.78},
    {"scheme_name": "SBI Magnum Gilt Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_gilt", "nav": 60.12, "aum": 6543.21},
    {"scheme_name": "ICICI Prudential Gilt Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_gilt", "nav": 93.45, "aum": 4567.89},
    {"scheme_name": "Kotak Gilt Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_gilt", "nav": 88.90, "aum": 2345.67},
    {"scheme_name": "Axis Gilt Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "debt_gilt", "nav": 22.67, "aum": 1234.56},
    {"scheme_name": "Aditya Birla Sun Life Government Securities Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_gilt", "nav": 71.23, "aum": 3456.78},
    {"scheme_name": "Nippon India Gilt Securities Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_gilt", "nav": 35.67, "aum": 2345.67},
    {"scheme_name": "UTI Gilt Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "debt_gilt", "nav": 57.89, "aum": 1234.56},
    
    # ============== DEBT FLOATER FUND ==============
    {"scheme_name": "HDFC Floating Rate Debt Fund - Growth", "amc": "HDFC Mutual Fund", "category": "debt_floater", "nav": 43.56, "aum": 15678.90},
    {"scheme_name": "SBI Floating Rate Debt Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "debt_floater", "nav": 14.78, "aum": 8901.23},
    {"scheme_name": "ICICI Prudential Floating Interest Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "debt_floater", "nav": 380.12, "aum": 12345.67},
    {"scheme_name": "Kotak Floating Rate Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "debt_floater", "nav": 1245.67, "aum": 6543.21},
    {"scheme_name": "Aditya Birla Sun Life Floating Rate Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "debt_floater", "nav": 298.90, "aum": 18234.56},
    {"scheme_name": "Nippon India Floating Rate Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "debt_floater", "nav": 41.23, "aum": 5678.90},
    
    # ============== HYBRID AGGRESSIVE ==============
    {"scheme_name": "SBI Equity Hybrid Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "hybrid_aggressive", "nav": 245.67, "aum": 58234.56},
    {"scheme_name": "ICICI Prudential Equity & Debt Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "hybrid_aggressive", "nav": 312.45, "aum": 32145.67},
    {"scheme_name": "HDFC Hybrid Equity Fund - Growth", "amc": "HDFC Mutual Fund", "category": "hybrid_aggressive", "nav": 89.12, "aum": 22345.67},
    {"scheme_name": "Kotak Equity Hybrid Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "hybrid_aggressive", "nav": 56.78, "aum": 5678.90},
    {"scheme_name": "Axis Equity Hybrid Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "hybrid_aggressive", "nav": 18.90, "aum": 3456.78},
    {"scheme_name": "Aditya Birla Sun Life Equity Hybrid '95 Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "hybrid_aggressive", "nav": 1345.67, "aum": 8901.23},
    {"scheme_name": "Nippon India Equity Hybrid Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "hybrid_aggressive", "nav": 89.12, "aum": 6543.21},
    {"scheme_name": "UTI Hybrid Equity Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "hybrid_aggressive", "nav": 312.45, "aum": 4567.89},
    {"scheme_name": "DSP Equity & Bond Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "hybrid_aggressive", "nav": 267.89, "aum": 7890.12},
    {"scheme_name": "Canara Robeco Equity Hybrid Fund - Regular Plan - Growth", "amc": "Canara Robeco Mutual Fund", "category": "hybrid_aggressive", "nav": 312.34, "aum": 9876.54},
    {"scheme_name": "Mirae Asset Hybrid Equity Fund - Regular Plan - Growth", "amc": "Mirae Asset Mutual Fund", "category": "hybrid_aggressive", "nav": 28.90, "aum": 12345.67},
    
    # ============== HYBRID BALANCED ==============
    {"scheme_name": "HDFC Balanced Fund - Growth", "amc": "HDFC Mutual Fund", "category": "hybrid_balanced", "nav": 389.12, "aum": 6543.21},
    {"scheme_name": "ICICI Prudential Balanced Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "hybrid_balanced", "nav": 245.67, "aum": 5678.90},
    {"scheme_name": "SBI Balanced Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "hybrid_balanced", "nav": 178.90, "aum": 4567.89},
    {"scheme_name": "Tata Balanced Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "hybrid_balanced", "nav": 356.78, "aum": 3456.78},
    {"scheme_name": "UTI Balanced Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "hybrid_balanced", "nav": 289.34, "aum": 2345.67},
    
    # ============== HYBRID CONSERVATIVE ==============
    {"scheme_name": "HDFC Hybrid Debt Fund - Growth", "amc": "HDFC Mutual Fund", "category": "hybrid_conservative", "nav": 67.89, "aum": 5678.90},
    {"scheme_name": "SBI Conservative Hybrid Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "hybrid_conservative", "nav": 56.78, "aum": 4567.89},
    {"scheme_name": "ICICI Prudential Regular Savings Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "hybrid_conservative", "nav": 67.89, "aum": 18234.56},
    {"scheme_name": "Kotak Debt Hybrid Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "hybrid_conservative", "nav": 51.23, "aum": 3456.78},
    {"scheme_name": "Aditya Birla Sun Life Regular Savings Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "hybrid_conservative", "nav": 56.78, "aum": 6543.21},
    {"scheme_name": "UTI Regular Savings Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "hybrid_conservative", "nav": 58.90, "aum": 2345.67},
    
    # ============== HYBRID DYNAMIC ASSET ALLOCATION ==============
    {"scheme_name": "HDFC Balanced Advantage Fund - Growth", "amc": "HDFC Mutual Fund", "category": "hybrid_dynamic", "nav": 412.34, "aum": 72345.67},
    {"scheme_name": "ICICI Prudential Balanced Advantage Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "hybrid_dynamic", "nav": 62.34, "aum": 58234.56},
    {"scheme_name": "SBI Balanced Advantage Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "hybrid_dynamic", "nav": 18.90, "aum": 28456.78},
    {"scheme_name": "Kotak Balanced Advantage Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "hybrid_dynamic", "nav": 17.89, "aum": 18234.56},
    {"scheme_name": "Nippon India Balanced Advantage Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "hybrid_dynamic", "nav": 16.78, "aum": 8901.23},
    {"scheme_name": "Axis Balanced Advantage Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "hybrid_dynamic", "nav": 17.23, "aum": 6543.21},
    {"scheme_name": "Aditya Birla Sun Life Balanced Advantage Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "hybrid_dynamic", "nav": 89.12, "aum": 25678.90},
    {"scheme_name": "UTI Unit Linked Insurance Plan - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "hybrid_dynamic", "nav": 45.67, "aum": 12345.67},
    {"scheme_name": "DSP Dynamic Asset Allocation Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "hybrid_dynamic", "nav": 23.45, "aum": 5678.90},
    {"scheme_name": "Tata Balanced Advantage Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "hybrid_dynamic", "nav": 17.89, "aum": 8901.23},
    {"scheme_name": "Motilal Oswal Balanced Advantage Fund - Regular Plan - Growth", "amc": "Motilal Oswal Mutual Fund", "category": "hybrid_dynamic", "nav": 19.06, "aum": 4567.89},
    {"scheme_name": "Edelweiss Balanced Advantage Fund - Regular Plan - Growth", "amc": "Edelweiss Mutual Fund", "category": "hybrid_dynamic", "nav": 45.67, "aum": 18234.56},
    
    # ============== HYBRID MULTI ASSET ALLOCATION ==============
    {"scheme_name": "ICICI Prudential Multi Asset Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "hybrid_multi_asset", "nav": 623.45, "aum": 32145.67},
    {"scheme_name": "SBI Multi Asset Allocation Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "hybrid_multi_asset", "nav": 49.23, "aum": 8901.23},
    {"scheme_name": "HDFC Multi Asset Fund - Growth", "amc": "HDFC Mutual Fund", "category": "hybrid_multi_asset", "nav": 62.34, "aum": 6543.21},
    {"scheme_name": "Axis Multi Asset Allocation Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "hybrid_multi_asset", "nav": 19.78, "aum": 5678.90},
    {"scheme_name": "Kotak Multi Asset Allocator Fund of Fund - Dynamic - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "hybrid_multi_asset", "nav": 178.90, "aum": 4567.89},
    {"scheme_name": "Nippon India Multi Asset Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "hybrid_multi_asset", "nav": 17.89, "aum": 3456.78},
    {"scheme_name": "UTI Multi Asset Allocation Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "hybrid_multi_asset", "nav": 67.89, "aum": 2345.67},
    {"scheme_name": "Tata Multi Asset Opportunities Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "hybrid_multi_asset", "nav": 19.45, "aum": 4567.89},
    {"scheme_name": "Quant Multi Asset Fund - Growth Option", "amc": "Quant Mutual Fund", "category": "hybrid_multi_asset", "nav": 112.34, "aum": 6789.01},
    
    # ============== HYBRID ARBITRAGE ==============
    {"scheme_name": "ICICI Prudential Equity Arbitrage Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "hybrid_arbitrage", "nav": 31.23, "aum": 18234.56},
    {"scheme_name": "SBI Arbitrage Opportunities Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "hybrid_arbitrage", "nav": 28.90, "aum": 8901.23},
    {"scheme_name": "Kotak Equity Arbitrage Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "hybrid_arbitrage", "nav": 33.45, "aum": 32145.67},
    {"scheme_name": "Axis Arbitrage Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "hybrid_arbitrage", "nav": 17.23, "aum": 5678.90},
    {"scheme_name": "HDFC Arbitrage Fund - Growth", "amc": "HDFC Mutual Fund", "category": "hybrid_arbitrage", "nav": 27.89, "aum": 12345.67},
    {"scheme_name": "Aditya Birla Sun Life Arbitrage Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "hybrid_arbitrage", "nav": 24.56, "aum": 15678.90},
    {"scheme_name": "Nippon India Arbitrage Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "hybrid_arbitrage", "nav": 24.78, "aum": 22345.67},
    {"scheme_name": "UTI Arbitrage Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "hybrid_arbitrage", "nav": 31.12, "aum": 6543.21},
    {"scheme_name": "DSP Arbitrage Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "hybrid_arbitrage", "nav": 16.45, "aum": 4567.89},
    {"scheme_name": "Tata Arbitrage Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "hybrid_arbitrage", "nav": 13.23, "aum": 8901.23},
    {"scheme_name": "Edelweiss Arbitrage Fund - Regular Plan - Growth", "amc": "Edelweiss Mutual Fund", "category": "hybrid_arbitrage", "nav": 17.89, "aum": 18234.56},
    
    # ============== HYBRID EQUITY SAVINGS ==============
    {"scheme_name": "HDFC Equity Savings Fund - Growth", "amc": "HDFC Mutual Fund", "category": "hybrid_equity_savings", "nav": 56.78, "aum": 8901.23},
    {"scheme_name": "SBI Equity Savings Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "hybrid_equity_savings", "nav": 19.12, "aum": 5678.90},
    {"scheme_name": "ICICI Prudential Equity Savings Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "hybrid_equity_savings", "nav": 21.34, "aum": 6543.21},
    {"scheme_name": "Kotak Equity Savings Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "hybrid_equity_savings", "nav": 21.56, "aum": 4567.89},
    {"scheme_name": "Axis Equity Saver Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "hybrid_equity_savings", "nav": 19.45, "aum": 3456.78},
    {"scheme_name": "Aditya Birla Sun Life Equity Savings Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "hybrid_equity_savings", "nav": 19.78, "aum": 7890.12},
    {"scheme_name": "Nippon India Equity Savings Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "hybrid_equity_savings", "nav": 14.23, "aum": 2345.67},
    {"scheme_name": "UTI Equity Savings Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "hybrid_equity_savings", "nav": 17.89, "aum": 1234.56},
    
    # ============== SOLUTION RETIREMENT ==============
    {"scheme_name": "HDFC Retirement Savings Fund - Equity Plan - Growth", "amc": "HDFC Mutual Fund", "category": "solution_retirement", "nav": 34.56, "aum": 5678.90},
    {"scheme_name": "SBI Retirement Benefit Fund - Aggressive Plan - Growth", "amc": "SBI Mutual Fund", "category": "solution_retirement", "nav": 18.90, "aum": 3456.78},
    {"scheme_name": "ICICI Prudential Retirement Fund - Pure Equity Plan - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "solution_retirement", "nav": 16.78, "aum": 2345.67},
    {"scheme_name": "Axis Retirement Savings Fund - Aggressive Plan - Regular Plan", "amc": "Axis Mutual Fund", "category": "solution_retirement", "nav": 17.23, "aum": 1234.56},
    {"scheme_name": "Tata Retirement Savings Fund - Progressive Plan - Growth", "amc": "Tata Mutual Fund", "category": "solution_retirement", "nav": 49.12, "aum": 4567.89},
    {"scheme_name": "Nippon India Retirement Fund - Wealth Creation Scheme - Growth", "amc": "Nippon India Mutual Fund", "category": "solution_retirement", "nav": 17.45, "aum": 3456.78},
    {"scheme_name": "UTI Retirement Benefit Pension Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "solution_retirement", "nav": 67.89, "aum": 2345.67},
    {"scheme_name": "Aditya Birla Sun Life Retirement Fund - 30s Plan - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "solution_retirement", "nav": 15.67, "aum": 1234.56},
    {"scheme_name": "Franklin India Pension Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "solution_retirement", "nav": 212.34, "aum": 890.12},
    
    # ============== SOLUTION CHILDREN ==============
    {"scheme_name": "HDFC Children's Gift Fund - Investment Plan - Growth", "amc": "HDFC Mutual Fund", "category": "solution_children", "nav": 289.34, "aum": 8901.23},
    {"scheme_name": "SBI Magnum Children's Benefit Fund - Investment Plan - Growth", "amc": "SBI Mutual Fund", "category": "solution_children", "nav": 312.45, "aum": 5678.90},
    {"scheme_name": "ICICI Prudential Child Care Fund - Gift Plan - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "solution_children", "nav": 234.56, "aum": 4567.89},
    {"scheme_name": "Axis Children's Gift Fund - Lock-in - Growth", "amc": "Axis Mutual Fund", "category": "solution_children", "nav": 23.45, "aum": 2345.67},
    {"scheme_name": "Tata Young Citizens Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "solution_children", "nav": 67.89, "aum": 3456.78},
    {"scheme_name": "UTI Children's Career Fund - Investment Plan - Growth", "amc": "UTI Mutual Fund", "category": "solution_children", "nav": 178.90, "aum": 6789.01},
    {"scheme_name": "Aditya Birla Sun Life Bal Bhavishya Yojna - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "solution_children", "nav": 19.12, "aum": 1234.56},
    
    # ============== OTHER INDEX FUNDS ==============
    {"scheme_name": "HDFC Index Fund - Nifty 50 Plan - Growth", "amc": "HDFC Mutual Fund", "category": "other_index", "nav": 212.34, "aum": 15678.90},
    {"scheme_name": "SBI Nifty Index Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "other_index", "nav": 189.45, "aum": 12345.67},
    {"scheme_name": "ICICI Prudential Nifty 50 Index Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "other_index", "nav": 212.34, "aum": 8901.23},
    {"scheme_name": "UTI Nifty 50 Index Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "other_index", "nav": 156.78, "aum": 28456.78},
    {"scheme_name": "HDFC Index Fund - Sensex Plan - Growth", "amc": "HDFC Mutual Fund", "category": "other_index", "nav": 678.90, "aum": 6543.21},
    {"scheme_name": "Nippon India Index Fund - Nifty 50 Plan - Growth", "amc": "Nippon India Mutual Fund", "category": "other_index", "nav": 38.90, "aum": 5678.90},
    {"scheme_name": "Axis Nifty 50 Index Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "other_index", "nav": 17.89, "aum": 4567.89},
    {"scheme_name": "Tata Nifty 50 Index Fund - Regular Plan - Growth", "amc": "Tata Mutual Fund", "category": "other_index", "nav": 29.45, "aum": 3456.78},
    {"scheme_name": "Motilal Oswal Nifty 50 Index Fund - Regular Plan - Growth", "amc": "Motilal Oswal Mutual Fund", "category": "other_index", "nav": 17.23, "aum": 8901.23},
    {"scheme_name": "DSP Nifty 50 Index Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "other_index", "nav": 18.90, "aum": 2345.67},
    {"scheme_name": "Bandhan Nifty 50 Index Fund - Regular Plan - Growth", "amc": "Bandhan Mutual Fund", "category": "other_index", "nav": 45.67, "aum": 6789.01},
    {"scheme_name": "UTI Nifty Next 50 Index Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "other_index", "nav": 19.45, "aum": 5678.90},
    {"scheme_name": "ICICI Prudential Nifty Next 50 Index Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "other_index", "nav": 48.90, "aum": 4567.89},
    {"scheme_name": "Motilal Oswal Nifty Midcap 150 Index Fund - Regular Plan - Growth", "amc": "Motilal Oswal Mutual Fund", "category": "other_index", "nav": 23.45, "aum": 8901.23},
    {"scheme_name": "Nippon India Nifty Midcap 150 Index Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "other_index", "nav": 18.67, "aum": 3456.78},
    
    # ============== OTHER GOLD ETF ==============
    {"scheme_name": "HDFC Gold ETF", "amc": "HDFC Mutual Fund", "category": "other_gold_etf", "nav": 56.78, "aum": 2345.67},
    {"scheme_name": "SBI Gold ETF", "amc": "SBI Mutual Fund", "category": "other_gold_etf", "nav": 57.89, "aum": 3456.78},
    {"scheme_name": "ICICI Prudential Gold ETF", "amc": "ICICI Prudential Mutual Fund", "category": "other_gold_etf", "nav": 56.45, "aum": 1234.56},
    {"scheme_name": "Kotak Gold ETF", "amc": "Kotak Mahindra Mutual Fund", "category": "other_gold_etf", "nav": 57.12, "aum": 2345.67},
    {"scheme_name": "Axis Gold ETF", "amc": "Axis Mutual Fund", "category": "other_gold_etf", "nav": 56.78, "aum": 1234.56},
    {"scheme_name": "Nippon India ETF Gold BeES", "amc": "Nippon India Mutual Fund", "category": "other_gold_etf", "nav": 56.23, "aum": 8901.23},
    {"scheme_name": "UTI Gold ETF", "amc": "UTI Mutual Fund", "category": "other_gold_etf", "nav": 512.34, "aum": 890.12},
    {"scheme_name": "Aditya Birla Sun Life Gold ETF", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "other_gold_etf", "nav": 56.67, "aum": 567.89},
    
    # ============== OTHER ETF ==============
    {"scheme_name": "Nippon India ETF Nifty BeES", "amc": "Nippon India Mutual Fund", "category": "other_etf", "nav": 267.89, "aum": 18234.56},
    {"scheme_name": "SBI ETF Nifty 50", "amc": "SBI Mutual Fund", "category": "other_etf", "nav": 267.45, "aum": 212345.67},
    {"scheme_name": "ICICI Prudential Nifty 50 ETF", "amc": "ICICI Prudential Mutual Fund", "category": "other_etf", "nav": 267.23, "aum": 8901.23},
    {"scheme_name": "UTI Nifty 50 ETF", "amc": "UTI Mutual Fund", "category": "other_etf", "nav": 267.12, "aum": 5678.90},
    {"scheme_name": "HDFC Nifty 50 ETF", "amc": "HDFC Mutual Fund", "category": "other_etf", "nav": 267.56, "aum": 4567.89},
    {"scheme_name": "Kotak Nifty 50 ETF", "amc": "Kotak Mahindra Mutual Fund", "category": "other_etf", "nav": 267.34, "aum": 3456.78},
    {"scheme_name": "Nippon India ETF Junior BeES", "amc": "Nippon India Mutual Fund", "category": "other_etf", "nav": 523.45, "aum": 6789.01},
    {"scheme_name": "Nippon India ETF Bank BeES", "amc": "Nippon India Mutual Fund", "category": "other_etf", "nav": 489.12, "aum": 8234.56},
    {"scheme_name": "Kotak Banking ETF", "amc": "Kotak Mahindra Mutual Fund", "category": "other_etf", "nav": 478.90, "aum": 5678.90},
    {"scheme_name": "SBI ETF Sensex", "amc": "SBI Mutual Fund", "category": "other_etf", "nav": 812.34, "aum": 68234.56},
    {"scheme_name": "HDFC Sensex ETF", "amc": "HDFC Mutual Fund", "category": "other_etf", "nav": 812.56, "aum": 2345.67},
    {"scheme_name": "Motilal Oswal Nasdaq 100 ETF", "amc": "Motilal Oswal Mutual Fund", "category": "other_etf", "nav": 145.67, "aum": 6789.01},
    
    # ============== OTHER FOF OVERSEAS ==============
    {"scheme_name": "Franklin India Feeder - Franklin US Opportunities Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "other_fof_overseas", "nav": 78.90, "aum": 3456.78},
    {"scheme_name": "Motilal Oswal Nasdaq 100 Fund of Fund - Regular Plan - Growth", "amc": "Motilal Oswal Mutual Fund", "category": "other_fof_overseas", "nav": 28.90, "aum": 8901.23},
    {"scheme_name": "ICICI Prudential US Bluechip Equity Fund - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "other_fof_overseas", "nav": 56.78, "aum": 2345.67},
    {"scheme_name": "DSP US Flexible Equity Fund - Regular Plan - Growth", "amc": "DSP Mutual Fund", "category": "other_fof_overseas", "nav": 51.23, "aum": 1234.56},
    {"scheme_name": "Nippon India US Equity Opportunities Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "other_fof_overseas", "nav": 28.45, "aum": 890.12},
    {"scheme_name": "Edelweiss US Technology Equity Fund of Fund - Regular - Growth", "amc": "Edelweiss Mutual Fund", "category": "other_fof_overseas", "nav": 19.78, "aum": 1234.56},
    {"scheme_name": "Kotak Nasdaq 100 Fund of Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "other_fof_overseas", "nav": 14.56, "aum": 2345.67},
    {"scheme_name": "Franklin Asian Equity Fund - Growth", "amc": "Franklin Templeton Mutual Fund", "category": "other_fof_overseas", "nav": 28.85, "aum": 567.89},
    {"scheme_name": "Aditya Birla Sun Life Global Excellence Equity Fund of Fund - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "other_fof_overseas", "nav": 17.23, "aum": 890.12},
    {"scheme_name": "PGIM India Global Equity Opportunities Fund - Regular Plan - Growth", "amc": "PGIM India Mutual Fund", "category": "other_fof_overseas", "nav": 41.23, "aum": 3456.78},
    {"scheme_name": "Mirae Asset NYSE FANG+ ETF Fund of Fund - Regular Plan - Growth", "amc": "Mirae Asset Mutual Fund", "category": "other_fof_overseas", "nav": 16.78, "aum": 2345.67},
    
    # ============== OTHER FOF DOMESTIC ==============
    {"scheme_name": "ICICI Prudential Asset Allocator Fund (FOF) - Growth", "amc": "ICICI Prudential Mutual Fund", "category": "other_fof_domestic", "nav": 89.12, "aum": 5678.90},
    {"scheme_name": "SBI Multi Asset Allocation Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "other_fof_domestic", "nav": 48.90, "aum": 4567.89},
    {"scheme_name": "Kotak Asset Allocator Fund - Regular Plan - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "other_fof_domestic", "nav": 178.90, "aum": 3456.78},
    {"scheme_name": "Aditya Birla Sun Life Asset Allocator Multi-Manager FoF - Growth", "amc": "Aditya Birla Sun Life Mutual Fund", "category": "other_fof_domestic", "nav": 32.45, "aum": 2345.67},
    {"scheme_name": "UTI Gold ETF Fund of Fund - Regular Plan - Growth", "amc": "UTI Mutual Fund", "category": "other_fof_domestic", "nav": 23.45, "aum": 1234.56},
    {"scheme_name": "Axis Gold Fund - Regular Plan - Growth", "amc": "Axis Mutual Fund", "category": "other_fof_domestic", "nav": 17.89, "aum": 890.12},
    {"scheme_name": "HDFC Gold Fund - Growth", "amc": "HDFC Mutual Fund", "category": "other_fof_domestic", "nav": 19.56, "aum": 1234.56},
    {"scheme_name": "SBI Gold Fund - Regular Plan - Growth", "amc": "SBI Mutual Fund", "category": "other_fof_domestic", "nav": 18.90, "aum": 2345.67},
    {"scheme_name": "Nippon India Gold Savings Fund - Growth Plan", "amc": "Nippon India Mutual Fund", "category": "other_fof_domestic", "nav": 24.56, "aum": 3456.78},
    {"scheme_name": "Kotak Gold Fund - Growth", "amc": "Kotak Mahindra Mutual Fund", "category": "other_fof_domestic", "nav": 25.67, "aum": 4567.89},
]


def generate_scheme_performance_data(amc_filter: str = "all", category_filter: str = "all", time_period: str = "default"):
    """Generate comprehensive scheme performance data"""
    random.seed(42)
    
    result = []
    for scheme in COMPREHENSIVE_SCHEMES:
        # Generate realistic returns based on category
        base_return = 12
        if "equity" in scheme["category"]:
            if "small_cap" in scheme["category"]:
                base_return = 18
            elif "mid_cap" in scheme["category"]:
                base_return = 15
            elif "sectoral" in scheme["category"]:
                base_return = 14
            else:
                base_return = 12
        elif "debt" in scheme["category"]:
            base_return = 7
        elif "hybrid" in scheme["category"]:
            base_return = 10
        
        variance = random.uniform(-3, 5)
        
        data = {
            **scheme,
            "1y": round(base_return + variance + random.uniform(-2, 3), 2),
            "3y": round(base_return + variance + random.uniform(0, 4), 2),
            "5y": round(base_return + variance + random.uniform(-1, 3), 2),
            "10y": round(base_return + variance + random.uniform(-2, 2), 2),
            "inception": round(base_return + variance + random.uniform(1, 5), 2),
        }
        result.append(data)
    
    # Filter by AMC
    if amc_filter and amc_filter != "all":
        result = [s for s in result if amc_filter.lower() in s["amc"].lower()]
    
    # Filter by category
    if category_filter and category_filter != "all":
        result = [s for s in result if s["category"] == category_filter]
    
    return result


def generate_risk_metrics_data(amc_filter: str = "all", category_filter: str = "all"):
    """Generate comprehensive risk metrics data"""
    random.seed(42)
    
    result = []
    for scheme in COMPREHENSIVE_SCHEMES:
        # Generate risk metrics based on category
        if "equity" in scheme["category"]:
            if "small_cap" in scheme["category"]:
                sd = round(random.uniform(16, 22), 2)
                beta = round(random.uniform(1.05, 1.25), 2)
            elif "mid_cap" in scheme["category"]:
                sd = round(random.uniform(13, 18), 2)
                beta = round(random.uniform(1.0, 1.15), 2)
            else:
                sd = round(random.uniform(10, 14), 2)
                beta = round(random.uniform(0.9, 1.05), 2)
        elif "debt" in scheme["category"]:
            sd = round(random.uniform(1, 5), 2)
            beta = round(random.uniform(0.1, 0.4), 2)
        elif "hybrid" in scheme["category"]:
            sd = round(random.uniform(6, 12), 2)
            beta = round(random.uniform(0.5, 0.85), 2)
        else:
            sd = round(random.uniform(8, 15), 2)
            beta = round(random.uniform(0.7, 1.0), 2)
        
        data = {
            **scheme,
            "sd": sd,
            "beta": beta,
            "alpha": round(random.uniform(-4, 6), 2),
            "jensens_alpha": round(random.uniform(-3, 5), 2),
            "sharpe": round(random.uniform(0.4, 1.5), 2),
            "treynor": round(random.uniform(5, 18), 2),
            "sortino": round(random.uniform(0.5, 1.8), 2),
        }
        result.append(data)
    
    if amc_filter and amc_filter != "all":
        result = [s for s in result if amc_filter.lower() in s["amc"].lower()]
    
    if category_filter and category_filter != "all":
        result = [s for s in result if s["category"] == category_filter]
    
    return result


def generate_declining_nav_data(amc_filter: str = "all", category_filter: str = "all"):
    """Generate declining NAV data"""
    random.seed(42)
    
    result = []
    for scheme in COMPREHENSIVE_SCHEMES:
        decline = round(random.uniform(-25, -5), 2)
        current_nav = scheme["nav"]
        highest_nav = round(current_nav / (1 + decline/100), 2)
        
        data = {
            **scheme,
            "highest_nav_date": f"{'January' if random.random() > 0.5 else 'September'} {random.randint(1, 28)}, 2024",
            "sensex": round(random.uniform(75000, 85000), 1),
            "highest_nav": highest_nav,
            "current_nav": current_nav,
            "decline_percent": decline,
        }
        result.append(data)
    
    # Sort by decline and take top 50
    result = sorted(result, key=lambda x: x["decline_percent"])[:50]
    
    if amc_filter and amc_filter != "all":
        result = [s for s in result if amc_filter.lower() in s["amc"].lower()]
    
    if category_filter and category_filter != "all":
        result = [s for s in result if s["category"] == category_filter]
    
    return result


def generate_nav_tracker_data(amc_filter: str, category_filter: str = "all"):
    """Generate NAV tracker data"""
    random.seed(42)
    
    result = []
    for scheme in COMPREHENSIVE_SCHEMES:
        current_nav = scheme["nav"]
        highest_nav = round(current_nav * random.uniform(1.05, 1.25), 2)
        lowest_nav = round(current_nav * random.uniform(0.75, 0.95), 2)
        
        data = {
            **scheme,
            "current_nav": current_nav,
            "highest_nav": highest_nav,
            "lowest_nav": lowest_nav,
            "highest_nav_date": f"{'October' if random.random() > 0.5 else 'December'} {random.randint(1, 28)}, 2024",
            "lowest_nav_date": f"{'March' if random.random() > 0.5 else 'June'} {random.randint(1, 28)}, 2023",
        }
        result.append(data)
    
    if amc_filter and amc_filter != "all":
        result = [s for s in result if amc_filter.lower() in s["amc"].lower()]
    
    if category_filter and category_filter != "all":
        result = [s for s in result if s["category"] == category_filter]
    
    return result


def calculate_sip_returns(monthly_amount: float, start_date: str, scheme_returns: float = 12.0):
    """Calculate SIP returns for a given scheme"""
    from datetime import datetime
    
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        today = datetime.now()
        
        months = (today.year - start.year) * 12 + (today.month - start.month)
        if months <= 0:
            months = 1
        
        r = scheme_returns / 100 / 12
        
        if r > 0:
            future_value = monthly_amount * (((1 + r) ** months - 1) / r) * (1 + r)
        else:
            future_value = monthly_amount * months
        
        total_invested = monthly_amount * months
        returns = future_value - total_invested
        
        if total_invested > 0:
            cagr = ((future_value / total_invested) ** (12 / months) - 1) * 100 if months > 0 else 0
        else:
            cagr = 0
        
        return {
            "monthly_sip": monthly_amount,
            "total_months": months,
            "total_invested": round(total_invested, 2),
            "current_value": round(future_value, 2),
            "returns": round(returns, 2),
            "returns_percent": round((returns / total_invested * 100) if total_invested > 0 else 0, 2),
            "cagr": round(cagr, 2)
        }
    except Exception as e:
        return {"error": str(e)}


def calculate_swp_analysis(initial_investment: float, investment_date: str, withdrawal_percent: float, withdrawal_start_date: str, scheme_returns: float = 10.0):
    """Calculate SWP analysis"""
    from datetime import datetime
    
    try:
        invest_date = datetime.strptime(investment_date, "%Y-%m-%d")
        withdraw_start = datetime.strptime(withdrawal_start_date, "%Y-%m-%d")
        today = datetime.now()
        
        growth_months = (withdraw_start.year - invest_date.year) * 12 + (withdraw_start.month - invest_date.month)
        growth_months = max(growth_months, 0)
        
        r_monthly = scheme_returns / 100 / 12
        corpus_at_start = initial_investment * ((1 + r_monthly) ** growth_months)
        
        withdrawal_months = (today.year - withdraw_start.year) * 12 + (today.month - withdraw_start.month)
        withdrawal_months = max(withdrawal_months, 1)
        
        monthly_withdrawal = corpus_at_start * (withdrawal_percent / 100 / 12)
        
        remaining_corpus = corpus_at_start
        total_withdrawn = 0
        
        for _ in range(withdrawal_months):
            remaining_corpus = remaining_corpus * (1 + r_monthly) - monthly_withdrawal
            total_withdrawn += monthly_withdrawal
            if remaining_corpus < 0:
                remaining_corpus = 0
                break
        
        return {
            "initial_investment": initial_investment,
            "corpus_at_withdrawal_start": round(corpus_at_start, 2),
            "monthly_withdrawal": round(monthly_withdrawal, 2),
            "total_withdrawn": round(total_withdrawn, 2),
            "remaining_corpus": round(remaining_corpus, 2),
            "withdrawal_months": withdrawal_months,
            "effective_return": round(scheme_returns, 2)
        }
    except Exception as e:
        return {"error": str(e)}
