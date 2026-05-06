def convert_to_base_unit(size: float, unit: str) -> float:
    unit = unit.lower()
    if unit == 'mm': return size
    elif unit in ['µm', 'um', 'micrometers']: return size * 1e-3
    elif unit in ['nm', 'nanometers']: return size * 1e-6
    elif unit in ['cm', 'centimeters']: return size * 10.0
    elif unit in ['dm', 'decimeters']: return size * 100.0
    return size

def convert_from_base_unit(size_in_base: float, target_unit: str) -> float:
    target_unit = target_unit.lower()
    if target_unit == 'mm': return size_in_base
    elif target_unit in ['µm', 'um']: return size_in_base * 1000.0
    elif target_unit == 'nm': return size_in_base * 1000000.0
    elif target_unit == 'cm': return size_in_base / 10.0
    elif target_unit == 'dm': return size_in_base / 100.0
    return size_in_base

def calculate_actual_size(image_size: float, magnification: float) -> float:
    if magnification <= 0:
        raise ValueError("Magnification must be greater than zero.")
    if image_size < 0:
        raise ValueError("Image size cannot be negative.")
        
    return image_size / magnification
