# -*- coding: utf-8 -*-
"""
content.py
==========
Single source of truth for all editorial content shown on the YOTO Engineering
Solutions website. Every value here was extracted from the company presentation
(YOTO_Engineering_25-05-26.pptx). Edit this file to update site copy without
touching the templates or routing logic in app.py.
"""

# ---------------------------------------------------------------------------
# Core company identity
# ---------------------------------------------------------------------------
COMPANY = {
    "name": "YOTO Engineering Solutions",
    "short": "YOTO",
    "tagline": "Precision Components Supplier",
    "pitch": "A solution-driven engineering partner for global manufacturers",
    "intro": ("Precision Components Manufacturer. Product Development. "
              "Global Supply Support."),
    "founded": "2018",
    "website": "www.yotosource.com",
    "url": "https://www.yotosource.com",
    "email": "customerservice@yotosource.com",
    "phone": "+91 22 0000 0000",  # placeholder — not stated in source deck
}

# ---------------------------------------------------------------------------
# Headline statistics (organisation snapshot)
# ---------------------------------------------------------------------------
STATS = [
    {"value": 2018, "suffix": "",     "label": "Founded",       "is_year": True},
    {"value": 34,   "suffix": "",     "label": "Employees"},
    {"value": 1.8,  "suffix": "M",    "label": "FY Turnover (US$)", "decimals": 1, "prefix": "$"},
    {"value": 7,    "suffix": "+",    "label": "Locations"},
    {"value": 8,    "suffix": "",     "label": "Industries Served"},
    {"value": 0.025, "suffix": " mm", "label": "Boring-Bar Tolerance", "decimals": 3},
]

# ---------------------------------------------------------------------------
# Core verticals / what we do
# ---------------------------------------------------------------------------
VERTICALS = [
    {"icon": "settings", "title": "Precision Manufacturing",
     "desc": "CNC machining of cast, forged, bar and extruded parts."},
    {"icon": "truck", "title": "Sourcing & Supply Chain",
     "desc": "Multi-country supplier network with logistics and warehousing."},
    {"icon": "compass", "title": "Engineering Services",
     "desc": "Process planning, fixture design and program management."},
    {"icon": "lightbulb", "title": "Product Development",
     "desc": "Concept, CAD/CAM, prototype and validation support."},
]

# ---------------------------------------------------------------------------
# Operating locations
# ---------------------------------------------------------------------------
LOCATIONS = [
    {"city": "Kolhapur",  "role": "Manufacturing HQ",        "lat": 16.7050, "lng": 74.2433},
    {"city": "Mumbai",    "role": "Head Office",             "lat": 19.0760, "lng": 72.8777},
    {"city": "Pune",      "role": "Assembly & Engineering",  "lat": 18.5204, "lng": 73.8567},
    {"city": "Bangalore", "role": "Sourcing & Support",      "lat": 12.9716, "lng": 77.5946},
    {"city": "Baroda",    "role": "Sourcing Node",           "lat": 22.3072, "lng": 73.1812},
    {"city": "Bhiwandi",  "role": "Logistics & Warehouse",   "lat": 19.2967, "lng": 73.0631},
    {"city": "USA",       "role": "Customer Support Node",   "lat": 40.7128, "lng": -74.0060},
]

# ---------------------------------------------------------------------------
# Company journey / timeline
# ---------------------------------------------------------------------------
TIMELINE = [
    {"year": "2018",    "title": "YOTOSOURCE founded",
     "desc": "Supply chain company established."},
    {"year": "2019–20", "title": "First global parts",
     "desc": "CMM lab and warehouse infrastructure commissioned."},
    {"year": "2021–22", "title": "Manufacturing live",
     "desc": "ISO 9001 certified; crossed US$1M+ revenue."},
    {"year": "2023–24", "title": "Capacity expansion",
     "desc": "Land investment plus new machining lines."},
    {"year": "2025–26", "title": "USA + new plant",
     "desc": "Pune assembly line and a 24,000 sq ft facility."},
]

