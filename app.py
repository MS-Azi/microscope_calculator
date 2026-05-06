from flask import Flask, render_template, request, flash, redirect, url_for
from database import init_db, save_calculation, get_all_calculations
from core import calculate_actual_size, convert_to_base_unit, convert_from_base_unit

app = Flask(__name__)
app.secret_key = 'super-secret-calculating-key'

with app.app_context():
    init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        username = request.form.get('username')
        magnification_str = request.form.get('magnification')
        image_size_str = request.form.get('image_size')
        unit = request.form.get('unit', 'mm')
        
        if not username or not magnification_str or not image_size_str:
            flash("All fields are required.", "error")
            return redirect(url_for('index'))
            
        try:
            magnification = float(magnification_str)
            image_size = float(image_size_str)
            
            # Unit Conversion logic
            base_image_size = convert_to_base_unit(image_size, unit)
            base_actual_size = calculate_actual_size(base_image_size, magnification)
            actual_size = convert_from_base_unit(base_actual_size, unit)
            
            save_calculation(username, magnification, image_size, unit, actual_size)
            
            flash(f"Calculation successful! Actual Size: {actual_size:.4f} {unit}", "success")
        except ValueError as e:
            flash(f"Invalid input: {e}", "error")
            
        return redirect(url_for('index'))
        
    calculations = get_all_calculations()
    return render_template('index.html', calculations=calculations)

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
