# Binance Futures Trading Bot

## Overview

This project is a simplified Python trading bot that places Market and Limit orders on the Binance Futures environment using a command-line interface.

The application demonstrates structured code design, logging, input validation, and error handling.

## Features

- Place MARKET and LIMIT orders
- Support BUY and SELL sides
- Command-line interface (CLI)
- Input validation
- Structured logging
- Exception handling
- Modular project structure

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
└── trading_bot.log

## Setup Instructions

1. Install dependencies:

pip install -r requirements.txt

2. Configure environment variables:

Create a `.env` file and add:

API_KEY=your_api_key
API_SECRET=your_secret_key

## How to Run

### MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000

## Logging

All API requests, responses, and errors are logged to:

trading_bot.log

## Assumptions

- Using Binance demo/test environment
- Quantity values follow exchange minimum limits
- Logging is configured using Python logging module