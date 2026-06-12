# Binance Futures Testnet Trading Bot

## Objective

A Python CLI application that places MARKET and LIMIT orders on Binance Futures Testnet.

## Features

* BUY and SELL support
* MARKET and LIMIT orders
* Input validation
* Error handling
* Logging
* Modular project structure

## Installation

Create virtual environment:

python -m venv venv

Activate:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## Environment Variables

Create .env file:

API_KEY=your_api_key

API_SECRET=your_api_secret

## Run Market Order

python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run Limit Order

python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000

## Project Structure

bot/client.py

bot/orders.py

bot/validators.py

bot/logging_config.py

bot/cli.py

## Logging

Logs are stored in:

logs/trading_bot.log

## Assumptions

Binance Futures Testnet credentials are configured using environment variables.
Binance Futures Testnet integration was implemented.
Order requests, logging, validation, and exception handling were verified.
API authentication errors depend on Binance Testnet account/API configuration.