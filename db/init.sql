CREATE TABLE IF NOT EXISTS computers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,	
    inventory_number TEXT UNIQUE NOT NULL,	
    location TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,	
    breaking TEXT UNIQUE NOT NULL	
);

CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,	
    id_computer INTEGER NOT NULL,		
    id_category INTEGER NOT NULL,		
    name TEXT NOT NULL,			
    status INTEGER NOT NULL,		
    time_departure TEXT NOT NULL,		
    time_close TEXT,				
    FOREIGN KEY (id_computer) REFERENCES computers (id),
    FOREIGN KEY (id_category) REFERENCES categories (id)
);