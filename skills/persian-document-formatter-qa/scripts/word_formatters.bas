Attribute VB_Name = "PFDQ_WordFormatters"
Option Explicit

' Persian Document Formatter & QA — Word VBA helper module.
' Import into Word VBA and run only on a disposable working copy first.
' These helpers do not change document text, accept/reject revisions,
' remove protection, disable Track Changes, or change macro security.

Public Sub PFDQ_SetSelectedTextLanguagePersian()
    If Selection.Range.Start = Selection.Range.End Then
        MsgBox "Select the Persian text first.", vbInformation, "Persian Document Formatter"
        Exit Sub
    End If

    If MsgBox("Assign Persian proofing language to the ENTIRE selected range, including spaces, periods and punctuation? English identifiers and Arabic quotations inside the selection will also be affected. Confirm that the selection is Persian-only.", vbYesNo + vbQuestion, "Confirm language scope") <> vbYes Then Exit Sub

    Selection.Range.LanguageID = wdPersian
    MsgBox "Proofing language set to Persian for the selected range.", vbInformation, "Persian Document Formatter"
End Sub

Public Sub PFDQ_SetSelectedTextLanguageEnglishUS()
    If Selection.Range.Start = Selection.Range.End Then
        MsgBox "Select the English text first.", vbInformation, "Persian Document Formatter"
        Exit Sub
    End If

    Selection.Range.LanguageID = wdEnglishUS
    MsgBox "Proofing language set to English (United States) for the selected range.", vbInformation, "Persian Document Formatter"
End Sub

Public Sub PFDQ_SetSelectedParagraphReadingOrderRTL()
    ' Works with the insertion point or a selection; does not explicitly set alignment.
    Selection.Range.ParagraphFormat.ReadingOrder = wdReadingOrderRtl
    MsgBox "Selected paragraph reading order set to right-to-left. Alignment was not explicitly changed.", vbInformation, "Persian Document Formatter"
End Sub

' Applies the Persian-first body layout to a verified selection only.
' Does not change text, language or font. Use an existing working copy.
Public Sub PFDQ_JustifySelectedPersianParagraphsRTL()
    If ActiveDocument.ProtectionType <> wdNoProtection Then
        MsgBox "Document is protected; no changes made.", vbExclamation, "Persian Document Formatter"
        Exit Sub
    End If

    If MsgBox("Set RTL reading order AND justified alignment for all paragraphs touched by the current selection? Only use for Persian BODY paragraphs. Centered headings, lists, short table cells and English-only paragraphs should be excluded.", vbYesNo + vbQuestion, "Confirm Persian body selection") <> vbYes Then Exit Sub

    On Error GoTo FormatFailed
    With Selection.Range.ParagraphFormat
        .ReadingOrder = wdReadingOrderRtl
        .Alignment = wdAlignParagraphJustify
    End With
    MsgBox "Selected body paragraphs now RTL and justified. Language and fonts are unchanged; inspect punctuation/space language separately.", vbInformation, "Persian Document Formatter"
    Exit Sub

FormatFailed:
    MsgBox "Formatting error: " & Err.Description & ". Inspect the working copy; some paragraphs may have changed.", vbExclamation, "Persian Document Formatter"
End Sub

Public Sub PFDQ_SetSelectedParagraphReadingOrderLTR()
    ' Works with the insertion point or a selection; does not explicitly set alignment.
    Selection.Range.ParagraphFormat.ReadingOrder = wdReadingOrderLtr
    MsgBox "Selected paragraph reading order set to left-to-right. Alignment was not explicitly changed.", vbInformation, "Persian Document Formatter"
End Sub