# ---------------------------------------------------------------------------
# Value proposition
# ---------------------------------------------------------------------------
VALUE_PROPS = [
    {"icon": "trending-up", "title": "Margin Expansion",
     "desc": ("Competitive precision manufacturing from a low-cost, "
              "high-discipline operating base — supporting customer "
              "cost-down programs.")},
    {"icon": "zap", "title": "Faster Product Development",
     "desc": ("Concept-to-launch engineering with APQP discipline, CAD/CAM, "
              "prototyping and supplier readiness in one team.")},
    {"icon": "globe", "title": "Reliable Global Delivery",
     "desc": ("Multi-location sourcing, warehousing in USA / Europe and "
              "qualified logistics partners for predictable lead times.")},
]

MISSION = ("Make customer programs easier by connecting engineering, "
           "manufacturing and supply-chain capability — across YOTO and "
           "qualified partners.")

QUALITY_POLICY = ("Deliver high-quality products and services through "
                  "disciplined operations, robust quality systems and "
                  "continuous improvement.")

# ---------------------------------------------------------------------------
# Products — category cards
# ---------------------------------------------------------------------------
PRODUCTS = [
    {"slug": "castings", "title": "Casting Solutions",
     "image": "products/cast-compressor.jpg",
     "summary": ("Ferrous and non-ferrous casting network supported by "
                 "machining, inspection and global delivery."),
     "specs": [("Weight range", "0.04 kg – 1,000 kg"),
               ("Materials", "GCI · SG iron · Steel · Aluminium · Bronze"),
               ("Processes", "Investment · Centrifugal · Sand · Shell · Gravity die")]},
    {"slug": "pistons", "title": "Pistons & Liners",
     "image": "products/piston.jpg",
     "summary": ("Compressor pistons, cylinder liners and sleeves machined "
                 "to high-finish tolerances."),
     "specs": [("Materials", "Aluminium · Cast iron"),
               ("Finish", "Honed bores, ground OD"),
               ("Application", "Compressors, hydraulics, pumps")]},
    {"slug": "machined", "title": "Precision Machined Parts",
     "image": "products/machined-ring.jpg",
     "summary": ("Multi-material precision parts from bar stock, extrusion, "
                 "turn-mill and milling."),
     "specs": [("Materials", "EN31 · SS · Brass · Aluminium"),
               ("Precision", "Down to 2 µm on key machines"),
               ("Hard turned", "56 – 60 HRc")]},
    {"slug": "bronze", "title": "Bronze & Brass Components",
     "image": "products/bronze.jpg",
     "summary": ("Bronze and brass bushings, flanges and fittings for fluid "
                 "and motion applications."),
     "specs": [("Materials", "Bronze alloys · Brass"),
               ("Forms", "Bushes · Inserts · Rings · Fittings"),
               ("Finish", "Turned and polished")]},
    {"slug": "shafts", "title": "Precision Shafts",
     "image": "products/shaft.jpg",
     "summary": ("Turned, milled and ground shafts up to long-length in a "
                 "range of steels and alloys."),
     "specs": [("Materials", "EN31 · Steel alloys · SS · Brass · Aluminium"),
               ("Size range", "Up to long-length"),
               ("Features", "Splines · Keyways · Threads")]},
    {"slug": "gears", "title": "Gears & Ratchets",
     "image": "products/gear.jpg",
     "summary": ("Spur gears, worm gears, ratchets and toothed components "
                 "machined and hobbed."),
     "specs": [("Types", "Spur · Worm · Ratchet · Toothed rings"),
               ("Hardness", "Up to 56 – 60 HRc"),
               ("Inspection", "Profile projector verified")]},
    {"slug": "fabrication", "title": "Welded Flanges & Fabrication",
     "image": "products/welded-flange.jpg",
     "summary": ("MIG / TIG welded assemblies, flanges and structural "
                 "fabrication with assembly support."),
     "specs": [("Welding", "MIG · TIG · Advanced processes"),
               ("Fabrication", "Bending · Forming · Cutting"),
               ("Output", "Welded assemblies & structures")]},
    {"slug": "sheet-metal", "title": "Sheet Metal Assemblies",
     "image": "products/sheet-metal.jpg",
     "summary": ("Sheet, plate and structural fabrication delivered as "
                 "finished assemblies."),
     "specs": [("Processes", "Cutting · Bending · Forming"),
               ("Materials", "Sheet · Plate · Structural"),
               ("Output", "Assembly-ready parts")]},
    {"slug": "npd", "title": "New Product Development",
     "image": "products/actuator.jpg",
     "summary": ("Own-IP engineered products: pneumatic linear actuators and "
                 "locomotive hydraulic oil pumps."),
     "specs": [("Linear Actuator", "Industrial motion control"),
               ("Locomotive Oil Pump", "3 bar · 10 LPM target"),
               ("Status", "Engineering & validation phase")]},
]

