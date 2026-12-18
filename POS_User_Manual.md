# Point of Sale v4.48.168.11 — User Manual

**CES Hardware Depot Incorporated · xVentures Technologies POS**
Version covered: Point of Sale v4.48.168.11 (POS – ACCTG – LTS) · Manual date: December 16, 2026

---

## How to read this manual

Every screenshot in this manual is marked up the same way:

| Mark | Meaning |
|---|---|
| **Red numbered circle** ① ② ③ | Matches the numbered row in the table under the picture |
| **Red box with yellow highlight** | The button, field or area being described |
| **Blue arrow with label** | The action you should take (click, double-click, press) |

Keyboard keys are written in square brackets, the same way the POS shows them on screen: **[F2]**, **[Enter]**, **[Ctrl + C]**.

> **TIP** boxes give shortcuts and good habits. **CAUTION** boxes warn about steps that change sales or cash records.

---

## 1. Overview

The POS has two menus at the top-right of the screen: **Sales** (everything a cashier does) and **xVentures Technologies** (configuration and log out). Every window opens inside the main green-bar screen.

![Cashier daily workflow](images/00_daily_workflow.png)

A normal shift looks like this:

1. **Log in** with your cashier account.
2. **Open Sales ▸ Transaction** and keep it open for the whole shift.
3. **Ring up each customer**: scan or search items, set quantities, apply discounts.
4. **Post the order** with **[Insert]**, take payment, give change and the receipt.
5. **At the end of the shift**, make sure no sale is left *unposted*.
6. **Do the Cash Count** (count the drawer by denomination).
7. **Print the X-Reading / Z-Reading** if your supervisor requires it.
8. **Log out.**

---

## 2. Getting started

### 2.1 Logging in

Start the POS from its desktop shortcut and log in with the user code and password your supervisor gave you.

- Only **one copy of the POS can run per computer**. If you open it again you get an **"Already Opened"** / *"Application Instance is Already Running"* message. Close the extra window and use the one already open (check the Windows taskbar).
- *"User Login Failed – Outside Branch Scope"* means your account is not assigned to this branch. Ask your administrator.
- *"System Database Not Connected/Started"* means the POS cannot reach the server. Check the network cable/Wi-Fi, then call your administrator.

### 2.2 The main screen

![Main screen – title bar (top-left)](images/01a_title.png)

![Main screen – clock and menus (top-right)](images/01_main_screen.png)

| # | Area | What it is for |
|---|---|---|
| 1 | Title bar | Company name and POS version (**Point of Sale v4.48.168.11**). Quote this version when you report a problem. |
| 2 | Clock & date | The POS date and time. **Check it at the start of every shift**: sales are recorded with this date. |
| 3 | **Sales** menu | Every cashier function (see Section 3). |
| 4 | **xVentures Technologies** menu | **Config** and **Logout**. |
| 5 | Minimized windows | Windows you minimized, such as *SALES TRANSACTION*, sit at the bottom-left of the screen. Click one to bring it back. |

![Minimized window at the bottom-left](images/01b_minimized.png)

---

## 3. The Sales menu

Click **Sales** at the top-right to open the menu.

![Sales menu](images/02_sales_menu.png)

| # | Menu item | Use it to… | Section |
|---|---|---|---|
| 1 | **Transaction** | Sell: the main cashier screen | 4 |
| 2 | **Sales History** | Look up, view and reprint posted or unposted sales; X/Z readings | 5 |
| 3 | **Sales Returns** | View the history of returned items and refunds | 6 |
| 4 | **Delivery Receipt** | Create DRs for items that will be delivered | 7 |
| 5 | **Bodega Slip** | Create warehouse (bodega) release slips for pick-up items | 8 |
| 6 | **Senior / PWD** | Register Senior Citizen and PWD customers for the 20% discount | 9 |
| 7 | **Cash Count** | End-of-shift drawer count | 10.1 |
| 8 | **Cashier Sales Summary** | Per-shift summary of sales, returns, cash count and short/over | 10.2 |
| 9 | **Admin Tools** | Supervisor-only fixes (re-cash count, post unposted, update readings) | 11 |

---

## 4. Selling: the Transaction screen

Open **Sales ▸ Transaction**. Keep this window open all shift. If you need another screen, minimize it instead of closing it; it waits at the bottom-left of the screen.

