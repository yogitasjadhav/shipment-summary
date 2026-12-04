# Publish the project on GitHub Pages

1. Sign in to GitHub and create a **new public repository**.
2. Open the new repository.
3. Upload these five files directly into the top level of the repository:
   - `index.html`
   - `shipment_summary.py`
   - `orders.csv`
   - `README.md`
   - `PUBLISHING.md`
4. Check that the files are not inside another folder.
5. Open the repository's **Settings**.
6. Select **Pages** from the sidebar.
7. Under **Build and deployment**, choose **Deploy from a branch**.
8. Choose branch **main**.
9. Choose folder **/ (root)**.
10. Select **Save**.
11. Wait for GitHub Pages to publish the site. Refresh the Pages settings page if needed.
12. Open the link shown in the Pages section.

## Troubleshooting

### A file is missing

- Check that all five files are uploaded.
- Check the spelling and capitalization of `shipment_summary.py` and `orders.csv`.
- Make sure both files are in the same top-level folder as `index.html`.
- Wait for the page to finish loading, then refresh it.

### Changes do not appear yet

- Make sure the updated file was committed to the `main` branch.
- Wait a short time for GitHub Pages to publish the changes.
- Refresh the page. If an old version still appears, try a hard refresh or open the link in a private browser window.