# ---------------------------------------------------------------------------
# Services
# ---------------------------------------------------------------------------
SERVICES = [
    {"icon": "tool", "title": "Precision Machining",
     "desc": ("Turn-mill, 3 / 4 / 5-axis, multi-spindle, EDM, grinding and "
              "honing for complex parts.")},
    {"icon": "layers", "title": "Finishing & Coating",
     "desc": ("Anodizing, passivation, chemfilm, powder coating and "
              "specialty surface coatings.")},
    {"icon": "thermometer", "title": "Heat Treatment",
     "desc": "Standard heat-treatment cycles and vacuum heat treatment."},
    {"icon": "search", "title": "Inspection & NDT",
     "desc": ("Magnetic particle inspection (MPI), liquid penetrant (LPI) "
              "and process validation.")},
    {"icon": "git-merge", "title": "Fabrication & Welding",
     "desc": ("MIG / TIG welding, bending, forming, cutting and assembly "
              "support for structures.")},
    {"icon": "cpu", "title": "Assembly & Testing",
     "desc": ("Ultrasonic cleaning, hot-air oven conditioning and "
              "fluid-flow functional testing.")},
    {"icon": "pen-tool", "title": "R&D / Manufacturing Engineering",
     "desc": ("CAD / CAM / CAE, APQP governance, fixture design and program "
              "management from concept to launch.")},
    {"icon": "shopping-cart", "title": "Sourcing & Supply Chain",
     "desc": ("Multi-country supplier network, warehousing and qualified "
              "logistics for predictable lead times.")},
]

# Engineering / NPD process stages
NPD_PROCESS = [
    {"no": "01", "title": "Concept",   "desc": "Customer requirement + feasibility"},
    {"no": "02", "title": "Design",    "desc": "3D CAD modeling, CAE simulation"},
    {"no": "03", "title": "Plan",      "desc": "APQP, CAM, process routing"},
    {"no": "04", "title": "Prototype", "desc": "Tooling, sampling, validation"},
    {"no": "05", "title": "Launch",    "desc": "PPAP, capacity ramp, handover"},
]

# ---------------------------------------------------------------------------
# Industries served (8) — representative sectors derived from the deck
# ---------------------------------------------------------------------------
INDUSTRIES = [
    {"icon": "wind",      "title": "Compressors & Pumps",
     "desc": "Rotors, cylinders, pistons and housings for compression and pumping equipment."},
    {"icon": "droplet",   "title": "Hydraulics & Pneumatics",
     "desc": "Precision bodies, spools and fittings for fluid-power systems."},
    {"icon": "truck",     "title": "Automotive & Mobility",
     "desc": "Hard-turned and milled components for drivetrain and chassis applications."},
    {"icon": "shield",    "title": "Aerospace & Defence",
     "desc": "Tight-tolerance machined parts with full inspection traceability."},
    {"icon": "zap",       "title": "Energy & Power",
     "desc": "Cast and machined assemblies for power generation and transmission."},
    {"icon": "settings",  "title": "Industrial Machinery",
     "desc": "Shafts, gears, flanges and structural fabrication for equipment builders."},
    {"icon": "train",     "title": "Railways & Locomotive",
     "desc": "Hydraulic oil pumps and durable cast and machined locomotive parts."},
    {"icon": "cpu",       "title": "Robotics & Electromechanical",
     "desc": "Assembly-ready precision parts for motion-control and robotic systems."},
]

