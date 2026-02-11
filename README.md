# Resume Screener

An AI-powered resume screening tool that evaluates resumes against job descriptions using OpenAI or Google GenAI.

## Features

- Screen multiple resumes against a job description
- Supports both OpenAI (GPT-4o-mini) and Google GenAI (Gemini 2.0 Flash)
- Outputs structured JSON responses and Excel summary
- Configurable via YAML configuration file

## Project Structure

```
resume-screener/
├── main.py                 # Entry point
├── config.yaml             # Configuration file
├── requirements.txt        # Python dependencies
├── data/
│   ├── resumes/            # Input resume files (.txt)
│   └── job_description/    # Job description files (.txt)
├── src/
│   ├── config_reader.py    # Configuration loader
│   ├── data_loader.py      # Resume and JD data loading
│   ├── exceptions.py       # Custom exceptions
│   ├── llm_call.py         # OpenAI and Google GenAI API calls
│   ├── pipeline.py         # Main screening pipeline
│   ├── schema.py           # Pydantic schema for LLM response
│   └── utils.py            # Utility functions
└── output/                 # Generated output files
```

## Setup Instructions

### Prerequisites

- Python 3.10+ (recommended: Python 3.12 or 3.13)

### 1. Create Virtual Environment

```bash
python3 -m venv venv
```

### 2. Activate Virtual Environment

```bash
# macOS/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Environment Variables

```bash
# For OpenAI (if client: 'openai')
export OPENAI_API_KEY="your-openai-api-key"

# For Google GenAI (if client: 'genai')
export GOOGLE_API_KEY="your-google-api-key"
```

On Windows, use `set` instead of `export`:

```cmd
set OPENAI_API_KEY=your-openai-api-key
set GOOGLE_API_KEY=your-google-api-key
```

### 5. Configure the Project

Edit `config.yaml` to set:
- Input paths for resumes and job descriptions
- Output path
- LLM model and parameters
- Project name and run number(you can update `run` to get output for each run)

### 6. Run the Project

```bash
python main.py
```

## Output

The pipeline generates:
- Individual JSON files for each resume in `output/<project_name>_run_<run>/llm_response/`
- An Excel summary file `resume_screening_results.xlsx` in the output folder

## Switching Between LLM Providers

By default, the pipeline uses Google GenAI. To switch to OpenAI, edit `config.yaml` and change:

```python
client: 'openai'
```