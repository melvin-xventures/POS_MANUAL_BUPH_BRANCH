# Xventures Enterprise Management System (XEMS) & Point of Sale v4.48 — Operations Manual

**Xventures Technologies**
Covers: XEMS — Xventures Enterprise Management System (Accounting System, web) · POS – ACCTG – LTS v4.48 · Xventures Printer Service (Trade 5.38.08)

---

## How to read this manual

Every screenshot uses the same light markings, so the screen stays readable:

| Mark | Meaning |
|---|---|
| **Blue numbered badge** ① ② ③ | Matches the numbered row in the table under the picture |
| **Thin blue outline** | The button, field or area being described |
| **Dimmed background** | Everything that is *not* being described is shaded slightly, so the highlighted parts stand out |
| **Blue arrow with a white label** | The action to take (click, double-click, type) |
| **Blurred text** | Staff and customer names hidden for privacy |
| **"SAMPLE" watermark** | An illustrative printout made with training data. Printouts **without** the watermark are printouts of the sample transactions saved in the demo database. |

Keyboard keys are written in square brackets, the way the programs show them: **[F2]**, **[Enter]**, **[Ctrl + O]**.

All screenshots were taken at **1920 × 1080**, the most common desktop screen size, so they look the way XEMS and the POS look on a typical office or counter PC.

The worked examples in this manual were **saved** in the demo database, so you can see their effect on stock, the books and the reports: **PO#0000616**, **VPT#0001450**, **JV#0006405** and POS sale **SI#0468371**.

> **TIP** boxes give shortcuts and good habits.
>
> **CAUTION** boxes warn about steps that change sales, stock or accounting records.

---

## 1. System overview

**In brief:** Explains the three programs, who uses each one, and how they connect: the POS and XEMS share one database, and the Printer Service prints for XEMS.

The store runs on three programs that share **one database**:

![How XEMS, the POS and the Printer Service work together](images/flow_system.png)

| Program | Who uses it | What it does |
|---|---|---|
| ![XEMS](images/icon_xems.png) **XEMS**<br>Xventures Enterprise Management System (Accounting System) | Bookkeeper, purchaser, branch manager, admin | Web-based back office. Holds all setup (branches, staff, items, prices, accounts), purchasing, collections, journal entries and every report. |
| ![POS](images/icon_pos.png) **POS v4.48** | Cashiers | Front counter: sells items, takes payments, records returns, Senior/PWD discounts, cash counts and X/Z readings. |
| ![Printer Service](images/icon_printer.png) **Printer Service** | Runs in the background for XEMS | Prints XEMS forms and reports (PO, receiving voucher, check voucher, OR, JV, stock transfer, report grids) using Crystal Reports layouts. The POS does **not** use it: the POS prints its own receipts, slips and readings. |
| ![Xventures Program Updater](images/icon_updater.png) **Xventures Program Updater** | Admin / IT, once per PC (then whenever there is an update) | Downloads and installs the POS, the Printer Service and the XEMS Browser, keeps them up to date, and installs **Crystal Reports**, which the POS and the Printer Service need to run (1.2). |

**Most setup is done in XEMS.** The POS only *uses* what XEMS defines: if an item, price, cashier or member is wrong at the counter, fix it in XEMS, not in the POS.

### 1.1 Start-up order every morning

**In brief:** The order to open the programs so that the POS can sell and XEMS can print.

1. Make sure the **server PC** is on (it runs the database and the XEMS web server).
2. Open **POS v4.48** and log in (cashiers). The POS prints its own receipts.
3. On the back-office PC, open **Printer Service** (it goes straight to the system tray; nothing pops up).
4. Open **XEMS** and log in (back-office staff).

### 1.2 Installing and updating: Xventures Program Updater

**In brief:** One program installs everything a PC needs: Crystal Reports first, then the POS, the Printer Service and the XEMS Browser. Later it is also how you get updates.

Open **Xventures Program Updater** from its desktop icon (the updater adds this icon to the desktop the first time it runs).

![Xventures Program Updater on a new PC: nothing installed yet](images/u01_updater_main.png)

| # | Item | What it means |
|---|---|---|
| 1 | **POS** | The Point of Sale. *Not installed* on a new PC; afterwards it shows the installed version. |
| 2 | **Printer Service** | Prints XEMS forms and reports. |
| 3 | **XEMS Browser** | The XEMS program used to open the back office. |
| 4 | **Install / Update** | **Install** when the program is not on this PC yet. **Update** when it is: the updater checks for a newer version, installs it if there is one, then opens the program. |
| 5 | **Crystal Reports** | Required by the POS and the Printer Service. **✓ Crystal Reports 13.0.27** = installed. If it is missing the button reads **Install Crystal Reports** (or **Update Crystal Reports** when an older version is installed). |
| 6 | **Status line** | *Ready*, or what is running now (for example *POS: Downloading POS*). |

> **CAUTION:** Close the POS before opening the updater. If the POS is open, the updater stops with *"Please Close the POS first"*. Only one copy of the updater can run at a time.

**First-time installation, in this order:**

1. **Crystal Reports.** Click the button at the bottom right (5) and follow *Installing Crystal Reports* below. Restart the PC when it is done.
2. **POS.** Click **Install** on the POS row. The updater connects, downloads, installs and then opens the POS at its login screen.
3. **Printer Service.** Click **Install** on the Printer Service row. When it finishes, the Printer Service starts in the system tray.
4. **XEMS Browser** (back-office PCs only). Click **Install**. The XEMS setup program opens: approve the Windows prompt and let it finish. The updater then sets the XEMS start page to your store's XEMS address and reopens XEMS.

#### Installing Crystal Reports

When Crystal Reports is missing, the button at the bottom right reads **Install Crystal Reports**:

![Crystal Reports not installed yet](images/u06_crystal_missing.png)

| # | Item | What it means |
|---|---|---|
| 1 | **Install Crystal Reports** | Click to download and install it. |
| 2 | **Status line** | *Ready*: the program rows can still be used while Crystal Reports installs. |

The first time, the updater downloads the installer (about 110 MB) and keeps it, so later installs and repairs start straight away. The status bar shows the progress:

![Downloading, then installing Crystal Reports](images/u07_crystal_download.png)

| # | What you see | Meaning |
|---|---|---|
| 1–2 | *Downloading Crystal Reports 11% … 55%* | Download in progress. |
| 3 | *Installing Crystal Reports…* | Download finished; the Windows installer is open. |

Then the SAP Crystal Reports installer opens. Click through it:

![SAP Crystal Reports installer, page by page](images/u08_crystal_wizard.png)

| # | Installer page | What to do |
|---|---|---|
| 1 | **Welcome** | Click **Next**. |
| 2 | **License Agreement** | Select **I accept the License Agreement**, then **Next**. Approve the Windows admin prompt if one appears. |
| 3 | **The following applications should be closed** | Lists programs that use Crystal Reports, here *Avts Printer* (the Printer Service). Close it from the system tray (right-click › Exit), then click **Retry**. |
| 4 | **Copying new files** | Wait; it takes about a minute. |
| 5 | **Successfully installed** | Click **Finish**. |
| 6 | **You must restart your system** | Click **Yes** to restart now, or **No** to restart later (restart before using the POS or the Printer Service). |

Back in the updater, the button turns green and a message confirms the install:

![Crystal Reports installed](images/u09_crystal_done.png)

| # | Item | What it means |
|---|---|---|
| 1 | **✓ Crystal Reports 13.0.27** | Installed and up to date. |
| 2 | **Message** | *Crystal Reports has been installed. Please restart the computer to finish the installation.* |
| 3 | **OK** | Closes the message. Restart the PC before opening the POS or the Printer Service. |

> **TIP:** Install Crystal Reports **before** the POS and the Printer Service, or close them first. If they are open, the installer stops at page 3 until they are closed.

#### Installing the POS, the Printer Service and the XEMS Browser

**While a program installs**, its progress screen shows the four stages:

![Installing the POS: download in progress](images/u02_updater_progress.png)

| # | Item | What it means |
|---|---|---|
| 1 | **Current step** | What is happening now and which version is being installed. |
| 2 | **Back** | Returns to the list; the install keeps running in the background. You can start another program meanwhile (the status line then shows how many updates are running). |
| 3 | **Connect › Download › Install › Launch** | ✓ = done, blue circle = current stage. |
| 4 | **Progress bar** | Download or extraction progress. |
| 5 | **Size, speed and %** | For example *5.8 MB of 7.1 MB · 3.3 MB/s · 82%*. |
| 6 | **Status line** | Which program is busy. |

![From download to launch: Downloading › Launching › POS is ready](images/u05_updater_stages.png)

**When it is done**, the row shows **✓ Done** for a moment, then its button changes to **Update**:

![Printer Service installed; POS already shows Update](images/u03_updater_done.png)

| # | Item | What it means |
|---|---|---|
| 1 | **POS** | Installed: shows the installed version and an **Update** button. |
| 2 | **Printer Service** | *Printer Service is ready*: installed and started. |
| 3 | **Done** | The install finished without errors. |