### 4.1 Screen tour

![Transaction screen](images/20_transaction_empty.png)

| # | Field / area | Key | Description |
|---|---|---|---|
| 1 | Transaction number | – | Shows **00000** until the first item is added; then the next number is assigned (e.g. **0004843**). |
| 2 | Customer ID | **[F1]** | Leave blank for a **walk-in** customer. Type a member/customer ID for credit (charge) sales. |
| 3 | Customer lookup | **[F3]** | Jumps to the customer field so you can find a customer. |
| 4 | Item search box | **[F2]** | Scan a barcode or type part of the item name here. |
| 5 | Search mode | **[F5]** | Switches between **BARCODE** and **NAME** search. |
| 6 | Shelf | – | Shelf location of the selected item. Useful when you have to fetch the item. |
| 7 | Search results | – | Matching items with **Barcode, Item, QTY (stock on hand) and Price**. |
| 8 | Quantity entry | **[F4]**, **[Enter]** | Type the quantity of the selected item and press **[Enter]**. **[F8] Auto** sets automatic quantity mode for scanning. |
| 9 | Price / Total preview | – | Unit price and line total of the item before you add it. |
| 10 | Credit Balance / Available Credit Line | – | For customers with a charge account: what they owe and how much more credit they can use. |
| 11 | **Pre-Ordered List** | **[Home]** | The customer's basket: every item added, with QTY, PRICE and TOTAL. |
| 12 | Shortcut legend | – | Reminder of the order-level keys (see the cheat sheet in Section 13). |
| 13 | Totals | – | **TOTAL**, **DISCOUNT** and **AMOUNT DUE** (the amount to collect, in large green numbers). |

![One sale – keyboard flow](images/00_sale_flow.png)

### 4.2 Step 1: Choose the customer

- **Walk-in customer:** do nothing. The sale is recorded as *Walk-In*.
- **Account (charge) customer:** press **[F1]**, type the customer ID and press **[Enter]**. Check **Credit Balance** and **Available Credit Line** (callout 10) before you sell on credit.

> **CAUTION:** *"Changing Client will clear ALL Added Items."* Set the customer **before** you add items. Changing the customer afterwards empties the basket.

### 4.3 Step 2: Find the item

1. Press **[F5]** to choose **BARCODE** (scanner) or **NAME** (typing).
2. Press **[F2]** and scan the barcode, or type part of the name.
3. In NAME mode the results list updates **while you type**. Type a few letters and wait a moment for the list to refresh.

![Searching items by name](images/21_item_search.png)

| # | What you see |
|---|---|
| 1 | Search text typed in **[F2]**, here *port*. It matches every item that contains "port" (PORTABLE, PORTICO, PORTLAND…). |
| 2 | Search mode set to **NAME**. |
| 3 | The item you want. Use the arrow keys or click to highlight it, then press **[Enter]**. |
| 4 | **QTY = stock on hand.** Check it before promising a quantity to the customer. |

> **TIP:** Type the most unusual word in the item name ("portland", "omni", "fino") instead of a common one like "pvc". You get fewer, more accurate results.
>
> **TIP:** If you type too fast, the POS can show *"Error in Search String."* Click **OK**, clear the box and type a little slower. Scanning barcodes is always fastest.

### 4.4 Step 3: Enter the quantity and add to the basket

1. When you press **[Enter]** on an item, the cursor jumps to the **Quantity** box (**[F4]**) and the **Price** and **Total** appear.
2. Type the quantity (e.g. **2**) and press **[Enter]**.
3. The item moves to the **Pre-Ordered List**, the totals update, and the cursor returns to the search box for the next item.

![Item added to the order](images/22_item_added.png)

| # | What changed |
|---|---|
| 1 | A transaction number was assigned (**0004843**). |
| 2 | The new line in the **Pre-Ordered List**: 2 × 40KGS PORTLAND CEMENT @ 275.00 = 550.00. |
| 3 | **ITEM COUNT** went up. |
| 4 | **AMOUNT DUE** now shows the amount to collect. |
| 5 | Search mode returns to **BARCODE**, ready for the next scan. |
| 6 | The search box is cleared and has the cursor again. |

**Messages you may see when adding items**

