/**
 * BMS Smart Home — Google Sheets lead receiver
 * =============================================
 * This receives contact-form submissions from the website and appends them
 * as rows to your Google Sheet.
 *
 * ── SETUP (one time, ~3 minutes) ─────────────────────────────────────────
 * 1. Create a new Google Sheet at https://sheets.new
 *    (or open an existing one). Give it any name, e.g. "BMS Заявки".
 * 2. In the menu choose:  Extensions → Apps Script.
 * 3. Delete whatever code is shown, then paste THIS ENTIRE FILE in.
 * 4. Click  Save  (the floppy-disk icon).
 * 5. Click  Deploy → New deployment.
 *      • Click the gear ⚙ next to "Select type" → choose  Web app.
 *      • Description:        BMS lead receiver
 *      • Execute as:         Me (your account)
 *      • Who has access:     Anyone
 *    Click  Deploy.  Approve/authorize when Google asks (it's your own script).
 * 6. Copy the  Web app URL  it shows you. It looks like:
 *      https://script.google.com/macros/s/AKfy....../exec
 * 7. Put that URL into the project's  .env  file:
 *      SHEETS_WEBHOOK_URL=https://script.google.com/macros/s/AKfy....../exec
 *    then restart the BMS server. Done — submissions now land in the sheet.
 *
 * Tip: to test, open the Web app URL in a browser — you should see
 *      {"ok":true,"service":"BMS lead receiver"}.
 *
 * Note: if you later change this script, you must Deploy → Manage deployments
 *       → edit → "New version" for changes to take effect (the URL stays the same).
 */

// The Google Sheet this script writes to. Copy the id from your sheet's URL:
//   https://docs.google.com/spreadsheets/d/<THIS_LONG_ID>/edit
var SHEET_ID = 'PASTE_YOUR_GOOGLE_SHEET_ID_HERE';
// Optional: put leads on a specific tab. Leave as 'Leads' or change it.
var SHEET_NAME = 'Leads';

function doPost(e) {
  try {
    var data = {};
    if (e && e.postData && e.postData.contents) {
      data = JSON.parse(e.postData.contents);
    }

    // Bind to the BMS sheet by ID (works whether this script is created from
    // inside the sheet or as a standalone Apps Script project).
    var ss = SpreadsheetApp.openById(SHEET_ID);
    var sheet = ss.getSheetByName(SHEET_NAME);
    if (!sheet) {
      sheet = ss.getSheets()[0]; // fall back to the first tab
    }

    // Add a header row the first time.
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(['Время', 'Имя', 'Телефон', 'Источник']);
      sheet.getRange(1, 1, 1, 4).setFontWeight('bold');
    }

    sheet.appendRow([
      data.timestamp || new Date(),
      data.name || '',
      "'" + (data.phone || ''),   // leading ' keeps the phone as text (no reformatting)
      data.source || ''
    ]);

    return _json({ ok: true });
  } catch (err) {
    return _json({ ok: false, error: String(err) });
  }
}

function doGet() {
  return _json({ ok: true, service: 'BMS lead receiver' });
}

function _json(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}