#### Repairing Crystal Reports

Clicking the Crystal Reports button when it is already installed asks whether to run the installer again:

![Crystal Reports repair prompt](images/u04_crystal_repair.png)

| # | Item | What it means |
|---|---|---|
| 1 | **Message** | The installed Crystal Reports version. |
| 2 | **Yes** | Runs the installer again to repair Crystal Reports (use this when POS readings or XEMS printouts fail to print). |
| 3 | **No** | Leaves it as it is. |

> **TIP:** The **Update** button is also a safe way to open the POS or the Printer Service: if the version is already current, the updater says *Already up to date* and simply opens the program. Updating replaces the old program and its desktop shortcut, so cashiers always open the latest version.

> **TIP:** The updater needs an internet connection. If it says *No internet connection*, check the network and click the button again. A download that was cut off is downloaded again automatically.

---

# Part A — Xventures Enterprise Management System (Accounting System)

**In brief:** XEMS (Xventures Enterprise Management System) is the back office: setup, purchasing, payables, collections, journals and all reports. Anything the POS sells or prints is defined here first.

## 2. Getting around XEMS

**In brief:** How to find any screen in XEMS: the top bar, the General menu, the side menu, and the list layout every module shares.

XEMS opens in its own browser window (**XEMS**). After you log in you land on the **Dashboard**.

### 2.1 Top bar and the General menu

**In brief:** The General menu holds company-wide setup lists: branches, staff, item classifications and accounting setup.

![XEMS top bar and General menu](images/x01_general_menu.png)

| # | Area | What it is for |
|---|---|---|
| 1 | **General** column | Company setup: **Branches, Payment Terms, Workforce** (staff), **Signatures, Permission Preset**. |
| 2 | **Inventory** column | Item classification lists: **Category, Sub-Category, Drug Class, Generic Name, Packaging, Shelves**. |
| 3 | **Beginning** column | Accounting setup: **Clearing, Direct Balances** (opening balances), **FS Formats, Chart Accounts, Auto Entry Accounts**. |
| 4 | **☰ Side menu** | Opens the daily work menu (Merchants, Inventory, Transactions, Stock Transfer, Reports). |
| 5 | **Search** | Quick search across records. |

### 2.2 The side menu

**In brief:** The side menu (☰) holds the day-to-day modules: Merchants, Inventory, Transactions, Stock Transfer and Reports.

Click **☰** (top-left) to open it. Click a heading to expand it.

![Side menu](images/x03_sidemenu.png)

| # | Heading | Contains |
|---|---|---|
| 1 | **Merchants** | **Members**, **Senior Citizen**, **Vendors** |
| 2 | **Inventory** | **Inventory Listing**, **Promo Items Listing**, **Stock Adjustment** (Regular / Vendor), **Price Management**, **Barcode Registration** |
| 3 | **Transactions** | Purchasing, payables, collections and journals (see 2.3) |
| 4 | **Stock Transfer** | **Stock Request**, **ST-Out Picklist**, **Stock Transfer** |
| 5 | **Reports** | All XEMS reports (Section 7) |

### 2.3 The Transactions menu

**In brief:** Every document that moves money or stock in XEMS starts in this menu: orders, receiving, bills, payments and journal entries.

![Transactions menu](images/x04_sidemenu_transactions.png)

| # | Menu item | Use it to… |
|---|---|---|
| 1 | **Purchase Order** | Order stock from a vendor (Section 4.1) |
| 2 | **Receiving** | Receive a vendor delivery into stock; creates a **VPT#** (Voucher Payable Trade) (4.2) |
| 3 | **Receiving – Branches** | Receive stock transferred from another branch |
| 4 | **Collections** | Record payments from members/customers (Section 5) |
| 5 | **Voucher Payable** | Bills to pay to vendors (4.3) |
| 6 | **Check Issuance** | Pay vouchers by check (4.3) |
| 7 | **Journal Entry** | Manual accounting entries (Section 6) |
| 8 | **Bank Deposit** | Record cash deposited to the bank |
| 9 | **AR Debit/Credit Memo** | Adjust a customer/member balance |
| 10 | **AP Debit/Credit Memo** | Adjust a vendor balance |

### 2.4 How every list screen works

**In brief:** Every XEMS module opens on a list like this one. Learn it once to search, sort, open, print and export in any module.

All XEMS lists (branches, items, POs, collections…) share the same layout:

![A typical XEMS list: Branches](images/x02_branches.png)

