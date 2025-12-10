

## 🪙 ChainVault - Blockchain Manager

`ChainVault` is a **Streamlit-based blockchain simulation app** built with Python that allows users to create wallets, send transactions, mine new blocks, and visualize the blockchain ledger — all in an intuitive web interface.  

This project demonstrates the core principles of blockchain technology: hashing, proof-of-work mining, transaction records, and chain validation — in an interactive and educational way.

***

### 🚀 Features

- **💼 Wallet Management**
  - Create and manage wallet addresses.
  - Simulate transactions with sender name, date, and amount.

- **📤 Transaction Handling**
  - Add, view, and delete pending transactions.
  - Automatically assign transaction IDs and timestamps.

- **⛏️ Mining System**
  - Proof-of-Work mining process with adjustable difficulty.
  - Add mined blocks to the chain and validate integrity.

- **🔗 Blockchain Ledger**
  - View all blocks with transaction details.
  - Validate blockchain integrity at any time.

- **📊 Statistics Dashboard**
  - Real-time summary of blockchain metrics: total blocks, transactions, amount, difficulty, etc.
  - Export blockchain data as `.txt` or `.json`.

- **✨ User Interface**
  - Beautiful UI powered by **Streamlit** with custom CSS.
  - Real-time updates using `st.session_state`.

***

### 🧩 Tech Stack

| Component | Technology |
|------------|-------------|
| Frontend | Streamlit |
| Backend | Python (OOP) |
| Hashing | hashlib (SHA-256, MD5) |
| Data Storage | In-memory JSON using session state |
| Export Formats | Text & JSON |

***

### 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/chainvault-blockchain-manager.git
   cd chainvault-blockchain-manager
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate    # for macOS/Linux
   venv\Scripts\activate       # for Windows
   ```

3. **Install dependencies**
   ```bash
   pip install streamlit
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

   *(Replace `app.py` with your file name if it differs.)*

***

### 🖥️ Usage Guide

1. **Create a wallet** → Generates a new wallet address.  
2. **Add transactions** → Input sender details, date, and amount.  
3. **Mine pending transactions** → Start mining with one click.  
4. **View blocks** → Explore each block in the blockchain.  
5. **Export blockchain** → Download records in `.txt` or `.json` format.  

***



***

### 📘 Example Session

- Create new wallet → `WALLET-1A2B3C4D`
- Add 2 transactions → ₹500 and ₹300  
- Mine block → Creates Block #1  
- Validate blockchain → ✅ Valid  
- Export → `blockchain_export_YYYYMMDD_HHMMSS.txt`

***

### 🧠 Learning Outcomes

- Understand **block and chain structure**.  
- Learn how **hashing and proof-of-work** operate.  
- Use **Streamlit state management** for live blockchain simulation.  

***



Would you like me to add a section showing **screenshots and usage GIFs** for GitHub display? It can make your README more visually engaging.
