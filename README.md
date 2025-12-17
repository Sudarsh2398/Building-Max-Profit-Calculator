Building Profit Calculator

A simple Streamlit web application that helps determine the maximum profit construction strategy based on limited time. The app evaluates different building types and computes the optimal combination using Dynamic Programming.

Features

Optimize building selection for maximum earnings

Supports multiple building types:

Theatre
Pub
Commercial Park

Clean and interactive Streamlit UI

Real-time profit calculation

Visual breakdown of:

Total earnings

Number of each building constructed

Time utilization

Tabular construction summary

Building Rules
Building	Build Time	Earning per Time Unit
Theatre	5 units	1500
Pub	4 units	1000
Commercial Park	10 units	2000
How It Works

The total available time is provided by the user

The system calculates:

When to construct each building

How much profit it generates after completion

A Dynamic Programming (DP) approach is used to ensure the maximum possible profit

Tech Stack

Python

Streamlit

Pandas

Installation
1. Clone the repository
git clone repo-url

2. Create virtual environment
python -m venv .venv
.venv\Scripts\activate   # Windows

3. Install dependencies
pip install streamlit pandas

Run the Application
streamlit run app.py

Usage

Enter total available time units

View:

Maximum earnings
Optimal building count
Time utilization
Analyze construction breakdown in table form
Algorithm Used
Dynamic Programming
Time Complexity: O(n × number_of_buildings)
Space Complexity: O(n)

Project Structure
.
├── app.py
├── README.md
└── requirements.txt

Author
Sai Sudharsan S G