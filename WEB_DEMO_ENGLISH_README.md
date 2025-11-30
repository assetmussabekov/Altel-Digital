# 🌐 Live Demo Web Interface for AI Social Media Moderation Bot

## 🚀 Starting the Live Demo

### 1. Start the web server
```bash
python web_demo.py
```

### 2. Open in browser
Go to: **http://localhost:5000**

## 📱 Live Demo Features

### ✨ Interactive Interface
- **Platform Selection**: Instagram, Facebook, VK, YouTube
- **Live Progress**: Real-time processing with percentages
- **Visual Statistics**: Charts and diagrams
- **Comment Preview**: Examples of processed comments

### 🔄 Demo Process
1. **Select Platform** - click on the card of the desired social network
2. **Live Processing** - watch progress in real-time
3. **View Results** - browse statistics and comments
4. **Download** - export results to Excel

### 📊 What the Demo Shows
- **Comment Count** - how many processed
- **Moderation** - how many moderated
- **Comment Types** - questions, reviews, complaints
- **Sentiment** - positive, negative, neutral
- **Languages** - Russian, Kazakh, mixed
- **Processing Time** - system speed

### 🎯 Supported Platforms
- ✅ **Instagram ALTEL** - @altel_kz
- ✅ **Instagram TELE2** - @tele2kazakhstan  
- ✅ **Facebook ALTEL** - ALTEL5G
- ✅ **Facebook TELE2** - Tele2KZ
- ✅ **VK ALTEL** - altel5g
- ✅ **VK TELE2** - tele2kz
- ✅ **YouTube ALTEL** - @ALTEL5G
- ✅ **YouTube TELE2** - Tele2Kazakhstan

## 🛠️ Technical Details

### Architecture
- **Backend**: Flask web server
- **Frontend**: HTML5 + CSS3 + JavaScript
- **API**: RESTful endpoints for live updates
- **Real-time**: AJAX polling for status

### Project Files
```
web_demo.py          # Main web server
templates/
  └── demo.html      # HTML template
static/
  ├── style.css      # CSS styles
  └── script.js      # JavaScript logic
```

### API Endpoints
- `POST /api/start_demo` - Start demo
- `GET /api/demo_status/<id>` - Demo status
- `GET /api/demo_results/<id>` - Results
- `GET /api/download/<id>` - Download Excel

## 🎨 Interface Features

### Design
- **Modern UI** - gradients and animations
- **Responsive** - works on all devices
- **Icons** - Font Awesome for social networks
- **Color Scheme** - platform brand colors

### Interactivity
- **Hover Effects** - animations on hover
- **Progress Bar** - process visualization
- **Modal Windows** - detailed comment view
- **Live Updates** - no page reload

## 🔧 Configuration

### Settings
All settings in `config/settings.yaml`:
- Maximum comment count
- Processing timeouts
- API keys (for production)

### Logging
All actions logged to console:
- Demo start
- Processing progress
- Errors and exceptions

## 📈 Performance

### Metrics
- **Startup Time**: < 1 second
- **Processing**: ~0.1 second per comment
- **Updates**: every 500ms
- **Memory**: minimal consumption

### Optimization
- Asynchronous processing
- Result caching
- Lazy comment loading
- Static file compression

## 🚨 Troubleshooting

### Startup Issues
```bash
# If port is busy
python web_demo.py --port 5001

# If Flask is missing
pip install flask flask-cors
```

### Demo Issues
- Check internet connection
- Ensure URLs are correct
- Check console logs

## 🎉 Ready to Use!

The Live Demo is fully ready and shows all capabilities of the AI Social Media Moderation Bot in real-time!
