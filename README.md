# AutoStream AI Agent

## Project Description
This project is a conversational AI agent that converts user interactions into business leads. It detects user intent, provides pricing information using a local knowledge base, and captures leads.

## Features
- Intent Detection
- RAG-based Knowledge Retrieval
- Lead Capture System

## How to Run
pip install -r requirements.txt  
python app.py

## Architecture
The project uses a modular structure. Intent detection is handled using rule-based logic. Data is stored in a JSON file and retrieved when needed. User data is stored in memory and used to trigger lead capture.

## WhatsApp Integration
This system can be integrated with WhatsApp using APIs like Twilio, where messages are received via webhooks and processed by the agent.
