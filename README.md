# 🧠 Automated Web Browser Testing( DDT )
This project provides a comprehensive solution for automating web browser interactions using the Playwright library. The primary goal is to simplify the process of automating web browser interactions—such as clicking, navigating, and filling out forms—by leveraging a data-driven testing approach and utilizing a simple, intuitive API. The project consists of several key components, including the Web class, which interacts with the web browser, and the Excel class, which reads Excel files and executes actions defined within those files.

## 🚀 Features
- Automate web browser interactions using the Playwright library
- Read Excel files and execute actions defined in the file
- Provide a simple and intuitive API for automating web browser interactions
- Support for multiple web browsers, including Chromium
- Ability to perform actions such as clicking, navigating, and filling out forms

## 🛠️ Tech Stack
* Backend: Python
* Libraries:
  + Playwright (`playwright.sync_api`)
  + `openpyxl`
  + `os`
  + `re`

## 📦 Installation
To install the project, follow these steps:
1. Clone the repository using `git clone`
2. Install the required libraries using `pip install -r requirements.txt`
3. Ensure you have the necessary dependencies installed, including Python and the required libraries

## 💻 Usage
To use the project, follow these steps:
1. Create an instance of the `Web` class to interact with a web browser
2. Use the `Excel` class to read an Excel file and execute actions defined in the file
3. Utilize the `get_attr` function to retrieve the corresponding method for a given action name

## 📂 Project Structure
```markdown
.
├── common
│   ├── Excels
│   │   ├── Excel.py
│   │   ├── NewExcel.py
│   ├── Web
│   │   ├── Web.py
├── runner.py
```

