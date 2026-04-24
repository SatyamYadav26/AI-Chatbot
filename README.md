# AutoStream AI Agent

## Overview

This project is a conversational AI agent that converts user interactions into qualified leads using intent detection, RAG, and tool execution.

## Features

* Intent detection (greeting, inquiry, high-intent)
* RAG-based responses using local knowledge base
* Lead capture workflow
* Stateful conversation memory

## Tech Stack

* Python
* LangChain
* OpenAI GPT-4o-mini

## How to Run

1. Install dependencies
2. Add API key in `.env`
3. Run `python app.py`

## Architecture

The agent uses rule-based intent detection and a simple RAG pipeline using a JSON knowledge base. Conversation state is maintained using a dictionary to track lead collection stages. Tool execution is triggered only after all required fields are collected.

## WhatsApp Integration

The agent can be integrated with WhatsApp using Twilio API. Incoming messages trigger a webhook, which passes user input to the agent and returns responses back via Twilio.
