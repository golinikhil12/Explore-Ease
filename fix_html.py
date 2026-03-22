import sys
import os

file_path = os.path.join(r'c:\Users\golin\OneDrive\Desktop\ExploreEase', 'templates', 'result.html')

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Normalize line endings to avoid issues with replace
old_div = '''<div class="alert-banner alert-{{ alert.type }} glass-card"
                style="padding: 15px; border-left: 5px solid {% if alert.type == 'warning' %}#ff9800{% elif alert.type == 'info' %}#2196f3{% else %}#4caf50{% endif %}; display: flex; align-items: center; justify-content: space-between;">'''
old_icon = '''<i class="fas {% if alert.type == 'warning' %}fa-exclamation-triangle{% elif alert.type == 'info' %}fa-info-circle{% else %}fa-check-circle{% endif %}"
                        style="margin-right: 10px; font-size: 1.2rem; color: {% if alert.type == 'warning' %}#ff9800{% elif alert.type == 'info' %}#2196f3{% else %}#4caf50{% endif %};"></i>'''

old_div_cr = old_div.replace('\n', '\r\n')
old_icon_cr = old_icon.replace('\n', '\r\n')

new_div = '''{% set alert_color = '#4caf50' %}
            {% set alert_icon = 'fa-check-circle' %}
            {% if alert.type == 'warning' %}
                {% set alert_color = '#ff9800' %}
                {% set alert_icon = 'fa-exclamation-triangle' %}
            {% elif alert.type == 'info' %}
                {% set alert_color = '#2196f3' %}
                {% set alert_icon = 'fa-info-circle' %}
            {% endif %}
            <div class="alert-banner alert-{{ alert.type }} glass-card"
                style="padding: 15px; border-left: 5px solid {{ alert_color }}; display: flex; align-items: center; justify-content: space-between;">'''

new_icon = '''<i class="fas {{ alert_icon }}"
                        style="margin-right: 10px; font-size: 1.2rem; color: {{ alert_color }};"></i>'''

if old_div in content:
    content = content.replace(old_div, new_div)
    content = content.replace(old_icon, new_icon)
elif old_div_cr in content:
    content = content.replace(old_div_cr, new_div.replace('\n', '\r\n'))
    content = content.replace(old_icon_cr, new_icon.replace('\n', '\r\n'))
else:
    print("Could not find targets")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('Done')
