"""Update 7.4-13 for the new captures, the saved POS sale and the real POS printouts."""
from pathlib import Path

MD = Path(__file__).resolve().parent.parent / "XEMS_POS_Manual.md"
t = MD.read_text(encoding="utf-8")

R = [
("| 4 | **Credit** | Credit balances (liabilities, equity, revenue). Total debits must equal total credits. |\n\n### 7.5",
 "| 4 | **Credit** | Credit balances (liabilities, equity, revenue). Total debits must equal total credits. |\n| 5 | **Effect of the sample JE** | **253 Petty Cash Fund = ₱36,000.00**, up from ₱35,000.00 before JV#0006405 was saved. Cash on Hand went down by the same ₱1,000. |\n\n### 7.5"),
("| 1 | **Revenue** | Cash Sales and Credit Sales (from the POS), less Sales Returns and Sales Discount = **Total Net Sales**. |\n| 2 | **Gross Profit** | Net Sales − Cost of Goods Sold. |\n| 3 | **Other income** | Interest, service fees, rebates and other income, followed further down by **Expenses** and **Net Profit (Loss)**. |",
 "| 1 | **Date range** | Period covered (set in Filters). |\n| 2 | **Print / Excel** | Print or export. |\n| 3 | **Revenue** | Cash Sales and Credit Sales (from the POS), less Sales Returns and Sales Discount = **Total Net Sales**. After the sample sale, **Cash Sales rose by ₱110.00** (18,442.33 → 18,552.33) and **Cost of Goods Sold by ₱92.70** (10 × 4.72 + 5 × 9.10). |\n| 4 | **Gross Profit** | Net Sales − Cost of Goods Sold. |\n| 5 | **Other income** | Interest, service fees, rebates and other income, followed further down by **Expenses** and **Net Profit (Loss)**. |"),
# item search: stock
("| 4 | **QTY = stock on hand.** 0.00 means the system has no stock. |",
 "| 4 | **QTY = stock on hand.** 0.00 means the system has no stock. Biogesic 500mg shows **1297**: the 500 received in XEMS (4.2) are already available to sell. |"),
("> **TIP:** Pharmacists can use **[F6]** to offer a cheaper brand of the same generic medicine.",
 "> **TIP:** Pharmacists can use **[F6]** to offer a cheaper brand of the same generic medicine."),
# post order
("| 2 | **Cash Tendered [F3]** | Type the money received (sample: 200). |\n| 3 | **Memo [F4]** | Customer name or note. |\n| 4 | **Clerk Code [F12]** | Code of the staff who assisted (from XEMS Workforce). **Required in this store.** |",
 "| 2 | **Cash Tendered [F3]** | Type the money received (sample: 200), then press **[Enter]** to move to Clerk Code. |\n| 3 | **Memo [F4]** | Customer name or note (sample: SAMPLE SALE - MANUAL). It prints as *Sold To* on the receipt. |\n| 4 | **Clerk Code [F12]** | Code of the staff who assisted (from XEMS Workforce). Shown as dots. **Required in this store.** |"),
("If the clerk code is blank or wrong, the POS refuses to post:\n\n![Clerk Code Not Found](images/p15_clerk_code.png)\n\n*\"Clerk Code Not Found.\"* Click **OK**, type a valid code in **Clerk Code (1)** and press **[Enter]** again.\n\nAfter posting, the POS prints the receipt on the receipt printer:\n\n![Sample POS receipt / sales invoice](images/pr_receipt_si.png)",
 "If the clerk code is blank or wrong, the POS refuses to post with *\"Clerk Code Not Found.\"* Click **OK**, type a valid code and press **[Enter]** again.\n\nPress **[Enter]** to post. The POS saves the sale and asks about the receipt:\n\n![Sale saved](images/p15_sale_saved.png)\n\n| # | Button | What it does |\n|---|---|---|\n| 1 | **Yes** | Prints the receipt directly from the POS (no Printer Service needed). |\n| 2 | **No** | No receipt. Reprint later from Sales History with **[Ctrl + P]**. |\n\nThe POS then shows *\"Transaction has been Completed\"* and clears the screen for the next customer.\n\n**Real POS receipt of the sample sale (SI#0468371):**\n\n![Real POS receipt / sales invoice](images/real_pos_receipt.png)\n\n**The effect:** stock on hand drops right away. Searching Biogesic 500mg again shows **1287** (1297 − 10):\n\n![Stock after the sale](images/p11b_stock_after_sale.png)\n\n| # | What you see |\n|---|---|\n| 1 | Search *biogesic 500*. |\n| 2 | **QTY 1287**: the 10 pieces sold were deducted. |\n\nThe sale also shows at once in XEMS **Sales History** (7.2) and in the **Income Statement** (7.5)."),
# unposted list new capture
("![Unposted sales list](images/p_28_unposted_list.png)", "![Unposted sales list](images/p13_unposted_list.png)"),
("| 4 | List | Memo, total, clerk, customer, type, date. |", "| 4 | List | Memo, total, clerk, customer, type, date (empty when nothing is held). |"),
# sales history
("| 9 | **Pager** | Pages and per-page count. |",
 "| 9 | **Pager** | Pages and per-page count. |\n| 10 | **The sample sale** | **SI#0468371 · CASH · ₱110.00 · tendered 200.00 · change 90.00 · 04:19 PM · memo SAMPLE SALE**. |"),
("| 2 | Totals | Gross, Discount, Due. |\n| 3 | **[Escape] Close** | Close. |",
 "| 2 | Totals | Gross 110.00, Discount 0.00, Due **110.00**. |\n| 3 | **[Escape] Close** | Close. |"),
# readings
("**Sample X-Reading and Z-Reading printouts (printed by the POS):**\n\n![Sample X-Reading (end of shift)](images/pr_xreading.png)\n\n![Sample Z-Reading (daily sales report)](images/pr_zreading.png)",
 "**Real X-Reading printed by the POS** (double-clicking the first cash count of the day):\n\n![Real X-Reading (end of shift)](images/real_pos_xreading.png)\n\nAfter printing, the POS shows *\"Your Document has been held in a Queue.\"* This only means the job was handed to Windows. Click **OK**.\n\n![Print queued message](images/p24_held_in_queue.png)\n\n**Illustrative Z-Reading (daily sales report):**\n\n![Illustrative Z-Reading (daily sales report)](images/pr_zreading.png)"),
# senior
("![Senior / PWD list](images/p_60_senior_pwd.png)", "![Senior / PWD list](images/p40_senior_pwd.png)"),
("![New Senior/PWD record](images/p_61_senior_new.png)\n\n| # | Field | Description |\n|---|---|---|\n| 1–3 | **First name, M.I., Last name** | As printed on the ID. |",
 "![New Senior/PWD record (sample data)](images/p41_senior_new.png)\n\n| # | Field | Description |\n|---|---|---|\n| 1 | **First Name** | As printed on the ID (sample: JUAN). |\n| 2 | **Middle Initial** | (sample: S). |\n| 3 | **Last Name** | (sample: SAMPLE). |"),
("| 4 | **ID** | OSCA / PWD ID number (must be unique). |\n| 5 | **Mobile** | Contact number. |\n| 6 | **Address** | Home address. |\n| 7 | **Save** | Saves the record. |\n| 8 | **Close** | Closes the form. |\n\n> **TIP:** Search by ID before adding. *\"Senior Citizens ID Already Used\"* means the person is already registered.",
 "| 4 | **ID** | OSCA / PWD ID number (must be unique). |\n| 5 | **Mobile Number** | Contact number. |\n| 6 | **Address** | Home address. |\n| 7 | **Save** | Saves the record. |\n| 8 | **Close** | Closes the form. |\n\nIf the ID is already registered, the POS refuses to save:\n\n![Duplicate ID](images/p42_senior_id_used.png)\n\n| # | What you see |\n|---|---|\n| 1 | The ID that is already in the registry. *\"Senior Citizens ID Already Used.\"* Search for the existing record instead of adding a new one. |\n\n> **TIP:** Search by ID before adding, so you never create duplicates."),
# cash count
("4. The POS prints the **Cash Count slip**. Sign it and submit it with the cash.\n\n![Sample cash count slip](images/pr_cashcount.png)",
 "4. The POS prints the **Cash Count slip**. Sign it and submit it with the cash.\n\nThe denomination screen looks like this (shown here in the supervisor's **Re-Cash Count** version, with ₱100 × 1 and ₱10 × 1 entered):\n\n![Cash count denominations](images/p30_recash_count.png)\n\n| # | Part | Description |\n|---|---|---|\n| 1 | **Bills** | Quantity of 1,000 / 500 / 200 / 100 / 50 / 20 bills. |\n| 2 | **Coins** | Quantity of 10 / 5 / 1 peso and 25c / 10c / 5c / 1c coins. |\n| 3 | **Cash Count** | Total counted, filled in when you click **Calculate** (here ₱110.00). |\n| 4 | **Short/Over** | Difference from the cash the system expects. |\n| 5 | **User / Get** | (Re-Cash Count only) the cashier code whose count is being corrected. |\n| 6 | **Calculate / Save / Close** | Compute the total, save the count (cannot be undone), or close without saving. |\n\n> **CAUTION:** When an admin account opens **Cash Count**, the POS shows **Re-Cash Count**, which edits another cashier's saved count. Cashiers should always do their own Cash Count under their own login.\n\n**Illustrative cash count slip:**\n\n![Illustrative cash count slip](images/pr_cashcount.png)"),
("![Cashier Sales Summary (POS)](images/p_80_cashier_summary.png)", "![Cashier Sales Summary (POS)](images/p50_cashier_summary.png)"),
# admin tools
("![Admin tools](images/p_90_admin_tools.png)", "![Admin tools](images/p60_admin_tools.png)"),
("| 4 | **Update X-Z Readings** | Recalculates reading totals. |",
 "| 4 | **Update X-Z Readings** | Recalculates reading totals. |\n| 5 | **Sync Sales to Z-Reading** | New in v4.48.226: brings posted sales into the Z-Reading totals. Use only when your administrator asks. |"),
("*Screens in Sections 9.7, 11, 12 and 13 were captured from an earlier POS build (v4.48.168). They work the same way in v4.48.*",
 "*The small warning dialogs in 9.7 and 12.1 and the system menu were captured from an earlier POS build (v4.48.168); they look the same in v4.48.*"),
]
for a, b in R:
    if a not in t:
        print("NOT FOUND:", a[:80].replace("\n", " | "))
    t = t.replace(a, b)
MD.write_text(t, encoding="utf-8")
print("done")
