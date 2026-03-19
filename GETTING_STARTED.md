# InterviewHelperAI - Getting Started Guide

## Quick Start

### 1. Installation

```bash
# Clone repository
git clone <repository-url>
cd interviewco

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Keys

```bash
# Copy example config
cp .env.example .env

# Edit .env and add your API keys:
# - OPENAI_API_KEY (get from https://platform.openai.com/api-keys)
# - Or GOOGLE_API_KEY for Google Gemini
# - Or ANTHROPIC_API_KEY for Claude
```

### 3. Run Application

```bash
# Start CLI interface
python run.py

# Commands:
# > start           - Start listening
# > stop            - Stop listening
# > status          - Show status
# > language        - Change language
# > settings        - Show settings
# > stealth         - Toggle stealth mode
# > history         - Show conversation
# > exit            - Exit app
```

## Features

### Real-Time Listening
- **Audio Capture**: Captures interview audio automatically
- **Transcription**: Converts speech to text in real-time
- **Voice Detection**: Automatically detects when questions are asked

### AI Response Generation
- **Multi-Provider**: OpenAI GPT-4, Google Gemini, Claude
- **Fast Responses**: < 1 second response time
- **Context Aware**: Uses resume and interview context for personalized answers

### Screen Analysis
- **Problem Detection**: Identifies LeetCode, HackerRank problems on screen
- **OCR**: Reads problem statements automatically
- **Code Solutions**: Generates code solutions with explanations

### Stealth Mode
- **Undetectable**: Hides from screen sharing and Task Manager
- **Low Profile**: Minimal CPU and memory usage
- **Invisible Input**: Masks keyboard and mouse activity

### Language Support
- **52 Languages**: English, Spanish, French, German, Japanese, Chinese, and 46 more
- **Multilingual**: Responds in any supported language
- **Translation**: Real-time translation of questions and answers

### Conversation Management
- **History**: Keeps track of interview questions and answers
- **Context**: Uses conversation history for better responses
- **Export**: Save conversation transcripts

## Architecture

```
┌─────────────────────────────────────────┐
│        Interview Audio Input             │
└────────────┬────────────────────────────┘
             │
┌────────────▼──────────────────────────┐
│     Audio Capture & Processing         │
│  - Voice Activity Detection            │
│  - Noise Reduction                     │
└────────────┬──────────────────────────┘
             │
┌────────────▼──────────────────────────┐
│    Speech-to-Text (Transcription)      │
│  - OpenAI Whisper                      │
│  - Google Speech-to-Text               │
└────────────┬──────────────────────────┘
             │
        ┌────┴────┬─────────────────┐
        │          │                 │
    ┌───▼──┐   ┌──▼────┐  ┌────────▼──┐
    │  NLP │   │Screen │  │Conversation
    │Check │   │Capture│  │Manager
    └───┬──┘   └──┬────┘  └────────┬──┘
        │         │                 │
        └────┬────┴─────────────────┘
             │
┌────────────▼──────────────────────────┐
│      AI Response Engine                 │
│  - Context Building                    │
│  - Prompt Generation                   │
│  - LLM API Calls                       │
└────────────┬──────────────────────────┘
             │
┌────────────▼──────────────────────────┐
│    UI Overlay & Display                │
│  - Real-time Response Display          │
│  - Conversation History                │
└────────────┬──────────────────────────┘
             │
        ┌────▼────────────────┐
        │ Stealth Mode Manager │
        │ - Process Hiding     │
        │ - Input Masking      │
        │ - Screen Share Hide  │
        └─────────────────────┘
