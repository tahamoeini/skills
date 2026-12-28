Attribute VB_Name = "PersianProofing"
Option Explicit

' Desktop PowerPoint only. Import into a working copy and select confirmed
' Persian text (including its spaces/punctuation). Does not alter glyphs,
' paragraph direction, alignment, fonts or other slides. Not runtime-tested.
Public Sub SetSelectedPersianProofing()
    On Error GoTo Failed
    If ActiveWindow.Selection.Type <> ppSelectionText Then
        MsgBox "Select confirmed Persian text first.", vbExclamation
        Exit Sub
    End If
    If ActiveWindow.Selection.TextRange.Length = 0 Then
        MsgBox "Select a non-empty text range.", vbExclamation
        Exit Sub
    End If
    If MsgBox("Set proofing language on the selected text only? Exclude Latin and Arabic quotations.", _
              vbYesNo + vbQuestion) <> vbYes Then Exit Sub
    ActiveWindow.Selection.TextRange.LanguageID = msoLanguageIDFarsi
    MsgBox "Language assigned. Verify the selected range in PowerPoint and visually inspect the slide.", vbInformation
    Exit Sub
Failed:
    MsgBox "No verified repair: " & Err.Description, vbExclamation
End Sub
