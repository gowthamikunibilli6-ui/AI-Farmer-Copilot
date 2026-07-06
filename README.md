# AI Farmer Copilot

## Problem Statement
Farmers often struggle to decide:

- Which crop to grow
- Fertilizer recommendations
- Weather conditions
- Market prices

## Solution
AI Farmer Copilot uses multiple AI agents to assist farmers.

## Architecture

![Architecture](architecture.png)

## Agents

### Weather Agent
Provides weather information.

### Agronomy Agent
Suggests suitable crops.

### Fertilizer Agent
Recommends fertilizers.

### Market Agent
Provides market price insights.

### Security Guard
Validates user inputs.

## Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Demo

Enter:
Andhra Pradesh

Output:

Crop: Rice
Weather: Sunny
Fertilizer: Urea
Market Price: ₹2200/quintal