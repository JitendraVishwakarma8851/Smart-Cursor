# Smart Cursor - PC Controller & Drawing Tablet

Simple web-based app to control your laptop/PC and draw from your mobile.

## Setup

### 1. Start Server
```bash
cd clg/server
npm install
node server.js
```

### 2. Start PC Controller
```bash
cd clg/pc
pip install socketio-client pyautogui
python controller.py
```

### 3. Connect Mobile (2 ways)

**Option A: QR Code (Easy)**
- Run: `python show_qr.py` 
- Scan QR code with mobile camera
- App opens automatically!

**Option B: Manual**
- Open `clg/mobile/index.html` in mobile browser
- Or visit `http://YOUR_PC_IP:3001` from mobile

## Features

✅ **QR Code Connection**
- Automatic IP detection
- One-click mobile connection
- No manual IP typing needed

✅ **Touchpad Control**
- Drag finger = Move cursor
- Tap = Pen OFF  
- To Drow Somthing

✅ **Drawing Mode**
- Toggle "Draw ON/OFF" button
- Draw mode = Click and drag to draw
- Move mode = Just move cursor

✅ **Control Buttons**
- Select(Left Click), Details(Right Click)
- Undo (Ctrl+Z)
- Pen OFF/ON(Draw toggle)

## Usage

1. **QR Connection**: Run `python show_qr.py` and scan
2. **Normal Control**: Just drag finger to move cursor
3. **Drawing**: Turn on "Draw" mode, then drag to draw
4. **Clicking**: Use buttons or tap on touchpad

Perfect for presentations, drawing, and remote PC control!
