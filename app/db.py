"""
Database connection and query helpers.
All queries use parameterized SQL with ? placeholders.
"""
import sqlite3
from flask import g, current_app
import os

# Global flag set at startup based on schema introspection
HAS_MANUFACTURER_FK = False

def get_db():
    """Get or create database connection for current request."""
    if 'db' not in g:
        g.db = sqlite3.connect(current_app.config['DATABASE'])
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    """Close database connection at end of request."""
    db = g.pop('db', None)
    if db is not None:
        db.close()

def query(sql, params=()):
    """
    Execute a SELECT query and return all results.
    Uses parameterized queries with ? placeholders.
    """
    db = get_db()
    try:
        cursor = db.execute(sql, params)
        return cursor.fetchall()
    except sqlite3.Error as e:
        current_app.logger.error(f"Query error: {e}")
        raise

def execute(sql, params=()):
    """
    Execute an INSERT/UPDATE/DELETE query and commit.
    Uses parameterized queries with ? placeholders.
    Returns the last row ID for INSERTs.
    """
    db = get_db()
    try:
        cursor = db.execute(sql, params)
        db.commit()
        return cursor.lastrowid
    except sqlite3.Error as e:
        db.rollback()
        current_app.logger.error(f"Execute error: {e}")
        raise

def init_db(app=None):
    """Initialize database connection and introspect schema."""
    global HAS_MANUFACTURER_FK
    
    db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '8_CarManagementSystem.db')
    
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"Database not found: {db_path}")
    
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    
    try:
        # Check if manufacturer_id column exists in Cars table
        cursor = conn.execute("PRAGMA table_info(Cars)")
        columns = [row[1] for row in cursor.fetchall()]
        
        if 'manufacturer_id' in columns:
            # Check for foreign key constraint
            cursor = conn.execute("PRAGMA foreign_key_list(Cars)")
            fks = cursor.fetchall()
            if fks:
                HAS_MANUFACTURER_FK = True
    except sqlite3.Error as e:
        print(f"Schema introspection error: {e}")
    finally:
        conn.close()
    
    print(f"Database initialized. HAS_MANUFACTURER_FK = {HAS_MANUFACTURER_FK}")
    
    # Register teardown handler if app is provided
    if app:
        app.teardown_appcontext(close_db)