| Message | Meaning / what to do |
|---|---|
| *Item Out of Stock.* / *Insufficient Stock.* | The system stock is lower than the quantity. Check the shelf, then tell your supervisor so inventory can be corrected. |
| *Price must be greater than cost.* | The item price is wrong in the system. Do not sell it; call your supervisor. |
| *Unable to Modify Bundle / Package / Group Items. It can only be Deleted.* | Bundles and packages cannot be edited line by line. Delete the line and add it again. |

### 4.5 Optional: Discount ([F12])

Press **[F12]** to open the discount box.

![Discount code](images/24_discount.png)

| # | Control | Description |
|---|---|---|
| 1 | Discount type | Drop-down that selects how the discount is entered (by **CODE**). |
| 2 | Code box | Type the discount code your supervisor gave you. |
| 3 | **Apply** | Applies the discount. |
| 4 | **[Esc] Cancel** | Closes the box without a discount. |
| 5 | DISCOUNT line | Shows the percentage and amount after you apply it. |

Discount levels set up in this POS are **None, 1%, 2%, 3%, 4% and 20%**. The 20% is the Senior Citizen / PWD discount; the customer must be registered first (Section 9). *"Discount Code not Found."* means the code was typed wrong or is not active.

### 4.6 Optional: Add Charge ([F10])

Use **[F10]** to add a service or extra charge that is not a stock item.

![Add charge](images/25_add_charge.png)

| # | Field | Description |
|---|---|---|
| 1 | Charge type | **Mix and Match Colorants**, **Freight Charge**, **Damage Tiles** or **Delivery Charge**. |
| 2 | QTY | Number of units of the charge (default 1). |
| 3 | Amount | The charge amount. |
| 4 | **[Enter] Post Amount** | Adds the charge to the basket. **[Esc] Close** cancels. |

### 4.7 Optional: Payment options ([Ctrl + O])

Press **[Ctrl + O]** **before** posting to mark the sale as paid by an e-wallet.

![Payment options](images/23_payment_options.png)

| # | Control | Description |
|---|---|---|
| 1 | **[F8] G-Cash** | Tick it for a G-Cash payment. The POS asks *"Press 'Yes' to Apply GCash Payment Option"*. |
| 2 | **Cancel [Escape]** | Closes the panel without changes. |

### 4.8 Step 4: Post the order and take payment ([Insert])

When the basket is complete, press **[Insert] Post Order**. The **CASH TRANSACTION / Post Order** window opens.

> **Note:** This window was not captured for this manual because opening it on the live system starts a real posted sale. Do a practice sale with your supervisor to see it.

Fields and keys in the Post Order window:

| Key / field | Use |
|---|---|
| **Cash tendered** | Type the amount the customer handed you. The POS shows the **CHANGE**. |
| **PAYMENT [F8]** | Pick the payment method (cash, G-Cash, debit/credit card, check). |
| **Card details** | For card payments: **Reference (Required)**, Card Number last 4 digits (optional), Card Name (optional), Bank/Service Provider. |
| **Check details** | Check No. and Check Date (mm/dd/yyyy) for check payments/encashment. |
| **Set Credit [F6]** | Charge the sale to the customer's credit account (needs a customer, see 4.2). |
| **[F4] Memo / Name** | Customer name or note. Required for some sales (*"Walk-In Name is Required"*, *"Memo is Required"*). |
| **Clerk Code** | Code of the sales clerk who assisted, when required. |
| **Big Invoice** | Prints the full-size invoice instead of the small receipt. |
| **[Enter]** | Post the sale. **[Escape]** goes back to the basket without posting. |

After posting you see *"Cash Sales has been Saved Successfully."* or *"Sales Transaction has Been Saved Successfully."*, and the receipt prints.

**Common posting messages**

| Message | What to do |
|---|---|
| *Cash must be Greater than Amount Due* | The cash typed is less than the amount due. Re-enter it. |
| *Credit Transaction Requires Customer Details.* | Enter the customer ID (**[F1]**) before charging to credit. |
| *Member Reached Credit Limit* / *has Zero (0) Credit Limit* / *has Over Due Credit* | The customer cannot buy on credit. Ask for cash or call your supervisor. |
| *Credit Transaction Not Allowed.* | This customer or terminal cannot do credit sales. |
| *Unable to Get Invoice Number. Please Try Posting Again.* | Network hiccup. Press **[Insert]** again; if it repeats, call your administrator. |
| *Sales Transaction must be Greater than Zero.* / *Empty Sales Transaction* | The basket is empty or totals zero. |

