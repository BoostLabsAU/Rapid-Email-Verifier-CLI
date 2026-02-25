# Rapid Email Verifier CLI 🚀

A lightweight, terminal-based tool to bulk-validate email addresses from CSV files. It automatically separates your lists into `Cleaned` and `Junk` files so you can maintain a pristine email list.

Our goal was to provide an easy-to-use terminal and standalone `.exe` tool to empower non-technical team members to validate emails without any hassle or complicated setups.

---

## 🙏 Credits & Support

We MUST express our thanks and deep support to the original creators who provided this blazing fast API for free!

- **Original API Project on GitHub:** [email-verifier by umuterturk](https://github.com/umuterturk/email-verifier)
- **API Hosted At:** [Rapid Email Verifier API](https://rapid-email-verifier.fly.dev/)

If you enjoy this CLI tool or find it helpful in your day-to-day operations, please support the creator!
- ☕ **Buy Me a Coffee:** [CodeOnBrew](https://buymeacoffee.com/codeonbrew)
- 🐦 **X (Twitter):** [@CodeOnBrew](https://x.com/CodeOnBrew)

---

## 🛠 Features

- **Blazing Fast API**: Uses the Rapid Email Verifier API to concurrently check hundreds of emails at once.
- **Easy Terminal Prompts**: Not a dev? No worries! Just run the tool and it will ask you for your file name.
- **Auto-Detects Columns**: It tries to guess which column holds the emails (e.g., `Email`, `Subscriber`). If it can't find it, it naturally prompts you.
- **Clean Distinctions**: Generates two new files: `YourFile_Cleaned.csv` and `YourFile_Junk.csv` (with the invalid reasons!).
- **Standalone `.exe` Support**: You can easily download the pre-built executable from our Releases page and use it out-of-the-box!

---

## 🚀 Download for Windows (No Python Required)

If you don't want to mess with Python or code, just download the pre-built standalone tool:

1. Go to the **[Releases](../../releases)** page on the right side of this GitHub repository.
2. Download the latest `process_emails.exe` file.
3. Place the `.exe` file in the same folder as your CSV list.
4. Double-click it! The tool will open in your terminal and ask for the filename.

---

## � Developer Setup (Running from source)

If you want to run this using Python or build it yourself:

1. Clone or download this project.
2. Make sure you have Python installed.
3. Install the necessary requirements:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the script:
   ```bash
   python process_emails.py
   ```
   *Note: If you have an `email_list.csv` in the same folder, it will automatically use that. Otherwise, it will pause and ask you for the filename.*

You can also pass the filename directly like a pro:
   ```bash
   python process_emails.py my_list.csv
   ```

### Building the `.exe` Yourself
If you want to compile your own version:
1. `pip install pyinstaller`
2. `pyinstaller --onefile process_emails.py`
3. Your executable will be inside the generated `dist/` folder!
