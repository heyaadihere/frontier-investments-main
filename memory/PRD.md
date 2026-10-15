# Frontier Investments Website - Product Requirements Document

## Original Problem Statement
Build a website for Frontier Investments (frontierinvestments.co) that:
1. Clones the design from https://www.dezerv.in/ (pixel-perfect)
2. Uses content, pages, and logo from the original frontierinvestments.co site
3. Includes lots of videos, animations, transitions, and features
4. Has functional contact form sending emails to contact@frontierinvestments.co
5. Includes footer credit: "Website Powered by Techbook Technologies" linked to https://techbook.co.in/
6. All calculators must be functional and interactive
7. Portfolio Upload feature for clients to submit portfolios for review

## Tech Stack
- **Frontend:** React, React Router, Tailwind CSS, shadcn/ui, Framer Motion
- **Backend:** FastAPI, Pydantic, Motor (MongoDB async driver)
- **Storage:** Emergent Object Storage (for portfolio file uploads)
- **Database:** MongoDB (portfolio submissions, contact forms, newsletter)
- **Email:** SendGrid API (currently blocked - needs user action on permissions)

## What's Been Implemented

### Completed Features (as of Mar 2026)
- Full multi-page React application with dezerv.in design
- 9 Interactive Financial Calculators (Crorepati, Marriage, Education, House, Emergency, SIP, Goal Planner, SIP vs EMI, Portfolio Forecasting)
- **Portfolio Upload Feature** — clients can upload portfolio files (PDF, Excel, CSV, Word, Images) for expert review, stored in object storage with MongoDB tracking
- Complete navigation system with dropdowns linking to 30+ pages
- Updated logo in header and footer
- 8 Testimonials with professional Indian faces in auto-scrolling section
- All CTAs functional across the site — "Review My Portfolio" links to /portfolio-upload
- ScrollToTop component for proper page navigation
- Footer links corrected to navigate to proper pages
- Mobile responsive navigation with working CTAs
- Techbook Technologies footer credit
- NRI Connect section with specific terminology
- Whitish luxury background on Stats, Services, and Testimonials sections
- Subtle animated grid background on hero section

### Known Issues
- **Email functionality BLOCKED:** SendGrid returns 403 Forbidden - user needs to verify domain and API key permissions
- Minor ESLint warnings (non-critical)

## Architecture

```
/app
├── backend
│   ├── server.py             # FastAPI with all APIs (contact, calculators, portfolio upload)
│   ├── storage_service.py    # Emergent Object Storage integration
│   ├── calculator_utils.py   # Financial calculation logic
│   ├── mf_data_service.py    # Data for research tools (UI deprecated)
│   ├── tests/                # pytest tests
│   └── requirements.txt
└── frontend
    ├── src
    │   ├── components/
    │   │   ├── HeroSection.jsx           # Hero with "Review My Portfolio" + "Explore Calculators"
    │   │   ├── CalculatorsSection.jsx    # "Smart Financial Calculators" section
    │   │   ├── TestimonialsSection.jsx   # Auto-scrolling testimonials
    │   │   ├── Navbar.jsx                # Nav with "Review My Portfolio" CTA
    │   │   └── Footer.jsx
    │   ├── pages/
    │   │   ├── PortfolioUploadPage.jsx   # Portfolio upload feature
    │   │   ├── calculators/              # 9 calculator pages
    │   │   └── ...
    │   ├── data/mockData.js
    │   └── App.js
    └── package.json
```

## Key API Endpoints
- `POST /api/portfolio/upload` - Upload portfolio file (multipart/form-data)
- `GET /api/portfolio/submissions` - List all portfolio submissions
- `POST /api/contact` - Contact form (blocked by SendGrid)
- `POST /api/newsletter` - Newsletter signup (blocked by SendGrid)
- `POST /api/calculators/*` - Calculator endpoints (sip, crorepati, etc.)

## Prioritized Backlog

### P0 - Critical (Blocked)
- [ ] Email functionality - Requires user to fix SendGrid permissions

### P1 - High Priority
- [ ] Build remaining content pages from original site
- [ ] Add more videos and animations
- [ ] Portfolio upload email notifications (dependent on SendGrid fix)

### P2 - Medium Priority
- [ ] Fix ESLint warnings
- [ ] Refactor calculator pages to reduce code duplication
- [ ] Migrate static content from mockData.js to backend APIs
- [ ] Clean up deprecated mf_data_service.py

### P3 - Low Priority
- [ ] Add more interactive animations
- [ ] Performance optimization
- [ ] Admin dashboard for portfolio submissions

## Test Reports
- `/app/test_reports/iteration_1.json` - Initial test report (100% pass)
- `/app/test_reports/iteration_2.json` - Portfolio upload + CTA updates (100% pass, 11/11 backend + all frontend)

## Oct 2026 – Client changes (doc "Changes on the Website - 02 Oct 2026")
- Removed SEBI-registered claim; now "not a SEBI registered entity, AMFI certified Mutual Fund Distributors (ARN-92591)" on About Us, Disclaimer, Terms. Badges -> "AMFI Certified MFD".
- Removed all "Wealth Management" wording site-wide.
- Process steps: 02 Asset Allocation Alignment, 03 Portfolio Mapping (new description).
- Home card Wealth Builder -> Corpus Builder (new description); menu/footer/contact/page badge -> "Specialised Investment Services"; /wealth-builder heading updated, "capital-building framework".
- Menus reordered/renamed (Oct 2026): Services = Specialised Investment Services, Goal Planning, Retirement Planning, Insurance Plans, Tax Optimization, NRI Connect. Calculators = Goal Planner, Retirement Planner (/calculators/financial-planning), Crorepati, Emergency Fund Builder, SIP vs EMI, Portfolio Forecasting.
