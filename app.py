import streamlit as st
import hashlib
import time
from datetime import datetime
from typing import List
import uuid
import json

# Transaction Class
class Transaction:
    def __init__(self, sender: str, sender_name: str, date: str, amount: float):
        self.sender = sender
        self.sender_name = sender_name
        self.date = date
        self.amount = amount
        self.timestamp = int(time.time() * 1000)
        self.transaction_id = self._generate_transaction_id()

    def _generate_transaction_id(self) -> str:
        data = f"{self.sender}{self.sender_name}{self.date}{self.amount}{self.timestamp}"
        return hashlib.md5(data.encode()).hexdigest()[:8]

    def to_dict(self):
        return {
            "sender": self.sender,
            "sender_name": self.sender_name,
            "date": self.date,
            "amount": self.amount,
            "timestamp": self.timestamp,
            "transaction_id": self.transaction_id
        }

    def __str__(self):
        return f"TX[{self.transaction_id[:6]}] {self.sender_name} ({self.sender}) | Date: {self.date} | Amount: Rs.{self.amount:.2f}"

# Block Class
class Block:
    def __init__(self, index: int, timestamp: int, previous_hash: str, transactions: List[Transaction]):
        self.index = index
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.transactions = transactions
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        data = f"{self.index}{self.timestamp}{self.previous_hash}{self.nonce}"
        for tx in self.transactions:
            data += f"{tx.sender}{tx.date}{tx.amount}"
        return hashlib.sha256(data.encode()).hexdigest()

    def mine_block(self, difficulty: int):
        target = "0" * difficulty
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "hash": self.hash,
            "nonce": self.nonce,
            "transactions": [tx.to_dict() for tx in self.transactions]
        }

# Blockchain Class
class Blockchain:
    def __init__(self, difficulty: int = 4):
        self.chain: List[Block] = []
        self.pending_transactions: List[Transaction] = []
        self.difficulty = difficulty
        self.mining_reward = 10.0
        self._create_genesis_block()

    def _create_genesis_block(self):
        genesis_tx = Transaction("SYSTEM", "Genesis", "Genesis Block", 0.0)
        genesis_block = Block(0, int(time.time() * 1000), "0", [genesis_tx])
        genesis_block.mine_block(self.difficulty)
        self.chain.append(genesis_block)

    def create_wallet(self) -> str:
        return f"WALLET-{str(uuid.uuid4())[:8].upper()}"

    def add_transaction(self, transaction: Transaction):
        if not transaction.sender:
            raise ValueError("Transaction must have a sender")
        if transaction.amount <= 0:
            raise ValueError("Transaction amount must be positive")
        self.pending_transactions.append(transaction)

    def mine_pending_transactions(self):
        if not self.pending_transactions:
            return False
        new_block = Block(
            len(self.chain),
            int(time.time() * 1000),
            self.get_latest_block().hash,
            self.pending_transactions.copy()
        )
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
        self.pending_transactions.clear()
        return True

    def is_chain_valid(self) -> bool:
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            if current_block.hash != current_block.calculate_hash():
                return False
            if current_block.previous_hash != previous_block.hash:
                return False
            if not current_block.hash.startswith("0" * self.difficulty):
                return False
        return True

    def get_latest_block(self) -> Block:
        return self.chain[-1]

    def get_total_transactions(self) -> int:
        return sum(len(block.transactions) for block in self.chain)

    def get_total_amount(self) -> float:
        return sum(tx.amount for block in self.chain for tx in block.transactions)

    def delete_pending_transaction(self, index: int) -> bool:
        if 0 <= index < len(self.pending_transactions):
            self.pending_transactions.pop(index)
            return True
        return False

    def export_to_text(self) -> str:
        output = "========== BLOCKCHAIN EXPORT ==========\n"
        output += f"Generated: {datetime.now()}\n"
        output += f"Total Blocks: {len(self.chain)}\n"
        output += f"Difficulty: {self.difficulty}\n"
        output += f"Chain Valid: {self.is_chain_valid()}\n\n"
        for block in self.chain:
            output += f"Block #{block.index}\n"
            output += f"Hash: {block.hash}\n"
            output += f"Previous Hash: {block.previous_hash}\n"
            output += f"Timestamp: {datetime.fromtimestamp(block.timestamp/1000)}\n"
            output += f"Nonce: {block.nonce}\n"
            output += "Transactions:\n"
            for tx in block.transactions:
                output += f"  - {tx}\n"
            output += "\n"
        return output

