# 🚀 Ollama Setup Guide

Your RAG Chatbot now uses **Ollama** instead of OpenAI. Ollama is a free, local LLM that runs on your machine.

## ✅ Quick Setup (5 minutes)

### Step 1: Download Ollama
- Visit: https://ollama.ai
- Download for **Windows**
- Install like any other application

### Step 2: Start Ollama
1. Open the Ollama app (it runs in the background)
2. You should see the Ollama icon in your taskbar

### Step 3: Download a Model
Open **Command Prompt** or **PowerShell** and run:

```bash
ollama pull mistral
```

This downloads the Mistral model (~4GB). Other options:
- `ollama pull neural-chat` (faster, good quality)
- `ollama pull llama2` (slower, very good quality)
- `ollama pull orca-mini` (smallest)

### Step 4: Verify Ollama is Running
```bash
curl http://localhost:11434
```

You should see a response (not an error).

### Step 5: Run the Chatbot
```powershell
streamlit run app.py
```

Open your browser to **http://localhost:8501** and start asking questions!

---

## 📊 Model Comparison

| Model | Size | Speed | Quality | Best For |
|-------|------|-------|---------|----------|
| **mistral** | 4.1GB | ⚡⚡⚡ Fast | ⭐⭐⭐⭐ Excellent | **Recommended** |
| neural-chat | 3.8GB | ⚡⚡⚡⚡ Very Fast | ⭐⭐⭐ Good | Quick responses |
| llama2 | 3.8GB | ⚡⚡ Slow | ⭐⭐⭐⭐⭐ Best | Accurate, slow |
| orca-mini | 1.8GB | ⚡⚡⚡⚡⚡ Instant | ⭐⭐⭐ Good | Low RAM |

---

## ❌ Troubleshooting

### "Connection refused" Error
- **Problem**: Ollama is not running
- **Solution**: 
  ```bash
  ollama serve
  ```
  Use this if Ollama app doesn't start automatically, or keep the app open in background

### Slow Responses
- **Problem**: Your CPU is being maxed out
- **Solution**: Use a smaller model:
  ```bash
  ollama pull orca-mini
  ```
  Then edit `utils/rag_pipeline.py` line 23 to change `model="mistral"` to `model="orca-mini"`

### "Model not found"
- **Problem**: Model wasn't downloaded
- **Solution**: 
  ```bash
  ollama pull mistral
  ```

### Very Poor Answers
- **Problem**: Model quality vs question complexity
- **Solution**: Use a better model:
  ```bash
  ollama pull llama2
  ```
  Edit `utils/rag_pipeline.py` line 23 to: `model="llama2"`

---

## 🔧 Advanced: Switch Models

To use a different model, edit [utils/rag_pipeline.py](utils/rag_pipeline.py) line 23:

**Current (Mistral):**
```python
llm = Ollama(
    model="mistral",
    temperature=0,
    base_url="http://localhost:11434"
)
```

**Change to Llama2:**
```python
llm = Ollama(
    model="llama2",
    temperature=0,
    base_url="http://localhost:11434"
)
```

Then restart Streamlit.

---

## ⚙️ System Requirements

- **RAM**: 8GB minimum (16GB recommended)
- **Disk**: ~4GB per model
- **CPU**: Any modern processor (runs on CPU, GPU support optional)

---

## 🎯 Next Steps

1. ✅ Install Ollama
2. ✅ Pull a model (`ollama pull mistral`)
3. ✅ Run the app (`streamlit run app.py`)
4. ✅ Ask medical imaging questions!

Happy chatting! 💬
