# Network Traffic Analysis Dashboard

## Overview

This project is a simple and interactive Network Traffic Analysis Dashboard built using Python and Streamlit.  
The dashboard analyzes network traffic behavior using the UNSW-NB15 dataset and provides visual insights into normal and abnormal network activities.

The goal of this project is to explore network traffic patterns, identify suspicious behavior, and present meaningful analytics in a clean and understandable way without using machine learning models.

---
## Dashboard Preview

### Main Dashboard
![Main Dashboard](screenshots/dashboard1.png)

---

### Traffic Analysis
![Traffic Analysis](screenshots/dashboard2.png)

---

### Interactive Filters
![Filters](screenshots/filter.png)

---

### Key Insights
![Insights](screenshots/insights.png)

---

## Project Objectives

- Analyze network traffic behavior
- Explore attack categories and abnormal traffic patterns
- Visualize protocol and service usage
- Identify high-volume and packet-intensive traffic
- Build an interactive dashboard for network monitoring

---

## Dataset

This project uses the **UNSW-NB15 Network Intrusion Dataset**, which contains realistic network traffic generated in a controlled cyber range environment.

The dataset includes:
- Normal traffic
- Exploit attacks
- DoS attacks
- Reconnaissance activity
- Fuzzers
- Backdoors
- Shellcode attacks
- Worms

Dataset source:

- UNSW Canberra Cyber
- Australian Defence Force Academy

---

## Technologies Used

- Python
- Pandas
- Matplotlib
- Streamlit

---

## Dashboard Features

### Traffic Overview
- Total network connections
- Attack ratio
- Most used protocol
- Maximum traffic volume

### Protocol Analysis
- Most used network protocols
- Traffic distribution across protocols

### Attack Analysis
- Distribution of attack categories
- Comparison between normal and abnormal traffic

### Traffic Behavior Analysis
- Average traffic volume by attack type
- Average connection duration
- Average packet activity

### Heavy Traffic Detection
- Top high-volume network connections
- Identification of suspicious traffic behavior

---

## Key Insights

- TCP dominates most network traffic connections.
- Exploit and DoS attacks generate the highest packet activity.
- High-volume traffic is strongly associated with abnormal behavior.
- Connection duration alone is not a strong indicator of malicious activity.
- Packet counts are highly correlated with traffic volume.

---

## Project Structure

```text
network-traffic-dashboard/
│
├── app.py
├── requirements.txt
├── README.md
│
└── data/
    └── UNSW_NB15_training-set.csv
```

---

## Installation

Clone the repository:

```bash
git clone <your-repository-link>
cd network-traffic-dashboard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Dashboard

Run the Streamlit application:

```bash
streamlit run app.py
```

The dashboard will open automatically in your browser.

---

## Example Analysis Performed

- Network traffic distribution analysis
- Protocol usage analysis
- Attack category comparison
- Traffic volume investigation
- Packet activity analysis
- Correlation analysis between network features

---

## Future Improvements

Possible future extensions for this project:

- Real-time traffic monitoring
- Interactive filtering and search
- Machine learning anomaly detection
- Time-series traffic analysis
- Deployment to cloud platforms

---

## Author

Master’s student in Informatik  
Specialization: Computational Intelligence & Data Analytics  
Background in Telecom & Network Engineering (Routing, Switching, 4G/5G)

---

## License

This project is intended for educational and portfolio purposes.