### 4.9 Hold a sale: Save as Unposted ([Ctrl + S]) and recall ([Ctrl + U])

If a customer steps away (to get more items, or get money), **park** the sale so you can serve the next person:

1. Press **[Ctrl + S] Save as Unposted**. The basket is saved and the screen clears.
2. To bring it back, press **[Ctrl + U] Unposted**. The *UNPOSTED SALES* list opens.

![Unposted sales list](images/28_unposted_list.png)

| # | Control | Description |
|---|---|---|
| 1 | **[F5]** Search field | Search by Memo (name) or another field. |
| 2 | **[F6]** Keyword | Type the name or memo you saved the sale under. |
| 3 | **Show** | Lists matching unposted sales. |
| 4 | List | Memo, total, clerk, customer, type and date. Select one to **Load** it back into the Transaction screen. |
| 5 | **[F8] Refresh** | Reloads the list. |

You can only load an unposted sale when the Transaction screen is empty:

![Save or cancel first](images/26_unposted_warning.png)

> **TIP:** Always type a name in the Memo when you save as unposted (e.g. "Juan – blue shirt"). It makes the sale easy to find later.
>
> **CAUTION:** Unposted sales **block the end-of-shift Cash Count** (Section 10.1). Post or cancel all of them before you close.

### 4.10 Cancel the whole order ([Ctrl + C])

Press **[Ctrl + C] Cancel Order** to throw away the current basket. Confirm with **Yes**.

![Cancel confirmation](images/27_cancel_confirm.png)

The POS answers *"Your Current Transaction Has Been Canceled."* and the screen resets to **# 00000**.

---

## 5. Sales History

**Sales ▸ Sales History** lists every sale. Use it to find a receipt, check what a customer bought, reprint, or export.

![Sales History](images/10_sales_history.png)

| # | Control | Description |
|---|---|---|
| 1 | **Readings** | Opens the X-Reading / Z-Reading / Excel Export menu (5.2). |
| 2 | Status | **POSTED** (completed sales) or **UNPOSTED** (held sales). |
| 3 | Search by | **TR #**, **Cashier**, **Customer** or **Memo**. |
| 4 | Keyword | The text to look for (e.g. an SI number or a name). |
| 5 | From / To | Date range. Click a part of the date (month, day or year) and type to change it. |
| 6 | **Show** | Runs the search. |
| 7 | **Export** | Exports the list to Excel. |
| 8 | Result row | TR# (e.g. **SI#0038015**), type, PC, cashier, customer, discount, amount due, returns, cash tendered, change, date and memo. |
| 9 | Paging | First / previous / next / last page, page number, total records and **Per Page**. |

> **TIP:** The dates open on **today**. If the list is empty, widen the **From** date and press **Show** again.

### 5.1 Viewing and reprinting a sale

Double-click a row to open **History Transaction Details**.

![History transaction details](images/11_history_details.png)

| # | Area | Description |
|---|---|---|
| 1 | Item lines | **QTY** sold, **RQTY** (quantity already returned), item, price and total. |
| 2 | Totals | Gross, Discount and Due. |
| 3 | **[Escape] Close** | Closes the window. |
| 4 | **[Ctrl + P] Print Receipt** | Reprints the receipt for this sale. |

### 5.2 Readings (X and Z) and Excel export

Click **Readings** in Sales History:

![Readings menu](images/12_readings_menu.png)

| # | Option | Description |
|---|---|---|
| 1 | **X-Reading** | Mid-day or shift sales report. Can be printed any number of times; does not close the day. |
| 2 | **Z-Reading** | End-of-day **SALES REPORT (Z-READING)** with the grand sales of the day and of the period. Print it **once, at day end**, as your store procedure requires. |
| 3 | **Excel Export** | Exports the listed sales to an Excel file. |

---

## 6. Sales Returns

**Sales ▸ Sales Returns** opens **SALES HISTORY :: RETURNS**, the list of completed returns and refunds.

![Sales returns history](images/30_sales_returns.png)

| # | Control | Description |
|---|---|---|
| 1 | Search by | TR # and other fields. |
| 2 | Keyword | Text to search for. |
| 3 | From / To | Date range. |
| 4 | **Show** | Lists the returns. |
| 5 | Total Amount | Total value of the returns listed. |

