function monthlyPayrollSummary() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("Payroll");
  var range = sheet.getDataRange().getValues();
  Logger.log("Payroll summary generated.");
}