```

## API Providers

### OpenAI (Recommended)
- **Model**: GPT-4 (or GPT-3.5-turbo for faster responses)
- **Cost**: ~$0.03 per response
- **Speed**: < 1 second
- **Quality**: Best quality

Setup:
```bash
# Get key from https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4
```

### Google Gemini
- **Model**: Gemini Pro
- **Cost**: Free tier available
- **Speed**: < 1 second
- **Quality**: Very good

Setup:
```bash
GOOGLE_API_KEY=...
GOOGLE_PROJECT_ID=...
```

### Anthropic Claude
- **Model**: Claude 3 Opus
- **Cost**: Varies
- **Speed**: < 1.5 seconds
- **Quality**: Excellent

Setup:
```bash
ANTHROPIC_API_KEY=...
```

### Local Ollama
- **Model**: Neural Chat (free, runs locally)
- **Cost**: Free
- **Speed**: 2-5 seconds (depends on hardware)
- **Quality**: Good

Setup:
```bash
# Install Ollama from https://ollama.ai
ollama run neural-chat
# Then set AI_PROVIDER=ollama
```

## Customization

### Change Response Tone

Edit `.env`:
```
RESPONSE_TONE=formal      # Professional, formal responses
RESPONSE_TONE=casual      # Casual, conversational
RESPONSE_TONE=technical   # Detailed technical explanations
RESPONSE_TONE=beginner_friendly  # Simple explanations
```

### Change UI Position

```
UI_POSITION=top-left       # Top-left corner
UI_POSITION=top-right      # Top-right corner
UI_POSITION=bottom-left    # Bottom-left corner
UI_POSITION=bottom-right   # Bottom-right corner (default)
```

### Adjust Settings

Edit `src/config/settings.py`:
```python
# Response timeout (seconds)
RESPONSE_TIMEOUT = 5

# Max response length (characters)
MAX_RESPONSE_LENGTH = 500

# UI opacity (0-1)
UI_OPACITY = 0.9

# Dark mode
DARK_MODE = True
```

## Usage Examples

### Example 1: Technical Interview

```
> start
🎤 Starting interview assistant...
✓ Assistant started. Listening for interview questions...

[Interviewer asks]: "Explain the difference between let, const, and var in JavaScript"

[Assistant shows response]:
"In JavaScript, var is function-scoped and hoisted, let is block-scoped and
not hoisted to the value, and const is block-scoped and creates immutable
bindings. For modern JavaScript, use const by default, let when reassignment
is needed, and avoid var."
```

### Example 2: System Design Interview

```
> language
🌐 AVAILABLE LANGUAGES:
   ... [select your language]

> start

[Interviewer]: "Design a URL shortener like bit.ly"

[System detects problem on screen]
[Assistant provides architecture with:
 - Database schema
 - API design
 - Scaling considerations
 - Tradeoffs discussion]
```

### Example 3: Coding Interview

```
> start

[Screen shows LeetCode problem]
[Assistant detects: "Two Sum" problem]

[Assistant provides:
 - Problem explanation
 - Multiple solution approaches
 - Time/space complexity
 - Code solution]
```

## Troubleshooting

### Audio not capturing
```
> status
# Check if microphone is properly detected
# Verify audio permissions in system settings
# Test with different audio input device
```

### Transcription errors
```
# Try different language setting
> language
# Select correct language

# Check audio quality
# Ensure clear audio input
```

### Slow responses
```
# Try faster provider (GPT-3.5 instead of GPT-4)
> provider
# Select OpenAI
# Edit .env: OPENAI_MODEL=gpt-3.5-turbo

# Or use local Ollama for faster responses
```

### Stealth mode not working
```
# Windows: Run as administrator
# Linux/Mac: Check permissions
# Verify stealth settings in .env

STEALTH_MODE=true
HIDE_TASK_MANAGER=true
HIDE_MOUSE=true
HIDE_KEYBOARD=true
```

## Performance Tips

1. **Faster Responses**: Use GPT-3.5-turbo instead of GPT-4
2. **Lower Cost**: Use Google Gemini or local Ollama
3. **Better Quality**: Use GPT-4 or Claude
4. **Offline**: Use local Ollama model
5. **Memory**: Enable CACHE_ENABLED=true

## Security & Privacy

- All conversations can be stored locally
- API keys are encrypted in .env
- Option to disable history storage
- GDPR compliant data handling
- Open source for security audit

## Limitations & Ethics

⚠️ **Important Legal Notice**:

This tool should be used ethically and responsibly:
1. Check interview platform terms of service
2. Some platforms detect assistance tools
3. Use for learning and preparation only
4. Comply with local laws and regulations
5. Respect interview protocols

The developers are not responsible for:
- Misuse or unethical use
- Consequences of platform terms violations
- Bans or legal consequences
- Ethical concerns

## Contributing

Contributions welcome! Please:
1. Fork repository
2. Create feature branch
3. Submit pull request with tests
4. Follow code style (black, flake8)

## Support

- **Email**: support@interviewhelperai.com
- **GitHub**: Report issues and feature requests
- **Discord**: Community support

## License

MIT License - See LICENSE file

## Disclaimer

This software is provided "as is" for educational purposes. Users are solely
responsible for ethical use and compliance with applicable laws and platform
terms of service.

---

**Happy interviewing! May your next interview go smoothly.** 🚀
