$root = "D:\SERVER FILES\POS manual"
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open("$root\POS_User_Manual.docx")
    $doc.TablesOfContents | ForEach-Object { $_.Update() }
    $doc.Fields.Update() | Out-Null
    $doc.Save()
    $doc.SaveAs2("$root\POS_User_Manual.doc", 0)       # Word 97-2003 .doc
    $doc.ExportAsFixedFormat("$root\POS_User_Manual.pdf", 17, $false, 0, 0, 0, 0, 7, $true, $true, 1)
    "pages: " + $doc.ComputeStatistics(2)
    $doc.Close($false)
} finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}
