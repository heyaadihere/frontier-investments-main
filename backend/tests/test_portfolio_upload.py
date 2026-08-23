"""
Test file for Portfolio Upload feature and related endpoints
Tests: POST /api/portfolio/upload, GET /api/portfolio/submissions
"""
import pytest
import requests
import os
import tempfile

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')

class TestPortfolioUpload:
    """Portfolio upload endpoint tests"""

    def test_api_root(self):
        """Test API is accessible"""
        response = requests.get(f"{BASE_URL}/api/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        print("PASS: API root accessible")

    def test_portfolio_submissions_get_empty(self):
        """Test GET portfolio submissions returns list structure"""
        response = requests.get(f"{BASE_URL}/api/portfolio/submissions")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert "data" in data
        assert "count" in data
        assert isinstance(data["data"], list)
        print(f"PASS: Portfolio submissions endpoint returns {data['count']} submissions")

    def test_portfolio_upload_missing_file(self):
        """Test upload fails without file"""
        response = requests.post(
            f"{BASE_URL}/api/portfolio/upload",
            data={"name": "Test User", "email": "test@example.com"}
        )
        # Should return 422 (validation error) when file is missing
        assert response.status_code == 422
        print("PASS: Upload correctly rejects request without file")

    def test_portfolio_upload_invalid_file_type(self):
        """Test upload rejects unsupported file types"""
        with tempfile.NamedTemporaryFile(suffix=".exe", delete=False) as f:
            f.write(b"test content")
            f.flush()
            
            with open(f.name, "rb") as file:
                response = requests.post(
                    f"{BASE_URL}/api/portfolio/upload",
                    files={"file": ("test.exe", file, "application/octet-stream")},
                    data={
                        "name": "Test User",
                        "email": "test@example.com",
                        "phone": "",
                        "notes": ""
                    }
                )
        assert response.status_code == 400
        data = response.json()
        assert "not supported" in data.get("detail", "").lower() or "exe" in data.get("detail", "").lower()
        print("PASS: Upload correctly rejects .exe file type")

    def test_portfolio_upload_pdf_success(self):
        """Test successful PDF upload"""
        # Create a minimal PDF content
        pdf_content = b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj 2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj 3 0 obj<</Type/Page/MediaBox[0 0 612 792]/Parent 2 0 R>>endobj\nxref\n0 4\n0000000000 65535 f \n0000000009 00000 n \n0000000058 00000 n \n0000000115 00000 n \ntrailer<</Size 4/Root 1 0 R>>\nstartxref\n193\n%%EOF"
        
        response = requests.post(
            f"{BASE_URL}/api/portfolio/upload",
            files={"file": ("TEST_portfolio.pdf", pdf_content, "application/pdf")},
            data={
                "name": "TEST_Portfolio User",
                "email": "test_portfolio@example.com",
                "phone": "+91 9876543210",
                "notes": "Test portfolio submission"
            }
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert "submission_id" in data
        assert "message" in data
        print(f"PASS: PDF upload successful, submission_id={data['submission_id'][:8]}")
        return data["submission_id"]

    def test_portfolio_upload_csv_success(self):
        """Test successful CSV upload"""
        csv_content = b"Symbol,Quantity,AvgPrice\nRELIANCE,10,2500\nTCS,5,3500\nINFY,20,1500"
        
        response = requests.post(
            f"{BASE_URL}/api/portfolio/upload",
            files={"file": ("TEST_holdings.csv", csv_content, "text/csv")},
            data={
                "name": "TEST_CSV User",
                "email": "test_csv@example.com",
                "phone": "",
                "notes": ""
            }
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert "submission_id" in data
        print(f"PASS: CSV upload successful, submission_id={data['submission_id'][:8]}")

    def test_portfolio_upload_excel_success(self):
        """Test successful Excel upload (XLSX simulated with proper content type)"""
        # Minimal xlsx-like content (actual xlsx validation happens on frontend)
        xlsx_content = b"PK\x03\x04test content for xlsx"
        
        response = requests.post(
            f"{BASE_URL}/api/portfolio/upload",
            files={"file": ("TEST_portfolio.xlsx", xlsx_content, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")},
            data={
                "name": "TEST_Excel User",
                "email": "test_excel@example.com",
                "phone": "+91 1234567890",
                "notes": "Test excel upload"
            }
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        print(f"PASS: Excel upload successful, submission_id={data['submission_id'][:8]}")

    def test_portfolio_upload_image_success(self):
        """Test successful image upload (PNG)"""
        # Minimal PNG header
        png_content = b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\nIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82'
        
        response = requests.post(
            f"{BASE_URL}/api/portfolio/upload",
            files={"file": ("TEST_screenshot.png", png_content, "image/png")},
            data={
                "name": "TEST_Image User",
                "email": "test_image@example.com",
                "phone": "",
                "notes": "Screenshot of portfolio"
            }
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        print(f"PASS: Image upload successful, submission_id={data['submission_id'][:8]}")

    def test_portfolio_submissions_verify_persistence(self):
        """Verify submissions are persisted in database"""
        response = requests.get(f"{BASE_URL}/api/portfolio/submissions")
        assert response.status_code == 200
        data = response.json()
        
        # Check that our test submissions are present
        test_submissions = [s for s in data["data"] if s.get("name", "").startswith("TEST_")]
        assert len(test_submissions) >= 1, "No test submissions found in database"
        
        # Validate submission structure
        if test_submissions:
            sub = test_submissions[0]
            assert "id" in sub
            assert "name" in sub
            assert "email" in sub
            assert "file_id" in sub
            assert "storage_path" in sub
            assert "original_filename" in sub
            assert "status" in sub
            print(f"PASS: Verified {len(test_submissions)} test submissions persisted with correct structure")


class TestHeroAndCalculatorsCTAs:
    """Test related endpoints that CTAs link to"""
    
    def test_calculators_sip_endpoint(self):
        """Test SIP calculator endpoint works"""
        response = requests.post(
            f"{BASE_URL}/api/calculators/sip",
            json={
                "monthly_investment": 10000,
                "annual_return_rate": 12,
                "years": 10
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert "data" in data
        print("PASS: SIP calculator endpoint working")

    def test_contact_endpoint(self):
        """Test contact form endpoint (for CTA validation)"""
        response = requests.post(
            f"{BASE_URL}/api/contact",
            json={
                "name": "TEST_CTA User",
                "email": "test_cta@example.com",
                "phone": "+91 9876543210",
                "service": "wealth-builder",
                "message": "Test message from CTA"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        print("PASS: Contact endpoint working (for CTAs)")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
