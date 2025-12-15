"""
Business Logic Engines Module.
Contains algorithms for Trend Detection, Customer Behavior (CRM),
Pricing Strategy, and NLP Generation.
"""
import random
from datetime import timedelta
from faker import Faker
import config as cfg

fake = Faker('es_CO') 
# Global InMemory Database for CRM 
CITY_CUSTOMER_INDEX={c['city']: [] for c in cfg.CITIES_CONFIG}
CRM_DATABASE=[]
# TREND ENGINE
def get_active_products(year, city_climate):
    """
    Filters available products based on current year and city climate.
    Returns: List of products, List of weights (probabilities).
    """
    active_products=[]
    weights=[]
    for p in cfg.PRODUCT_DB:
        # Climate Filter
        climate_match = (p['climate']=='All') or \
                        (city_climate== 'Temperate') or \
                        (p['climate']==city_climate)
        # Lifecycle Filter
        start,peak,end=p['lifecycle']
        if start<= year<=end and climate_match:
            # Gaussian-like curve for trend weight
            w = 1.0
            if year == peak: w = 6.0       
            elif abs(year - peak) == 1: w = 3.0 
            else: w = 0.5                 
            active_products.append(p)
            weights.append(w)  
    return active_products, weights
# CUSTOMER ENGINE
def create_profiled_customer(current_date, city, target_gender):
    """
    Creates a new customer profile ensuring gender consistency with the bought product.
    """
    # Gender Logic (Gift probability)
    if target_gender=='F':
        sex='F' if random.random() < 0.9 else 'M'
    elif target_gender == 'M':
        sex='M' if random.random() < 0.85 else 'F'
    else: 
        sex=random.choice(['F', 'M'])
    
    # Name Generation (Colombian Locale)
    if sex=='F': 
        name= fake.first_name_female() + " " + fake.last_name()
    else: 
        name= fake.first_name_male() + " " + fake.last_name()
    profile_type =random.choices(['VIP','FREQUENT','CASUAL','TOURIST'], weights=[5, 25, 40, 30])[0]
    return {
        'id':fake.uuid4(),
        'name':name,
        'email':fake.free_email(),
        'gender':sex,
        'city':city,
        'profile_type':profile_type,
        'registration_date':current_date,
        'last_purchase':current_date,
        'satisfaction_score':100,
        'total_spent': 0
    }
def get_smart_customer(current_date, city, product_target_gender):
    """
    Decides between Customer Retention (Recurring) or Acquisition (New).
    Uses indexed search for performance O(1).
    """
    # Determine target gender for the search
    if product_target_gender=='F': search_sex= 'F' if random.random() < 0.9 else 'M'
    elif product_target_gender=='M': search_sex='M' if random.random() < 0.85 else 'F'
    else: search_sex = random.choice(['F', 'M'])
    # Search in Index
    candidates = CITY_CUSTOMER_INDEX.get(city, [])
    valid_candidates = []
    # Optimization: Filter a sample if list is too large
    if len(candidates) < 100:
        valid_candidates = [c for c in candidates if c['gender']==search_sex and c['satisfaction_score'] > 0]
    elif candidates:
        for _ in range(5): # Random retry strategy
            attempt = random.choice(candidates)
            if attempt['gender'] == search_sex and attempt['satisfaction_score'] > 0:
                valid_candidates.append(attempt); break
    # Retention Logic
    retention_ratio = min(0.5,len(candidates) / 1000)
    if valid_candidates and random.random()< retention_ratio:
        return random.choice(valid_candidates), "Recurring"
    else:
        # Create New
        new_customer = create_profiled_customer(current_date, city, target_gender=search_sex)
        CRM_DATABASE.append(new_customer)
        if city in CITY_CUSTOMER_INDEX: CITY_CUSTOMER_INDEX[city].append(new_customer)
        else: CITY_CUSTOMER_INDEX[city] = [new_customer]
        return new_customer, "New"

# 3. MARKETING & FINANCE ENGINES
def get_marketing_source(year, customer_type):
    if customer_type == "Recurring": 
        return random.choices(['Email Marketing','Direct','SMS'], weights=[50, 40, 10])[0]
    if year <= 2017: return random.choices(['FB Ads','SEO','Referral'], weights=[50, 30, 20])[0]
    elif year <= 2020: return random.choices(['IG Ads','FB Ads','Influencer'], weights=[50, 20, 30])[0]
    else: return random.choices(['TikTok Ads','Reels','Google Shopping'], weights=[40, 30, 30])[0]
def calculate_dynamic_pricing(date, base_price):
    month, day = date.month, date.day
    discount, campaign = 0, "Full Price"
    # Black Friday
    if month == 11 and day > 24: 
        discount, campaign = random.choice([0.3, 0.4, 0.5]), "Black Friday"
    # Seasonal Clearance
    elif month in [1, 7] and day < 15 and random.random() < 0.4: 
        discount, campaign = 0.2, "Clearance"
    # Flash Sale
    elif random.random() < 0.05: 
        discount, campaign = 0.1, "Flash Sale"
    final_price = int(base_price * (1 - discount))
    return base_price, discount, final_price, campaign
# 4. NLP ENGINE (Review Generator)
def generate_chaotic_review(rating, product_name, category):
    """
    Generates realistic reviews including typos, emojis and sentiment logic.
    Note: Review text remains in Spanish for data realism.
    """
    pos_phrases =["me encantó", "excelente", "top", "súper bien", "brutal", "muy buena calidad"]
    neg_phrases=["pésimo", "no me gustó", "mala calidad", "fatal", "tenaz", "no es lo que pedí"]
    clean_name =product_name.split('(')[0].strip()
    if rating >= 4:
        base = f"{random.choice(pos_phrases)} este {clean_name}"
    elif rating <= 2:
        base = f"{random.choice(neg_phrases)} ({clean_name})"
    else:
        base = f"el {clean_name} está bien pero esperaba más"
    # Humanizing (Chaos)
    if random.random() < 0.3: base = base.lower()
    if random.random() < 0.2: base = base.replace("que", "q").replace("por", "x") 
    if random.random() < 0.4: 
        emoji = random.choice("😍🔥🥰") if rating >= 3 else random.choice("😡😭👎")
        base += f" {emoji}"   
    return base
def get_realistic_time_delta():
    # Peak hours: 12 PM and 8 PM
    weights = [1,1,1,1,2,4,10,20,40,60,70,80,85,80,70,60,60,70,90,100,90,70,40,20]
    hour = random.choices(range(24), weights=weights)[0]
    return timedelta(hours=hour, minutes=random.randint(0,59))
def get_payment_method(year):
    if year <= 2018: return random.choices(['Cash', 'Credit Card'], weights=[60, 40])[0]
    elif year <= 2021: return random.choices(['Credit Card', 'Nequi', 'Cash'], weights=[35, 30, 35])[0]
    else: return random.choices(['Nequi/Daviplata', 'Credit Card', 'BNPL (Addi)'], weights=[50, 30, 20])[0]