How returns work in this POS:

- A return is recorded against the **original sales invoice**. The returned quantity then appears in the **RQTY** column of that sale's details (Section 5.1).
- When a return is completed the POS shows *"Return Transaction has Been Completed. Would you like to Print Return Slip?"* Answer **Yes** and give the customer the **RETURN SLIP – REFUND** (or **REPLACEMENT**) slip.
- Cash, G-Cash and card returns are subtracted in the Cashier Sales Summary (*Cash Return*, *G-Cash Return*, *DC-Card Return*).

> **CAUTION:** Returns change cash and inventory. Process them only with your supervisor's approval and the customer's original receipt.

---

## 7. Delivery Receipts (DR)

Use a DR when sold items will be **delivered** to the customer.

![Delivery receipts list](images/40_delivery_receipts.png)

| # | Control | Description |
|---|---|---|
| 1 | Search by | **DR #** and other fields. |
| 2 | Keyword | Text to search. |
| 3 | From / To | Date range. |
| 4 | **SHOW** | Lists DRs (DR#, PC, user, customer, delivered by, amount, freight, items, reference, memo). |
| 5 | **NEW DR** | Creates a new Delivery Receipt. |

### Creating a new DR

![New Delivery Receipt](images/41_new_dr.png)

| # | Field | Description |
|---|---|---|
| 1 | **Delivered By [F2]** | Driver or helper making the delivery. |
| 2 | **Customer [F4]** | The customer receiving the goods. *"Customer Field is Required."* |
| 3 | Reference | Sales invoice or other reference number. |
| 4 | **LOAD SALES** | Loads the customer's purchased items. |
| 5 | Item columns | Code, purchase date, product, **purchased qty**, **delivered qty** (already delivered), **balance qty**, **TO-DR QTY** (type how many go on *this* trip), price, total. |
| 6 | Memo | Notes: address, landmark, contact person. |
| 7 | **SAVE** | Saves and prints the DR. |
| 8 | **CANCEL** | Asks *"Do You Want to Cancel Transaction?"* and closes without saving. |

> **TIP:** For partial deliveries, put only this trip's quantity in **TO-DR QTY**. The **BALANCE QTY** keeps track of what is still owed to the customer.

---

## 8. Bodega Slip (BS)

A Bodega Slip authorises the **warehouse/bodega** to release purchased items that the customer picks up. It works like a DR.

![Bodega slip list](images/50_bodega_slip.png)

| # | Control | Description |
|---|---|---|
| 1 | Search by | Slip number and other fields. |
| 2 | From / To | Date range. |
| 3 | **SHOW** | Lists slips. |
| 4 | **NEW BS** | Creates a new bodega slip. |

![New Bodega Slip](images/51_new_bs.png)

| # | Field | Description |
|---|---|---|
| 1 | **Delivered By [F2]** | Warehouse staff releasing the items. |
| 2 | **Customer [F4]** | The customer picking up the items. |
| 3 | Reference | Invoice number. |
| 4 | **LOAD SALES** | Loads the customer's purchases; then type **TO-DR QTY** for each item released. |
| 5 | **SAVE** | Saves and prints the slip. |
| 6 | **CANCEL** | Closes without saving. |

---

## 9. Senior Citizens / PWD

Register Senior Citizen and PWD customers here before applying their 20% discount.

![Senior / PWD list](images/60_senior_pwd.png)

| # | Control | Description |
|---|---|---|
| 1 | **[F5]** Search field | Field to search by. |
| 2 | **[F6]** Keyword | Name or ID to search. |
| 3 | **Show** | Lists matching records (name, ID, contact no., address). |
| 4 | **[F7] Open / Close** | Shows or hides the data-entry panel. |
| 5 | **[Ctrl + N] New** | New record. |
| 6 | **[F8] Refresh** | Reloads the list. |

![New Senior/PWD record](images/61_senior_new.png)

| # | Field | Description |
|---|---|---|
| 1 | First Name | As printed on the ID. |
| 2 | Middle Initial | |
| 3 | Last Name | |
| 4 | ID | OSCA / PWD ID number. Must be unique: *"Senior Citizens ID Already Used."* |
| 5 | Mobile Number | |
| 6 | Address | |
| 7 | **Save** | Saves the record. |
| 8 | **Close** | Closes the panel. |

> **TIP:** Search by ID first. If the customer is already registered, do not create a duplicate.

---

## 10. End of shift

### 10.1 Cash Count

**Sales ▸ Cash Count** records the money in your drawer at the end of your shift.

Before it opens, the POS checks for held sales. If any exist you get:

![Clear unposted first](images/70_cashcount_unposted_warning.png)

*"You are Required to Clear ALL Unposted Transactions."* Go to **[Ctrl + U]** in the Transaction screen and **post or cancel** every held sale, then open Cash Count again.

Cash Count rules:

- Enter the **count per denomination** (1,000 / 500 / 200 / 100 / 50 / 20 bills, 10 / 5 / 1 coins and centavo coins). *"Cash Count Denominations is Required."*
- Enter checks/COCI (cash or cash items) and add-on cash in their own fields.
- *"Cash Count must be equal or greater than the Recorded Sales"*: the count is lower than the cash sales. Recount the drawer before you save.
- Saving asks *"Once you Continue this Process, It Cannot be Undone. Make sure all your data is correct."* Check everything before you confirm.

### 10.2 Cashier Sales Summary

**Sales ▸ Cashier Sales Summary** shows one line per cash count (shift) with the cashier, date and all sales and return types.

![Cashier sales summary](images/80_cashier_summary.png)

| # | Control | Description |
|---|---|---|
| 1 | Search by | **Cashier** and other fields. |
| 2 | Keyword | Cashier name or code. |
| 3 | From / To | Date range. |
| 4 | **Show** | Lists the shifts. |
| 5 | Totals bar | Cash Sales, Cash Returns, Collections, **Net Cash**, **Cash Count** and **Short/Over** for the whole list. |

Columns (scroll right to see them all): Code, Name, Date, Cash Sales, GCash Sales, DC-Card Sales, Credit Sales, Cash Return, G-Cash Return, DC-Card Return, Credit Return, Collections, **Net Cash**, **Cash Count**, **Short/Over**, Memo.

> **Note:** Double-clicking a row **prints** that shift's cash-count report to the default printer. On this PC the default printer is *Bullzip PDF Printer*, so a "Save PDF" window opens.

---

## 11. Admin Tools (supervisors only)

![Admin tools](images/90_admin_tools.png)

| # | Button | What it does |
|---|---|---|
| 1 | **Re-Cash Count** | Re-opens a cash count so it can be corrected. |
| 2 | **Post Credit SNL** | Posts pending credit (charge) transactions. |
| 3 | **Post Unposted** | Posts all unposted transactions at once (*"All Unposted Transaction has been Posted."*). |
| 4 | **Update X-Z Readings** | Recalculates the X and Z reading totals. |

> **CAUTION:** These actions change accounting records and cannot easily be undone. Cashiers should not use them.

---

## 12. System menu: Config and Logout

![System menu](images/03_system_menu.png)

| # | Option | Description |
|---|---|---|
| 1 | **Config** | Terminal configuration (administrator use). |
| 2 | **Logout** | Ends your session. The POS asks *"You are about to Logout. Do you want to Continue?"* Always log out at the end of your shift or when you leave the counter. |

---

## 13. Keyboard shortcut cheat sheet

Print this page and keep it at the counter.

**Transaction screen**

| Key | Action |
|---|---|
| **F1** | Customer ID field |
| **F2** | Item search box (scan / type) |
| **F3** | Customer lookup |
| **F4** | Quantity box |
| **F5** | Switch search mode BARCODE ↔ NAME |
| **F8** | Auto-quantity on/off |
| **Enter** | Select item / add quantity to basket |
| **Home** | Go to the Pre-Ordered List |
| **Del** | Delete the selected item line |
| **F10** | Add Charge (colorants, freight, delivery, damage tiles) |
| **F11** | Select Batch |
| **F12** | Discount code |
| **Insert** | **Post Order** (payment window) |
| **Ctrl + O** | Payment options (G-Cash) |
| **Ctrl + S** | Save as Unposted (hold the sale) |
| **Ctrl + U** | Open Unposted sales |
| **Ctrl + C** | Cancel the whole order |
| **Esc** | Close the current pop-up |

**List screens** (Sales History, Unposted, Senior/PWD, etc.)

| Key | Action |
|---|---|
| **F5 / F6** | Search field / keyword box |
| **F7 / F8** | Show / hide data form · Refresh |
| **Ctrl + N** | New record |
| **Ctrl + G** | Focus the grid |
| **Double-click / Enter** | Open / view details |
| **Ctrl + P** | Print / reprint receipt (in details) |
| **Page Up / Page Down** | Previous / next page |
| **Home / End** | First / last page |
| **Esc** | Close |

---

## 14. Troubleshooting

| Problem / message | Cause | Fix |
|---|---|---|
| *Already Opened* / *Application Instance is Already Running* | The POS is already running | Use the existing window (taskbar). Do not open a second copy. |
| *Error in Search String* | Typing too fast in NAME search | Click OK, clear the box, type slower or scan the barcode. |
| Search list stays empty | Wrong search mode | Press **F5** to switch BARCODE/NAME. |
| *Save or Cancel Your Current Transaction Before You Can Load Unposted Sales* | The basket is not empty | Post (**Insert**), hold (**Ctrl+S**) or cancel (**Ctrl+C**) first. |
| *You are Required to Clear ALL Unposted Transactions* | Held sales still exist | **Ctrl+U** → post or cancel each one. |
| *Discount Code not Found* | Wrong or inactive code | Re-type it; ask your supervisor. |
| *Item Out of Stock* / *Insufficient Stock* | System stock is lower than the request | Check the shelf; report it to the inventory staff. |
| *Your Document has been held in a Queue* | The print job was cancelled or the printer is busy | Check the printer; reprint from Sales History (**Ctrl+P**). |
| *Your Network Connection might be Unstable* / *Could Not Connect to Server* | Network or server problem | Check the cable/Wi-Fi; call your administrator. Do not keep re-posting. |
| Sales History or a report is empty | The date range is today only | Change **From/To** and click **Show**. |

---

## 15. Tips to operate the POS better

**Speed at the counter**

1. **Work from the keyboard.** F2 → scan → Enter → qty → Enter → Insert is much faster than the mouse.
2. **Scan barcodes whenever possible.** It is faster than typing and avoids picking the wrong item.
3. **Leave the Transaction window open all shift.** Minimize it instead of closing it.
4. **Use Save as Unposted (Ctrl+S)** for customers who step away, so the line keeps moving.
5. **Search by the rare word** in an item name, and check the **Shelf** field to find items quickly.

**Accuracy and cash control**

6. **Set the customer first**, before adding items. Changing it later clears the basket.
7. **Read the Amount Due aloud** to the customer, and count the change back.
8. **Check stock (QTY) before promising quantities**, especially for cement, tiles and other bulk items.
9. **Count the drawer by denomination twice** before saving the Cash Count. It cannot be undone.
10. **Clear unposted sales before closing.** Every held sale must be posted or cancelled.
11. **Review Short/Over daily** in the Cashier Sales Summary. Small repeated shortages point to a process problem.

**Security and good habits**

12. **Log out whenever you leave the counter.** Never let someone else sell under your account.
13. **Never share your password.** Every sale and return is recorded under the logged-in cashier.
14. **Check the date and time** on the main screen at the start of every shift.
15. **Returns and Admin Tools need supervisor approval.**
16. **Print the Z-Reading only once, at day end**, following store procedure.
17. **Report system messages exactly.** A photo of the message and the version number (v4.48.168.11) helps support fix problems faster.

---

## 16. Glossary

| Term | Meaning |
|---|---|
| **TR# / SI#** | Transaction / Sales Invoice number. |
| **Pre-Ordered List** | The current customer's basket in the Transaction screen. |
| **Posted** | A completed sale saved to the books. |
| **Unposted** | A held/parked sale, not yet completed. |
| **RQTY** | Returned quantity on a sale line. |
| **DR** | Delivery Receipt: goods delivered to the customer. |
| **BS / Bodega Slip** | Warehouse release slip for customer pick-up. |
| **X-Reading** | Interim sales report; does not close the day. |
| **Z-Reading** | End-of-day sales report. |
| **COCI** | Cash or Cash Items (checks counted as cash). |
| **DC-Card** | Debit / credit card payments. |
| **Short / Over** | Difference between the cash counted and the cash the system expects. |
| **Walk-In** | A customer without an account. |
