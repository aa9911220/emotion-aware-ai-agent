

# Emotion-Aware Retrieval Agent

An emotion-aware emotional support AI agent built with Retrieval-Augmented Generation (RAG), working memory, emotion detection, and skill routing.

This project was created for an Information Retrieval and AI Agents assignment.

---

# Features

* Emotion Detection
* Skill Routing
* Working Memory
* Retrieval-Augmented Generation (RAG)
* ChromaDB Vector Database
* Sentence Embedding Search
* Multi-turn Emotional Support Conversation
* LLM Integration using Berget AI API

---

# System Architecture

```text
User Input
    ↓
Emotion Detection
    ↓
Skill Routing
    ↓
Working Memory
    ↓
Retrieval System (ChromaDB)
    ↓
LLM Response
```

---

# How the System Works

The agent first analyzes the emotional state of the user using a lightweight rule-based emotion detection module.

Based on the detected emotion, the system selects a conversational skill strategy:

| Emotion    | Skill      |
| ---------- | ---------- |
| stress     | coping     |
| anxiety    | calming    |
| sadness    | validation |
| loneliness | connection |
| general    | support    |

The system then retrieves emotionally relevant support knowledge from a ChromaDB vector database using sentence embeddings.

Recent conversation history is stored as working memory and injected back into the prompt to maintain conversational context.

Finally, the combined context is sent to a Large Language Model through the Berget AI API.

---

# Technologies Used

* Python
* ChromaDB
* Sentence Transformers
* Berget AI API
* Retrieval-Augmented Generation (RAG)
* Vector Search
* Large Language Models (LLMs)

---

# Project Structure

```text
project/
│
├── agent.py
├── retrieval.py
├── build_db.py
├── main.py
├── support_knowledge.txt
├── requirements.txt
├── README.md
├── report.pdf
└── db/
```

---

# File Descriptions

## agent.py

Main AI agent logic.
Handles:

* emotion detection
* skill routing
* working memory
* LLM communication

## retrieval.py

Handles retrieval from ChromaDB using sentence embeddings.

## build_db.py

Builds the vector database from the emotional support knowledge base.

## main.py

CLI chat interface for interacting with the agent.

## support_knowledge.txt

Knowledge base used for retrieval.
Contains emotional support strategies and coping suggestions.

---

# Installation

## 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/emotion-aware-retrieval-agent.git
```

## 2. Move into the project folder

```bash
cd emotion-aware-retrieval-agent
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

# API Setup

This project uses the Berget AI API.

Set your API key before running the project.

## Windows PowerShell

```powershell
$env:BERGET_API_KEY="YOUR_API_KEY"
```

## macOS / Linux

```bash
export BERGET_API_KEY="YOUR_API_KEY"
```

---

# Build the Vector Database

Run:

```bash
python build_db.py
```

This creates the ChromaDB vector database inside the `db/` folder.

---

# Run the Agent

```bash
python main.py
```

---

# Example Conversation

```text
You: I feel stressed and overwhelmed.

Bot: I'm really sorry you're feeling this way. It may help to take things one step at a time and allow yourself short breaks throughout the day. Remember that your feelings are valid, and you do not have to handle everything alone.
```

---

# Information Retrieval Components

This project focuses on retrieval-enhanced conversational AI.

The retrieval pipeline includes:

1. Sentence embedding generation
2. Vector similarity search
3. Context injection into prompts
4. Emotion-aware retrieval usage

The project demonstrates how Information Retrieval techniques can improve contextual understanding in AI agents.

---

# AI Agent Components

The system includes several agent-oriented components:

## Working Memory

Stores recent conversation history for multi-turn dialogue continuity.

## Emotion Detection

Detects user emotional state using rule-based classification.

## Skill Routing

Selects different conversational strategies depending on emotion.

## Retrieval System

Retrieves emotionally relevant support knowledge from a vector database.

---

# Reflection

One important insight from this project was learning that AI agents require more than language generation alone.

Working memory, retrieval systems, and skill routing all contribute to more context-aware and reliable interactions.

AI coding tools accelerated development significantly, but understanding the architecture and debugging process remained essential.

---

# Video Demo

Add your video link here.

```text
VIDEO_LINK_HERE
```

---

# Report

The report for this assignment is included in the repository as:

```text
report.pdf
```

---

# License

This project was created for educational purposes.
