"""
Manufacturers blueprint: CRUD operations for Manufacturers table.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.db import query, execute
from app.validators import validate_manufacturer_name, validate_manufacturer_founded_year

manufacturers_bp = Blueprint('manufacturers', __name__)

@manufacturers_bp.route('/')
def list_manufacturers():
    """List all manufacturers."""
    try:
        sql = "SELECT * FROM Manufacturers ORDER BY name"
        manufacturers = query(sql)
    except Exception as e:
        flash(f"Error loading manufacturers: {str(e)}", "error")
        manufacturers = []
    
    return render_template('manufacturers/list.html', manufacturers=manufacturers)

@manufacturers_bp.route('/create', methods=['GET', 'POST'])
def create_manufacturer():
    """Create a new manufacturer."""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        country = request.form.get('country', '').strip()
        founded_year = request.form.get('founded_year', '').strip()
        website = request.form.get('website', '').strip()
        
        # Server-side validation: name uniqueness (case-insensitive)
        name_ok, name_msg = validate_manufacturer_name(name)
        if not name_ok:
            flash(name_msg, 'error')
            return render_template('manufacturers/form.html', manufacturer=None, form_data=request.form)
        
        # Server-side validation: founded_year range
        founded_year_ok, founded_year_msg = validate_manufacturer_founded_year(founded_year)
        if not founded_year_ok:
            flash(founded_year_msg, 'error')
            return render_template('manufacturers/form.html', manufacturer=None, form_data=request.form)
        
        try:
            sql = "INSERT INTO Manufacturers (name, country, founded_year, website) VALUES (?, ?, ?, ?)"
            execute(sql, (name, country, int(founded_year) if founded_year else None, website))
            flash("Manufacturer created successfully!", "success")
            return redirect(url_for('manufacturers.list_manufacturers'))
        except Exception as e:
            flash(f"Error creating manufacturer: {str(e)}", "error")
            return render_template('manufacturers/form.html', manufacturer=None, form_data=request.form)
    
    return render_template('manufacturers/form.html', manufacturer=None, form_data=None)

@manufacturers_bp.route('/<int:manufacturer_id>')
def detail_manufacturer(manufacturer_id):
    """View manufacturer details."""
    try:
        manufacturers = query("SELECT * FROM Manufacturers WHERE manufacturer_id = ?", (manufacturer_id,))
        if not manufacturers:
            flash("Manufacturer not found", "error")
            return redirect(url_for('manufacturers.list_manufacturers'))
        manufacturer = manufacturers[0]
        return render_template('manufacturers/detail.html', manufacturer=manufacturer)
    except Exception as e:
        flash(f"Error loading manufacturer: {str(e)}", "error")
        return redirect(url_for('manufacturers.list_manufacturers'))

@manufacturers_bp.route('/<int:manufacturer_id>/edit', methods=['GET', 'POST'])
def edit_manufacturer(manufacturer_id):
    """Edit an existing manufacturer."""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        country = request.form.get('country', '').strip()
        founded_year = request.form.get('founded_year', '').strip()
        website = request.form.get('website', '').strip()
        
        # Server-side validation: name uniqueness (case-insensitive), excluding current record
        name_ok, name_msg = validate_manufacturer_name(name, exclude_id=manufacturer_id)
        if not name_ok:
            flash(name_msg, 'error')
            return render_template('manufacturers/form.html', manufacturer={'manufacturer_id': manufacturer_id}, form_data=request.form)
        
        # Server-side validation: founded_year range
        founded_year_ok, founded_year_msg = validate_manufacturer_founded_year(founded_year)
        if not founded_year_ok:
            flash(founded_year_msg, 'error')
            return render_template('manufacturers/form.html', manufacturer={'manufacturer_id': manufacturer_id}, form_data=request.form)
        
        try:
            sql = "UPDATE Manufacturers SET name = ?, country = ?, founded_year = ?, website = ? WHERE manufacturer_id = ?"
            execute(sql, (name, country, int(founded_year) if founded_year else None, website, manufacturer_id))
            flash("Manufacturer updated successfully!", "success")
            return redirect(url_for('manufacturers.detail_manufacturer', manufacturer_id=manufacturer_id))
        except Exception as e:
            flash(f"Error updating manufacturer: {str(e)}", "error")
            return render_template('manufacturers/form.html', manufacturer={'manufacturer_id': manufacturer_id}, form_data=request.form)
    
    # GET: Load manufacturer data
    try:
        manufacturers = query("SELECT * FROM Manufacturers WHERE manufacturer_id = ?", (manufacturer_id,))
        if not manufacturers:
            flash("Manufacturer not found", "error")
            return redirect(url_for('manufacturers.list_manufacturers'))
        manufacturer = manufacturers[0]
        return render_template('manufacturers/form.html', manufacturer=manufacturer, form_data=None)
    except Exception as e:
        flash(f"Error loading manufacturer: {str(e)}", "error")
        return redirect(url_for('manufacturers.list_manufacturers'))

@manufacturers_bp.route('/<int:manufacturer_id>/delete', methods=['GET', 'POST'])
def delete_manufacturer(manufacturer_id):
    """Delete a manufacturer (GET shows confirmation, POST performs deletion)."""
    if request.method == 'POST':
        try:
            execute("DELETE FROM Manufacturers WHERE manufacturer_id = ?", (manufacturer_id,))
            flash("Manufacturer deleted successfully!", "success")
            return redirect(url_for('manufacturers.list_manufacturers'))
        except Exception as e:
            flash(f"Error deleting manufacturer: {str(e)}", "error")
            return redirect(url_for('manufacturers.list_manufacturers'))
    
    # GET: Show confirmation page
    try:
        manufacturers = query("SELECT * FROM Manufacturers WHERE manufacturer_id = ?", (manufacturer_id,))
        if not manufacturers:
            flash("Manufacturer not found", "error")
            return redirect(url_for('manufacturers.list_manufacturers'))
        manufacturer = manufacturers[0]
        return render_template('manufacturers/confirm_delete.html', manufacturer=manufacturer)
    except Exception as e:
        flash(f"Error loading manufacturer: {str(e)}", "error")
        return redirect(url_for('manufacturers.list_manufacturers'))

