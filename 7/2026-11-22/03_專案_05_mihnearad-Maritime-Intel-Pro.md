# GitHub 專案 05：mihnearad/Maritime-Intel-Pro

- 日期：2026-11-22
- URL：https://github.com/mihnearad/Maritime-Intel-Pro
- 描述：The Equasis Data Fetcher is a Streamlit-based web application designed to retrieve and analyze maritime vessel information from the Equasis database. It offers functionalities for fetching detailed information about vessels and entire fleets, and it provides an interface for querying this data using natural language questions powered by OpenAI.
- Stars：10  |  Forks：1  |  Language：Python
- License：
- Topics：equasis, maritime, python, scraping-websites
- 更新時間：2026-04-15T14:08:42+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：6/10 [implementation_signals, stale_backfill]

## 在做什麼
The Equasis Data Fetcher is a Streamlit-based web application designed to retrieve and analyze maritime vessel information from the Equasis database. It offers functionalities for fetching detailed information about vessels and entire fleets, and it provides an interface for querying this data using natural language questions powered by OpenAI.
Maritime Intel Pro is a Streamlit-based web application designed to retrieve and analyze maritime vessel information from the Equasis database. It offers functionalities for fetching detailed information about vessels and entire fleets, and it provides an interface for querying this data using natural language questions powered by OpenAI.
- **Vessel Info**: Fetch detailed information about a specific vessel using its IMO number.
- **Data Query**: Leverage OpenAI's GPT-3.5 to ask questions directly about the fetched fleet data.

主要語言：Python；Topics：equasis, maritime, python, scraping-websites；Stars：10

## 技術
- **Vessel Info**: Fetch detailed information about a specific vessel using its IMO number.
- **Fleet Info**: Retrieve and display fleet information for a specified company identifier.
- **Data Query**: Leverage OpenAI's GPT-3.5 to ask questions directly about the fetched fleet data.

## 架構
Maritime Intel Pro is a Streamlit-based web application designed to retrieve and analyze maritime vessel information from the Equasis database. It offers functionalities for fetching detailed information about vessels and entire fleets, and it provides an interface for querying this data using natural language questions powered by OpenAI.

## README 摘錄（節選）
```text
# Maritime Intel Pro
Maritime Intel Pro is a Streamlit-based web application designed to retrieve and analyze maritime vessel information from the Equasis database. It offers functionalities for fetching detailed information about vessels and entire fleets, and it provides an interface for querying this data using natural language questions powered by OpenAI.
At the moment it's only querying data from: equasis.org
## Features
- **Vessel Info**: Fetch detailed information about a specific vessel using its IMO number.
- **Fleet Info**: Retrieve and display fleet information for a specified company identifier.
- **Data Query**: Leverage OpenAI's GPT-3.5 to ask questions directly about the fetched fleet data.
## Setup and Installation
1. **Clone the Repository**
[code block omitted]
2. **Create and Activate a Virtual Environment** (optional but recommended):
[code block omitted]
3. **Install Requirements**
[code block omitted]
4. **Set Up Environment Variables**
- You need to set the `OPENAI_API_KEY` in your environment to interact with OpenAI's API (required for data querying). You can do this by setting the environment variable directly or by using a `.env` file:
[code block omitted]
5. **Run the Streamlit Application**
[code block omitted]
## Usage
- Navigate to the URL provided by Streamlit after running the application.
- Use the sidebar to select the type of query you wish to perform.
- For **Fleet Info** and **Vessel Info**, input the required identifiers and click the corresponding fetch button.
- For **Data Query**, after fetching the fleet info, type your query into the input field and press "Execute Query" to see the results.
## Contributing
Contributions to this project are welcome. Please ensure that you update tests as appropriate and adhere to the existing coding style.
## License
This project is licensed under the MIT License.
```
