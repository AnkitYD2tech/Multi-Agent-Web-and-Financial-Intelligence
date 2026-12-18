# 💰 Financial AI Agent

## 📌 Project Overview

The **Financial AI Agent** is an AI-powered multi-agent application developed using Python and NVIDIA's Gemma model. It combines web search capabilities and financial data analysis to provide useful insights about companies and the stock market.

The project uses two specialized AI agents:

- **Web Search Agent:** Searches the internet for the latest financial information and company news using DuckDuckGo.
- **Finance AI Agent:** Retrieves stock prices, analyst recommendations, and company financial news using Yahoo Finance tools.

Both agents work together through a Multi-Agent AI system to generate structured, informative responses with source references.

## 🚀 Features

- AI-powered financial analysis.
- Real-time stock price information through Yahoo Finance tools.
- Analyst recommendations for companies.
- Latest company and stock market news.
- Web search integration using DuckDuckGo.
- Multi-agent collaboration.
- Structured responses using Markdown tables.
- Source references for financial information.

## 🛠️ Technologies Used

- Python
- NVIDIA AI / Gemma 3n
- Phidata (Phi)
- DuckDuckGo Search
- Yahoo Finance Tools
- Python-dotenv

## 📂 Project Structure

```text
Financial-AI-Agent/
│
├── financial_agent.py
├── requirement.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Financial-AI-Agent.git
```

### 2. Navigate to the project directory

```bash
cd Financial-AI-Agent
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirement.txt
```

### 5. Configure NVIDIA API Key

Create a `.env` file in the project directory:

```env
NVIDIA_API_KEY=your_nvidia_api_key
```

Make sure the application loads the API key from the environment instead of storing it directly in the Python source code.

### 6. Run the application

```bash
python financial_agent.py
```

## 💡 Example Usage

The project includes an example query:

```python
multi_ai_agent.print_response(
    "Summarize analyst recommendations and share the latest news for Tesla",
    stream=True
)
```

The AI agents collaborate to retrieve financial information and generate a response containing analyst recommendations, company news, and relevant sources.

## 🔮 Future Improvements

- Add stock price prediction capabilities.
- Develop an interactive financial dashboard.
- Support multiple companies and stock market analysis.
- Integrate additional financial data sources.
- Add portfolio tracking and investment analysis.
- Develop a web interface using Streamlit or FastAPI.

## 👨‍💻 Author

**Ankit Kumar**

Integrated B.Tech + M.Tech in Computer Science and Engineering  
Machine Learning & Data Science

## 📄 License

This project is open-source and available for educational and research purposes.
