# Mocka AI 🎨

A professional product mockup generator powered by Google's Gemini AI and built with Streamlit. Upload product images and automatically generate high-quality mockups in various styles for e-commerce, social media, and marketing purposes.

![Mocka AI Interface](resources/screen.png)

## Features

- **Multiple Mockup Styles**: 16+ predefined styles including:
  - Classic e-commerce (Studio White, Gradient Studio, Shadow Box)
  - Lifestyle and social media ready (Outdoor, Flatlay, Minimalist)
  - On-model presentations (In-hand, Casual hold, Over-shoulder)
  - Creative branding (Magazine ad, Splash effects, Seasonal themes)
  - Premium displays (Luxury, Retail shelf, 360 showcase)

- **AI-Powered Generation**: Uses Google Gemini 2.5 Flash Image Preview (nano banana) for intelligent prompt enhancement and professional mockup generation
- **Batch Processing**: Upload multiple product images at once
- **Interactive UI**: Modern, responsive web interface with custom styling
- **Workflow Automation**: Built with LangGraph for reliable processing pipeline

## Installation

### Prerequisites

- Python 3.13+
- Google API key with Gemini access

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd mocka-ai
```

2. Install dependencies using uv (recommended):
```bash
uv sync
```

Or with pip:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your Google API key:
```
GOOGLE_API_KEY=your_google_api_key_here
```

## Usage

### Running the Application

Start the Streamlit app:
```bash
streamlit run streamlit_app.py
```

The application will be available at `http://localhost:8501`

### Using the Interface

1. **Select a Mockup Style**: Choose from 16+ predefined styles in the dropdown
2. **Upload Product Images**: Support for JPG, PNG, BMP, TIFF formats
3. **Generate Mockups**: Click the generate button to create 3-4 mockup variations
4. **View Results**: Generated mockups will appear with download options

### API Usage

You can also use the underlying agent directly:

```python
from agent import mockup_agent
from PIL import Image

# Load your product images
images = [Image.open("product1.jpg"), Image.open("product2.jpg")]

# Generate mockups
result = mockup_agent.invoke({
    'images': images,
    'mockup_style': 'Studio White'
})

# Access the generated mockups
response = result['response']
```

## Architecture

The project uses an AI agent workflow built with LangGraph for reliable processing:

### AI Agent Pipeline

1. **Input Validation**: Validates uploaded images and mockup style selection
2. **Prompt Enhancement**: Uses Gemini 2.5 Flash to transform style descriptions into detailed, optimized image generation prompts
3. **Mockup Generation**: Leverages Gemini 2.5 Flash Image Preview (nano banana) to create multiple professional mockup variations
4. **Error Handling**: Graceful error handling with informative feedback

### Key Technologies

- **Google Gemini 2.5 Flash**: For intelligent prompt enhancement and text processing
- **Google Gemini 2.5 Flash Image Preview**: Advanced multimodal AI model for high-quality mockup generation
- **LangGraph**: Orchestrates the multi-step AI workflow with state management
- **StateGraph**: Manages data flow between validation, enhancement, and generation steps

### Workflow Diagram

![AI Agent Workflow](resources/workflow.png)

The diagram above shows the complete LangGraph workflow with conditional edges, error handling, and state management that powers Mocka AI's intelligent processing pipeline.

## Dependencies

Key libraries used:
- **Streamlit**: Web interface framework
- **Google GenAI**: AI model integration
- **LangGraph**: Workflow orchestration
- **PIL/Pillow**: Image processing
- **LangChain**: AI application framework

## Project Structure

```
mocka-ai/
├── agent.py              # AI agent workflow with LangGraph StateGraph
├── streamlit_app.py      # Web interface with Gemini integration
├── pyproject.toml        # Project configuration
├── .env.example          # Environment template
├── resources/
│   └── workflow.png      # LangGraph workflow diagram
└── README.md
```
