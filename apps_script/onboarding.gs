function onFormSubmit(e) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("Employees");
  var row = e.values;
  sheet.appendRow(row);
  var email = row[2];
  MailApp.sendEmail(email, "Welcome!", "Your onboarding has started.");
}