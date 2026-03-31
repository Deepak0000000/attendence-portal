# Attendence/__init__.py
"""
Attendence package initializer.
"""
from .student import show_student_panel
from .analytics import show_analytics_panel
from .admin import show_admin_panel
import logging
logging.captureWarnings(True)
