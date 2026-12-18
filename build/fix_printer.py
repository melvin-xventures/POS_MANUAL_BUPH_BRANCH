"""Rewrite manual text: Printer Service serves XEMS; the POS prints on its own."""
from pathlib import Path

MD = Path(__file__).resolve().parent.parent / "XEMS_POS_Manual.md"
t = MD.read_text(encoding="utf-8")

REPL = [
    ("| **Printer Service** (desktop icon **Printer Service**) | Runs in the background | Prints receipts, cash-count slips, readings and XEMS forms (PO, voucher, OR, JV) using Crystal Reports layouts. |",
     "| **Printer Service** (desktop icon **Printer Service**) | Runs in the background for XEMS | Prints XEMS forms and reports (PO, receiving voucher, check voucher, OR, JV, stock transfer, report grids) using Crystal Reports layouts. The POS does **not** use it: the POS prints its own receipts, slips and readings. |"),
    ("**In brief:** Explains the three programs (XEMS, POS and Printer Service), who uses each one, and how they share one database.",
     "**In brief:** Explains the three programs, who uses each one, and how they connect: the POS and XEMS share one database, and the Printer Service prints for XEMS."),
    ("2. Open **Printer Service** (it goes straight to the system tray; nothing pops up).\n3. Open **POS v4.48.226** and log in (cashiers).\n4. Open **XEMS** and log in (back-office staff).",
     "2. Open **POS v4.48.226** and log in (cashiers). The POS prints its own receipts.\n3. On the back-office PC, open **Printer Service** (it goes straight to the system tray; nothing pops up).\n4. Open **XEMS** and log in (back-office staff)."),
    ("**In brief:** The order to open the programs so that the POS can sell and every printout comes out.",
     "**In brief:** The order to open the programs so that the POS can sell and XEMS can print."),
    ("After posting, the Printer Service prints the receipt:", "After posting, the POS prints the receipt on the receipt printer:"),
    ("**Sample X-Reading and Z-Reading printouts (Printer Service):**", "**Sample X-Reading and Z-Reading printouts (printed by the POS):**"),
    ("4. The Printer Service prints the **Cash Count slip**.", "4. The POS prints the **Cash Count slip**."),
    ("# Part C — Printer Service and printouts", "# Part C — Printing and sample printouts"),
    ("**In brief:** The Printer Service prints every receipt, slip, report and form for both programs. This part also shows a sample of each printout.",
     "**In brief:** Who prints what: the POS prints its own receipts and slips, and the Printer Service prints everything for XEMS. This part also lists every sample printout."),
    ("**In brief:** The background program that turns POS and XEMS print requests into printed receipts, slips and forms.",
     "**In brief:** The background program that turns XEMS print requests into printed forms and reports."),
    ("The Printer Service is a small program that does all printing for the POS **and** XEMS. When the POS posts a sale or XEMS clicks **Print**, the job is sent to the Printer Service, which fills a Crystal Reports layout and prints it on the default printer.",
     "The Printer Service is a small program made **for XEMS**. XEMS runs in a browser and cannot print formatted documents by itself, so when you click **Print** (or the printer icon on a report), XEMS sends the job to the Printer Service, which fills a Crystal Reports layout and prints it on the default printer.\n\nThe **POS does not need the Printer Service**: it has its own printing for receipts, cash count slips, readings and return slips."),
    ("- It must stay running all day. If it is closed, nothing prints, even though the sale is saved.\n- Receipts go to the receipt printer (e.g. **EPSON TM-T82X**, 80 mm). Larger forms go to the default printer or **Bullzip PDF Printer** (saves a PDF instead of printing).",
     "- It must stay running while XEMS is used. If it is closed, XEMS print buttons do nothing, even though the record is saved.\n- XEMS forms go to the default printer, or to **Bullzip PDF Printer** to save a PDF instead of printing."),
    ("| Printout | Printed from | Layout |\n|---|---|---|\n| Sales invoice / receipt (small or **Big Invoice**) | POS – posting a sale, Ctrl+P reprint | INV_POS / INV_POS_BIG |\n| Cash count slip | POS – Cash Count, Cashier Sales Summary | Cash count report |\n| X-Reading (end of shift) / Z-Reading (daily) | POS – Sales History ▸ Readings | Shift / daily reports |\n| Return slip (refund / replacement) | POS – Sales Returns | Return slip |\n| Purchase Order",
     "**Printed by the Printer Service (XEMS):**\n\n| Printout | Printed from | Layout |\n|---|---|---|\n| Purchase Order"),
    ("| Report grids (ledgers, aging, cashier summary…) | XEMS – Reports ▸ printer icon | Crt_Reports |\n",
     "| Report grids (ledgers, aging, cashier summary…) | XEMS – Reports ▸ printer icon | Crt_Reports |\n\n**Printed by the POS itself (no Printer Service needed):**\n\n| Printout | Printed from |\n|---|---|\n| Sales invoice / receipt (small or **Big Invoice**) | Posting a sale; **Ctrl+P** reprint in Sales History |\n| Cash count slip | Cash Count; Cashier Sales Summary (double-click) |\n| X-Reading (end of shift) / Z-Reading (daily) | Sales History ▸ Readings |\n| Return slip (refund / replacement) | Sales Returns |\n"),
    ("**If nothing prints:**\n\n1. Check that the Printer Service icon is in the system tray. If not, open it from the desktop.\n2. Check that the printer is on, has paper and is not jammed.\n3. Reprint from **Sales History** (**Ctrl+P**) or the XEMS record's **Print** button. The sale itself is already saved.\n4. *\"Your Document has been held in a Queue\"* means the job is waiting. Fix the printer and it prints automatically, or reprint.",
     "**If XEMS does not print:**\n\n1. Check that the Printer Service icon is in the system tray of the XEMS PC. If not, open it from the desktop.\n2. Check that the printer is on, has paper and is not jammed.\n3. Click the record's **Print** button again. The record itself is already saved.\n\n**If the POS does not print:** check the receipt printer (power, paper, cable), then reprint from **Sales History** with **Ctrl+P**. *\"Your Document has been held in a Queue\"* means the job is waiting; fix the printer and it prints, or reprint."),
    ("| Nothing prints | Printer Service closed or printer offline | See Section 14. |",
     "| XEMS Print does nothing | Printer Service closed or printer offline | Open Printer Service; see Section 14. |\n| POS receipt does not print | Receipt printer offline or out of paper | Fix the printer; reprint with Ctrl+P in Sales History. |"),
    ("10. **Keep the Printer Service running** and check that the first receipt of the day prints.",
     "10. **Check that the first POS receipt of the day prints**, and keep the Printer Service running on the XEMS PC."),
    ("**Sample PO printout (Printer Service):**", "**Sample PO printout (XEMS, via the Printer Service):**"),
]
for a, b in REPL:
    if a not in t:
        print("NOT FOUND:", a[:70])
    t = t.replace(a, b)
MD.write_text(t, encoding="utf-8")
print("done")
