"""Insert an 'In brief' summary under each part/chapter/topic heading (idempotent)."""
from pathlib import Path

MD = Path(__file__).resolve().parent.parent / "XEMS_POS_Manual.md"

B = {
    "1. System overview": "Explains the three programs (XEMS, POS and Printer Service), who uses each one, and how they share one database.",
    "1.1 Start-up order every morning": "The order to open the programs so that the POS can sell and every printout comes out.",
    "Part A — XEMS Accounting System": "XEMS is the back office: setup, purchasing, payables, collections, journals and all reports. Anything the POS sells or prints is defined here first.",
    "2. Getting around XEMS": "How to find any screen in XEMS: the top bar, the General menu, the side menu, and the list layout every module shares.",
    "2.1 Top bar and the General menu": "The General menu holds company-wide setup lists: branches, staff, item classifications and accounting setup.",
    "2.2 The side menu": "The side menu (☰) holds the day-to-day modules: Merchants, Inventory, Transactions, Stock Transfer and Reports.",
    "2.3 The Transactions menu": "Every document that moves money or stock in XEMS starts in this menu: orders, receiving, bills, payments and journal entries.",
    "2.4 How every list screen works": "Every XEMS module opens on a list like this one. Learn it once to search, sort, open, print and export in any module.",
    "3. One-time setup (do this before the POS can sell)": "The master data that must exist before the first sale: branches, staff, accounts, items, vendors, members and prices.",
    "3.1 Branches and Payment Terms": "Branches identify each store (name, TIN, manager, warehouse). Payment Terms set how many days customers and vendors have to pay.",
    "3.2 Workforce (staff) — this is where POS users come from": "The staff master list. Each person's code becomes their POS cashier/clerk code, and their branch assignment decides where they can log in.",
    "3.3 Chart of Accounts": "The list of accounting accounts that every transaction posts to. It drives the Trial Balance, Income Statement and Balance Sheet.",
    "3.4 Item master (Inventory Listing)": "The catalogue of everything the store sells: names, barcodes, prices, costs, shelves and stock. The POS reads its items from here.",
    "3.5 Members, Senior Citizens and Vendors": "The people and companies the store deals with: member customers, Senior/PWD discount holders and suppliers.",
    "4. Purchasing cycle": "How stock is ordered, received, billed and paid for: Purchase Order → Receiving → Voucher Payable → Check Issuance.",
    "4.1 Purchase Order (PO)": "A purchase order is the request sent to a vendor for items and quantities. It does not change stock or accounting until it is received.",
    "4.2 Receiving (vendor delivery)": "Receiving records what the vendor actually delivered. Saving it adds the items to stock and creates the bill to pay (VPT#).",
    "4.3 Voucher Payable and Check Issuance": "Voucher Payable lists the bills owed to vendors. Check Issuance pays them and prints the check voucher.",
    "5. Collections (payments from members and customers)": "Collections record payments on credit (charge) sales and other receivables, and issue the official receipt (ORM#).",
    "6. Journal Entries": "Manual debit/credit entries for anything no other module records, such as cash over/short, remittances and corrections.",
    "7. XEMS Reports": "All reports in one place: accounting, inventory, management and other reports, each with filters, printing and Excel export.",
    "7.1 Cashier Sales Summary — the POS cash check": "Lists every POS cash count with its sales, collections and over/short. The bookkeeper's main tool for checking cashiers.",
    "7.2 Sales History": "Every POS sale (SI# cash, CI# credit) with amounts, discounts, returns and unpaid balances.",
    "7.3 Inventory Summary": "Quantity and value (at cost) of the items in stock for the selected period.",
    "7.4 Trial Balance": "The balance of every account as of a date. Total debits must equal total credits, which proves the books are in balance.",
    "7.5 Income Statement (Statement of Financial Performance)": "Shows sales, cost of goods sold, other income and expenses for a period, ending in net profit or loss.",
    "Part B — Point of Sale v4.48": "The POS is the cashier's program at the counter: selling, payments, returns, Senior/PWD discounts, cash counts and readings.",
    "8. The POS main screen and Sales menu": "The POS home screen and the SALES menu that opens every cashier function.",
    "9. Selling (Transaction screen)": "The main cashier screen, used for every customer: find items, set quantities, apply discounts, choose payment, post and print.",
    "9.1 Screen tour": "What each part of the Transaction screen is for, and its shortcut key.",
    "9.2 Find the item": "Search by name, barcode or generic name, check stock and shelf, then select the item.",
    "9.3 Enter the quantity": "Type the quantity and press Enter to add the item to the customer's basket.",
    "9.4 Discount code [F12]": "Applies an approved discount (including Senior/PWD) to the current sale using a discount code.",
    "9.5 Payment options [Ctrl + O]": "Chooses how the customer pays when it is not cash: credit, GCash, PayMaya, QR or subsidy.",
    "9.6 Post the order [Insert]": "Completes the sale: enter the cash received and the clerk code, post, give change and hand over the printed receipt.",
    "9.7 Hold a sale (unposted) and cancel": "Park a sale while a customer steps away and recall it later, or cancel the whole basket.",
    "10. Sales History, reprints and readings": "Look up past sales, reprint receipts, export sales, and print the X and Z readings.",
    "10.1 Find a sale": "Search posted or unposted sales by number, cashier, customer, memo or date, and export them to text or PDF.",
    "10.2 View and reprint": "Shows the items of one sale and reprints its receipt.",
    "10.3 X-Reading and Z-Reading": "The X-Reading summarises one cashier's shift. The Z-Reading closes and summarises the whole day.",
    "10.4 Sales Returns": "Lists refunds and replacements recorded against original sales invoices.",
    "11. Senior Citizen / PWD registry": "Registers Senior Citizen and PWD customers (name, ID and contact details) so their statutory discount can be applied and reported.",
    "12. End of shift": "What every cashier does before leaving: clear held sales, count the drawer, and check the over/short.",
    "12.1 Cash Count": "Records the cash in the drawer by denomination and prints the signed cash count slip. Cannot be undone once saved.",
    "12.2 Cashier Sales Summary": "Per-shift summary of sales, returns, collections, cash counted and over/short, with reprint of each cash count.",
    "13. Admin Tools and system menu (supervisors)": "Supervisor-only corrections (re-cash count, posting held or credit sales, recalculating readings), plus terminal configuration and logout.",
    "Part C — Printer Service and printouts": "The Printer Service prints every receipt, slip, report and form for both programs. This part also shows a sample of each printout.",
    "14. xVentures Printer Service": "The background program that turns POS and XEMS print requests into printed receipts, slips and forms.",
    "14.1 Sample printouts at a glance": "Where to find each sample printout in this manual.",
    "15. Worked example: one item from purchase to report": "Follows one item through every module, from purchase order to the financial reports, to show how XEMS and the POS connect.",
    "16. Keyboard cheat sheet (POS)": "All POS shortcut keys on one page. Print it and keep it at the counter.",
    "17. Troubleshooting": "Common messages and problems, what causes them, and how to fix them.",
    "18. Tips to operate the system better": "Good habits for setup, speed at the counter, cash control and clean books.",
    "19. Glossary": "Short definitions of the document numbers, terms and abbreviations used in XEMS and the POS.",
}


def main():
    lines = MD.read_text(encoding="utf-8").splitlines()
    out, used = [], set()
    i = 0
    while i < len(lines):
        ln = lines[i]
        out.append(ln)
        title = ln.lstrip("#").strip() if ln.startswith("#") else None
        if title in B:
            used.add(title)
            # skip if already present
            nxt = next((l for l in lines[i + 1:i + 4] if l.strip()), "")
            if not nxt.startswith("**In brief:**"):
                out += ["", f"**In brief:** {B[title]}"]
        i += 1
    MD.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("inserted", len(used), "missing", set(B) - used)


if __name__ == "__main__":
    main()
