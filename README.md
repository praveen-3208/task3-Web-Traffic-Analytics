\# Web Traffic Analytics Dashboard



\## Project Overview

Web Traffic Analytics is a data analytics project developed as part of the \*\*VirtualWorks Data Analytics Internship – Task 3\*\*.



The project analyzes website traffic data to understand visitor behavior, session activity, website engagement, and user navigation patterns.



An interactive dashboard is developed using Python and Streamlit to present the analysis through charts, metrics, and tables.



\## Objectives

\- Analyze total website page views.

\- Calculate total website sessions.

\- Measure average session duration.

\- Calculate website bounce rate.

\- Identify website drop-off points.

\- Understand user navigation journeys.

\- Analyze user engagement.

\- Provide business recommendations.



\## Technologies Used

\- Python

\- Pandas

\- Matplotlib

\- Streamlit

\- CSV Dataset



\## Project Structure



```text

Web-Traffic-Analytics/

│

├── charts/

├── data/

│   └── website\_traffic.csv

│

├── app.py

├── analysis.py

├── charts.py

├── requirements.txt

└── README.md

```



\## Features



\### 1. Page Views Analysis

Analyzes the number of views received by each website page.



\### 2. Session Analysis

Calculates total sessions and average session duration.



\### 3. Bounce Rate

Identifies sessions where visitors viewed only one page.



\### 4. Device Analysis

Analyzes website traffic from different devices.



\### 5. User Journey Analysis

Displays the sequence of pages visited during each session.



\### 6. Drop-off Analysis

Identifies the last recorded page in each session.



\### 7. Engagement Analysis

Classifies sessions into high and low engagement based on pages visited and session duration.



\### 8. Business Recommendations

Provides suggestions to improve website navigation, content, and user engagement.



\## Dataset Information



The dataset contains the following columns:



| Column | Description |

|---|---|

| date | Date of website activity |

| session\_id | Unique session identifier |

| page | Website page visited |

| duration | Time spent on the page |

| device | Device used by visitor |

| source | Traffic source |



\*\*Note:\*\* The dataset used in this project is simulated data.



\## Installation and Execution



\### Step 1: Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### Step 2: Open the project folder



```bash

cd Web-Traffic-Analytics

```



\### Step 3: Install dependencies



```bash

pip install -r requirements.txt

```



\### Step 4: Run the dashboard



```bash

streamlit run app.py

```



\### Step 5: Open in browser



```text

http://localhost:8501

```



\## Expected Outcomes



\- Understand website visitor behavior.

\- Identify popular website pages.

\- Measure website engagement.

\- Identify potential visitor exit points.

\- Understand user navigation patterns.

\- Generate data-driven business recommendations.



\## Internship Details



\*\*Internship:\*\* VirtualWorks Data Analytics Internship



\*\*Task:\*\* Task 3 – Web Traffic Analytics



\*\*Task ID:\*\* task3



\## Author



\*\*Praveen G.G.\*\*



GitHub: https://github.com/praveen-3208



\---



\*Developed as part of the VirtualWorks Data Analytics Internship.\*



