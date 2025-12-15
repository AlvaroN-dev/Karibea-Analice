"""
Master Configuration Module for Karibéa Data Simulation.
Defines static data constants, product catalog, and economic parameters.
"""
# Geografig configuracion
CITIES_CONFIG=[
    {'city':'Barranquilla', 'climate': 'Warm','start_year':2015, 'region':'Costa'},
    {'city':'Cartagena','climate': 'Warm','start_year':2015,'region':'Costa'},
    {'city':'Santa Marta','climate': 'Warm','start_year':2016,'region': 'Costa'},
    {'city':'Bogotá', 'climate':'Cold','start_year': 2017,'region': 'Andina'},
    {'city':'Medellín', 'climate':'Temperate','start_year':2018, 'region': 'Andina'},
    {'city':'Cali','climate':'Warm','start_year':2019,'region': 'Pacifico'},
    {'city':'Bucaramanga','climate': 'Temperate','start_year':2020, 'region':'Andina'},
    {'city':'Tunja','climate': 'Cold','start_year':2020,'region': 'Andina'},
    {'city':'Chía', 'climate': 'Cold','start_year':2021,'region':'Andina'},
    {'city':'Envigado','climate':'Temperate','start_year':2022, 'region':'Andina'},
    {'city':'Pasto','climate': 'Cold','start_year':2023,'region':'Andina'},
    {'city':'Villavicencio','climate':'Warm', 'start_year':2024,'region':'Llanos'}
]
# Economic context (Colombian Inflation 2015-2025)
ANNUAL_INFLATION={
    2015:1.00,2016:1.06,2017:1.10,2018:1.14,2019:1.18, 
    2020:1.20,2021:1.26,2022:1.40,2023:1.55,2024:1.68,2025:1.78
}

# Customer profiles
CUSTOMER_PROFILES={
    'VIP':{'freq_days': 45,'retention_prob': 0.85},
    'FREQUENT':{'freq_days': 90,'retention_prob': 0.50},
    'CASUAL':{'freq_days': 180,'retention_prob': 0.20},
    'TOURIST':{'freq_days': 365,'retention_prob': 0.05}
}
# PRODUCT DATABASE
PRODUCT_DB=[
    # CLOTH => Cold climate
    {'name':'Jean Skinny (Entubado)','cat':'Clothing','sub':'Pants','climate':'Cold','gender':'F','lifecycle':[2015, 2016,2019]},
    {'name':'Bomber Jacket Verde','cat': 'Clothing','sub':'Jackets', 'climate':'Cold','gender':'U','lifecycle':[2015, 2017,2019]},
    {'name':'Chaqueta Cuero Biker','cat': 'Clothing','sub':'Jackets','climate':'Cold','gender':'M','lifecycle':[2016, 2018,2022]},
    {'name':'Hoodie Oversize','cat': 'Clothing','sub':'Hoodies','climate': 'Cold','gender':'U','lifecycle':[2018,2021,2025]},
    {'name':'Jogger Tie-Dye','cat':'Clothing','sub':'Pants','climate':'Cold','gender':'U','lifecycle':[2020,2020,2021]},
    {'name':'Chaleco Sastre','cat':'Clothing','sub':'Vests','climate':'Cold','gender':'F','lifecycle':[2022, 2024,2025]},
    {'name':'Pantalón Wide Leg','cat':'Clothing','sub':'Pants','climate':'Cold','gender':'F','lifecycle':[2021,2024,2025]},
    {'name':'Chaqueta Puffer','cat':'Clothing','sub':'Jackets','climate':'Cold','gender':'U','lifecycle':[2021,2023,2025]},
    {'name':'Camisa Leñadora','cat':'Clothing','sub':'Shirts','climate':'Cold','gender':'M','lifecycle':[2015,2017,2020]},
    {'name':'Pantalón Cargo Hombre','cat':'Clothing','sub':'Pants','climate':'Cold','gender':'M','lifecycle':[2022,2024,2025]},
    # Cloth => Warm climate
    {'name':'Short Jean Deshilachado','cat':'Clothing','sub':'Shorts','climate': 'Warm','gender':'F','lifecycle':[2015,2016,2018]},
    {'name':'Vestido Floral Corto','cat':'Clothing','sub':'Dresses','climate':'Warm','gender':'F','lifecycle':[2015,2018,2020]},
    {'name':'Camisa Lino Blanca','cat':'Clothing','sub':'Shirts','climate':'Warm','gender':'M','lifecycle':[2018,2022,2025]},
    {'name':'Biker Shorts','cat':'Clothing','sub':'Shorts','climate':'Warm','gender':'F','lifecycle':[2018,2019,2022]},
    {'name':'Conjunto Lino Beige','cat':'Clothing','sub':'Sets','climate':'Warm','gender':'F','lifecycle':[2021,2024,2025]},
    {'name':'Top Corset Satinado','cat':'Clothing','sub':'Tops','climate':'Warm','gender':'F','lifecycle':[2022,2024,2025]},
    {'name':'Minifalda Tablas','cat':'Clothing','sub':'Skirts','climate':'Warm','gender':'F','lifecycle':[2022,2023,2025]},
    # Cosmetics => All climates
    {'name':'Labial Mate Seco','cat':'Cosmetics','sub':'Lips','climate':'All','gender':'F','lifecycle':[2015,2016,2018]},
    {'name':'Barba Kit Cuidado','cat':'Cosmetics','sub':'Beard','climate':'All','gender':'M','lifecycle':[2016,2020,2025]},
    {'name':'Serum Vitamina C','cat':'Cosmetics','sub':'Skincare','climate':'All','gender':'U','lifecycle':[2019,2022,2025]},
    {'name':'Gloss Voluminizador','cat':'Cosmetics','sub':'Lips','climate':'All','gender':'F','lifecycle':[2022,2024,2025]},
    {'name':'Protector Solar Color','cat':'Cosmetics','sub':'Skincare','climate':'All','gender':'U','lifecycle':[2022,2024,2025]}
]