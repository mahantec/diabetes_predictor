#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
if [[ ! -f "diabetes_predictor.py" || ! -f "diabetes_model.joblib" || ! -f "requirements.txt" ]]; then
  printf '%s\n' 'یکی از فایل‌های برنامه، مدل یا requirements.txt در این پوشه پیدا نشد.'
  read -r -p 'برای بستن Enter بزنید: '
  exit 1
fi
if command -v python3 >/dev/null 2>&1; then
  PYTHON=python3
elif command -v python >/dev/null 2>&1; then
  PYTHON=python
else
  printf '%s\n' 'Python 3.10 یا جدیدتر نصب نیست.'
  read -r -p 'برای بستن Enter بزنید: '
  exit 1
fi
if [[ ! -x ".venv/bin/python" ]]; then
  "$PYTHON" -m venv .venv || {
    printf '%s\n' 'ساخت محیط پایتون ناموفق بود. در بعضی لینوکس‌ها بستهٔ python3-venv لازم است.'
    read -r -p 'برای بستن Enter بزنید: '
    exit 1
  }
fi
if ! ".venv/bin/python" -c 'import numpy, pandas, sklearn, joblib; assert sklearn.__version__ == "1.9.1"' >/dev/null 2>&1; then
  printf '%s\n' 'در حال نصب کتابخانه‌های لازم؛ اجرای اول ممکن است چند دقیقه طول بکشد.'
  ".venv/bin/python" -m pip install -r requirements.txt || {
    printf '%s\n' 'نصب کتابخانه‌ها ناموفق بود. اتصال اینترنت را بررسی و دوباره اجرا کنید.'
    read -r -p 'برای بستن Enter بزنید: '
    exit 1
  }
fi
if ! ".venv/bin/python" -c 'import tkinter' >/dev/null 2>&1; then
  printf '%s\n' 'Tkinter روی این سیستم نصب نیست. آن را با مدیر بستهٔ سیستم نصب کنید.'
  read -r -p 'برای بستن Enter بزنید: '
  exit 1
fi
exec ".venv/bin/python" "diabetes_predictor.py"
