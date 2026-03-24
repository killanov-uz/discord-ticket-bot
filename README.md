# 🎫 Discord Ticket Bot – Professional Support System

A fully-featured and production-ready Discord ticket system built with Python and `discord.py`, designed for scalability, persistence, and real-world usage.

---

## 🚀 Overview

This project provides a complete support ticket solution for Discord servers, featuring interactive UI components, persistent data storage, and automated workflow management.

It is ideal for communities, businesses, and creators who need a reliable and organized support system.

---

## ✨ Key Features

* 🎛️ Interactive ticket panel (no commands required)
* 📂 Automatic category creation per ticket type
* 👤 One active ticket per user (persistent)
* 🔘 Button-based interactions (modern UI)
* ♻️ Fully persistent system (survives bot restarts)
* 🧾 Automatic ticket logging (exported as `.txt`)
* 🔐 Role-based access control (support teams)
* ⚡ Fast and efficient ticket creation & handling
* 🧠 SQLite database integration

---

## 🧱 Tech Stack

* **Python 3**
* **discord.py**
* **SQLite (built-in database)**
* **Async programming (async/await)**

---

## 📦 Project Structure

```
discord-ticket-bot/
│
├── bot.py
├── requirements.txt
├── README.md
├── .gitignore
└── tickets.db (ignored)
```

---

## ⚙️ Installation

### 1. Clone the repository

```
git clone https://github.com/killanov-uz/discord-ticket-bot.git
cd discord-ticket-bot
```

---

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

### 3. Configure your bot

Open `bot.py` and replace:

```
bot.run("YOUR_TOKEN_HERE")
```

---

### 4. Run the bot

```
python bot.py
```

---

## 🧪 Usage

Run the following command inside your Discord server:

```
!painel
```

This will create an interactive support panel where users can:

* Select ticket type (Support, Sales, Bug)
* Automatically create private channels
* Communicate with staff
* Close tickets with confirmation

---

## 🔄 Persistence System

This bot uses SQLite to ensure:

* Tickets remain tracked after restarts
* Duplicate tickets are prevented
* Buttons continue working even after reboot

---

## 📁 Logging System

When a ticket is closed:

* Full conversation is exported
* Saved as a `.txt` file
* Sent to a dedicated `logs-tickets` channel

---

## 🔐 Permissions Required

Make sure your bot has:

* Manage Channels
* Send Messages
* View Channels
* Manage Roles (optional but recommended)

---

## 🎥 Demo (Recommended)

Add a demo video or GIF here to showcase:

* Creating a ticket
* Interacting with the panel
* Closing and logging

---

## 💼 Real-World Applications

* Customer support systems
* Discord communities
* Online businesses
* SaaS support channels
* Gaming servers

---

## 📈 Future Improvements

* Web dashboard integration
* Multi-server support
* Database upgrade (PostgreSQL)
* Ticket analytics
* Deployment automation

---

## 🤝 Contributing

Contributions are welcome!
Feel free to fork this project and submit a pull request.

---

## 📄 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

Developed by **Killanov** 🚀
GitHub: https://github.com/killanov-uz

---

## ⭐ Support

If you found this project useful, consider giving it a star ⭐
It helps a lot!
