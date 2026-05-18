name: Daily Stock Screener Cron

on:
  schedule:
    # 11:00 PM UTC is exactly 7:00 AM Singapore Time (SGT) next day
    - cron: '0 23 * * *'
  workflow_dispatch: # Allows you to trigger it manually from GitHub UI to test

jobs:
  run-screener:
    runs-on: ubuntu-latest

    steps:
    - name: Checkout Repository Code
      uses: actions/checkout@v4

    - name: Set up Python
      uses: actions/setup-python@v5
      with:
        python-python: '3.10'

    - name: Install Dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt

    - name: Run Screener Script
      env:
        SENDER_EMAIL: ${{ secrets.SENDER_EMAIL }}
        SENDER_PASSWORD: ${{ secrets.SENDER_PASSWORD }}
      run: python main.py