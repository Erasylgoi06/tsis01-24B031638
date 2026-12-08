# Assignment 06 — Inventory availability checker
Software Engineering / Yerasyl Amanbek
This isolated branch does not alter the TSIS main branch or v1.0 tag.
Run Python 3: `python checker.py '[10,3]'` or `python test_checker.py`.
The workbook implementation is provided separately in the submission ZIP. Create a visual worksheet with stock in A4, request in B4, and this formula in C4:
```excel
=IFERROR(IF(AND(ISNUMBER(A4),ISNUMBER(B4),A4>=0,A4<=1000,B4>=1,B4<=1000,MOD(A4,1)=0,MOD(B4,1)=0),IF(B4<=A4,"AVAILABLE","UNAVAILABLE"),"INVALID: use whole units in range"),"INVALID: use whole units in range")
```
Input cells must contain numeric whole units. No credentials, database, or real inventory. This is a local spreadsheet-based low-code prototype, not a hosted visual app. Formula results were tested in artifact_tool. Independent student verification and acceptance of the spreadsheet as a low-code environment remain pending.
