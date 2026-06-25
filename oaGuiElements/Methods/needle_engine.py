# oaGuiElements/Methods/needle_engine.py
# Author: Anthony Peter Kuzub
# Version: 20260331.2355.1
#
# Description: Python wrapper for the Rust Needle Engine.

import logging

import math

class NeedleEngine:
    """
    Pure Python trigonometric geometry calculator.
    Replaced Rust dependency as per user request.
    """
    def __init__(self):
        pass

    def calculate_geometry(self, cx: float, cy: float, config_dict: dict):
        value = config_dict.get("value", 0.0)
        min_val = config_dict.get("min_val", 0.0)
        max_val = config_dict.get("max_val", 100.0)
        start_angle_deg = config_dict.get("start_angle_deg", 180.0)
        end_angle_deg = config_dict.get("end_angle_deg", 0.0)
        extent_deg = config_dict.get("extent_deg", 180.0)
        counter_clockwise = config_dict.get("counter_clockwise", False)
        
        range_val = max_val - min_val
        perc = (value - min_val) / range_val if range_val != 0 else 0
        perc = max(0.0, min(1.0, perc))
        
        if counter_clockwise:
            angle_deg = end_angle_deg + (perc * extent_deg)
        else:
            angle_deg = start_angle_deg - (perc * extent_deg)
            
        angle_rad = math.radians(angle_deg)
        
        length = config_dict.get("length", 50.0) * config_dict.get("needle_scale", 1.0)
        width = config_dict.get("width", 2.0)
        tail = config_dict.get("tail", 0.0)
        style = config_dict.get("style", "line")
        
        end_x = cx + length * math.cos(angle_rad)
        end_y = cy - length * math.sin(angle_rad)
        
        if style == "line":
            return {"draw_type": "line", "coords": [cx, cy, end_x, end_y]}
        elif style == "polygon":
            # Simple wedge for polygon
            hw = width / 2
            left_rad = angle_rad + math.pi/2
            right_rad = angle_rad - math.pi/2
            p1x = cx + hw * math.cos(left_rad)
            p1y = cy - hw * math.sin(left_rad)
            p2x = cx + hw * math.cos(right_rad)
            p2y = cy - hw * math.sin(right_rad)
            
            tail_x = cx - tail * math.cos(angle_rad)
            tail_y = cy + tail * math.sin(angle_rad)
            return {"draw_type": "polygon", "coords": [tail_x, tail_y, p1x, p1y, end_x, end_y, p2x, p2y]}
            
        # Fallback for complex shapes to simple line
        return {"draw_type": "line", "coords": [cx, cy, end_x, end_y]}