| # | Control | Description |
|---|---|---|
| 1 | **Search-by drop-down** | Choose the field to search (Branch, Name, PO#…). |
| 2 | **Search box** | Type and press **[Enter]**. Many lists also have **date-from / date-to** boxes. |
| 3 | **Action buttons** | **Create** (new record), **View** (open the selected row), **Print**, **Excel**. Select a row first, then click View. |
| 4 | **Column headers** | Click a header to sort; click again to reverse. |

At the bottom of every list (scroll down) are the **pager** (Previous / page numbers / Next) and **View** (rows per page: 25, 50, 100…).

> **TIP:** When a list looks empty, check the date-from/date-to boxes and the status filter (e.g. **Open**) before assuming the record is missing.

---

## 3. One-time setup (do this before the POS can sell)

**In brief:** The master data that must exist before the first sale: branches, staff, accounts, items, vendors, members and prices.

![XEMS setup order](images/flow_setup.png)

### 3.1 Branches and Payment Terms

**In brief:** Branches identify each store (name, TIN, manager, warehouse). Payment Terms set how many days customers and vendors have to pay.

**General ▸ Branches** holds each store's name, code, TIN, address, manager and designated warehouse. **General ▸ Payment Terms** defines terms such as *Due on receipt* or *30 days*, which XEMS uses to compute due dates on receiving and credit sales.

### 3.2 Workforce (staff) — this is where POS users come from

**In brief:** The staff master list. Each person's code becomes their POS cashier/clerk code, and their branch assignment decides where they can log in.

![Workforce listing](images/x06_workforce.png)

| # | Column | Why it matters |
|---|---|---|
| 1 | **Code** | The staff code. Cashiers' and clerks' codes are what the POS asks for as **Clerk Code** and shows as the cashier on reports. |
| 2 | **Assignment** | The branch the person works in. A POS login *"Outside Branch Scope"* means this is wrong. |
| 3 | **Position** | Job title (Branch Manager, Pharmacist In-Charge, Bookkeeper…). |
| 4 | **Credit-Line Trade / SNL** | Branch where the employee's own credit purchases are charged. |
| 5 | **Search** | Find a person by name or code. |

**General ▸ Permission Preset** controls which menus and reports each role can open. Only an administrator should change it.

### 3.3 Chart of Accounts

**In brief:** The list of accounting accounts that every transaction posts to. It drives the Trial Balance, Income Statement and Balance Sheet.

![Chart of Accounts](images/x05_chart_accounts.png)

| # | Column | Description |
|---|---|---|
| 1 | **Search** | Find an account by name. |
| 2 | **Account #** | Account code (e.g. **111** Cash on Hand, **120** Cash Sales, **253** Petty Cash Fund). |
| 3 | **Type** | ASSET, LIABILITY, EQUITY, REVENUE or EXPENSES. Decides where the account appears in the financial statements. |
| 4 | **Balance** | Current balance from all posted transactions. |

Opening balances are entered once in **Beginning ▸ Direct Balances**. **Auto Entry Accounts** tells XEMS which accounts POS sales, returns and collections post to.

> **CAUTION:** Do not rename or delete accounts that already have transactions. Ask your accountant to create a new account instead.

### 3.4 Item master (Inventory Listing)

**In brief:** The catalogue of everything the store sells: names, barcodes, prices, costs, shelves and stock. The POS reads its items from here.

**☰ ▸ Inventory ▸ Inventory Listing** shows every item the POS can sell.

![Inventory listing](images/x10_inventory_listing.png)

| # | Control | Description |
|---|---|---|
| 1 | **Status filter** | All / Active / Inactive items. |
| 2 | **Search** | Item name, barcode or ID. |
| 3 | **Category filter** | Limit the list to one category. |
| 4 | **Buttons** | **View** (open item), **Update Shelves**, **Print**, **Excel**, **Count Slip** (printable stock-count sheet). |
| 5 | **Barcode** | The code scanned at the POS. |
| 6 | **Cost / Price / Markups** | Latest cost, selling price and markup percentages. |
| 7 | **Shelf / Status** | Shelf location shown on the POS, and Active/Inactive. |

Select an item and click **View** to see the full item record:

![Item record](images/x11_item_view.png)

| # | Area | Description |
|---|---|---|
| 1 | **Item Name** | Name printed on receipts and shown in the POS search. |
| 2 | **Prices** | **Regular/Walk-In Price**, **Member Price**, **Special Price**, **Latest Cost**. The POS uses the walk-in price unless a member is selected. |
| 3 | **MOA / Re-Order Point** | **MOA** (Memorandum of Agreement): the value agreed with the supplier for this item under a memorandum of agreement. **Re-Order Point**: the stock level that triggers the **Reorder Point List** report. |
| 4 | **Flags** | **Barcoded**, **Expirable** (asks for lot/expiry on receiving), **Medicine**. |
| 5 | **Classification** | Generic Name, Parent, **Category, Sub Category, Drug Class**. |
| 6 | **Vendor / Shelf / Status** | Main vendor, shelf code and Active status. |
| 7 | **Modify** | Edit the item. |
| 8 | **Back** | Return to the list. |

Price changes are done in batches through **Inventory ▸ Price Management** (each batch is logged with who made it and when). New barcodes are added in **Barcode Registration**.

### 3.5 Members, Senior Citizens and Vendors

**In brief:** The people and companies the store deals with: member customers, Senior/PWD discount holders and suppliers.

- **Merchants ▸ Members**: member customers (member price, credit line, patronage).
- **Merchants ▸ Senior Citizen**: Senior/PWD registry used for the 20% discount (the POS can also add records, Section 11).
- **Merchants ▸ Vendors**: suppliers used in POs and receiving.

---

## 4. Purchasing cycle

**In brief:** How stock is ordered, received, billed and paid for: Purchase Order → Receiving → Voucher Payable → Check Issuance.

![Purchasing cycle](images/flow_purchasing.png)

### 4.1 Purchase Order (PO)

**In brief:** A purchase order is the request sent to a vendor for items and quantities. It does not change stock or accounting until it is received.

**☰ ▸ Transactions ▸ Purchase Order** lists all POs.

![Purchase order listing](images/x20_po_listing.png)

| # | Control | Description |
|---|---|---|
| 1 | **PO#** | Search field. |
| 2 | **Status** | **Open** (not yet fully received), Closed, All. |
| 3 | **Date range** | From / to dates. |
| 4 | **Search** | Keyword (vendor, PO#, memo). |
| 5 | **Create** | New purchase order. |
| 6 | **Print** | Prints the selected PO through the Printer Service. |
| 7 | **Status column** | Open POs can still be loaded into Receiving. |
| 8 | **New PO** | The sample **PO#0000616** saved below appears at the top: Golden Century Marketing, ref. SAMPLE-0001, ₱2,360.00, **Open**. |

**Creating a PO — sample entry (saved)**

1. Click **Create**.
2. **Vendor**: click the box, type part of the name (e.g. *GOLDEN*) and press **[Enter]**. XEMS shows the vendor's **AP Balance**.
3. **Item**: click the first item row, type part of the item name and pick it from the list.

![Picking an item](images/x21_po_item_search.png)

| # | What you see |
|---|---|
| 1 | Selected vendor. |
| 2 | **AP Balance**: what the store still owes this vendor. |
| 3 | Item suggestions as you type. |
| 4 | The number in brackets is the **current stock** of each item. |

4. Double-click the **Quantity** cell, type the quantity and press **[Tab]**. The **Expected Rate** (last cost) fills in and the **Amount** is computed.
5. Add a **Ref. No** and a **Note**, then click **Save**.

![Sample PO entry](images/x22_po_new_sample.png)

| # | Field | Sample value |
|---|---|---|
| 1 | Vendor | GOLDEN CENTURY MARKETING (1003) |
| 2 | AP Balance | Shown automatically |
| 3 | Item line | BIOGESIC 500MG TAB (PIECE) · rate 4.72 · qty 500 · amount 2,360.00 |
| 4 | TOTAL | ₱2,360.00 |
| 5 | Ref. No | SAMPLE-0001 |
| 6 | Note | Free text for the purchaser |
| 7 | **Save** | Saves the PO and gives it a PO# |
| 8 | **Cancel** | Leaves without saving (XEMS asks *"Leave site?"*; click **Leave**) |

After **Save**, XEMS confirms and offers to print:

![PO saved](images/x22b_po_saved.png)

| # | Button | What it does |
|---|---|---|
| 1 | **Print Order** | Sends the PO to the **Printer Service**, which opens a print preview (below). |
| 2 | **Close** | Closes the message. You can print later with **Print** on the PO list. |

**The Printer Service preview** opens in its own window on top of XEMS (if you don't see it, click its icon on the taskbar):

![Printer Service preview of PO#0000616](images/ps_po_preview.png)

| # | Part | Description |
|---|---|---|
| 1 | **Preview window** | Titled with the document number (**PO#0000616**). Use the arrows to page through and the magnifier to zoom. |
| 2 | **Print icon** | Opens the Windows **Print** dialog. Pick the printer (here **Bullzip PDF Printer**, which saves a PDF) and click **Print**. |

**PO printout from the Printer Service (PO#0000616):**

![Purchase order printout](images/real_ps_po.png)

### 4.2 Receiving (vendor delivery)

**In brief:** Receiving records what the vendor actually delivered. Saving it adds the items to stock and creates the bill to pay (VPT#, Voucher Payable Trade).

**☰ ▸ Transactions ▸ Receiving** records what actually arrived. Saving it **adds the stock** and creates a **VPT#** (Voucher Payable Trade).

![Receiving listing](images/x23_receiving_listing.png)

| # | Control | Description |
|---|---|---|
| 1 | **VPT#** | Search field. |
| 2 | **Date range** | From / to. |
| 3 | **Search** | Vendor, reference, VPT#. |
| 4 | **Create** | New receiving. |
| 5 | **Balance** | Amount still unpaid on each voucher. |
| 6 | **New receiving** | The sample **VPT#0001450** saved below: Golden Century Marketing, INV-SAMPLE-1001, ₱2,360.00, unpaid. |

**Receiving — sample entry (saved)**

1. Click **Create** and choose the **Vendor**.
2. Click **Purchase Orders [Insert]** (or press **[Insert]**). The **Open Transactions** window lists the vendor's open POs:

![Loading an open PO](images/x24a_receiving_load_po.png)

| # | Control | Description |
|---|---|---|
| 1 | **Open PO** | PO#0000616 for ₱2,360.00, dated 12/16/2026. |
| 2 | **Add PO** | Copies the PO's items, quantities and costs into the receiving. |
| 3 | **[Esc] Close** | Closes the window. |

3. Type the **LOT#** and **EXPIRY** of each line, the supplier's **Invoice #** and a **Memo**, then click **Save**.

![Sample receiving entry](images/x24_receiving_new_sample.png)

| # | Field | What to enter |
|---|---|---|
| 1 | **Vendor** | Supplier on the delivery receipt / invoice. |
| 2 | **Purchase Orders [Insert]** | Press **[Insert]** to load an open PO; its items and quantities fill in automatically. |
| 3 | **Payment Method** | Checking Account, Cash, etc. |
| 4 | **Reference # / Invoice #** | The supplier's invoice or DR number (sample: INV-SAMPLE-1001). |
| 5 | **Terms / Receive Date / Due Date** | Due date follows the payment terms. |
| 6 | **Loaded PO** | The PO that was added (PO#0000616 · ₱2,360.00). Click **Remove** to take it off. |
| 7 | **Item line** | PO#0000616 · BIOGESIC 500MG TAB · **LOT# L2412A** · **EXPIRY 12/31/2028** · barcode · **QTY 500** · **COST 4.72** · amount 2,360.00. |
| 8 | **Totals** | Items, accounts, volume rebates, decimal adjustment (short/over) and **AMOUNT DUE**. |
| 9 | **Save** | Posts the receiving: stock goes up and a VPT# is created. **[F7] Barcode** (bottom) lets you scan items in. |

XEMS asks you to confirm, because a receiving **cannot be undone**:

![Confirm receiving](images/x24b_receiving_confirm.png)

| # | Button | What it does |
|---|---|---|
| 1 | **Continue** | Posts the receiving. |
| 2 | **Cancel** | Goes back to the form. |

It then shows *"Good Job! Data has been Saved Successfully"* with **Print Items**. Clicking it sends the voucher to the Printer Service:

![Document sent to the Printer Service](images/x24c_document_sent.png)

*"Document has been Sent. Check your task bar for printer Window."* Click **OK** (1), then open the Printer Service preview from the taskbar and print it as in 4.1.

**Receiving / voucher printout (VPT#0001450):**

![Receiving voucher printout](images/real_ps_vpt.png)

### 4.2.1 The effect: the item's stock card

To see an item's movement history, open any PO or Receiving form, put the cursor on an item line and press **[F10]**. The **Stock Card** opens in a new tab.

![Stock card after the sample receiving](images/x12_stockcard_after_receiving.png)

| # | Part | Description |
|---|---|---|
| 1 | **The sample receiving** | **VPT#0001450 · 12/16/2026 · QTY-IN 500** · balance **1,297** · cost 4.72 · expiry 12/31/2028 · batch L2412A · Golden Century Marketing · ₱2,360.00. |
| 2 | **QTY-OUT** | Each POS sale (SI# cash, CI# credit) takes stock out. |
| 3 | **Balance** | Running stock after every movement: 797 before the receiving, **1,297** after. |
| 4 | **Expiry / Batch / Vendor** | Filled in from the receiving, so expiring lots can be traced. |
| 5 | **Totals** | Total IN, total OUT and **BALANCE** for the item. Click the underlined numbers for details. |
| 6 | **Stock card tab** | Opens as a separate tab: *BIOGESIC 500MG TAB (PIECE) – 1659*. |

> **CAUTION:** Check quantities, lot numbers and expiry dates against the actual delivery before saving. Receiving changes inventory and the vendor's payable balance.

### 4.3 Voucher Payable and Check Issuance

**In brief:** Voucher Payable lists the bills owed to vendors. Check Issuance pays them and prints the check voucher.

- **Voucher Payable** lists the VPT# (Voucher Payable Trade) bills created by receiving (plus manual bills such as utilities).
- **Check Issuance** pays one or more vouchers. It records the bank account, check number and date, reduces the vendor's balance and prints the **check voucher (CV)**.
- Use **AP Debit/Credit Memo** for vendor returns, price adjustments and rebates.

---

## 5. Collections (payments from members and customers)

**In brief:** Collections record payments on credit (charge) sales and other receivables, and issue the official receipt (OR#).

**☰ ▸ Transactions ▸ Collections** records payments on credit (charge) sales made at the POS, issuing an **OR#** official receipt.

![Collections listing](images/x25_collections_listing.png)

| # | Control | Description |
|---|---|---|
| 1 | **Create** | New collection. |
| 2 | **OR#** | Official receipt number. |
| 3 | **Status** | Cash, Check, etc. |
| 4 | **Search** | Find a payee, OR# or reference. |

![New collection](images/x26_collection_new.png)

| # | Field | Description |
|---|---|---|
| 1 | **Payee** | The member/customer paying. |
| 2 | **[Insert] Transactions** | Loads the payee's unpaid credit invoices (**CI#**) into the list below. |
| 3 | **Account** | Where the money goes (e.g. **Cash on Hand (111)**) with its current balance. Here it shows ₱134,140.77, which is ₱1,000 lower than before because of the sample journal entry in Section 6. |
| 4 | **Payment Date / Check Date** | Dates of the payment. |
| 5 | **Ref # / Check No.** | Check number or reference. |
| 6 | **Outstanding Transactions** | Each unpaid invoice with due date, original amount and open balance. Type the amount paid in **Payment**. |
| 7 | **Memo** | Notes. |
| 8 | **Save** | Posts the collection and prints the official receipt. |

![Illustrative official receipt (collection)](images/pr_or.png)

> **TIP:** POS cashiers' collections also appear in the **Cashier Sales Summary** report and must be included in their cash count.

---

## 6. Journal Entries

**In brief:** Manual debit/credit entries for anything no other module records, such as cash over/short, remittances and corrections.

Use **☰ ▸ Transactions ▸ Journal Entry** for entries that no other screen creates: cash count over/short, remittances, reclassifications and corrections.

![Journal entry listing](images/x27_je_listing.png)

| # | Control | Description |
|---|---|---|
| 1 | **JV#** | Search field. |
| 2 | **Date range** | From / to. |
| 3 | **Create** | New journal entry. |
| 4 | **New entry** | The sample **JV#0006405** saved below (₱1,000.00). |
| 5 | **Memo** | Explanation of each entry. Always write one. |

**Sample entry: replenishing petty cash (saved)**

![Sample journal entry](images/x28_je_new_sample.png)

| # | Field | Sample value |
|---|---|---|
| 1 | **Journal Date** | 12/16/2026 |
| 2 | **Book Register** | General Journal Register – JV# |
| 3 | **Debit line** | 253 Petty Cash Fund · Debit 1,000.00 · "Replenish petty cash" |
| 4 | **Credit line** | 111 Cash on Hand · Credit 1,000.00 |
| 5 | **TOTAL** | Debits ₱1,000.00 = Credits ₱1,000.00. XEMS only saves a **balanced** entry. |
| 6 | **Memo** | Sample entry: petty cash replenishment (user manual demo) |
| 7 | **Save** | Saves the entry as JV#0006405 and offers **Print Journal**. |

**Journal voucher printout from the Printer Service (JV#0006405):**

![Journal voucher printout](images/real_ps_jv.png)

**The effect:** Petty Cash Fund goes up and Cash on Hand goes down by ₱1,000. See the Trial Balance in 7.4.

---

## 7. XEMS Reports

**In brief:** All reports in one place: accounting, inventory, management and other reports, each with filters, printing and Excel export.

Click **☰ ▸ Reports**. Reports are grouped into four columns:

![Reports page](images/x40_reports_index.png)

| # | Group | Reports |
|---|---|---|
| 1 | **Accounting** | Account Ledger (and Summary), **Income Statement, Balance Sheet, Trial Balance**, Transactions Journal, AR Ledger, AP Ledger, PDC Receivable/Payable Schedule, Expense Ledger |
| 2 | **Inventory** | Below Cost, Detailed Inventory, Inventory Batch, **Inventory Summary**, Group Summary, Expired Items, No Movement Stock, Out of Stock, **Reorder Point List**, Stock Movement Summary, Sales by SKU, Sales Ranked by SKU |
| 3 | **Management** | **Cashier Sales Summary**, Clerk Sales Summary, Credit Listing, **Sales History**, Sales Return, Patronage, Aging (Members / Vendors), Clerk Key Result Area, Gross Profit Margin, Sales per Station, Real-Time Daily Offtake |
| 4 | **Other** | History (Members / Vendors), Purchases per Vendor, Promo Items, Cash Count, Network reports |

Every report has the same controls: the **Filters** button (top-right) for dates and options, a **printer** icon (prints through the Printer Service) and an **Excel** icon (export). **Blue underlined amounts** can be clicked to drill down to the transactions behind them.

### 7.1 Cashier Sales Summary — the POS cash check

**In brief:** Lists every POS cash count with its sales, collections and over/short. The bookkeeper's main tool for checking cashiers.

Shows every POS **cash count** (shift) with its sales, collections and over/short. This is where the bookkeeper checks the cashiers.

![Cashier Sales Summary](images/x41_rpt_cashier_summary.png)

| # | Item | Description |
|---|---|---|
| 1 | **Date range** | Period covered. |
| 2 | **Cash** | Total cash counted for the period. |
| 3 | **Print / Excel** | Print or export. |
| 4 | **Filters** | Choose staff and dates (below). |
| 5 | **One row per cash count** | Ref (CC#), cashier code, name, date/time, member and non-member sales, cash, GCash and credit sales, returns, collections, **Net Cash**, **Cash Count**, **Over/Short**. |
| 6 | **Summary** | Cash Sales − Cash Returns + Collections = **Net Sales**; compared with **Cash Count** to give **Over** or **Short**. |

![Report filters](images/x42_rpt_filters.png)

| # | Filter | Description |
|---|---|---|
| 1 | **Staff** | One cashier or ALL. |
| 2 | **Date range** | From / to. |
| 3 | **Apply Filters** | Re-runs the report. |

### 7.2 Sales History

**In brief:** Every POS sale (SI# cash, CI# credit) with amounts, discounts, returns and unpaid balances.

Every POS sale: **SI#** = cash sales invoice, **CI#** = credit (charge) invoice.

![Sales History report](images/x44_rpt_sales_history.png)

| # | Item | Description |
|---|---|---|
| 1 | **Header** | Date range, member filter, type (ALL / cash / credit) and total balance. |
| 2 | **Generate DATA-III** | Generates the DATA-III sales export file for the selected period. |
| 3 | **The sample POS sale** | **SI#0468371 · 12/16/2026 16:19 · clerk 4576 · WALK-IN · ₱110.00**. It appears here as soon as the cashier posts it. |
| 4 | **Code** | SI# / CI# invoice number. Matches the number on the customer's receipt. |
| 5 | **Clerk Code** | The clerk entered in the POS Post Order window. |
| 6 | **Balance** | Unpaid amount of credit sales; collections bring it to zero. |

### 7.3 Inventory Summary

**In brief:** Quantity and value (at cost) of the items in stock for the selected period.

![Inventory Summary report](images/x45_rpt_inventory_summary.png)

| # | Item | Description |
|---|---|---|
| 1 | **Date range** | Period covered (set in Filters). |
| 2 | **TOTAL** | Total value (qty × cost) of the listed items. |
| 3 | **Print** | Print through the Printer Service. |
| 4 | **Sample item** | BIOGESIC 500MG TAB (ID 1659) now appears, valued at cost 4.72. Its net movement in the period includes the 500 received. |
| 5 | **Page total** | Total quantity and value; it rose from ₱14,678.76 to ₱16,637.56 after the sample receiving. |

### 7.4 Trial Balance

**In brief:** The balance of every account as of a date. Total debits must equal total credits, which proves the books are in balance.

![Trial Balance](images/x43_rpt_trial_balance.png)

| # | Item | Description |
|---|---|---|
| 1 | **As-of date** | Balances up to this date. |
| 2 | **Print / Excel** | Print or export. |
| 3 | **Debit** | Debit balances (assets, expenses). |
| 4 | **Credit** | Credit balances (liabilities, equity, revenue). Total debits must equal total credits. |
| 5 | **Effect of the sample JE** | **253 Petty Cash Fund = ₱36,000.00**, up from ₱35,000.00 before JV#0006405 was saved. Cash on Hand went down by the same ₱1,000. |

### 7.5 Income Statement (Statement of Financial Performance)

**In brief:** Shows sales, cost of goods sold, other income and expenses for a period, ending in net profit or loss.

![Income Statement](images/x46_rpt_income_statement.png)

| # | Section | Description |
|---|---|---|
| 1 | **Date range** | Period covered (set in Filters). |
| 2 | **Print / Excel** | Print or export. |
| 3 | **Revenue** | Cash Sales and Credit Sales (from the POS), less Sales Returns and Sales Discount = **Total Net Sales**. After the sample sale, **Cash Sales rose by ₱110.00** (18,442.33 → 18,552.33) and **Cost of Goods Sold by ₱92.70** (10 × 4.72 + 5 × 9.10). |
| 4 | **Gross Profit** | Net Sales − Cost of Goods Sold. |
| 5 | **Other income** | Interest, service fees, rebates and other income, followed further down by **Expenses** and **Net Profit (Loss)**. |

> **TIP:** Run the **Trial Balance** first. If debits and credits do not match, fix that before printing the Income Statement or Balance Sheet.

---

# Part B — Point of Sale v4.48

**In brief:** The POS is the cashier's program at the counter: selling, payments, returns, Senior/PWD discounts, cash counts and readings.

## 8. The POS main screen and Sales menu

**In brief:** The POS home screen and the SALES menu that opens every cashier function.

Start **POS v4.48** from the desktop and log in with your user code and password. The green bar shows the store name, **Point of Sale v4.48**, the time and the date. Check the date every morning: sales are recorded with it.

Click **SALES** (top-right) to open the menu:

![POS Sales menu](images/p02_sales_menu.png)

| # | Menu item | Use it to… | Section |
|---|---|---|---|
| 1 | **Transaction** | Sell (main cashier screen) | 9 |
| 2 | **Sales History** | Find, view and reprint sales; X/Z readings; export | 10 |
| 3 | **Sales Returns** | View returns and refunds | 10.4 |
| 4 | **Senior / PWD** | Register Senior Citizen / PWD customers | 11 |
| 5 | **Cash Count** | End-of-shift drawer count | 12.1 |
| 6 | **Cashier Sales Summary** | Shift summary with over/short | 12.2 |
| 7 | **Admin Tools** | Supervisor-only fixes | 13 |

> **CAUTION:** Only one copy of the POS can run per computer. A second copy shows *"Application Instance is Already Running."* Click **OK** and use the window already open.

---

## 9. Selling (Transaction screen)

**In brief:** The main cashier screen, used for every customer: find items, set quantities, apply discounts, choose payment, post and print.

![A cashier's day](images/flow_daily.png)

### 9.1 Screen tour

**In brief:** What each part of the Transaction screen is for, and its shortcut key.

![Transaction screen](images/p10_transaction.png)

| # | Field / area | Key | Description |
|---|---|---|---|
| 1 | Transaction # | – | Shows **00000** until the first item is added. |
| 2 | Member ID | **[F1]** | Leave blank for walk-in. Enter a member ID for member price or credit sales. |
| 3 | Member lookup | **[F3]** | Find a member by name. |
| 4 | Item search | **[F2]** | Scan a barcode or type part of the name. |
| 5 | Search mode | **[F5]** | **NAME** or **BARCODE**. |
| 6 | Shelf | – | Shelf location of the highlighted item. |
| 7 | Results | **[F6]** | Barcode, item, **QTY on hand**, price. **[F6]** searches by **generic name**. |
| 8 | Quantity | **[Enter]** | Quantity of the selected item. |
| 9 | Price / Total | – | Unit price and line total. |
| 10 | Credit Balance / Line | – | For members with credit. |
| 11 | **Pre-Order List** | **[Home]** | The customer's basket. |
| 12 | Shortcut legend | – | **[F10] Promo, [F12] Discount Code, [F11] Select Batch, [Insert] Post Order, [Ctrl+O] Payment Options, [Ctrl+C] Cancel, [Ctrl+U] Unposted, [Ctrl+S] Save as Unposted** |
| 13 | Totals | – | **TOTAL, DISCOUNT, AMOUNT DUE**. |

### 9.2 Find the item

**In brief:** Search by name, barcode or generic name, check stock and shelf, then select the item.

Press **[F2]**, type part of the name (or scan the barcode) and wait a moment for the list.

![Item search](images/p11_item_search.png)

| # | What you see |
|---|---|
| 1 | Search text, here *biogesic*. |
| 2 | Search mode **NAME**. |
| 3 | The item to sell. Click or use the arrow keys, then press **[Enter]**. |
| 4 | **QTY = stock on hand.** 0.00 means the system has no stock. Biogesic 500mg shows **1297**: the 500 received in XEMS (4.2) are already available to sell. |
| 5 | **[F6] Search via Generic** finds all brands of one generic (e.g. paracetamol). |

> **TIP:** Pharmacists can use **[F6]** to offer a cheaper brand of the same generic medicine.

### 9.3 Enter the quantity

**In brief:** Type the quantity and press Enter to add the item to the customer's basket.

Type the quantity and press **[Enter]**. The item moves to the basket and the cursor returns to the search box.

![Items in the basket](images/p12_order_items.png)

| # | What changed |
|---|---|
| 1 | A transaction number was assigned (**0287761**). |
| 2 | Basket lines: 10 × Biogesic 500mg @ 5.50 = 55.00 and 5 × Yakult @ 11.00 = 55.00. |
| 3 | **ITEM COUNT: 2**. |
| 4 | **AMOUNT DUE ₱110.00**. |
| 5 | Search box selected and ready for the next item. |

Use **[F11] Select Batch** to choose a specific lot/expiry, and **[Del]** in the basket (**[Home]**) to remove a line.

### 9.4 Discount code [F12]

**In brief:** Applies an approved discount (including Senior/PWD) to the current sale using a discount code.

![Discount code](images/p16_discount.png)

| # | Control | Description |
|---|---|---|
| 1 | **DISCOUNT ▾** | Discount type (by code). |
| 2 | **Code** | Type the discount code from your supervisor (Senior/PWD uses its own code). |
| 3 | **Apply** | Applies it; the DISCOUNT total updates. |
| 4 | **[Esc] Cancel** | Close without a discount. |

### 9.5 Payment options [Ctrl + O]

**In brief:** Chooses how the customer pays when it is not cash: credit, GCash, PayMaya, QR or subsidy.

Choose the payment type **before** posting when the customer does not pay cash.

![Payment options](images/p17_payment_options.png)

| # | Control | Description |
|---|---|---|
| 1 | **Payment type** | **CASH, CREDIT** (charge to member), **GCASH, RICE SUBSIDY, PAYMAYA, BPI-QRPH**. Use the arrow keys. |
| 2 | **Cancel [Escape]** | Close without changes. |
| 3 | **Select [Enter]** | Apply the selected type. |

### 9.6 Post the order [Insert]

**In brief:** Completes the sale: enter the cash received and the clerk code, post, give change and hand over the printed receipt.

Press **[Insert]**. The **CASH TRANSACTION** window opens.

![Cash transaction (Post Order) window](images/p14_post_order.png)

| # | Field | Description |
|---|---|---|
| 1 | **AMOUNT DUE** | Amount to collect. |
| 2 | **Cash Tendered [F3]** | Type the money received (sample: 200), then press **[Enter]** to move to Clerk Code. |
| 3 | **Memo [F4]** | Customer name or note (sample: SAMPLE SALE - MANUAL). It prints as *Sold To* on the receipt. |
| 4 | **Clerk Code [F12]** | Code of the staff who assisted (from XEMS Workforce). Shown as dots. **Required in this store.** |
| 5 | **[F10] Options · [Enter] Post Order · [Escape] Cancel** | Post with **[Enter]**; **[Escape]** returns to the basket. |
| 6 | **Change** | Change to give back (sample: 90.00). |
| 7 | **[F1] Big Invoice · [F2] Dual Print** | Full-size invoice instead of the small receipt; print two copies. |

If the clerk code is blank, wrong, or assigned to another branch, the POS refuses to post with *"Clerk Code Not Found."* Click **OK**, type a valid code for this branch and press **[Enter]** again.

Press **[Enter]** to post. The POS saves the sale and asks about the receipt:

![Sale saved](images/p15_sale_saved.png)

| # | Button | What it does |
|---|---|---|
| 1 | **Yes** | Prints the receipt directly from the POS (no Printer Service needed). |
| 2 | **No** | No receipt. Reprint later from Sales History with **[Ctrl + P]**. |

The POS then shows *"Transaction has been Completed"* and clears the screen for the next customer.

**POS receipt of the sample sale (SI#0468371):**

![POS receipt / sales invoice](images/real_pos_receipt.png)

**The effect:** stock on hand drops right away. Searching Biogesic 500mg again shows **1287** (1297 − 10):

![Stock after the sale](images/p11b_stock_after_sale.png)

| # | What you see |
|---|---|
| 1 | Search *biogesic 500*. |
| 2 | **QTY 1287**: the 10 pieces sold were deducted. |

The sale also shows at once in XEMS **Sales History** (7.2) and in the **Income Statement** (7.5).

> **TIP:** Read the **AMOUNT DUE** aloud, count the cash in front of the customer, and count the change back.

### 9.7 Hold a sale (unposted) and cancel

**In brief:** Park a sale while a customer steps away and recall it later, or cancel the whole basket.

- **[Ctrl + S] Save as Unposted** parks the current basket so you can serve the next customer. Type a memo (customer name) so you can find it later.
- **[Ctrl + U] Unposted** opens the held sales list. Select one to load it back. The basket must be empty first.
- **[Ctrl + C] Cancel Order** discards the basket after a **Yes** confirmation (*"Your Current Transaction Has Been Canceled."*).

![Unposted sales list](images/p13_unposted_list.png)

| # | Control | Description |
|---|---|---|
| 1 | **[F5]** search field | Memo, clerk, customer… |
| 2 | **[F6]** keyword | Text to find. |
| 3 | **Show** | Lists matching held sales. |
| 4 | List | Memo, total, clerk, customer, type, date (empty when nothing is held). |
| 5 | **[F8] Refresh** | Reload the list. |

![Save or cancel the current sale first](images/p_26_unposted_warning.png)

> **CAUTION:** Held sales **block the Cash Count**. Post or cancel every one before closing your shift.

---

## 10. Sales History, reprints and readings

**In brief:** Look up past sales, reprint receipts, export sales, and print the X and Z readings.

### 10.1 Find a sale

**In brief:** Search posted or unposted sales by number, cashier, customer, memo or date, and export them to text or PDF.

**SALES ▸ Sales History**

![POS Sales History](images/p20_sales_history.png)

| # | Control | Description |
|---|---|---|
| 1 | **Readings** | X-Reading and Z-Reading (10.3). |
| 2 | **Type** | ALL, CASH, CREDIT… |
| 3 | **Status** | **POSTED** or **UNPOSTED**. |
| 4 | **Search by** | TR #, cashier, customer, memo. |
| 5 | **Keyword** | e.g. an SI number. |
| 6 | **From / To** | Date range (opens on today). |
| 7 | **Show** | Runs the search. |
| 8 | **Export Text / Export PDF** | Saves the listed sales as a text file (receipt soft copy) or a PDF. |
| 9 | **Pager** | Pages and per-page count. |
| 10 | **The sample sale** | **SI#0468371 · CASH · ₱110.00 · tendered 200.00 · change 90.00 · 04:19 PM · memo SAMPLE SALE**. |

### 10.2 View and reprint

**In brief:** Shows the items of one sale and reprints its receipt.

Double-click a row:

![Transaction details](images/p21_history_details.png)

| # | Area | Description |
|---|---|---|
| 1 | Item lines | **QTY**, **RQTY** (returned qty), item, price, total. |
| 2 | Totals | Gross 110.00, Discount 0.00, Due **110.00**. |
| 3 | **[Escape] Close** | Close. |
| 4 | **[Ctrl + P] Print Receipt** | Reprints the receipt (marked *RePrint*). |

### 10.3 X-Reading and Z-Reading

**In brief:** The X-Reading summarises one cashier's shift. The Z-Reading closes and summarises the whole day.

![Readings menu](images/p22_readings_menu.png)

| # | Option | Description |
|---|---|---|
| 1 | **X-Reading** | End-of-shift report per cashier. Can be printed any time; does not close the day. |
| 2 | **Z-Reading** | Daily sales report. Print **once, at the end of the day**. |

![X-Reading list](images/p23_xreading.png)

| # | Control | Description |
|---|---|---|
| 1 | **Search by** | Cashier, etc. |
| 2 | **From / To** | Date range. |
| 3 | **Show** | Lists the cash counts. |
| 4 | **Row** | One per cash count: code, name, date, cash sales, credit sales, returns, collections, net cash, cash count. Double-click to print that X-Reading. |
| 5 | **Totals** | Cash Sales, Cash Returns, Collections, Net Cash, Cash Count, Short/Over. |

**X-Reading printed by the POS** (double-clicking the first cash count of the day):

![X-Reading (end of shift)](images/real_pos_xreading.png)

After printing, the POS shows *"Your Document has been held in a Queue."* This only means the job was handed to Windows. Click **OK**.

![Print queued message](images/p24_held_in_queue.png)

**Illustrative Z-Reading (daily sales report):**

![Illustrative Z-Reading (daily sales report)](images/pr_zreading.png)

**Reading the Z-Reading:** *Grand Beg. Sales* + *Grand Sales of the Day* = *Grand End. Sales* (the running total since the POS was installed; it must never go down). *Total Deductions* (discounts, returns, voids) are subtracted from gross sales to give **Net Sales**. *Short / Over* = Actual Cash Count − Cash on Hand.

### 10.4 Sales Returns

**In brief:** Lists refunds and replacements recorded against original sales invoices.

**SALES ▸ Sales Returns** lists completed returns. A return is always tied to the original SI#; the returned quantity appears as **RQTY** in that sale's details. The POS asks *"Would you like to Print Return Slip?"*; answer **Yes** and give the slip to the customer.

> **CAUTION:** Returns change cash and stock. Process them only with supervisor approval and the original receipt.

---

## 11. Senior Citizen / PWD registry

**In brief:** Registers Senior Citizen and PWD customers (name, ID and contact details) so their statutory discount can be applied and reported.

![Senior / PWD list](images/p40_senior_pwd.png)

| # | Control | Description |
|---|---|---|
| 1 | **[F5]** search field | Field to search. |
| 2 | **[F6]** keyword | Name or ID. |
| 3 | **Show** | List matches. |
| 4 | **[F7] Open/Close** | Show or hide the entry form. |
| 5 | **[Ctrl + N] New** | New record. |
| 6 | **[F8] Refresh** | Reload. |

![New Senior/PWD record (sample data)](images/p41_senior_new.png)

| # | Field | Description |
|---|---|---|
| 1 | **First Name** | As printed on the ID (sample: JUAN). |
| 2 | **Middle Initial** | (sample: S). |
| 3 | **Last Name** | (sample: SAMPLE). |
| 4 | **ID** | OSCA / PWD ID number (must be unique). |
| 5 | **Mobile Number** | Contact number. |
| 6 | **Address** | Home address. |
| 7 | **Save** | Saves the record. |
| 8 | **Close** | Closes the form. |

If the ID is already registered, the POS refuses to save:

![Duplicate ID](images/p42_senior_id_used.png)

| # | What you see |
|---|---|
| 1 | The ID that is already in the registry. *"Senior Citizens ID Already Used."* Search for the existing record instead of adding a new one. |

> **TIP:** Search by ID before adding, so you never create duplicates.

---

## 12. End of shift

**In brief:** What every cashier does before leaving: clear held sales, count the drawer, and check the over/short.

### 12.1 Cash Count

**In brief:** Records the cash in the drawer by denomination and prints the signed cash count slip. Cannot be undone once saved.

**SALES ▸ Cash Count** records the drawer by denomination. If held sales exist you first see:

![Clear unposted sales first](images/p_70_cashcount_unposted_warning.png)

Then:

1. Enter the **quantity of each bill and coin** (1,000 down to 1 centavo).
2. Enter checks and any **add-on cash** in their fields.
3. Check the total, then confirm. *"Once you Continue this Process, It Cannot be Undone."*
4. The POS prints the **Cash Count slip**. Sign it and submit it with the cash.

The denomination screen looks like this (shown here in the supervisor's **Re-Cash Count** version, with ₱100 × 1 and ₱10 × 1 entered):

![Cash count denominations](images/p30_recash_count.png)

| # | Part | Description |
|---|---|---|
| 1 | **Bills** | Quantity of 1,000 / 500 / 200 / 100 / 50 / 20 bills. |
| 2 | **Coins** | Quantity of 10 / 5 / 1 peso and 25c / 10c / 5c / 1c coins. |
| 3 | **Cash Count** | Total counted, filled in when you click **Calculate** (here ₱110.00). |
| 4 | **Short/Over** | Difference from the cash the system expects. |
| 5 | **User / Get** | (Re-Cash Count only) the cashier code whose count is being corrected. |
| 6 | **Calculate / Save / Close** | Compute the total, save the count (cannot be undone), or close without saving. |

> **CAUTION:** When an admin account opens **Cash Count**, the POS shows **Re-Cash Count**, which edits another cashier's saved count. Cashiers should always do their own Cash Count under their own login.

**Illustrative cash count slip:**

![Illustrative cash count slip](images/pr_cashcount.png)

**Reading the slip:** *Net Cash* = Cash Sales − Returns + Collections (what the system expects in cash). *Cash Count* = the money you counted. *Short/Over* = Cash Count − Net Cash. Credit sales are listed but are not cash.

### 12.2 Cashier Sales Summary

**In brief:** Per-shift summary of sales, returns, collections, cash counted and over/short, with reprint of each cash count.

![Cashier Sales Summary (POS)](images/p50_cashier_summary.png)

| # | Control | Description |
|---|---|---|
| 1 | **Search by** | Cashier, etc. |
| 2 | **Keyword** | Name or code. |
| 3 | **From / To** | Date range. |
| 4 | **Show** | List the shifts. |
| 5 | **Totals** | Cash sales, cash returns, collections, **Net Cash, Cash Count, Short/Over**. |

Double-clicking a row reprints that shift's cash count. The same data appears in XEMS **Reports ▸ Cashier Sales Summary** (7.1).

---

## 13. Admin Tools and system menu (supervisors)

**In brief:** Supervisor-only corrections (re-cash count, posting held or credit sales, recalculating readings), plus terminal configuration and logout.

![Admin tools](images/p60_admin_tools.png)

| # | Button | What it does |
|---|---|---|
| 1 | **Re-Cash Count** | Reopens a cash count for correction. |
| 2 | **Post Credit SNL** | Posts pending credit (charge) transactions. |
| 3 | **Post Unposted** | Posts all held sales at once. |
| 4 | **Update X-Z Readings** | Recalculates reading totals. |
| 5 | **Sync Sales to Z-Reading** | New in v4.48.226: brings posted sales into the Z-Reading totals. Use only when your administrator asks. |

![System menu](images/p_03_system_menu.png)

| # | Option | Description |
|---|---|---|
| 1 | **Config** | Terminal settings (administrator). |
| 2 | **Logout** | Ends your session. Always log out when you leave the counter. |

> **CAUTION:** Admin tools change accounting records and cannot easily be undone.

*The small warning dialogs in 9.7 and 12.1 and the system menu were captured from an earlier POS build (v4.48.168); they look the same in v4.48.*

---

# Part C — Printing and sample printouts

**In brief:** Who prints what: the POS prints its own receipts and slips, and the Printer Service prints everything for XEMS. This part also lists every sample printout.

## 14. Xventures Printer Service

**In brief:** The background program that turns XEMS print requests into printed forms and reports.

The Printer Service is a small program made **for XEMS**. XEMS runs in a browser and cannot print formatted documents by itself, so when you click **Print** (or the printer icon on a report), XEMS sends the job to the Printer Service, which fills a Crystal Reports layout and prints it on the default printer.

The **POS does not need the Printer Service**: it has its own printing for receipts, cash count slips, readings and return slips.

- Start it from the **Printer Service** desktop icon. It opens **hidden in the system tray** (the arrow next to the clock) as *Xventures-Printer*.
- It must stay running while XEMS is used. If it is closed, XEMS print buttons do nothing, even though the record is saved.
- XEMS forms go to the default printer, or to **Bullzip PDF Printer** to save a PDF instead of printing.

**How an XEMS print works, step by step** (tested with PO#0000616, VPT#0001450 and JV#0006405):

1. In XEMS, click **Print Order / Print Items / Print Journal** after saving, or **Print** on a list or report.
2. XEMS answers *"Document has been Sent. Check your task bar for printer Window."* Click **OK**.
3. The Printer Service opens a **preview window** titled with the document number (see 4.1). Click its taskbar icon if it is behind XEMS.
4. Click the **printer icon** in the preview, choose the printer and click **Print**.
5. With **Bullzip PDF Printer**, a *Create File* window asks where to save the PDF. Untick *Open the document after creation* if you don't need to view it.

**Printed by the Printer Service (XEMS):**

| Printout | Printed from | Layout |
|---|---|---|
| Purchase Order | XEMS – Purchase Order ▸ Print | RPTC_PO |
| Receiving / Voucher Payable | XEMS – Receiving / Voucher Payable | RPTC_VPT |
| Check Voucher | XEMS – Check Issuance | RPTC_CV |
| Official Receipt | XEMS – Collections | RPTC_OR |
| Journal Voucher | XEMS – Journal Entry | RPTC_JV |
| Stock Transfer | XEMS – Stock Transfer | RPTC_ST |
| Report grids (ledgers, aging, cashier summary…) | XEMS – Reports ▸ printer icon | Crt_Reports |

**Printed by the POS itself (no Printer Service needed):**

| Printout | Printed from |
|---|---|
| Sales invoice / receipt (small or **Big Invoice**) | Posting a sale; **Ctrl+P** reprint in Sales History |
| Cash count slip | Cash Count; Cashier Sales Summary (double-click) |
| X-Reading (end of shift) / Z-Reading (daily) | Sales History ▸ Readings |
| Return slip (refund / replacement) | Sales Returns |

**If XEMS does not print:**

1. Check that the Printer Service icon is in the system tray of the XEMS PC. If not, open it from the desktop.
2. Check that the printer is on, has paper and is not jammed.
3. Click the record's **Print** button again. The record itself is already saved.

**If the POS does not print:** check the receipt printer (power, paper, cable), then reprint from **Sales History** with **Ctrl+P**. The message *"Your Document has been held in a Queue"* appears after every POS print job; if no paper comes out, fix the printer and reprint.

### 14.1 Sample printouts at a glance

**In brief:** Where to find each printout in this manual. "Sample entry" printouts come from the sample transactions saved in the demo database; "Illustrative" ones are training mock-ups (marked SAMPLE).

| Printout | Printed by | Kind | Section |
|---|---|---|---|
| Purchase order PO#0000616 | Printer Service (XEMS) | Sample entry | 4.1 |
| Receiving voucher VPT#0001450 | Printer Service (XEMS) | Sample entry | 4.2 |
| Journal voucher JV#0006405 | Printer Service (XEMS) | Sample entry | 6 |
| Official receipt (collection) | Printer Service (XEMS) | Illustrative | 5 |
| Sales invoice / receipt SI#0468371 | POS | Sample entry | 9.6 |
| X-Reading (end of shift) | POS | Sample entry | 10.3 |
| Z-Reading (daily) | POS | Illustrative | 10.3 |
| Cash count slip | POS | Illustrative | 12.1 |

### 14.2 Printouts from XEMS (Printer Service)

**In brief:** What each XEMS form looks like when the Printer Service prints it, using the sample transactions saved for this manual.

#### Purchase Order — PO#0000616

Printed from **Purchase Order ▸ Print Order** (after saving) or **Print** on the PO list. Shows the supplier, PO status and date, each product with cost, quantity, quantity served (SGTD) and amount, the reference, memo, total, and Prepared / Checked / Approved By lines.

![Purchase Order printout (PO#0000616)](images/real_ps_po.png)

#### Receiving / Voucher Payable — VPT#0001450

Printed from **Receiving ▸ Print Items** after saving. Shows the supplier, bill and due dates, the supplier's invoice reference, each product with barcode/lot, expiry, quantity and cost, the memo, totals and **Amount Due**, and Encoded / Checked By.

![Receiving voucher printout (VPT#0001450)](images/real_ps_vpt.png)

#### Journal Voucher — JV#0006405

Printed from **Journal Entry ▸ Print Journal** after saving. Shows the journal date and register, each account with debit, credit and remarks, the balanced totals, the memo, and Prepared / Checked / Approved By.

![Journal voucher printout (JV#0006405)](images/real_ps_jv.png)

#### Official Receipt — collection (illustrative)

Printed from **Collections** after saving. Shows who paid, the payment date and account, each invoice paid and the total received.

![Official receipt printout (illustrative)](images/pr_or.png)

### 14.3 Printouts from the POS

**In brief:** What the POS prints directly on the receipt printer, without the Printer Service.

#### Sales invoice / receipt — SI#0468371

Printed when the cashier answers **Yes** to *"Would you like to Print the Receipt?"*, or reprinted with **[Ctrl + P]** in Sales History. Shows the SI#, date and time, clerk, each item with quantity and price, sub-total, discount, **Amount Due**, tendered and **Change**, the VAT breakdown, *Sold To* details, and the POS provider's accreditation.

![POS receipt (SI#0468371)](images/real_pos_receipt.png)

#### X-Reading — end of shift

Printed by double-clicking a cash count in **Sales History ▸ Readings ▸ X-Reading**. Shows the cashier, beginning cash, cash/credit/services sales, returns, collections, expenses, cash on hand, actual cash count and **Short/Over**.

![X-Reading printout](images/real_pos_xreading.png)

#### Z-Reading — daily sales report (illustrative)

Printed once at the end of the day from **Sales History ▸ Readings ▸ Z-Reading**. Adds the running grand totals, VAT breakdown, discounts, returns, voids and **Total Net Sales**.

![Z-Reading printout (illustrative)](images/pr_zreading.png)

#### Cash count slip (illustrative)

Printed when the cashier saves the **Cash Count**, or reprinted from the Cashier Sales Summary. Shows sales, returns, collections, **Net Cash**, **Cash Count**, **Short/Over** and the count of each denomination, with the cashier's signature line.

![Cash count slip (illustrative)](images/pr_cashcount.png)

---

## 15. Worked example: one item from purchase to report

**In brief:** Follows one item through every module, from purchase order to the financial reports, to show how XEMS and the POS connect.

Every step below was **actually saved** in the demo database on 12/16/2026; the results are what the system showed afterwards.

| Step | App | Action | Result seen in the system |
|---|---|---|---|
| 1 | XEMS | Create and save **PO** for 500 × Biogesic 500mg @ 4.72 from Golden Century, ref. SAMPLE-0001 (4.1) | **PO#0000616**, ₱2,360.00, status **Open**; printed through the Printer Service |
| 2 | XEMS | **Receiving**: Add PO#0000616, lot L2412A, expiry 12/31/2028, invoice INV-SAMPLE-1001, Save → Continue (4.2) | **VPT#0001450** payable ₱2,360.00; stock card line **+500**, balance 797 → **1,297** |
| 3 | XEMS | **Journal Entry**: Dr Petty Cash Fund 1,000 / Cr Cash on Hand 1,000 (6) | **JV#0006405**; Petty Cash 35,000 → **36,000**; Cash on Hand 135,140.77 → **134,140.77** |
| 4 | POS | Sell 10 × Biogesic + 5 × Yakult, cash ₱200, clerk 4576, **[Enter]** (9) | **SI#0468371** receipt; change ₱90; POS stock 1,297 → **1,287** |
| 5 | XEMS | **Reports ▸ Sales History** (7.2) | SI#0468371, ₱110.00, clerk 4576 at the top |
| 6 | XEMS | **Reports ▸ Income Statement** (7.5) | Cash Sales **+110.00**; Cost of Goods Sold **+92.70** |
| 7 | XEMS | **Reports ▸ Inventory Summary** (7.3) | Biogesic 500mg listed; total value ₱14,678.76 → ₱16,637.56 |
| 8 | POS | End of shift: **Cash Count** under the cashier's own login (12.1) | Cash count slip; shift appears in Cashier Sales Summary (7.1) |
| 9 | XEMS | **Check Issuance** pays VPT#0001450 (4.3) | Vendor balance goes down |

---

## 16. Keyboard cheat sheet (POS)

**In brief:** All POS shortcut keys on one page. Print it and keep it at the counter.

| Key | Action |
|---|---|
| **F1** | Member ID |
| **F2** | Item search (scan / type) |
| **F3** | Member lookup |
| **F5** | Search mode NAME ↔ BARCODE |
| **F6** | Search via generic name |
| **Enter** | Select item / add quantity / post |
| **Home** | Go to the basket (Pre-Order List) |
| **Del** | Remove the selected basket line |
| **F10** | Promo |
| **F11** | Select batch (lot / expiry) |
| **F12** | Discount code |
| **Insert** | Post order (payment window) |
| **Ctrl + O** | Payment options (Cash, Credit, GCash, PayMaya, QR…) |
| **Ctrl + S** | Save as unposted (hold) |
| **Ctrl + U** | Open unposted sales |
| **Ctrl + C** | Cancel order |
| **Ctrl + P** | Reprint receipt (in sale details) |
| **Esc** | Close / cancel the current pop-up |

**In the Post Order window:** **F3** cash tendered · **F4** memo · **F12** clerk code · **F10** options · **F1** big invoice · **F2** dual print.

**XEMS:** **[Insert]** loads POs into Receiving and invoices into Collections · **[F7]** barcode entry in Receiving · **[Tab]** moves to the next cell in item grids.

---

## 17. Troubleshooting

**In brief:** Common messages and problems, what causes them, and how to fix them.

| Problem / message | Cause | Fix |
|---|---|---|
| *Application Instance is Already Running* | POS already open | Use the open window. |
| *Please Close the POS first* (updater) | The Xventures Program Updater was opened while the POS is running | Close the POS, then open the updater again. |
| *No internet connection* (updater) | The PC is offline | Check the network cable / Wi-Fi and click Install / Update again. |
| POS readings or XEMS printouts do not print / Crystal Reports error | Crystal Reports is missing or damaged | Open the Xventures Program Updater and install Crystal Reports (or click it and choose **Yes** to repair) (1.2). |
| *Clerk Code Not Found* | Clerk code blank, wrong, or assigned to another branch | Enter a valid Workforce code for this branch (check the employee's branch in XEMS Workforce). |
| *User Login Failed – Outside Branch Scope* | Staff assigned to another branch | Fix **Assignment** in XEMS Workforce. |
| Item not found / wrong price at POS | Item inactive, or price not updated | Check the item in XEMS **Inventory Listing**; update via **Price Management**. |
| QTY shows 0.00 but stock is on the shelf | Delivery not yet received in XEMS | Post the **Receiving**; or do a **Stock Adjustment** after a count. |
| *You are Required to Clear ALL Unposted Transactions* | Held sales exist | **Ctrl+U**, then post or cancel each one. |
| *Cash Count must be equal or greater than the Recorded Sales* | Count lower than cash sales | Recount the drawer. |
| XEMS Print does nothing | Printer Service closed or printer offline | Open Printer Service; see Section 14. |
| *Document has been Sent. Check your task bar for printer Window.* | Normal XEMS message | Click OK, then open the Printer Service preview from the taskbar and print. |
| *Your Document has been held in a Queue* (POS) | Normal message after a POS print | Click OK. If nothing printed, check the printer and reprint. |
| Cash Count opens as **Re-Cash Count** | Logged in with an admin account | Log in as the cashier to do the shift's own count. |
| POS receipt does not print | Receipt printer offline or out of paper | Fix the printer; reprint with Ctrl+P in Sales History. |
| XEMS list is empty | Date or status filter | Widen the dates; set status to All. |
| XEMS shows *Leave site?* | Unsaved changes on a form | **Cancel** to stay, **Leave** to discard. |
| Trial Balance does not balance | Incomplete or one-sided entry | Review recent Journal Entries; call the accountant. |
| *Could Not Connect to Server* | Network / server PC off | Check cable/Wi-Fi and the server PC; do not keep re-posting. |

---

## 18. Tips to operate the system better

**In brief:** Good habits for setup, speed at the counter, cash control and clean books.

**Set up once, correctly (XEMS)**

1. **Fix data at the source.** Items, prices, staff and members live in XEMS. The POS only shows them.
2. **Mark medicines Expirable** so receiving asks for lot and expiry, and the **Expired Items** report works.
3. **Set re-order points** on fast movers and check the **Reorder Point List** before writing POs.
4. **Use Price Management** for price changes so every change is logged with who and when.
5. **Always write a memo/note** on POs, journal entries and collections. Six months later it is the only explanation.

**Speed at the counter (POS)**

6. **Work from the keyboard:** F2 → scan → qty → Enter → Insert → cash → Enter.
7. **Scan barcodes** whenever possible; register missing barcodes in XEMS **Barcode Registration**.
8. **Use [F6] generic search** to offer alternatives when a brand is out of stock.
9. **Hold, don't cancel:** Ctrl+S for customers who step away, and type their name in the memo.

**Cash control**

10. **Check that the first POS receipt of the day prints**, and keep the Printer Service running on the XEMS PC.
11. **Clear unposted sales** before Cash Count.
12. **Count twice** before saving the Cash Count. It cannot be undone.
13. **Review Over/Short daily** in XEMS Cashier Sales Summary. Small repeated shortages point to a process problem.
14. **Print the Z-Reading once a day** and file it with the cash count slips.

**Accounting hygiene**

15. **Reconcile weekly:** Trial Balance → AR/AP ledgers → Inventory Summary.
16. **Post collections the same day** so member balances and aging stay correct.
17. **Never share passwords.** Every sale, edit and report is recorded under the logged-in user. Log out when you leave.

---

## 19. Glossary

**In brief:** Short definitions of the document numbers, terms and abbreviations used in XEMS and the POS.

| Term | Meaning |
|---|---|
| **XEMS** | Xventures Enterprise Management System (Accounting System): the web-based back office covered in Part A. |
| **SI#** | Sales invoice number of a cash sale. |
| **CI#** | Charge (credit) invoice number of a credit sale. |
| **PO#** | Purchase order number. |
| **VPT#** | Voucher Payable Trade: the payable number created by Receiving for a vendor delivery. |
| **OR#** | Official receipt number of a collection. |
| **JV#** | Journal voucher number. |
| **CC#** | Cash count reference. |
| **Unposted** | A held sale, not yet completed. |
| **RQTY** | Quantity already returned on a sale line. |
| **X-Reading** | End-of-shift report; does not close the day. |
| **Z-Reading** | End-of-day sales report. |
| **Short / Over** | Cash counted minus the cash the system expects. |
| **Clerk Code** | Staff code (XEMS Workforce) of the person who assisted the sale. |
| **AP / AR** | Accounts payable (owed to vendors) / accounts receivable (owed by members). |
| **MOA** | Memorandum of Agreement: the value agreed with the supplier for an item, shown in the item record. |
| **Walk-In** | A customer without a member account. |
