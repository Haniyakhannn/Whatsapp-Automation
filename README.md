## WhatsApp Bulk Message Automation (Python + Selenium)

This project automates sending WhatsApp messages to multiple contacts directly through **WhatsApp Web**.
It uses **Python**, **Selenium**, and **pyperclip** to paste and send a single message to a list of phone numbers stored in a CSV file.

---

### ✨ Features

* ✅ **Bulk messaging** – send the same message to 100+ contacts in one run.
* ✅ **CSV-based contact list** – store numbers in a simple file.
* ✅ **Cross-platform** – works on Windows, macOS, and Linux.
* ✅ **Free & personal use** – no paid API required.

---

### 🔧 Requirements

* **Python 3.8+**
* **Google Chrome** (latest version)
* **ChromeDriver** (managed automatically by `webdriver-manager`)
* Internet connection
* WhatsApp account with **WhatsApp Web** enabled

---

### 📦 Installation

1. **Clone / Download** this repository.
2. Install dependencies:

   ```bash
   pip install selenium pyperclip webdriver-manager
   ```
3. Prepare your contact list in `contacts.csv`:

   ```csv
   phone
   +923001112233
   +923004445566
   +923007778899
   ```

---

### ▶️ Usage

1. Open a terminal in the project directory.
2. Run the script:

   ```bash
   python whatsapp_automation.py
   ```
3. **Scan the QR code** that appears in the Chrome window to log in to WhatsApp Web.
4. Sit back and watch the script send the predefined message to each contact.

> 💡 **Tip:** Edit the `message` variable inside `bulk_sender.py` to change the text for all recipients.

---

### ⚠️ Important Notes

* **No spamming!** Sending unsolicited bulk messages can violate WhatsApp’s terms of service and may lead to account suspension.
* Keep the Chrome window **open** while the script runs. Closing it will stop the process.
* Adjust `time.sleep()` delays if your internet is slow or WhatsApp Web takes longer to load.

---

### 🛠️ Troubleshooting

* **QR code not loading** → Make sure ChromeDriver matches your Chrome version (webdriver-manager handles this automatically).
* **Messages not sending** → Increase the `time.sleep()` delays in the script to give WhatsApp Web more time to load.

---

### 📜 License

This project is for **educational and personal use only**.
Use responsibly and at your own risk.




