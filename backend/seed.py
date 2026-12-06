import os
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    print("Error: MONGO_URI not found in .env file.")
    exit(1)

# Connect to MongoDB
client = AsyncIOMotorClient(MONGO_URI)
db = client.get_database("digital_carrier")  # Change "test" if your database has a different name
courses_collection = db["courses"]
scholarships_collection = db["scholarships"]

# ==========================================
# 1. COMMERCE COURSES (50 Entries)
# ==========================================
commerce_courses = [
    # Accounting, Taxation and Finance
    {"name": "Accounting for Beginners", "provider": "SWAYAM Plus", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Assessment fee ₹1,000; certification available."},
    {"name": "Tally and Business Accounting", "provider": "C-DAC", "url": "https://www.cdac.in/", "domain": "Commerce", "description": "Paid; check certificate-course availability."},
    {"name": "Financial Accounting", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certificate exam may be paid."},
    {"name": "Management Accounting", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid certification exam where offered."},
    {"name": "Cost Accounting", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certification conditions vary."},
    {"name": "Income Tax Fundamentals", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certificate availability varies."},
    {"name": "GST and Indirect Taxation", "provider": "ICAI", "url": "https://www.icai.org/", "domain": "Commerce", "description": "Course-specific fees and certification."},
    {"name": "Accounting Fundamentals", "provider": "Infosys Springboard", "url": "https://infyspringboard.onwingspan.com/", "domain": "Commerce", "description": "Check course certificate conditions."},
    {"name": "Financial Literacy", "provider": "SEBI Investor", "url": "https://investor.sebi.gov.in/", "domain": "Commerce", "description": "Free educational resources; not all award certificates."},
    {"name": "Banking and Financial Services", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid exam where offered."},
    
    # Banking, Investment and Financial Markets
    {"name": "Securities Markets", "provider": "NISM", "url": "https://www.nism.ac.in/", "domain": "Commerce", "description": "Free resources and paid certification options."},
    {"name": "Mutual Fund Distributor Certification", "provider": "NISM", "url": "https://www.nism.ac.in/", "domain": "Commerce", "description": "Paid examination."},
    {"name": "Investment Adviser Certification", "provider": "NISM", "url": "https://www.nism.ac.in/", "domain": "Commerce", "description": "Paid examination; eligibility requirements apply."},
    {"name": "Financial Planning", "provider": "NISM", "url": "https://www.nism.ac.in/", "domain": "Commerce", "description": "Course/examination fees vary."},
    {"name": "Financial Markets", "provider": "NSE Academy", "url": "https://www.nseindia.com/education", "domain": "Commerce", "description": "Free and paid learning options."},
    {"name": "Stock Market Fundamentals", "provider": "BSE Institute", "url": "https://www.bsebti.com/", "domain": "Commerce", "description": "Course-specific fees."},
    {"name": "Banking Fundamentals", "provider": "Indian Institute of Banking & Finance", "url": "https://www.iibf.org.in/", "domain": "Commerce", "description": "Fees and eligibility vary."},
    {"name": "Digital Banking", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; certification conditions vary."},
    {"name": "Personal Finance", "provider": "SEBI Investor", "url": "https://investor.sebi.gov.in/", "domain": "Commerce", "description": "Free educational resources."},
    {"name": "FinTech Fundamentals", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certification availability varies."},
    
    # Business Management and Entrepreneurship
    {"name": "Principles of Management", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid exam where offered."},
    {"name": "Business Communication", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certificate conditions vary."},
    {"name": "Human Resource Management", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid exam where offered."},
    {"name": "Marketing Management", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid exam where offered."},
    {"name": "Entrepreneurship Development", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certificate conditions vary."},
    {"name": "Startup and Entrepreneurship Learning", "provider": "Startup India", "url": "https://www.startupindia.gov.in/", "domain": "Commerce", "description": "Free resources and programme-specific options."},
    {"name": "Small Business Management", "provider": "NIESBUD", "url": "https://niesbud.nic.in/", "domain": "Commerce", "description": "Programme-specific."},
    {"name": "Entrepreneurship Training", "provider": "EDII", "url": "https://www.ediindia.org/", "domain": "Commerce", "description": "Course-specific fees."},
    {"name": "Business Strategy", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid exam where offered."},
    {"name": "Project Management", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certificate availability varies."},
    
    # Business Analytics, Excel and Digital Marketing
    {"name": "Advanced Excel", "provider": "Microsoft Learn", "url": "https://learn.microsoft.com/", "domain": "Commerce", "description": "Free learning; credential availability varies."},
    {"name": "Power BI for Business Analytics", "provider": "Microsoft Learn", "url": "https://learn.microsoft.com/", "domain": "Commerce", "description": "Free learning; professional certification exam may cost extra."},
    {"name": "Data Analytics", "provider": "Infosys Springboard", "url": "https://infyspringboard.onwingspan.com/", "domain": "Commerce", "description": "Check individual course."},
    {"name": "Business Analytics", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid exam where offered."},
    {"name": "Data Visualization", "provider": "Tableau Learning", "url": "https://www.tableau.com/learn", "domain": "Commerce", "description": "Free learning resources and paid options."},
    {"name": "Digital Marketing", "provider": "Google Skillshop", "url": "https://skillshop.exceedlms.com/", "domain": "Commerce", "description": "Free; selected learning paths offer credentials."},
    {"name": "Digital Marketing Fundamentals", "provider": "HubSpot Academy", "url": "https://academy.hubspot.com/", "domain": "Commerce", "description": "Free; certification available for eligible courses."},
    {"name": "Social Media Marketing", "provider": "HubSpot Academy", "url": "https://academy.hubspot.com/", "domain": "Commerce", "description": "Free; eligible courses offer certification."},
    {"name": "E-Commerce", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certificate conditions vary."},
    {"name": "Search Engine Optimization", "provider": "HubSpot Academy", "url": "https://academy.hubspot.com/", "domain": "Commerce", "description": "Free; certification available for eligible courses."},
    
    # Economics, Business Law and Professional Development
    {"name": "Microeconomics", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certification conditions vary."},
    {"name": "Macroeconomics", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid exam where offered."},
    {"name": "Business Statistics", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certificate availability varies."},
    {"name": "Business Law", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certification conditions vary."},
    {"name": "Corporate Governance", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid exam where offered."},
    {"name": "Business Ethics", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certificate availability varies."},
    {"name": "Supply Chain Management", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid exam where offered."},
    {"name": "Operations Management", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Commerce", "description": "Free learning; paid exam where offered."},
    {"name": "International Business", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Commerce", "description": "Free learning; certificate availability varies."},
    {"name": "Professional Skills and Employability", "provider": "TCS iON", "url": "https://learning.tcsionhub.in/", "domain": "Commerce", "description": "Course-specific; check certificate conditions."}
]

# ==========================================
# 2. MEDICAL & HEALTHCARE COURSES (50 Entries)
# ==========================================
medical_courses = [
    # Medical Science and Public Health
    {"name": "Public Health", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certificate conditions vary."},
    {"name": "Epidemiology", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Medical", "description": "Free learning; paid exam where offered."},
    {"name": "Global Health", "provider": "WHO Academy", "url": "https://www.who.int/about/who-academy", "domain": "Medical", "description": "Free learning options; course-specific credentials."},
    {"name": "Health Systems", "provider": "WHO Academy", "url": "https://www.who.int/about/who-academy", "domain": "Medical", "description": "Course-specific."},
    {"name": "Introduction to Human Anatomy", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certification availability varies."},
    {"name": "Human Physiology", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certificate conditions vary."},
    {"name": "Medical Ethics", "provider": "WHO Academy", "url": "https://www.who.int/about/who-academy", "domain": "Medical", "description": "Course-specific."},
    {"name": "Infection Prevention and Control", "provider": "WHO Academy", "url": "https://www.who.int/about/who-academy", "domain": "Medical", "description": "Free courses available; check credential requirements."},
    {"name": "Antimicrobial Resistance", "provider": "WHO Academy", "url": "https://www.who.int/about/who-academy", "domain": "Medical", "description": "Course-specific."},
    {"name": "Health Research Fundamentals", "provider": "ICMR", "url": "https://main.icmr.nic.in/", "domain": "Medical", "description": "Check current training opportunities."},
    
    # Nursing and Patient Care
    {"name": "Nursing Education and Training", "provider": "Indian Nursing Council", "url": "https://indiannursingcouncil.org/", "domain": "Medical", "description": "Programme-specific."},
    {"name": "Basic Life Support", "provider": "Indian Red Cross Society", "url": "https://indianredcross.org/", "domain": "Medical", "description": "Training fees and certification depend on the centre."},
    {"name": "First Aid", "provider": "Indian Red Cross Society", "url": "https://indianredcross.org/", "domain": "Medical", "description": "Training fees vary."},
    {"name": "Patient Safety", "provider": "WHO Academy", "url": "https://www.who.int/about/who-academy", "domain": "Medical", "description": "Course-specific."},
    {"name": "Infection Control in Healthcare", "provider": "WHO Academy", "url": "https://www.who.int/about/who-academy", "domain": "Medical", "description": "Course-specific."},
    {"name": "Geriatric Care", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certificate availability varies."},
    {"name": "Palliative Care", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certification conditions vary."},
    {"name": "Community Health", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certificate conditions vary."},
    {"name": "Maternal and Newborn Health", "provider": "WHO Academy", "url": "https://www.who.int/about/who-academy", "domain": "Medical", "description": "Course-specific."},
    {"name": "Mental Health Awareness", "provider": "WHO Academy", "url": "https://www.who.int/about/who-academy", "domain": "Medical", "description": "Free learning options; check credentials."},
    
    # Pharmacy and Pharmaceutical Sciences
    {"name": "Pharmaceutical Sciences", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certificate conditions vary."},
    {"name": "Pharmacology", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Medical", "description": "Check course availability and prerequisites."},
    {"name": "Drug Safety and Pharmacovigilance", "provider": "PvPI", "url": "https://www.ipc.gov.in/", "domain": "Medical", "description": "Check current training opportunities."},
    {"name": "Clinical Research", "provider": "ICMR", "url": "https://main.icmr.nic.in/", "domain": "Medical", "description": "Course-specific."},
    {"name": "Clinical Trial Fundamentals", "provider": "ICMR", "url": "https://main.icmr.nic.in/", "domain": "Medical", "description": "Check current course availability."},
    {"name": "Pharmaceutical Quality Assurance", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Medical", "description": "Free learning; certification conditions vary."},
    {"name": "Drug Regulation and Safety", "provider": "CDSCO", "url": "https://cdsco.gov.in/", "domain": "Medical", "description": "Check official training resources."},
    {"name": "Pharmaceutical Biotechnology", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certificate availability varies."},
    {"name": "Pharmacy Practice", "provider": "Pharmacy Council of India", "url": "https://www.pci.nic.in/", "domain": "Medical", "description": "Check recognised programme requirements."},
    {"name": "Pharmacovigilance Fundamentals", "provider": "Indian Pharmacopoeia Commission", "url": "https://www.ipc.gov.in/", "domain": "Medical", "description": "Check current training opportunities."},
    
    # Allied Health, Diagnostics and Rehabilitation
    {"name": "Medical Laboratory Technology", "provider": "NCAHP", "url": "https://ncahp.gov.in/", "domain": "Medical", "description": "Recognised training programmes; fees vary."},
    {"name": "Radiology and Imaging Sciences", "provider": "NCAHP", "url": "https://ncahp.gov.in/", "domain": "Medical", "description": "Recognised training programmes; fees vary."},
    {"name": "Physiotherapy", "provider": "NCAHP", "url": "https://ncahp.gov.in/", "domain": "Medical", "description": "Professional qualifications require recognised education."},
    {"name": "Occupational Therapy", "provider": "NCAHP", "url": "https://ncahp.gov.in/", "domain": "Medical", "description": "Professional qualifications require recognised education."},
    {"name": "Medical Imaging Fundamentals", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Check course availability."},
    {"name": "Rehabilitation Sciences", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Course-specific."},
    {"name": "Nutrition and Dietetics", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certificate availability varies."},
    {"name": "Food and Nutrition", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Medical", "description": "Free learning; paid exam where offered."},
    {"name": "Biomedical Engineering", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Medical", "description": "Free learning; paid exam where offered."},
    {"name": "Medical Equipment and Healthcare Technology", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Medical", "description": "Free learning; certificate conditions vary."},
    
    # Hospital Management, Digital Health and Healthcare Administration
    {"name": "Hospital Management", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certificate availability varies."},
    {"name": "Healthcare Administration", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Course-specific."},
    {"name": "Health Informatics", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Medical", "description": "Free learning; paid exam where offered."},
    {"name": "Digital Health", "provider": "WHO Academy", "url": "https://www.who.int/about/who-academy", "domain": "Medical", "description": "Course-specific."},
    {"name": "Telemedicine", "provider": "eSanjeevani", "url": "https://esanjeevani.mohfw.gov.in/", "domain": "Medical", "description": "Service platform; not a general certificate course."},
    {"name": "Health Data Analytics", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certificate conditions vary."},
    {"name": "Medical Statistics", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Medical", "description": "Free learning; paid exam where offered."},
    {"name": "Healthcare Quality Management", "provider": "NPTEL", "url": "https://nptel.ac.in/", "domain": "Medical", "description": "Course-specific."},
    {"name": "Health Economics", "provider": "SWAYAM", "url": "https://swayam.gov.in/", "domain": "Medical", "description": "Free learning; certification availability varies."},
    {"name": "Healthcare Research Methods", "provider": "ICMR", "url": "https://main.icmr.nic.in/", "domain": "Medical", "description": "Check current training opportunities."}
]

# Standard documents required for scholarships
commerce_docs = ["Aadhaar card", "Recent passport-size photograph", "Previous examination marksheets", "Current admission letter", "College bonafide certificate", "Fee receipt", "Bank account details", "Income certificate", "Domicile certificate", "Caste certificate (if applicable)"]
medical_docs = commerce_docs + ["NEET scorecard (if applicable)", "CAP allotment letter"]

# ==========================================
# 3. COMMERCE SCHOLARSHIPS (50 Entries)
# ==========================================
commerce_scholarships = [
    # Government & University Portals
    {"name": "National Scholarship Portal General", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Central government scheme portal for undergraduate and postgraduate students."},
    {"name": "Maharashtra State Scholarship Schemes", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Commerce", "description": "State-level financial aid for domiciled students."},
    {"name": "State Government Open Merit Scholarship", "provider": "Maharashtra DHE", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Commerce", "description": "Merit-based scholarship for general category students."},
    {"name": "PM-USP Central Sector Scheme", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Financial aid for economically disadvantaged meritorious students."},
    {"name": "National Scholarship for Post Graduate Studies", "provider": "UGC", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Financial support for PG programs."},
    {"name": "Post-Matric Scholarship for SC Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Financial assistance for SC category students."},
    {"name": "Post-Matric Scholarship for ST Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Financial assistance for ST category students."},
    {"name": "Post-Matric Scholarship for OBC Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Financial assistance for OBC category students."},
    {"name": "Post-Matric Scholarship for Students with Disabilities", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Support for specially-abled students."},
    {"name": "Top Class Education Scheme for Disabilities", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Funding for premium institutes for students with disabilities."},
    {"name": "Post-Matric Scholarship for Minority Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "For students belonging to minority communities."},
    {"name": "Financial Assistance for EWS", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Commerce", "description": "Rajarshi Chhatrapati Shahu Maharaj Shikshan Shulkh Shishyavrutti Yojna."},
    {"name": "Tuition Fee and Examination Fee Reimbursement", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Commerce", "description": "Reimbursement schemes for eligible students."},
    {"name": "Minority Development Department Scholarships", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Commerce", "description": "State-level minority scholarships."},
    {"name": "Tribal Development Department Scholarships", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Commerce", "description": "State-level tribal student support."},
    {"name": "Social Justice Department Schemes", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Commerce", "description": "State-level social justice schemes."},
    {"name": "Higher Education Directorate Scholarships", "provider": "Maharashtra DHE", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Commerce", "description": "Higher education specific funding."},
    {"name": "University Grants Commission Scholarships", "provider": "UGC", "url": "https://www.ugc.ac.in/", "domain": "Commerce", "description": "Various UGC funded schemes."},
    {"name": "AICTE Scholarships", "provider": "AICTE", "url": "https://www.aicte-india.org/bureaus/student-development", "domain": "Commerce", "description": "For eligible technical commerce/management programmes."},
    {"name": "University and College Merit Scholarships", "provider": "Various Universities", "url": "#", "domain": "Commerce", "description": "Internal institutional scholarships based on academic merit."},
    
    # Private Foundations and Corporate
    {"name": "Reliance Foundation Undergraduate Scholarships", "provider": "Reliance Foundation", "url": "https://www.scholarships.reliancefoundation.org/", "domain": "Commerce", "description": "Merit-cum-means scholarship for undergraduate students."},
    {"name": "HDFC Bank Parivartan's ECSS Programme", "provider": "HDFC Bank", "url": "https://www.hdfcbank.com/personal/about-us/csr", "domain": "Commerce", "description": "Educational Crisis Scholarship Support."},
    {"name": "Tata Capital Pankh Scholarship Programme", "provider": "Tata Capital", "url": "https://www.tatacapital.com/", "domain": "Commerce", "description": "Support for students from low-income families."},
    {"name": "Kotak Kanya Scholarship", "provider": "Kotak Education Foundation", "url": "https://kotakeducation.org/", "domain": "Commerce", "description": "For meritorious girl students from underprivileged sections."},
    {"name": "Aditya Birla Scholarships", "provider": "Aditya Birla Group", "url": "https://www.adityabirlascholars.net/", "domain": "Commerce", "description": "For students at premier institutes."},
    {"name": "Sitaram Jindal Foundation Scholarship", "provider": "Sitaram Jindal Foundation", "url": "https://www.sitaramjindalfoundation.org/", "domain": "Commerce", "description": "Merit-cum-means scholarship."},
    {"name": "LIC Golden Jubilee Scholarship", "provider": "LIC", "url": "https://licindia.in/", "domain": "Commerce", "description": "For students from economically weaker families."},
    {"name": "Vidyasaarathi Scholarship Opportunities", "provider": "Vidyasaarathi", "url": "https://www.vidyasaarathi.co.in/", "domain": "Commerce", "description": "Corporate CSR scholarship portal."},
    {"name": "Buddy4Study Scholarship Opportunities", "provider": "Buddy4Study", "url": "https://www.buddy4study.com/", "domain": "Commerce", "description": "Aggregator of various private scholarships."},
    {"name": "Colgate Keep India Smiling Scholarship", "provider": "Colgate India", "url": "https://www.colgate.com/en-in/", "domain": "Commerce", "description": "Foundational support for education."},
    {"name": "Foundation for Excellence Scholarship", "provider": "FFE", "url": "https://ffe.org/", "domain": "Commerce", "description": "Support for exceptionally bright students with financial need."},
    {"name": "ONGC Foundation Scholarships", "provider": "ONGC", "url": "https://www.ongcscholar.org/", "domain": "Commerce", "description": "For SC/ST/OBC and General category students."},
    {"name": "Indian Oil Academic Scholarships", "provider": "IndianOil", "url": "https://iocl.com/", "domain": "Commerce", "description": "Merit scholarships for diverse streams."},
    {"name": "LIC Scholarship Opportunities", "provider": "LIC", "url": "https://licindia.in/", "domain": "Commerce", "description": "Additional insurance-backed educational support."},
    {"name": "Tata Trusts Education Grants", "provider": "Tata Trusts", "url": "https://www.tatatrusts.org/", "domain": "Commerce", "description": "Grants for excellence in education."},
    {"name": "Inlaks Scholarships", "provider": "Inlaks Foundation", "url": "https://www.inlaksfoundation.org/", "domain": "Commerce", "description": "For overseas postgraduate study."},
    {"name": "Narotam Sekhsaria Foundation Scholarships", "provider": "Foundation", "url": "https://pg.nsfoundation.co.in/", "domain": "Commerce", "description": "For PG students demonstrating academic excellence."},
    {"name": "JN Tata Endowment", "provider": "Tata", "url": "https://www.jntataendowment.org/", "domain": "Commerce", "description": "Loan scholarships for higher studies overseas."},
    {"name": "K.C. Mahindra Education Trust Scholarships", "provider": "Mahindra", "url": "https://www.kcmet.org/", "domain": "Commerce", "description": "Interest-free loan scholarships."},
    {"name": "Glow & Lovely Careers Scholarships", "provider": "Glow & Lovely", "url": "https://www.glowandlovelycareers.in/", "domain": "Commerce", "description": "Empowerment scholarships for young women."},
    
    # Discovery Resources & Additional Portals
    {"name": "Scholarship listings on NSP", "provider": "NSP Schemes", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Discover various central schemes."},
    {"name": "Scholarship listings on MahaDBT", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Commerce", "description": "Discover Maharashtra state schemes."},
    {"name": "Scholarship listings through UGC", "provider": "UGC", "url": "https://www.ugc.ac.in/", "domain": "Commerce", "description": "University Grants Commission portals."},
    {"name": "University Specific Scholarships", "provider": "Various Universities", "url": "#", "domain": "Commerce", "description": "Check individual university sites."},
    {"name": "College Specific Scholarships", "provider": "Various Colleges", "url": "#", "domain": "Commerce", "description": "Check individual college sites."},
    {"name": "Women in Higher Education Scholarships", "provider": "Buddy4Study", "url": "https://www.buddy4study.com/", "domain": "Commerce", "description": "Curated list of scholarships for women."},
    {"name": "Economically Disadvantaged Scholarships", "provider": "Vidyasaarathi", "url": "https://www.vidyasaarathi.co.in/", "domain": "Commerce", "description": "CSR funds for EWS."},
    {"name": "Disability Support Scholarships", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Search specifically for PwD schemes."},
    {"name": "Minority Community Scholarships", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Commerce", "description": "Search specifically for minority schemes."},
    {"name": "Postgraduate Study Scholarships", "provider": "UGC", "url": "https://www.ugc.ac.in/", "domain": "Commerce", "description": "Search specifically for PG schemes."}
]

# ==========================================
# 4. MEDICAL SCHOLARSHIPS (50 Entries)
# ==========================================
medical_scholarships = [
    # Government & State
    {"name": "National Scholarship Portal Medical", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Central schemes applicable to health science students."},
    {"name": "Maharashtra Post-Matric Scholarships", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Medical", "description": "State scholarships for various medical categories."},
    {"name": "PM-USP Central Sector Scheme Medical", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Financial aid for high-achieving science/medical students."},
    {"name": "Post-Matric Scholarship for SC Medical Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Support for SC students in MBBS/BDS/Nursing."},
    {"name": "Post-Matric Scholarship for ST Medical Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Support for ST students in medical fields."},
    {"name": "Post-Matric Scholarship for OBC Medical Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Support for OBC students in healthcare."},
    {"name": "Scholarships for Medical Students with Disabilities", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Specialized aid for PwD students in medicine."},
    {"name": "Top Class Education Scheme Medical", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "For students at premier medical institutes."},
    {"name": "Minority Scholarships Medical", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "For minority community students in healthcare."},
    {"name": "Maharashtra EBC/EWS Medical Assistance", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Medical", "description": "Rajarshi Chhatrapati Shahu Maharaj fee reimbursement for medical."},
    {"name": "Maharashtra Medical Tuition Fee Reimbursement", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Medical", "description": "Fee concessions for eligible medical students."},
    {"name": "Maharashtra Tribal Medical Scholarships", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Medical", "description": "Tribal department aid for health sciences."},
    {"name": "Maharashtra Social Justice Medical Scholarships", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Medical", "description": "Social justice department aid for medicine."},
    {"name": "Maharashtra Minority Medical Scholarships", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Medical", "description": "Minority department aid for healthcare students."},
    {"name": "Maharashtra Health Science Course Fee Assistance", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Medical", "description": "Specific to medical and allied health programmes."},
    {"name": "Scholarships for Professional Degree Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "General professional degree support."},
    {"name": "Scholarships for Nursing Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Targeted support for B.Sc. and M.Sc. Nursing."},
    {"name": "Scholarships for Pharmacy Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Targeted support for B.Pharm and M.Pharm."},
    {"name": "Scholarships for Allied Health Students", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Support for paramedical and allied health disciplines."},
    {"name": "University Merit Medical Scholarships", "provider": "Various Universities", "url": "#", "domain": "Medical", "description": "Internal institutional merit awards."},

    # Private Foundations & Corporate
    {"name": "HDFC Bank Parivartan's ECSS Medical", "provider": "HDFC Bank", "url": "https://www.hdfcbank.com/", "domain": "Medical", "description": "Includes support for professional medical degrees."},
    {"name": "Tata Capital Pankh Scholarship Medical", "provider": "Tata Capital", "url": "https://www.tatacapital.com/", "domain": "Medical", "description": "Includes professional healthcare courses."},
    {"name": "Reliance Foundation Medical Scholarships", "provider": "Reliance Foundation", "url": "https://www.scholarships.reliancefoundation.org/", "domain": "Medical", "description": "Merit-cum-means for UG health sciences."},
    {"name": "Sitaram Jindal Foundation Medical Scholarship", "provider": "Sitaram Jindal Foundation", "url": "https://www.sitaramjindalfoundation.org/", "domain": "Medical", "description": "Supports medical and engineering students."},
    {"name": "LIC Golden Jubilee Scholarship Medical", "provider": "LIC", "url": "https://licindia.in/", "domain": "Medical", "description": "Support for EWS students in professional courses."},
    {"name": "Vidyasaarathi Medical Scholarship Opportunities", "provider": "Vidyasaarathi", "url": "https://www.vidyasaarathi.co.in/", "domain": "Medical", "description": "Corporate CSR funds targeted at medical students."},
    {"name": "Buddy4Study Medical Opportunities", "provider": "Buddy4Study", "url": "https://www.buddy4study.com/", "domain": "Medical", "description": "Aggregator of healthcare scholarships."},
    {"name": "Colgate Keep India Smiling Medical", "provider": "Colgate India", "url": "https://www.colgate.com/en-in/", "domain": "Medical", "description": "Foundational support including BDS students."},
    {"name": "Tata Trusts Medical Education Grants", "provider": "Tata Trusts", "url": "https://www.tatatrusts.org/", "domain": "Medical", "description": "Grants for excellence in medical studies."},
    {"name": "ONGC Foundation Medical Scholarships", "provider": "ONGC", "url": "https://www.ongcscholar.org/", "domain": "Medical", "description": "Support for MBBS students."},
    {"name": "Indian Oil Medical Scholarships", "provider": "IndianOil", "url": "https://iocl.com/", "domain": "Medical", "description": "Merit scholarships including MBBS disciplines."},
    {"name": "K.C. Mahindra Medical Scholarships", "provider": "Mahindra", "url": "https://www.kcmet.org/", "domain": "Medical", "description": "Loan scholarships for higher medical studies."},
    {"name": "Narotam Sekhsaria Medical Scholarships", "provider": "Foundation", "url": "https://pg.nsfoundation.co.in/", "domain": "Medical", "description": "For PG medical students demonstrating excellence."},
    {"name": "Foundation for Excellence Medical", "provider": "FFE", "url": "https://ffe.org/", "domain": "Medical", "description": "Support for exceptionally bright MBBS/Pharm students."},
    {"name": "Aditya Birla Medical Scholarships", "provider": "Aditya Birla Group", "url": "https://www.adityabirlascholars.net/", "domain": "Medical", "description": "For students at premier medical institutes."},
    {"name": "Buddy4Study Women in Medicine", "provider": "Buddy4Study", "url": "https://www.buddy4study.com/", "domain": "Medical", "description": "Curated list of scholarships for women in healthcare."},
    {"name": "Vidyasaarathi EWS Medical", "provider": "Vidyasaarathi", "url": "https://www.vidyasaarathi.co.in/", "domain": "Medical", "description": "CSR funds for EWS medical students."},
    {"name": "NSP PwD Medical Scholarships", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Search specifically for PwD medical schemes."},
    {"name": "NSP Minority Medical Scholarships", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Search specifically for minority medical schemes."},
    {"name": "Private Medical College Financial Assistance", "provider": "Various Colleges", "url": "#", "domain": "Medical", "description": "Check the relevant college's official website."},

    # Discovery Resources
    {"name": "NSP Medical Scheme Search", "provider": "NSP", "url": "https://scholarships.gov.in/", "domain": "Medical", "description": "Search engine for central medical grants."},
    {"name": "MahaDBT Health Science Search", "provider": "MahaDBT", "url": "https://mahadbt.maharashtra.gov.in/", "domain": "Medical", "description": "Search engine for state medical grants."},
    {"name": "State Medical Education Department Schemes", "provider": "State Gov", "url": "#", "domain": "Medical", "description": "Check relevant state government websites."},
    {"name": "Directorate of Medical Education Scholarships", "provider": "DMER", "url": "#", "domain": "Medical", "description": "Check relevant state's medical education directorate."},
    {"name": "University Medical Scholarships Search", "provider": "Various Universities", "url": "#", "domain": "Medical", "description": "Check university portals."},
    {"name": "Government Medical College Assistance", "provider": "Gov Colleges", "url": "#", "domain": "Medical", "description": "Check relevant GMC websites."},
    {"name": "Nursing College Scholarships Search", "provider": "Various Colleges", "url": "#", "domain": "Medical", "description": "Check nursing college portals."},
    {"name": "Pharmacy College Scholarships Search", "provider": "Various Colleges", "url": "#", "domain": "Medical", "description": "Check pharmacy college portals."},
    {"name": "Allied Health Scholarships Search", "provider": "Various Colleges", "url": "#", "domain": "Medical", "description": "Check allied health college portals."},
    {"name": "PG Medical Education Funding Search", "provider": "Various", "url": "#", "domain": "Medical", "description": "Check university and institutional funding pages."}
]

# Append default documents to scholarships
for sch in commerce_scholarships:
    sch["documentsRequired"] = commerce_docs
for sch in medical_scholarships:
    sch["documentsRequired"] = medical_docs


async def seed_data(collection, data_list, collection_name):
    added = 0
    updated = 0
    for item in data_list:
        # Use 'name' as the unique identifier to update existing or insert new without duplicating
        result = await collection.update_one(
            {"name": item["name"]},
            {"$set": item},
            upsert=True
        )
        if result.upserted_id:
            added += 1
        else:
            updated += 1
    print(f"[{collection_name}] Successfully processed: {added} added, {updated} updated.")

async def main():
    print("Starting database seeding process... (Preserving existing CS/IT data)")
    
    all_courses = commerce_courses + medical_courses
    all_scholarships = commerce_scholarships + medical_scholarships
    
    await seed_data(courses_collection, all_courses, "Courses")
    await seed_data(scholarships_collection, all_scholarships, "Scholarships")
    
    print("\nDatabase seeding completed successfully! No existing data was deleted.")

if __name__ == "__main__":
    asyncio.run(main())