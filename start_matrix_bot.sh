#!/bin/bash

# Neosis Matrix Bot Startup Script

echo "🤖 Starting Neosis Matrix Bot..."

# Check if virtual environment exists
if [ -d "neosis_env" ]; then
    echo "📦 Activating virtual environment..."
    source neosis_env/bin/activate
else
    echo "⚠️ No virtual environment found. Using system Python."
fi

# Set environment variables
export PYTHONPATH="$PWD/core:$PYTHONPATH"

# Load environment file if it exists
if [ -f ".env" ]; then
    echo "📋 Loading environment from .env..."
    export $(cat .env | grep -v '^#' | xargs)
elif [ -f ".env.matrix" ]; then
    echo "📋 Loading environment from .env.matrix..."
    export $(cat .env.matrix | grep -v '^#' | xargs)
fi

# Check configuration
if [ -z "$MATRIX_USERNAME" ] || [ -z "$MATRIX_PASSWORD" ]; then
    echo "❌ Matrix credentials not configured!"
    echo "Please set MATRIX_USERNAME and MATRIX_PASSWORD in .env file"
    echo "Or copy .env.matrix to .env and fill in your details"
    exit 1
fi

echo "🔐 Connecting as: $MATRIX_USERNAME"
echo "🏠 Homeserver: ${MATRIX_HOMESERVER:-https://matrix.org}"

# Start the bot
echo "🚀 Starting Matrix bot..."
python3 core/matrix/neosis_matrix_bot.py

echo "🛑 Matrix bot stopped"