# ---------------------------------------------------------------------------
# Infrastructure — equipment roster
# ---------------------------------------------------------------------------
PLANT_STATS = [
    {"value": "4-axis",  "label": "CNC Machining"},
    {"value": "1000 mm", "label": "CMM Measurement Reach"},
    {"value": "0.025 mm", "label": "Boring-Bar Tolerance"},
    {"value": "40 kg",   "label": "Max Complex-Part Capability"},
]

# In-house equipment (Kolhapur)
EQUIPMENT_INHOUSE = [
    ("VMC", "HAAS VF4", "VF4 + Haas 4th Axis", "2022", "2", "3 µm"),
    ("VMC", "LMW J2", "J2 / U-Cam 4th Axis", "2022", "2", "10 µm"),
    ("VMC", "PVM-855", "855", "2025", "1", "2 µm"),
    ("VMC", "MAC POWER PRO-700", "700V", "2025", "1", "20 µm"),
    ("VMC", "PVM-1265", "1265 Through-Coolant", "2024", "1", "2 µm"),
    ("CNC", "LMW", "LL25T L5 Fanuc", "2021", "1", "10 µm"),
    ("CNC", "LMW", "LL20T L5 Fanuc", "2023", "1", "10 µm"),
    ("CNC", "LMW", "LL30T L5 Fanuc", "2025", "1", "10 µm"),
    ("CNC", "TSUGAMI", "Sliding-head", "—", "1", "3 µm"),
]

# Dedicated supplier-location equipment
EQUIPMENT_SUPPLIER = [
    ("HMC", "BFW", "Primo-440 BT40", "2022", "1", "10 µm"),
    ("HMC", "BFW", "Primo-440 BT50", "2022", "1", "10 µm"),
    ("CNC", "ACE", "J300LM", "2025", "1", "15 µm"),
    ("CNC", "ACE", "Super Jobber", "2024", "1", "15 µm"),
    ("VTL", "LMW", "LTV 30 PLUS", "2025", "1", "5 µm"),
    ("VMC", "COSMOS", "SM 60", "2025", "1", "15 µm"),
]

EQUIPMENT_SUMMARY = [
    {"value": "15", "label": "Machine Entries"},
    {"value": "17", "label": "Units Installed"},
    {"value": "5",  "label": "Process Families"},
    {"value": "2–20 µm", "label": "Precision Range"},
    {"value": "2021–2025", "label": "Vintage Range"},
]

# Assembly & testing infrastructure
ASSEMBLY_INFRA = [
    {"image": "facility/ultrasonic-clean.jpg", "title": "Ultrasonic Cleaning",
     "desc": ("Component cleanliness before assembly — critical for hydraulic, "
              "pneumatic and high-precision components.")},
    {"image": "facility/hot-air-oven.jpg", "title": "Hot Air Oven",
     "desc": ("Controlled heating and drying for process stability across "
              "adhesives, coatings and pre-assembly steps.")},
    {"image": "facility/flow-test.jpg", "title": "Fluid-Flow Testing Rig",
     "desc": ("Functional testing that validates flow, pressure and leak "
              "performance before shipment.")},
]

# Machine gallery for infrastructure page
MACHINE_GALLERY = [
    {"image": "facility/machine-vmc.jpg",  "title": "Vertical Machining Centre"},
    {"image": "facility/machine-hmc.jpg",  "title": "Horizontal Machining Centre"},
    {"image": "facility/machine-mill.jpg", "title": "Precision Milling Centre"},
    {"image": "facility/machine-turn.jpg", "title": "CNC Turning Centre"},
    {"image": "facility/welding.jpg",      "title": "MIG / TIG Welding"},
    {"image": "facility/mastercam.jpg",    "title": "CAD / CAM Programming"},
]

# Capacity roadmap
CAPACITY = [
    {"when": "Today",     "headline": "12,500 sq ft", "sub": "Kolhapur facility — current",
     "desc": "Operating precision machining floor."},
    {"when": "Mar 2027",  "headline": "Pune Line",    "sub": "Assembly & robotics",
     "desc": "Electromechanical and robotics applications."},
    {"when": "May 2027",  "headline": "24,000 sq ft", "sub": "Kolhapur facility — new",
     "desc": "Construction in progress — 2.4× footprint."},
]

