import pytest
import io
import fitz
from docx import Document
from fastapi.testclient import TestClient
import sys
import os

# Add backend directory to sys.path
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from app.main import app
from app.core.database import Base, engine

@pytest.fixture(scope="session", autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    # Cleanup if needed

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def sample_pdf_bytes():
    """Generates a valid, multi-section text-based PDF in memory."""
    doc = fitz.open()
    page = doc.new_page(width=612, height=792)  # Letter size
    
    # Header
    page.insert_text((50, 50), "Jane Doe", fontsize=18, fontname="helv")
    page.insert_text((50, 70), "jane.doe@example.com | (555) 123-4567 | San Francisco, CA | https://linkedin.com/in/janedoe | https://github.com/janedoe", fontsize=9, fontname="helv")
    
    # Summary
    page.insert_text((50, 105), "PROFESSIONAL SUMMARY", fontsize=12, fontname="helv")
    page.insert_text((50, 125), "Experienced Full-Stack Software Engineer with 4 years building scalable web services in Python and React. Passionate about clean architecture.", fontsize=10, fontname="helv")
    
    # Skills
    page.insert_text((50, 160), "TECHNICAL SKILLS", fontsize=12, fontname="helv")
    page.insert_text((50, 180), "Languages: Python, TypeScript, JavaScript, SQL, C++", fontsize=10, fontname="helv")
    page.insert_text((50, 195), "Frameworks & Tools: React, Next.js, FastAPI, Docker, PostgreSQL, Git", fontsize=10, fontname="helv")
    
    # Experience
    page.insert_text((50, 230), "WORK EXPERIENCE", fontsize=12, fontname="helv")
    page.insert_text((50, 250), "Senior Software Engineer | TechCorp Inc. (Jan 2022 - Present)", fontsize=10, fontname="helv")
    page.insert_text((60, 268), "• Architected high-throughput microservices using FastAPI and PostgreSQL handling 50k requests/min.", fontsize=9, fontname="helv")
    page.insert_text((60, 283), "• Led a team of 4 frontend engineers implementing Next.js and Tailwind CSS web portal.", fontsize=9, fontname="helv")
    
    # Education
    page.insert_text((50, 315), "EDUCATION", fontsize=12, fontname="helv")
    page.insert_text((50, 335), "B.S. in Computer Science - University of California, Berkeley (2020)", fontsize=10, fontname="helv")
    
    pdf_bytes = doc.tobytes()
    doc.close()
    return pdf_bytes

@pytest.fixture
def sample_docx_bytes():
    """Generates a valid DOCX document in memory."""
    doc = Document()
    doc.add_heading("John Smith", level=1)
    doc.add_paragraph("john.smith@example.com | (555) 987-6543 | New York, NY | https://linkedin.com/in/johnsmith")
    
    doc.add_heading("Summary", level=2)
    doc.add_paragraph("Backend Developer specializing in Python, PostgreSQL, and AWS cloud infrastructure.")
    
    doc.add_heading("Skills", level=2)
    doc.add_paragraph("Python, Django, FastAPI, Docker, AWS, PostgreSQL, Redis, Git")
    
    doc.add_heading("Experience", level=2)
    doc.add_paragraph("Software Engineer at CloudScale LLC (2021 - Present)")
    doc.add_paragraph("Engineered automated data pipelines using Python and Docker.", style="List Bullet")
    
    doc.add_heading("Education", level=2)
    doc.add_paragraph("B.Tech in Information Technology - Columbia University (2021)")
    
    bio = io.BytesIO()
    doc.save(bio)
    return bio.getvalue()
