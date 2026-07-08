# 📝 TaskMaster - To-Do List Application

A beautiful, feature-rich to-do list application with local storage persistence, built with vanilla JavaScript.

## ✨ Features

- ✅ **Add, Complete & Delete Tasks** - Manage your tasks easily
- 💾 **Local Storage** - All tasks saved automatically in browser
- 🎯 **Priority Levels** - Set tasks as High, Medium, or Low priority
- 🔍 **Filter Tasks** - View All, Active, or Completed tasks
- 📊 **Statistics** - Real-time count of total, completed, and remaining tasks
- 📥 **Export Tasks** - Download your tasks as JSON file
- 📤 **Import Tasks** - Import previously exported tasks
- 🗑️ **Clear Completed** - Remove all completed tasks at once
- 📱 **Responsive Design** - Works on desktop and mobile devices
- 🎨 **Modern UI** - Beautiful gradient design with smooth animations

## 🚀 Quick Start

### Option 1: Open Directly
1. Download the files:
   - `index.html`
   - `styles.css`
   - `app.js`

2. Open `index.html` in your browser
   - That's it! No installation needed.

### Option 2: Use with Local Server
```bash
# Using Python 3
python -m http.server 8000

# Using Python 2
python -m SimpleHTTPServer 8000

# Using Node.js
npx http-server

# Then open: http://localhost:8000
```

### Option 3: Deploy Online
- Upload the 3 files to any web hosting service (GitHub Pages, Netlify, Vercel, etc.)
- Open the hosted URL in your browser

## 📖 How to Use

### Adding Tasks
1. Type your task in the input field
2. Press Enter or click "➕ Add Task"
3. Task appears in the list instantly

### Managing Tasks
- **Complete Task**: Click the checkbox
- **Set Priority**: Select priority level from dropdown
- **Delete Task**: Click the trash icon
- **Filter Tasks**: Click All, Active, or Completed buttons

### Exporting & Importing
- **Export**: Click "📥 Export Tasks" to download as JSON
- **Import**: Click "📤 Import Tasks" and select a JSON file

### Statistics
- **Total Tasks**: Total count of all tasks
- **Completed**: Count of finished tasks
- **Remaining**: Count of active tasks

## 💾 Local Storage

All tasks are automatically saved to your browser's local storage:
- Tasks persist even after closing the browser
- Data is stored locally (not sent to any server)
- Clear browser cache to delete all tasks

## 🎨 Features Breakdown

### Task Properties
```javascript
{
    id: timestamp,
    text: "task description",
    completed: boolean,
    priority: "high"|"medium"|"low",
    createdAt: "date string",
    dueDate: null (expandable)
}
```

### Priority System
- 🔴 **High** - Important tasks
- 🟡 **Medium** - Regular tasks
- 🟢 **Low** - Optional tasks

## 🔧 Technical Stack

- **HTML5** - Structure
- **CSS3** - Styling with gradients and animations
- **Vanilla JavaScript** - No frameworks or libraries
- **Local Storage API** - Data persistence
- **File API** - Import/Export functionality

## 📱 Browser Support

- ✅ Chrome/Edge 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Opera 76+

## 🎯 Future Enhancements

- [ ] Due dates and reminders
- [ ] Categories/Tags
- [ ] Recurring tasks
- [ ] Dark/Light theme toggle
- [ ] Cloud sync (Firebase)
- [ ] Mobile app version
- [ ] Collaborative tasks

## 📄 License

MIT License - Feel free to use and modify!

## 🤝 Contributing

Feel free to fork and submit pull requests for any improvements.

---

**Created with ❤️ for productivity lovers**
