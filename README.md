# CrewAI Blog Generator 📝

An intelligent blog generation system using CrewAI that searches YouTube videos and creates comprehensive blog posts automatically.

## 🎯 Features

- **Automated Research**: Searches YouTube for relevant video content
- **Intelligent Analysis**: Extracts key concepts and insights from videos
- **Blog Generation**: Creates well-structured, engaging blog posts
- **AI-Powered Agents**: Uses GPT-4 for intelligent content creation
- **Sequential Processing**: Research → Write workflow

## 🛠️ Tech Stack

- **CrewAI**: Multi-agent AI framework
- **OpenAI GPT-4**: Language model for agents
- **Python 3.x**: Programming language
- **YouTube Tools**: Video search and content extraction

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key
- pip package manager

## 🚀 Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd crewAI
```

2. **Create virtual environment**
```bash
python -m venv venv
```

3. **Activate virtual environment**

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Set up environment variables**

Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

## 📁 Project Structure

```
crewAI/
│
├── agents.py           # Agent definitions (researcher, writer)
├── tasks.py            # Task definitions (research, write)
├── tools.py            # YouTube search tool configuration
├── crew.py             # Main crew orchestration
├── .env                # Environment variables (not committed)
├── requirements.txt    # Project dependencies
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## 🎮 Usage

Run the blog generator:

```bash
python crew.py
```

The script will:
1. Search YouTube for videos on the specified topic
2. Analyze and extract key information
3. Generate a blog post
4. Save output to `new-blog-post.md`

### Customize the Topic

Edit `crew.py` to change the blog topic:

```python
result = crew.kickoff(inputs={'topic': 'Your Topic Here'})
```

## 🤖 Agents

### Blog Researcher
- **Role**: YouTube Video Content Researcher
- **Goal**: Find and analyze relevant video content
- **Tools**: YouTube Video Search
- **Features**: Memory enabled, can delegate tasks

### Blog Writer
- **Role**: Tech Content Writer
- **Goal**: Create engaging blog posts from research
- **Tools**: YouTube Video Search
- **Features**: Memory enabled, focused execution

## 📝 Output

The generated blog post is saved as `new-blog-post.md` in the project directory with:
- Engaging title
- Clear introduction
- Well-organized sections
- Practical examples
- Strong conclusion
- Markdown formatting

## ⚙️ Configuration

### Modify Agent Behavior

Edit `agents.py` to customize:
- Agent roles and goals
- Backstories
- Tool assignments
- Delegation settings

### Modify Tasks

Edit `tasks.py` to customize:
- Task descriptions
- Expected outputs
- Context passing
- Output formats

### Change AI Model

Edit `agents.py`:
```python
os.environ["OPENAI_MODEL_NAME"] = "gpt-4-0125-preview"  # or other models
```

## 🐛 Troubleshooting

### ChromaDB Memory Error
If you encounter ChromaDB errors, disable memory in `crew.py`:
```python
memory=False,
cache=False,
```

### YouTube Channel Not Found
Use `YoutubeVideoSearchTool()` instead of channel-specific search:
```python
from crewai_tools import YoutubeVideoSearchTool
yt_tool = YoutubeVideoSearchTool()
```

### API Rate Limits
Adjust the rate limit in `crew.py`:
```python
max_rpm=50,  # Reduce from 100
```

## 📦 Dependencies

Key packages:
- `crewai` - Multi-agent framework
- `crewai-tools` - YouTube search tools
- `openai` - GPT-4 integration
- `python-dotenv` - Environment variable management
- `langchain` - LLM framework

See `requirements.txt` for complete list.


**Happy Blogging! 🚀**