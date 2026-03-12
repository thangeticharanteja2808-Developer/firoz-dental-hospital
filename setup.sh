#!/bin/bash
echo "======================================"
echo " Firoz Dental Hospital - Setup Script"
echo "======================================"

pip install -r requirements.txt

python manage.py migrate

python manage.py loaddata clinic/fixtures/initial_data.json

echo ""
echo "Creating superuser..."
python manage.py createsuperuser

python manage.py collectstatic --noinput

echo ""
echo "======================================"
echo " Setup Complete!"
echo " Run: python manage.py runserver"
echo " Admin: http://127.0.0.1:8000/admin/"
echo "======================================"
