# Shipment Summary

This project shows a simple shipment report in a web page. It uses Python in your browser to read `orders.csv`, calculate shipped revenue by warehouse, count pending and cancelled orders, and create `summary.txt`.

## How to open the page

1. Keep all five project files together in the same folder.
2. Publish the folder using the steps in `PUBLISHING.md`.
3. Open the GitHub Pages link.
4. Wait for the Python and data files to load.
5. Select **Run the summary** to see the report.
6. Select **Download summary.txt** to save the report.

The page needs an internet connection to load Pyodide.

## How to change the order data

Open `orders.csv` in a text editor or spreadsheet program. Keep the first row as the column headings:

`order_id,warehouse,item,quantity,unit_price,status`

Add or edit rows underneath. Use `Shipped`, `Pending`, or `Cancelled` for the status. Save the file as `orders.csv`, then upload the updated file to the same project folder in GitHub.
