"""
Cars blueprint: CRUD operations for Cars table.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, g
from app.db import get_db, query, execute, close_db
from app.validators import validate_car_year, validate_price
from datetime import datetime

cars_bp = Blueprint('cars', __name__)

@cars_bp.route('/')
def list_cars():
    """List all cars with optional search filter."""
    search_term = request.args.get('search', '').strip()
    
    try:
        if search_term:
            # Search by make OR model
            sql = "SELECT * FROM Cars WHERE make LIKE ? OR model LIKE ? ORDER BY year DESC, make, model"
            params = (f"%{search_term}%", f"%{search_term}%")
            cars = query(sql, params)
        else:
            sql = "SELECT * FROM Cars ORDER BY year DESC, make, model"
            cars = query(sql)
    except Exception as e:
        flash(f"Error loading cars: {str(e)}", "error")
        cars = []
    
    return render_template('cars/list.html', cars=cars, search_term=search_term)

@cars_bp.route('/create', methods=['GET', 'POST'])
def create_car():
    """Create a new car."""
    if request.method == 'POST':
        make = request.form.get('make', '').strip()
        model = request.form.get('model', '').strip()
        year = request.form.get('year', '').strip()
        color = request.form.get('color', '').strip()
        price = request.form.get('price', '').strip()
        
        # Server-side validation
        year_ok, year_msg = validate_car_year(year)
        if not year_ok:
            flash(year_msg, 'error')
            return render_template('cars/form.html', car=None, form_data=request.form)
        
        price_ok, price_msg = validate_price(price)
        if not price_ok:
            flash(price_msg, 'error')
            return render_template('cars/form.html', car=None, form_data=request.form)
        
        if not make:
            flash("Make is required", 'error')
            return render_template('cars/form.html', car=None, form_data=request.form)
        
        if not model:
            flash("Model is required", 'error')
            return render_template('cars/form.html', car=None, form_data=request.form)
        
        try:
            sql = "INSERT INTO Cars (make, model, year, color, price) VALUES (?, ?, ?, ?, ?)"
            execute(sql, (make, model, int(year), color, float(price)))
            flash("Car created successfully!", "success")
            return redirect(url_for('cars.list_cars'))
        except Exception as e:
            flash(f"Error creating car: {str(e)}", "error")
            return render_template('cars/form.html', car=None, form_data=request.form)
    
    return render_template('cars/form.html', car=None, form_data=None)

@cars_bp.route('/<int:car_id>')
def detail_car(car_id):
    """View car details."""
    try:
        cars = query("SELECT * FROM Cars WHERE car_id = ?", (car_id,))
        if not cars:
            flash("Car not found", "error")
            return redirect(url_for('cars.list_cars'))
        car = cars[0]
        return render_template('cars/detail.html', car=car)
    except Exception as e:
        flash(f"Error loading car: {str(e)}", "error")
        return redirect(url_for('cars.list_cars'))

@cars_bp.route('/<int:car_id>/edit', methods=['GET', 'POST'])
def edit_car(car_id):
    """Edit an existing car."""
    if request.method == 'POST':
        make = request.form.get('make', '').strip()
        model = request.form.get('model', '').strip()
        year = request.form.get('year', '').strip()
        color = request.form.get('color', '').strip()
        price = request.form.get('price', '').strip()
        
        # Server-side validation
        year_ok, year_msg = validate_car_year(year)
        if not year_ok:
            flash(year_msg, 'error')
            return render_template('cars/form.html', car={'car_id': car_id}, form_data=request.form)
        
        price_ok, price_msg = validate_price(price)
        if not price_ok:
            flash(price_msg, 'error')
            return render_template('cars/form.html', car={'car_id': car_id}, form_data=request.form)
        
        if not make:
            flash("Make is required", 'error')
            return render_template('cars/form.html', car={'car_id': car_id}, form_data=request.form)
        
        if not model:
            flash("Model is required", 'error')
            return render_template('cars/form.html', car={'car_id': car_id}, form_data=request.form)
        
        try:
            sql = "UPDATE Cars SET make = ?, model = ?, year = ?, color = ?, price = ? WHERE car_id = ?"
            execute(sql, (make, model, int(year), color, float(price), car_id))
            flash("Car updated successfully!", "success")
            return redirect(url_for('cars.detail_car', car_id=car_id))
        except Exception as e:
            flash(f"Error updating car: {str(e)}", "error")
            return render_template('cars/form.html', car={'car_id': car_id}, form_data=request.form)
    
    # GET: Load car data
    try:
        cars = query("SELECT * FROM Cars WHERE car_id = ?", (car_id,))
        if not cars:
            flash("Car not found", "error")
            return redirect(url_for('cars.list_cars'))
        car = cars[0]
        return render_template('cars/form.html', car=car, form_data=None)
    except Exception as e:
        flash(f"Error loading car: {str(e)}", "error")
        return redirect(url_for('cars.list_cars'))

@cars_bp.route('/<int:car_id>/delete', methods=['GET', 'POST'])
def delete_car(car_id):
    """Delete a car (GET shows confirmation, POST performs deletion)."""
    if request.method == 'POST':
        try:
            execute("DELETE FROM Cars WHERE car_id = ?", (car_id,))
            flash("Car deleted successfully!", "success")
            return redirect(url_for('cars.list_cars'))
        except Exception as e:
            flash(f"Error deleting car: {str(e)}", "error")
            return redirect(url_for('cars.list_cars'))
    
    # GET: Show confirmation page
    try:
        cars = query("SELECT * FROM Cars WHERE car_id = ?", (car_id,))
        if not cars:
            flash("Car not found", "error")
            return redirect(url_for('cars.list_cars'))
        car = cars[0]
        return render_template('cars/confirm_delete.html', car=car)
    except Exception as e:
        flash(f"Error loading car: {str(e)}", "error")
        return redirect(url_for('cars.list_cars'))

