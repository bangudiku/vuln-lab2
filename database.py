import sqlite3

def init_db():
    conn = sqlite3.connect('vulnlab.db')
    c = conn.cursor()
    
    # Create tables for the e-commerce website
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY,
                  username TEXT UNIQUE,
                  password TEXT,
                  email TEXT,
                  role TEXT,
                  api_key TEXT,
                  profile_pic TEXT)''')
                  
    c.execute('''CREATE TABLE IF NOT EXISTS products
                 (id INTEGER PRIMARY KEY,
                  name TEXT,
                  description TEXT,
                  price REAL,
                  category TEXT,
                  stock INTEGER,
                  seller_id INTEGER)''')
                  
    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY,
                  user_id INTEGER,
                  total REAL,
                  status TEXT,
                  payment_info TEXT,
                  shipping_address TEXT)''')

    # Create challenges table with expanded fields
    c.execute('''CREATE TABLE IF NOT EXISTS challenges
                 (id INTEGER PRIMARY KEY,
                  title TEXT,
                  description TEXT,
                  difficulty TEXT,
                  category TEXT,
                  vulnerability_type TEXT,
                  target_endpoint TEXT,
                  method TEXT,
                  flag TEXT,
                  hints TEXT,
                  impact TEXT,
                  prerequisites TEXT,
                  mitigation TEXT,
                  detection TEXT,
                  points INTEGER)''')

    # Sample modern vulnerabilities
    challenges = [
        (1, 
         'GraphQL Introspection Attack',
         'The product search API exposes sensitive schema information',
         'Low',
         'API Security',
         'GraphQL Information Disclosure',
         '/api/v1/graphql',
         'POST',
         'FLAG{gr4phql_1ntr0_l34k}',
         'Try querying the __schema field',
         'Sensitive API structure exposure',
         'Basic GraphQL knowledge',
         'Disable introspection in production',
         'Monitor for introspection queries',
         10),
         
        (2,
         'Prototype Pollution via JSON Merge',
         'The product filter function is vulnerable to prototype pollution',
         'High',
         'JavaScript Security',
         'Prototype Pollution',
         '/api/v1/products/filter',
         'POST',
         'FLAG{pr0t0_p0llut3d}',
         'Check how the filter parameters are merged',
         'Remote Code Execution',
         'JavaScript, Object manipulation',
         'Use Object.freeze(), avoid recursive merge',
         'Monitor object property modifications',
         30),
         
        (3,
         'Race Condition in Coupon Application',
         'The coupon system can be exploited through race conditions',
         'Critical',
         'Business Logic',
         'Race Condition',
         '/api/v1/cart/apply-coupon',
         'POST',
         'FLAG{r4c3_th3_c0up0n}',
         'Try applying the same coupon multiple times quickly',
         'Financial impact through duplicate discounts',
         'Burp Suite Turbo Intruder',
         'Implement transaction locks',
         'Monitor rapid successive requests',
         40)
        # ... more challenges to be added
    ]
    
    c.executemany('INSERT OR REPLACE INTO challenges VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)', challenges)
    
    # Add sample website data
    add_sample_data(c)
    
    conn.commit()
    conn.close()

def add_sample_data(cursor):
    # Add sample users
    users = [
        (1, 'admin', 'hashed_password', 'admin@local.host', 'admin', 'admin_api_key', 'default.jpg'),
        (2, 'user1', 'hashed_password', 'user1@local.host', 'user', 'user1_api_key', 'user1.jpg')
    ]
    cursor.executemany('INSERT OR REPLACE INTO users VALUES (?,?,?,?,?,?,?)', users)
    
    # Add sample products
    products = [
        (1, 'Secure Laptop', 'High security laptop', 999.99, 'Electronics', 10, 1),
        (2, 'Privacy Screen', 'Screen protector', 29.99, 'Accessories', 50, 1)
    ]
    cursor.executemany('INSERT OR REPLACE INTO products VALUES (?,?,?,?,?,?,?)', products)