# ---------------------------------------------------------------------------
# Quality
# ---------------------------------------------------------------------------
QA_EQUIPMENT = [
    ("CMM (1000 × 800 × 800 mm)", "Dimensional inspection"),
    ("TRIMOS measuring system", "Vertical precision measurement"),
    ("Surface finish testers", "Ra / Rz roughness verification"),
    ("Micrometers + bore gauges", "Production-floor verification"),
    ("Surface plate inspection", "Reference & layout inspection"),
    ("Profile projector", "Geometry / contour verification"),
]

QA_SYSTEM = [
    {"title": "Document Control",       "desc": "Controlled drawings, BoMs and procedures."},
    {"title": "Process Audits",         "desc": "Periodic internal and external audits."},
    {"title": "Non-Conformance",        "desc": "CAPA workflow and root-cause analysis."},
    {"title": "Calibration",            "desc": "Traceable gauge and instrument calibration."},
    {"title": "Continuous Improvement", "desc": "Kaizen and process-capability programs."},
]

DELIVERY_LANES = [
    {"title": "Development Lane",
     "items": ["Part development", "Tooling management",
               "Quality audit", "Measurement & approval"]},
    {"title": "Delivery Lane",
     "items": ["Supplier management", "Logistics planning",
               "Packing & dispatch", "Documentation"]},
]

INCOTERMS = ["CIF", "FOB", "DDP", "USA Warehouse", "Europe Warehouse"]

# ---------------------------------------------------------------------------
# Certifications
# ---------------------------------------------------------------------------
CERTIFICATIONS = [
    {"title": "ISO 9001:2015",
     "body": "TUV SUD South Asia",
     "entity": "YOTO Engineering Solutions",
     "desc": ("Quality management system certification, independently audited, "
              "with proof available for customer assurance and audits."),
     "image": "certs/iso-certificate.jpg"},
]

# ---------------------------------------------------------------------------
# Leadership team (initials used as avatars — no photos in source deck)
# ---------------------------------------------------------------------------
TEAM = [
    {"initials": "YR", "name": "Yogesh Raut", "role": "Business Head",
     "bio": "Mechanical engineer with 30 years in operations, manufacturing and supply chain.",
     "email": "yogesh@yotosource.com"},
    {"initials": "AC", "name": "Ashok Chandak", "role": "VP Sales & Marketing",
     "bio": "Customer engagement, business development and growth strategy.",
     "email": "c.ashok@yotosource.com"},
    {"initials": "SR", "name": "Sonal R", "role": "Head Finance & Legal",
     "bio": "Corporate finance, controls and legal governance.",
     "email": "finance@yotosource.com"},
    {"initials": "HT", "name": "Hari Tej", "role": "VP Engineering & Projects",
     "bio": "Engineering execution, program management and product development.",
     "email": "hari.tej@yotosource.com"},
    {"initials": "SS", "name": "S. Sreekanth", "role": "Director SCM & Advisor",
     "bio": "Supply chain strategy and senior advisory.",
     "email": "customerservice@yotosource.com"},
    {"initials": "DS", "name": "Dr. Sanjeev", "role": "Director & Scientist",
     "bio": "Technical and scientific direction.",
     "email": "customerservice@yotosource.com"},
]

# ---------------------------------------------------------------------------
# Testimonials (representative — drawn from the deck's value proposition)
# ---------------------------------------------------------------------------
TESTIMONIALS = [
    {"quote": ("One partner across manufacturing, engineering and supply chain "
               "made it far easier to launch and scale our program."),
     "name": "Global OEM", "role": "Compressor Manufacturer"},
    {"quote": ("FastQuote turned a complex RFQ into a structured, costed "
               "proposal with a clear feasibility view in days, not weeks."),
     "name": "Procurement Lead", "role": "Industrial Equipment"},
    {"quote": ("Reliable global delivery with USA and Europe warehousing gave "
               "us predictable lead times across continents."),
     "name": "Supply Chain Director", "role": "Hydraulics OEM"},
]

