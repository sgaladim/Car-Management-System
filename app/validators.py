"""
Server-side validation functions.
All validators return (ok: bool, message: str) tuples.
"""
from datetime import datetime
from app.db import query, HAS_MANUFACTURER_FK

def validate_car_year(year):
    """
    Validate car year: must be between 1886 (first car) and current_year+1.
    Returns (ok, message) tuple.
    """
    if year is None:
        return False, "Year is required"
    
    try:
        year_int = int(year)
        current_year = datetime.now().year
        
        if year_int < 1886:
            return False, f"Year must be at least 1886 (first automobile invented)"
        if year_int > current_year + 1:
            return False, f"Year cannot exceed {current_year + 1}"
        
        return True, ""
    except (ValueError, TypeError):
        return False, "Year must be a valid number"

def validate_price(price):
    """
    Validate car price: must be between 0 and 1,000,000.
    Returns (ok, message) tuple.
    """
    if price is None:
        return False, "Price is required"
    
    try:
        price_float = float(price)
        
        if price_float < 0:
            return False, "Price cannot be negative"
        if price_float > 1_000_000:
            return False, "Price cannot exceed $1,000,000"
        
        return True, ""
    except (ValueError, TypeError):
        return False, "Price must be a valid number"

def validate_manufacturer_name(name, exclude_id=None):
    """
    Validate manufacturer name uniqueness (case-insensitive).
    If exclude_id is provided, exclude that manufacturer from uniqueness check.
    Returns (ok, message) tuple.
    """
    if not name or not name.strip():
        return False, "Manufacturer name is required"
    
    name_lower = name.strip().lower()
    
    try:
        if exclude_id:
            # Check for duplicate names excluding current record
            results = query(
                "SELECT manufacturer_id FROM Manufacturers WHERE LOWER(name) = ? AND manufacturer_id != ?",
                (name_lower, exclude_id)
            )
        else:
            # Check for duplicate names
            results = query(
                "SELECT manufacturer_id FROM Manufacturers WHERE LOWER(name) = ?",
                (name_lower,)
            )
        
        if results:
            return False, f"A manufacturer with the name '{name}' already exists"
        
        return True, ""
    except Exception as e:
        return False, f"Error validating manufacturer name: {str(e)}"

def validate_manufacturer_founded_year(year):
    """
    Validate manufacturer founded year: must be between 1800 and current year.
    Returns (ok, message) tuple.
    """
    if year is None:
        return False, "Founded year is required"
    
    try:
        year_int = int(year)
        current_year = datetime.now().year
        
        if year_int < 1800:
            return False, "Founded year must be at least 1800"
        if year_int > current_year:
            return False, f"Founded year cannot exceed {current_year}"
        
        return True, ""
    except (ValueError, TypeError):
        return False, "Founded year must be a valid number"

