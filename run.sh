#!/usr/bin/env bash
# Cats vs Dogs CNN Classifier - Launcher Script (for Linux/Mac)
# For Windows, use: run.bat

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║  🐱🐶 CNN IMAGE CLASSIFIER - CATS VS DOGS LAUNCHER 🐱🐶  ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Activate virtual environment if exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Show menu
show_menu() {
    echo "Select an option:"
    echo ""
    echo "  1. 🌐 Start Streamlit Web App (http://localhost:8501)"
    echo "  2. 📡 Start Flask REST API (http://localhost:5000)"
    echo "  3. 📸 Predict Single Image"
    echo "  4. 📁 Batch Predict (folder)"
    echo "  5. ✅ Verify Setup"
    echo "  6. 📖 View README"
    echo "  0. ❌ Exit"
    echo ""
    echo "════════════════════════════════════════════════════════"
}

# Main loop
while true; do
    show_menu
    read -p "Enter your choice (0-6): " choice
    
    case $choice in
        1)
            echo ""
            echo "🌐 Starting Streamlit Web App..."
            echo "   Access: http://localhost:8501"
            echo "   Press Ctrl+C to stop"
            echo ""
            streamlit run app/streamlit_app.py
            ;;
        2)
            echo ""
            echo "📡 Starting Flask REST API..."
            echo "   Access: http://localhost:5000"
            echo "   Press Ctrl+C to stop"
            echo ""
            python app/flask_app.py
            ;;
        3)
            echo ""
            read -p "Enter image path: " image_path
            python predict.py --image "$image_path"
            ;;
        4)
            echo ""
            read -p "Enter folder path: " folder_path
            python predict.py --batch "$folder_path"
            ;;
        5)
            echo ""
            python verify_setup.py
            ;;
        6)
            echo ""
            less README.md
            ;;
        0)
            echo ""
            echo "Goodbye! 👋"
            break
            ;;
        *)
            echo "Invalid option. Please try again."
            ;;
    esac
    
    echo ""
    read -p "Press Enter to continue..."
done