# ---------------------------------------------------------------------------
# FastQuote workflow
# ---------------------------------------------------------------------------
FASTQUOTE = {
    "inputs": ["Drawings", "3D CAD", "Sample parts", "Design data",
               "Customer business needs", "Cost / delivery targets"],
    "engine": ["Supplier shortlisting", "Material & tooling availability",
               "Capacity database", "Cost model",
               "Logistics & landed-cost model", "Feasibility review"],
    "outputs": ["Cost proposal", "Feasibility report", "Tooling list",
                "Critical characteristics", "Process plan",
                "Delivery estimate", "Packing design"],
}

# ---------------------------------------------------------------------------
# Careers
# ---------------------------------------------------------------------------
CAREERS_VALUES = [
    {"icon": "award", "title": "People Development",
     "desc": "Skill, leadership and Industry 4.0 training programs."},
    {"icon": "trending-up", "title": "Growth Trajectory",
     "desc": "Year-on-year growth with capacity more than doubling by 2027."},
    {"icon": "shield", "title": "Quality Culture",
     "desc": "ISO 9001 discipline, Kaizen and continuous improvement."},
]

OPENINGS = [
    {"title": "CNC Machinist / Setter", "location": "Kolhapur",
     "type": "Full-time", "dept": "Manufacturing"},
    {"title": "CMM / Quality Inspector", "location": "Kolhapur",
     "type": "Full-time", "dept": "Quality"},
    {"title": "Manufacturing Engineer (CAD/CAM)", "location": "Pune",
     "type": "Full-time", "dept": "Engineering"},
    {"title": "Supply Chain Executive", "location": "Mumbai",
     "type": "Full-time", "dept": "Sourcing"},
    {"title": "Sales Engineer", "location": "Mumbai / USA",
     "type": "Full-time", "dept": "Sales & Marketing"},
]

# ---------------------------------------------------------------------------
# Office addresses
# ---------------------------------------------------------------------------
OFFICES = [
    {"name": "Mumbai — Head Office",
     "address": ("158, Udyog Bhavan, Sonawala Cross Roads, "
                 "Goregaon East — 400063, Mumbai, Maharashtra"),
     "lat": 19.1631, "lng": 72.8493},
    {"name": "Kolhapur — Manufacturing",
     "address": ("Gat No. 801, Behind Menon Piston, Nagaon, "
                 "Hatkanangale, Dist. Kolhapur — 416122, Maharashtra"),
     "lat": 16.7706, "lng": 74.3433},
]

# ---------------------------------------------------------------------------
# Gallery image filenames (relative to static/images/)
# ---------------------------------------------------------------------------
GALLERY = [f"gallery/g{n}.jpg" for n in [
    48, 49, 53, 54, 55, 56, 57, 59, 60, 62, 63, 64, 66, 67, 68, 69, 72, 73,
    74, 75, 76, 77, 81, 83, 90, 97, 100, 104, 107, 108, 111, 112, 113, 116,
    118, 123, 125, 126, 127, 129, 132, 134, 135, 140, 142, 145, 148, 149,
    150, 151, 152,
]]

# ---------------------------------------------------------------------------
# Navigation (label, endpoint)
# ---------------------------------------------------------------------------
NAV = [
    ("Home", "home"),
    ("About", "about"),
    ("Products", "products"),
    ("Services", "services"),
    ("Industries", "industries"),
    ("Infrastructure", "infrastructure"),
    ("Quality", "quality"),
    ("Certifications", "certifications"),
    ("Gallery", "gallery"),
    ("Careers", "careers"),
    ("Contact", "contact"),
]