Public Sub PFDQ_SetSelectedFontSlots()
    Dim rtlFont As String
    Dim latinFont As String

    If Selection.Range.Start = Selection.Range.End Then
        MsgBox "Select the text first.", vbInformation, "Persian Document Formatter"
        Exit Sub
    End If

    rtlFont = Trim$(InputBox("Enter the font name for right-to-left text (Word Font.NameBi):", "RTL font"))
    If Len(rtlFont) = 0 Then Exit Sub

    latinFont = Trim$(InputBox("Enter the font name for Latin text (Word Font.NameAscii):", "Latin font"))
    If Len(latinFont) = 0 Then Exit Sub

    With Selection.Range.Font
        .NameBi = rtlFont
        .NameAscii = latinFont
    End With

    MsgBox "RTL and Latin font slots updated for the selected range.", vbInformation, "Persian Document Formatter"
End Sub

Private Function PFDQ_FormatOneTable(ByVal tbl As Table) As Boolean
    On Error GoTo FormatFailed

    With tbl.Range
        .ParagraphFormat.Alignment = wdAlignParagraphRight
        .Cells.VerticalAlignment = wdCellAlignVerticalCenter
    End With

    PFDQ_FormatOneTable = True
    Exit Function

FormatFailed:
    PFDQ_FormatOneTable = False
    Err.Clear
End Function

Public Sub PFDQ_AlignAllTablesRightAndVCenter()
    Dim firstStory As Range
    Dim currentStory As Range
    Dim tbl As Table
    Dim formattedCount As Long
    Dim failedCount As Long
    Dim oldScreenUpdating As Boolean

    If ActiveDocument.ProtectionType <> wdNoProtection Then
        MsgBox "The document is protected. No changes were made.", vbExclamation, "Persian Document Formatter"
        Exit Sub
    End If

    If MsgBox( _
        "This applies right paragraph alignment and vertical centering to every table found in document story ranges." & vbCrLf & vbCrLf & _
        "It does not change table column direction, widths, borders, or text. Mixed English tables may become incorrectly aligned." & vbCrLf & vbCrLf & _
        "Run only on a working copy and only if every table should be right-aligned. Continue?", _
        vbYesNo + vbQuestion, "Confirm table formatting") <> vbYes Then
        Exit Sub
    End If

    oldScreenUpdating = Application.ScreenUpdating
    On Error GoTo UnexpectedFailure
    Application.ScreenUpdating = False

    For Each firstStory In ActiveDocument.StoryRanges
        Set currentStory = firstStory
        Do While Not currentStory Is Nothing
            For Each tbl In currentStory.Tables
                If PFDQ_FormatOneTable(tbl) Then
                    formattedCount = formattedCount + 1
                Else
                    failedCount = failedCount + 1
                End If
            Next tbl
            Set currentStory = currentStory.NextStoryRange
        Loop
    Next firstStory

    Application.ScreenUpdating = oldScreenUpdating
    MsgBox "Table formatting pass completed." & vbCrLf & _
           "Successful table passes: " & formattedCount & vbCrLf & _
           "Failed table passes: " & failedCount & vbCrLf & vbCrLf & _
           "Inspect nested/merged tables and all rendered pages.", _
           IIf(failedCount = 0, vbInformation, vbExclamation), "Persian Document Formatter"
    Exit Sub

UnexpectedFailure:
    Application.ScreenUpdating = oldScreenUpdating
    MsgBox "The macro stopped after an error: " & Err.Description & vbCrLf & _
           "Some earlier tables may already have been formatted. Review the working copy or undo the operation.", _
           vbCritical, "Persian Document Formatter"
End Sub

Public Sub PFDQ_SetSelectedTableColumnDirectionRTL()
    If Not Selection.Information(wdWithInTable) Then
        MsgBox "Place the cursor inside the table first.", vbInformation, "Persian Document Formatter"
        Exit Sub
    End If

    If MsgBox( _
        "This changes the table's visual column order so the first column appears on the right. It is not the same as right-aligning cell text." & vbCrLf & vbCrLf & _
        "Continue?", vbYesNo + vbQuestion, "Confirm table direction") <> vbYes Then
        Exit Sub
    End If

    Selection.Tables(1).TableDirection = wdTableDirectionRtl
    MsgBox "Selected table column direction set to right-to-left. Verify column order and merged cells.", vbInformation, "Persian Document Formatter"
End Sub
