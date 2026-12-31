\# Hotel Booking Dashboard



\## Install

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt



\## Run

python -m streamlit run app.py



\## Dataset

Hotel Booking Demand (Kaggle)

Link: https://www.kaggle.com/jessemostipak/hotel-booking-demand

License: CC BY 4.0 (Attribution 4.0 International)



\## Data cleaning

\- Removed identical rows (assumed duplicates, as there is no booking ID)

\- Filled missing values in children, country, agent and company

\- Replaced Undefined meal with SC

\- Removed rows with 0 guests or invalid price

\- Added arrival\_date, total\_guests and total\_nights



\## Main insights

1\. City Hotel has a higher average daily rate (111.2) than Resort Hotel (99.1).

2\. Prices are seasonal: they peak in August every year (about 169 in August 2017) and are much lower in winter (about 59 in November 2015).

3\. Online travel agents (Online TA) are the biggest source of bookings, with about 51,000 bookings (nearly 60%), far ahead of Offline TA/TO and Direct.

