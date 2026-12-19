# Swasthik_assit

A small, local personal-profile Q&A assistant. It uses the Qwen 2.5 1.5B SLM through Ollama and answers using facts in `profile_dataset.json`, which are included in `Modelfile`.

## Set up

1. Install and start [Ollama](https://ollama.com/download).
2. From this folder, download the base model and create the personalized model:

   ```powershell
   ollama pull qwen2.5:1.5b
   ollama create Swasthik_assit -f Modelfile
   ```

3. Start the chat:

   ```powershell
   .\.venv\Scripts\python.exe assistant.py
   ```

The assistant talks to Ollama on `http://127.0.0.1:11434`; no external API key or Python package is needed. Type `quit` or `exit` to leave.

## About personalization

This is a profile-grounded assistant, not a fine-tuned model: a resume and personal details are not enough to reliably train language-model weights. The structured profile dataset is `profile_dataset.json`; the local SLM receives the same facts and instructions in `Modelfile` to avoid making up missing details. When updating the profile, keep the facts in both files in sync and run the `ollama create` command again. The model is instructed to disclose birth date, contact details, social media IDs, and blood group only when specifically asked.
