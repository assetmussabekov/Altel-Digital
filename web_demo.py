#!/usr/bin/env python3
"""
Live-демо веб-интерфейс для AI-бота модерации социальных сетей
"""
import os
import sys
import json
import time
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import threading

# Добавляем путь к модулям проекта
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.main import AIModerationBot
from src.utils.logger import logger

app = Flask(__name__)
CORS(app)

# Глобальные переменные для демо
demo_results = {}
demo_status = {}
current_demo_id = None

class LiveDemoManager:
    """Менеджер для управления Live-демо"""
    
    def __init__(self):
        self.bot = AIModerationBot()
        self.demo_urls = {
            "Instagram ALTEL": "https://www.instagram.com/altel_kz/",
            "Instagram TELE2": "https://www.instagram.com/tele2kazakhstan/",
            "Facebook ALTEL": "https://www.facebook.com/ALTEL5G",
            "Facebook TELE2": "https://www.facebook.com/Tele2KZ",
            "VK ALTEL": "https://vk.com/altel5g",
            "VK TELE2": "https://vk.com/tele2kz",
            "YouTube ALTEL": "https://www.youtube.com/@ALTEL5G/featured",
            "YouTube TELE2": "https://www.youtube.com/user/Tele2Kazakhstan"
        }
    
    def run_demo(self, demo_id, platform_name, url):
        """Запускает демо для конкретной платформы"""
        global demo_results, demo_status
        
        try:
            demo_status[demo_id] = {
                "status": "running",
                "platform": platform_name,
                "url": url,
                "start_time": datetime.now().isoformat(),
                "progress": 0,
                "current_step": "Initializing..."
            }
            
            # Step 1: URL validation
            demo_status[demo_id]["current_step"] = "Validating URL..."
            demo_status[demo_id]["progress"] = 10
            time.sleep(0.5)  # Simulate loading
            
            # Step 2: Parsing comments
            demo_status[demo_id]["current_step"] = "Parsing comments..."
            demo_status[demo_id]["progress"] = 30
            time.sleep(0.5)
            
            # Run real analysis
            result = self.bot.run_analysis(url)
            
            if result:
                demo_status[demo_id]["progress"] = 60
                demo_status[demo_id]["current_step"] = "Analyzing content..."
                time.sleep(0.5)
                
                demo_status[demo_id]["progress"] = 80
                demo_status[demo_id]["current_step"] = "Generating responses..."
                time.sleep(0.5)
                
                # Сохраняем результаты
                demo_results[demo_id] = {
                    "platform": platform_name,
                    "url": url,
                    "success": True,
                    "comments_count": len(result.get("comments", [])),
                    "moderated_count": result.get("moderated_count", 0),
                    "moderation_percentage": result.get("moderation_percentage", 0),
                    "type_stats": result.get("type_stats", {}),
                    "sentiment_stats": result.get("sentiment_stats", {}),
                    "language_stats": result.get("language_stats", {}),
                    "comments": result.get("comments", [])[:10],  # Показываем первые 10
                    "processing_time": result.get("processing_time", 0),
                    "export_file": result.get("export_file", ""),
                    "end_time": datetime.now().isoformat()
                }
                
                demo_status[demo_id]["status"] = "completed"
                demo_status[demo_id]["progress"] = 100
                demo_status[demo_id]["current_step"] = "Completed!"
                
            else:
                demo_results[demo_id] = {
                    "platform": platform_name,
                    "url": url,
                    "success": False,
                    "error": "Failed to process URL",
                    "end_time": datetime.now().isoformat()
                }
                demo_status[demo_id]["status"] = "error"
                demo_status[demo_id]["current_step"] = "Error!"
                
        except Exception as e:
            demo_results[demo_id] = {
                "platform": platform_name,
                "url": url,
                "success": False,
                "error": str(e),
                "end_time": datetime.now().isoformat()
            }
            demo_status[demo_id]["status"] = "error"
            demo_status[demo_id]["current_step"] = f"Error: {str(e)}"

# Создаем менеджер демо
demo_manager = LiveDemoManager()

@app.route('/')
def index():
    """Главная страница демо"""
    return render_template('demo.html', platforms=demo_manager.demo_urls)

@app.route('/api/start_demo', methods=['POST'])
def start_demo():
    """Starts demo for selected platform"""
    global current_demo_id
    
    data = request.json
    platform_name = data.get('platform')
    url = data.get('url')
    
    if not platform_name or not url:
        return jsonify({"error": "Platform or URL not specified"}), 400
    
    # Generate unique demo ID
    demo_id = f"demo_{int(time.time())}"
    current_demo_id = demo_id
    
    # Start demo in separate thread
    thread = threading.Thread(
        target=demo_manager.run_demo,
        args=(demo_id, platform_name, url)
    )
    thread.daemon = True
    thread.start()
    
    return jsonify({
        "demo_id": demo_id,
        "status": "started",
        "message": f"Demo for {platform_name} started"
    })

@app.route('/api/demo_status/<demo_id>')
def get_demo_status(demo_id):
    """Returns demo status"""
    if demo_id in demo_status:
        return jsonify(demo_status[demo_id])
    else:
        return jsonify({"error": "Demo not found"}), 404

@app.route('/api/demo_results/<demo_id>')
def get_demo_results(demo_id):
    """Returns demo results"""
    if demo_id in demo_results:
        return jsonify(demo_results[demo_id])
    else:
        return jsonify({"error": "Results not found"}), 404

@app.route('/api/download/<demo_id>')
def download_results(demo_id):
    """Downloads results in Excel"""
    if demo_id in demo_results and demo_results[demo_id].get("export_file"):
        file_path = demo_results[demo_id]["export_file"]
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True)
    
    return jsonify({"error": "File not found"}), 404

@app.route('/api/platforms')
def get_platforms():
    """Returns list of available platforms"""
    return jsonify(demo_manager.demo_urls)

if __name__ == '__main__':
    print("🌐 Starting Live Demo Web Interface...")
    print("📱 Available platforms:")
    for name, url in demo_manager.demo_urls.items():
        print(f"   • {name}: {url}")
    print("\n🚀 Open your browser and go to: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
