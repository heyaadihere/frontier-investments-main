from fastapi import FastAPI, APIRouter, HTTPException, BackgroundTasks, UploadFile, File, Form, Response
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import List, Optional
import uuid
from datetime import datetime, timezone
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from storage_service import init_storage, put_object, get_object
from calculator_utils import (
    calculate_sip_future_value,
    calculate_lumpsum_future_value,
    calculate_retirement_corpus,
    calculate_sip_for_goal,
    calculate_emergency_fund,
    calculate_sip_vs_emi
)
from mf_data_service import (
    AMC_LIST,
    SCHEME_CATEGORIES,
    generate_scheme_performance_data,
    generate_risk_metrics_data,
    generate_declining_nav_data,
    generate_nav_tracker_data,
    calculate_sip_returns,
    calculate_swp_analysis
)



ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

# Contact Form Models
class ContactFormRequest(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    service: Optional[str] = None
    message: Optional[str] = None

class ContactFormResponse(BaseModel):
    status: str
    message: str

class ContactSubmission(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    phone: Optional[str] = None
    service: Optional[str] = None
    message: Optional[str] = None
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# Newsletter Models
class NewsletterRequest(BaseModel):
    email: EmailStr

class NewsletterResponse(BaseModel):
    status: str
    message: str

# Email sending function
def send_contact_email(contact_data: dict):
    """Send contact form notification email"""
    sendgrid_api_key = os.environ.get('SENDGRID_API_KEY')
    sender_email = os.environ.get('SENDER_EMAIL', 'noreply@frontierinvestments.co')
    recipient_email = 'contact@frontierinvestments.co'
    
    if not sendgrid_api_key:
        logger.warning("SendGrid API key not configured, skipping email")
        return False
    
    service_name = contact_data.get('service', 'Not specified')
    if service_name:
        service_mapping = {
            'wealth-builder': 'Wealth Builder',
            'goal-planner': 'Goal Planner',
            'insurance': 'Insurance Plans',
            'retirement': 'Retirement Goals',
            'tax': 'Tax Optimization',
            'nri': 'NRI Connect'
        }
        service_name = service_mapping.get(service_name, service_name)
    
    html_content = f"""
    <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <div style="background: linear-gradient(135deg, #1a1a1a 0%, #333 100%); padding: 30px; border-radius: 10px 10px 0 0;">
                    <h1 style="color: #d4af37; margin: 0;">New Contact Form Submission</h1>
                </div>
                <div style="background: #f9f9f9; padding: 30px; border-radius: 0 0 10px 10px; border: 1px solid #ddd;">
                    <h2 style="color: #1a1a1a; border-bottom: 2px solid #d4af37; padding-bottom: 10px;">Contact Details</h2>
                    
                    <table style="width: 100%; border-collapse: collapse;">
                        <tr>
                            <td style="padding: 10px 0; font-weight: bold; width: 150px;">Name:</td>
                            <td style="padding: 10px 0;">{contact_data.get('name', 'N/A')}</td>
                        </tr>
                        <tr>
                            <td style="padding: 10px 0; font-weight: bold;">Email:</td>
                            <td style="padding: 10px 0;"><a href="mailto:{contact_data.get('email', '')}">{contact_data.get('email', 'N/A')}</a></td>
                        </tr>
                        <tr>
                            <td style="padding: 10px 0; font-weight: bold;">Phone:</td>
                            <td style="padding: 10px 0;">{contact_data.get('phone', 'Not provided')}</td>
                        </tr>
                        <tr>
                            <td style="padding: 10px 0; font-weight: bold;">Service Interested:</td>
                            <td style="padding: 10px 0;">{service_name}</td>
                        </tr>
                    </table>
                    
                    <h3 style="color: #1a1a1a; margin-top: 20px;">Message:</h3>
                    <div style="background: #fff; padding: 15px; border-radius: 5px; border-left: 4px solid #d4af37;">
                        {contact_data.get('message', 'No message provided')}
                    </div>
                    
                    <p style="margin-top: 30px; font-size: 12px; color: #666;">
                        This email was sent from the Frontier Investments website contact form.
                    </p>
                </div>
            </div>
        </body>
    </html>
    """
    
    message = Mail(
        from_email=sender_email,
        to_emails=recipient_email,
        subject=f"New Contact Form Submission from {contact_data.get('name', 'Website Visitor')}",
        html_content=html_content
    )
    
    try:
        sg = SendGridAPIClient(sendgrid_api_key)
        response = sg.send(message)
        logger.info(f"Email sent successfully. Status code: {response.status_code}")
        return response.status_code == 202
    except Exception as e:
        logger.error(f"Failed to send email: {str(e)}")
        return False

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks

@api_router.post("/contact", response_model=ContactFormResponse)
async def submit_contact_form(request: ContactFormRequest, background_tasks: BackgroundTasks):
    """Submit contact form and send email notification"""
    try:
        # Save to database
        submission = ContactSubmission(
            name=request.name,
            email=request.email,
            phone=request.phone,
            service=request.service,
            message=request.message
        )
        
        doc = submission.model_dump()
        doc['timestamp'] = doc['timestamp'].isoformat()
        await db.contact_submissions.insert_one(doc)
        
        # Send email in background
        contact_data = {
            'name': request.name,
            'email': request.email,
            'phone': request.phone,
            'service': request.service,
            'message': request.message
        }
        background_tasks.add_task(send_contact_email, contact_data)
        
        return ContactFormResponse(
            status="success",
            message="Thank you for contacting us! We will get back to you soon."
        )
    except Exception as e:
        logger.error(f"Error submitting contact form: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to submit contact form")

@api_router.post("/newsletter", response_model=NewsletterResponse)
async def subscribe_newsletter(request: NewsletterRequest):
    """Subscribe to newsletter"""
    try:
        # Check if email already exists
        existing = await db.newsletter_subscribers.find_one({"email": request.email})
        if existing:
            return NewsletterResponse(
                status="info",
                message="You are already subscribed to our newsletter."
            )
        
        # Save to database
        doc = {
            "id": str(uuid.uuid4()),
            "email": request.email,
            "subscribed_at": datetime.now(timezone.utc).isoformat()
        }
        await db.newsletter_subscribers.insert_one(doc)
        
        return NewsletterResponse(
            status="success",
            message="Thank you for subscribing to our newsletter!"
        )
    except Exception as e:
        logger.error(f"Error subscribing to newsletter: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to subscribe to newsletter")

# Calculator Models
class SIPCalculatorRequest(BaseModel):
    monthly_investment: float
    annual_return_rate: float
    years: int

class RetirementCalculatorRequest(BaseModel):
    current_age: int
    retirement_age: int
    monthly_expenses: float
    inflation_rate: float = 6.0
    post_retirement_return: float = 8.0
    life_expectancy: int = 85

class GoalCalculatorRequest(BaseModel):
    target_amount: float
    years: int
    annual_return_rate: float

class EmergencyFundRequest(BaseModel):
    monthly_expenses: float
    months_coverage: int = 6

class SIPvsEMIRequest(BaseModel):
    amount: float
    years: int
    interest_rate: float
    sip_return_rate: float

# Calculator Endpoints
@api_router.post("/calculators/sip")
async def calculate_sip(request: SIPCalculatorRequest):
    """Calculate SIP returns"""
    try:
        result = calculate_sip_future_value(
            request.monthly_investment,
            request.annual_return_rate,
            request.years
        )
        return {"status": "success", "data": result}
    except Exception as e:
        logger.error(f"SIP calculation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@api_router.post("/calculators/retirement")
async def calculate_retirement(request: RetirementCalculatorRequest):
    """Calculate retirement corpus"""
    try:
        result = calculate_retirement_corpus(
            request.current_age,
            request.retirement_age,
            request.monthly_expenses,
            request.inflation_rate,
            request.post_retirement_return,
            request.life_expectancy
        )
        return {"status": "success", "data": result}
    except Exception as e:
        logger.error(f"Retirement calculation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@api_router.post("/calculators/goal")
async def calculate_goal(request: GoalCalculatorRequest):
    """Calculate SIP needed for a goal"""
    try:
        result = calculate_sip_for_goal(
            request.target_amount,
            request.years,
            request.annual_return_rate
        )
        return {"status": "success", "data": result}
    except Exception as e:
        logger.error(f"Goal calculation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@api_router.post("/calculators/emergency-fund")
async def calculate_emergency(request: EmergencyFundRequest):
    """Calculate emergency fund requirement"""
    try:
        result = calculate_emergency_fund(
            request.monthly_expenses,
            request.months_coverage
        )
        return {"status": "success", "data": result}
    except Exception as e:
        logger.error(f"Emergency fund calculation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@api_router.post("/calculators/sip-vs-emi")
async def calculate_comparison(request: SIPvsEMIRequest):
    """Compare SIP vs EMI"""
    try:
        result = calculate_sip_vs_emi(
            request.amount,
            request.years,
            request.interest_rate,
            request.sip_return_rate
        )
        return {"status": "success", "data": result}
    except Exception as e:
        logger.error(f"SIP vs EMI calculation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


# ============== RESEARCH TOOLS ENDPOINTS ==============

@api_router.get("/research/amc-list")
async def get_amc_list():
    """Get list of all AMCs"""
    return {"status": "success", "data": AMC_LIST}

@api_router.get("/research/scheme-categories")
async def get_scheme_categories():
    """Get list of all scheme categories"""
    return {"status": "success", "data": SCHEME_CATEGORIES}

@api_router.get("/research/scheme-performance")
async def get_scheme_performance(amc: str = "all", category: str = "all", period: str = "default"):
    """Get scheme performance data"""
    try:
        data = generate_scheme_performance_data(amc, category, period)
        return {"status": "success", "data": data, "count": len(data)}
    except Exception as e:
        logger.error(f"Scheme performance error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/research/risk-metrics")
async def get_risk_metrics(amc: str = "all", category: str = "all"):
    """Get risk metrics data"""
    try:
        data = generate_risk_metrics_data(amc, category)
        return {"status": "success", "data": data, "count": len(data)}
    except Exception as e:
        logger.error(f"Risk metrics error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/research/declining-nav")
async def get_declining_nav(amc: str = "all", category: str = "all"):
    """Get most declining NAV data"""
    try:
        data = generate_declining_nav_data(amc, category)
        return {"status": "success", "data": data, "count": len(data)}
    except Exception as e:
        logger.error(f"Declining NAV error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/research/nav-tracker")
async def get_nav_tracker(amc: str = "all", category: str = "all"):
    """Get NAV tracker data"""
    try:
        data = generate_nav_tracker_data(amc, category)
        return {"status": "success", "data": data, "count": len(data)}
    except Exception as e:
        logger.error(f"NAV tracker error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

class SIPAnalysisRequest(BaseModel):
    monthly_amount: float
    start_date: str
    scheme_return: float = 12.0

@api_router.post("/research/sip-analysis")
async def calculate_sip_analysis(request: SIPAnalysisRequest):
    """Calculate SIP analysis for a scheme"""
    try:
        result = calculate_sip_returns(
            request.monthly_amount,
            request.start_date,
            request.scheme_return
        )
        return {"status": "success", "data": result}
    except Exception as e:
        logger.error(f"SIP analysis error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

class SWPAnalysisRequest(BaseModel):
    initial_investment: float
    investment_date: str
    withdrawal_percent: float
    withdrawal_start_date: str
    scheme_return: float = 10.0

@api_router.post("/research/swp-analysis")
async def calculate_swp_endpoint(request: SWPAnalysisRequest):
    """Calculate SWP analysis"""
    try:
        result = calculate_swp_analysis(
            request.initial_investment,
            request.investment_date,
            request.withdrawal_percent,
            request.withdrawal_start_date,
            request.scheme_return
        )
        return {"status": "success", "data": result}
    except Exception as e:
        logger.error(f"SWP analysis error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/contact-submissions", response_model=List[ContactSubmission])
async def get_contact_submissions():
    """Get all contact submissions (admin endpoint)"""
    submissions = await db.contact_submissions.find({}, {"_id": 0}).to_list(1000)
    for sub in submissions:
        if isinstance(sub.get('timestamp'), str):
            sub['timestamp'] = datetime.fromisoformat(sub['timestamp'])
    return submissions


# ============== PORTFOLIO UPLOAD ENDPOINTS ==============

ALLOWED_EXTENSIONS = {"pdf", "xlsx", "xls", "csv", "doc", "docx", "png", "jpg", "jpeg"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

@api_router.post("/portfolio/upload")
async def upload_portfolio(
    file: UploadFile = File(...),
    name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(""),
    notes: str = Form(""),
):
    """Upload a portfolio file for review"""
    # Validate file extension
    ext = file.filename.split(".")[-1].lower() if "." in file.filename else ""
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"File type '.{ext}' not supported. Allowed: {', '.join(ALLOWED_EXTENSIONS)}",
        )

    data = await file.read()
    if len(data) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="File size exceeds 10MB limit")

    # Upload to object storage
    file_id = str(uuid.uuid4())
    storage_path = f"{APP_NAME}/portfolios/{file_id}.{ext}"

    MIME_TYPES = {
        "pdf": "application/pdf",
        "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "xls": "application/vnd.ms-excel",
        "csv": "text/csv",
        "doc": "application/msword",
        "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "png": "image/png",
        "jpg": "image/jpeg",
        "jpeg": "image/jpeg",
    }
    content_type = file.content_type or MIME_TYPES.get(ext, "application/octet-stream")

    try:
        result = put_object(storage_path, data, content_type)
    except Exception as e:
        logger.error(f"Storage upload failed: {e}")
        raise HTTPException(status_code=500, detail="Failed to upload file. Please try again.")

    # Save to MongoDB
    submission_id = str(uuid.uuid4())
    doc = {
        "id": submission_id,
        "name": name,
        "email": email,
        "phone": phone,
        "notes": notes,
        "file_id": file_id,
        "storage_path": result.get("path", storage_path),
        "original_filename": file.filename,
        "content_type": content_type,
        "file_size": len(data),
        "status": "pending_review",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    await db.portfolio_submissions.insert_one(doc)

    return {
        "status": "success",
        "message": "Portfolio uploaded successfully! Our team will review it and get back to you shortly.",
        "submission_id": submission_id,
    }


@api_router.get("/portfolio/submissions")
async def get_portfolio_submissions():
    """Get all portfolio submissions (admin endpoint)"""
    submissions = await db.portfolio_submissions.find({}, {"_id": 0}).to_list(1000)
    return {"status": "success", "data": submissions, "count": len(submissions)}


APP_NAME = "frontier-investments"

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    try:
        init_storage()
        logger.info("Object storage initialized at startup")
    except Exception as e:
        logger.error(f"Storage init failed at startup: {e}")

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()