# Initialize session state
if 'blockchain' not in st.session_state:
    st.session_state.blockchain = Blockchain(difficulty=4)
if 'wallet' not in st.session_state:
    st.session_state.wallet = ""
if 'mining_in_progress' not in st.session_state:
    st.session_state.mining_in_progress = False

# Page configuration
st.set_page_config(
    page_title="ChainVault - Blockchain Manager",
    page_icon="🔗",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2563EB;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1rem;
        color: #6B7280;
        margin-top: 0;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
    }
    .success-box {
        background-color: #D1FAE5;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #10B981;
    }
    .error-box {
        background-color: #FEE2E2;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #EF4444;
    }
    .stButton>button {
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">🔗 ChainVault - Blockchain Manager</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Secure Transaction Ledger System</p>', unsafe_allow_html=True)

bc = st.session_state.blockchain

# Statistics at the top
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("📦 Total Blocks", len(bc.chain))
with col2:
    st.metric("💳 Total Transactions", bc.get_total_transactions())
with col3:
    st.metric("💰 Total Amount", f"Rs.{bc.get_total_amount():.2f}")
with col4:
    status = "✅ Valid" if bc.is_chain_valid() else "❌ Invalid"
    st.metric("🔒 Chain Status", status)

st.divider()

# Main tabs
tab1, tab2, tab3, tab4 = st.tabs(["💼 Wallet & Transactions", "⛏️ Mining", "🔗 Blockchain View", "📊 Statistics"])

# Tab 1: Wallet & Transactions
with tab1:
    st.subheader("💼 Wallet Management")

    col1, col2 = st.columns([1, 2])
    with col1:
        if st.button("🆕 Create New Wallet", type="primary"):
            st.session_state.wallet = bc.create_wallet()
            st.success(f"Wallet created: {st.session_state.wallet}")

    with col2:
        wallet_input = st.text_input("Current Wallet Address", 
                                     value=st.session_state.wallet,
                                     placeholder="Create or paste wallet address",
                                     key="wallet_display")
        if wallet_input != st.session_state.wallet:
            st.session_state.wallet = wallet_input

    st.divider()

    st.subheader("💳 Create Transaction")

    col1, col2, col3 = st.columns(3)
    with col1:
        sender_name = st.text_input("Sender Name", placeholder="Enter your name")
    with col2:
        tx_date = st.date_input("Transaction Date", value=datetime.now())
    with col3:
        amount = st.number_input("Amount (Rs.)", min_value=0.01, step=0.01, format="%.2f")

    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("📤 Send Transaction", type="primary"):
            try:
                if not st.session_state.wallet:
                    st.error("Please create or enter a wallet address first!")
                elif not sender_name:
                    st.error("Please enter sender name!")
                elif amount <= 0:
                    st.error("Amount must be greater than 0!")
                else:
                    tx = Transaction(
                        st.session_state.wallet,
                        sender_name,
                        str(tx_date),
                        amount
                    )
                    bc.add_transaction(tx)
                    st.success(f"Transaction added! Amount: Rs.{amount:.2f}")
                    st.rerun()
            except Exception as e:
                st.error(f"Error: {str(e)}")

    st.divider()

    # Pending Transactions
    st.subheader("⏳ Pending Transactions")

    if bc.pending_transactions:
        for idx, tx in enumerate(bc.pending_transactions):
            col1, col2, col3, col4, col5 = st.columns([1, 2, 2, 2, 1])
            with col1:
                st.write(f"#{idx + 1}")
            with col2:
                st.write(tx.sender_name)
            with col3:
                st.write(f"{tx.sender[:20]}...")
            with col4:
                st.write(f"Rs.{tx.amount:.2f}")
            with col5:
                if st.button("🗑️", key=f"del_{idx}"):
                    bc.delete_pending_transaction(idx)
                    st.success("Transaction deleted!")
                    st.rerun()
    else:
        st.info("No pending transactions")

# Tab 2: Mining
with tab2:
    st.subheader("⛏️ Mine Pending Transactions")

    col1, col2 = st.columns([2, 1])
    with col1:
        st.write(f"**Pending Transactions:** {len(bc.pending_transactions)}")
        st.write(f"**Mining Difficulty:** {bc.difficulty}")
        st.write(f"**Mining Reward:** Rs.{bc.mining_reward:.2f}")

    with col2:
        if st.button("⛏️ Start Mining", type="primary", disabled=len(bc.pending_transactions) == 0):
            with st.spinner("Mining block... Please wait"):
                success = bc.mine_pending_transactions()
                if success:
                    st.success("✅ Block mined successfully!")
                    st.balloons()
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error("No transactions to mine!")

    st.divider()

    # Mining Settings
    st.subheader("⚙️ Mining Settings")
    new_difficulty = st.slider("Difficulty Level", 1, 6, bc.difficulty)
    if new_difficulty != bc.difficulty:
        bc.difficulty = new_difficulty
        st.success(f"Difficulty updated to {new_difficulty}")

# Tab 3: Blockchain View
with tab3:
    st.subheader("🔗 Blockchain Ledger")

    # Validation button
    if st.button("🔍 Validate Blockchain"):
        is_valid = bc.is_chain_valid()
        if is_valid:
            st.success("✅ Blockchain is valid and secure!")
        else:
            st.error("❌ Blockchain has been tampered with!")

    st.divider()

    # Display blocks in reverse order (newest first)
    for block in reversed(bc.chain):
        with st.expander(f"📦 Block #{block.index} - Hash: {block.hash[:20]}..."):
            st.write(f"**Hash:** `{block.hash}`")
            st.write(f"**Previous Hash:** `{block.previous_hash}`")
            st.write(f"**Timestamp:** {datetime.fromtimestamp(block.timestamp/1000)}")
            st.write(f"**Nonce:** {block.nonce}")
            st.write(f"**Transactions ({len(block.transactions)}):**")

            for tx in block.transactions:
                st.markdown(f"- **{tx.sender_name}** | `{tx.sender}` | {tx.date} | **Rs.{tx.amount:.2f}**")

# Tab 4: Statistics
with tab4:
    st.subheader("📊 Blockchain Statistics")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Blocks", len(bc.chain))
        st.metric("Total Transactions", bc.get_total_transactions())
        st.metric("Pending Transactions", len(bc.pending_transactions))
        st.metric("Total Amount Transacted", f"Rs.{bc.get_total_amount():.2f}")

    with col2:
        st.metric("Mining Difficulty", bc.difficulty)
        st.metric("Mining Reward", f"Rs.{bc.mining_reward:.2f}")
        st.metric("Chain Validity", "Valid ✓" if bc.is_chain_valid() else "Invalid ✗")
        st.metric("Latest Block Hash", bc.get_latest_block().hash[:20] + "...")

    st.divider()

    # Export functionality
    st.subheader("📤 Export Blockchain")

    if st.button("Generate Export File"):
        export_data = bc.export_to_text()
        st.download_button(
            label="📥 Download Blockchain Export",
            data=export_data,
            file_name=f"blockchain_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain"
        )

    # JSON Export
    if st.button("Generate JSON Export"):
        json_data = {
            "blockchain": [block.to_dict() for block in bc.chain],
            "pending_transactions": [tx.to_dict() for tx in bc.pending_transactions],
            "metadata": {
                "difficulty": bc.difficulty,
                "mining_reward": bc.mining_reward,
                "is_valid": bc.is_chain_valid(),
                "total_blocks": len(bc.chain),
                "total_transactions": bc.get_total_transactions()
            }
        }
        st.download_button(
            label="📥 Download JSON Export",
            data=json.dumps(json_data, indent=2),
            file_name=f"blockchain_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #6B7280; padding: 1rem;'>
    <p>ChainVault Blockchain Manager | Powered by Streamlit</p>
    <p>🔒 Secure • 🔗 Transparent • ⚡ Fast</p>
</div>
""", unsafe_allow_html=True)