# ---------------------------------------------------------------------------
# Per-page SEO metadata
# ---------------------------------------------------------------------------
SEO = {
    "home": {
        "title": "YOTO Engineering Solutions | Precision Components Manufacturer & Global Supply",
        "description": ("YOTO Engineering Solutions is an ISO 9001 precision components "
                        "manufacturer offering CNC machining, castings, product development "
                        "and global supply support for manufacturers worldwide."),
        "keywords": "precision components, CNC machining, castings, India manufacturer, "
                    "product development, supply chain, ISO 9001, YOTO Engineering"},
    "about": {
        "title": "About Us | YOTO Engineering Solutions",
        "description": ("Founded in 2018, YOTO Engineering Solutions is a specialist "
                        "precision engineering partner with global reach from India — "
                        "manufacturing, engineering and supply chain in one team."),
        "keywords": "about YOTO, precision engineering company India, company profile, "
                    "manufacturing partner, Kolhapur, Mumbai"},
    "products": {
        "title": "Products | Castings, Machined Parts, Gears & Shafts | YOTO Engineering",
        "description": ("Explore YOTO's precision product portfolio: castings, pistons & "
                        "liners, machined parts, bronze components, shafts, gears, welded "
                        "fabrication and new product development."),
        "keywords": "precision machined parts, castings, pistons, liners, gears, shafts, "
                    "bronze components, welded flanges, sheet metal assemblies"},
    "services": {
        "title": "Services | Machining, Finishing, Heat Treatment & NDT | YOTO Engineering",
        "description": ("Turn-mill and multi-axis machining, finishing and coating, heat "
                        "treatment, inspection & NDT, fabrication, assembly, testing and "
                        "manufacturing engineering."),
        "keywords": "CNC machining services, anodizing, passivation, heat treatment, MPI, "
                    "LPI, NDT, fabrication, welding, assembly testing"},
    "industries": {
        "title": "Industries Served | YOTO Engineering Solutions",
        "description": ("YOTO serves eight industries including compressors & pumps, "
                        "hydraulics, automotive, aerospace & defence, energy, machinery, "
                        "railways and robotics."),
        "keywords": "industries served, compressors, pumps, hydraulics, automotive, "
                    "aerospace, defence, energy, railways, robotics"},
    "infrastructure": {
        "title": "Infrastructure & Equipment | VMC, CNC, HMC & VTL | YOTO Engineering",
        "description": ("In-house and dedicated supplier equipment: HAAS, LMW, PVM, BFW, "
                        "ACE, Tsugami and Cosmos VMC / CNC / HMC / VTL machines with "
                        "2–20 µm precision."),
        "keywords": "CNC machine shop, VMC, HMC, VTL, HAAS VF4, LMW, Tsugami, machining "
                    "capacity, Kolhapur plant, infrastructure"},
    "quality": {
        "title": "Quality Assurance | CMM Inspection & FastQuote | YOTO Engineering",
        "description": ("CMM-led inspection backbone (1000 × 800 × 800 mm), TRIMOS, surface "
                        "finish testing, APQP, FastQuote RFQ workflow and two-lane delivery "
                        "execution."),
        "keywords": "quality assurance, CMM inspection, APQP, FastQuote, calibration, "
                    "CAPA, on-time delivery, precision measurement"},
    "certifications": {
        "title": "Certifications | ISO 9001 / TUV SUD | YOTO Engineering Solutions",
        "description": ("YOTO Engineering Solutions is ISO 9001 certified by TUV SUD South "
                        "Asia, with disciplined quality systems and independent audits."),
        "keywords": "ISO 9001, TUV SUD, certification, quality management system, "
                    "certified manufacturer, audit"},
    "gallery": {
        "title": "Gallery | Precision Parts & Manufacturing | YOTO Engineering",
        "description": ("A visual portfolio of YOTO's precision castings, machined "
                        "components, gears, shafts and assemblies."),
        "keywords": "precision parts gallery, machined components, castings photos, "
                    "manufacturing gallery, engineering portfolio"},
    "careers": {
        "title": "Careers | Join YOTO Engineering Solutions",
        "description": ("Build your career with a fast-growing precision engineering "
                        "company. View current openings across manufacturing, quality, "
                        "engineering, sourcing and sales."),
        "keywords": "careers, jobs, CNC machinist jobs, quality inspector, manufacturing "
                    "engineer, Kolhapur jobs, Pune jobs, Mumbai jobs"},
    "contact": {
        "title": "Contact Us | YOTO Engineering Solutions",
        "description": ("Get in touch with YOTO Engineering Solutions. Offices in Mumbai "
                        "and Kolhapur with global customer support. Request a quote today."),
        "keywords": "contact YOTO, request a quote, precision manufacturing enquiry, "
                    "Mumbai office, Kolhapur plant, customer support"},
}
