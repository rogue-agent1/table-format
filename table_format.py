#!/usr/bin/env python3
"""table_format - Format data as tables (ASCII, Markdown, CSV)."""
import sys, csv, io
def ascii_table(headers, rows, align="left"):
    widths=[max(len(str(h)),max((len(str(r[i])) for r in rows),default=0)) for i,h in enumerate(headers)]
    def fmt(val,w):
        s=str(val)
        if align=="right": return s.rjust(w)
        if align=="center": return s.center(w)
        return s.ljust(w)
    sep="+-"+"-+-".join("-"*w for w in widths)+"-+"
    print(sep); print("| "+" | ".join(fmt(h,w) for h,w in zip(headers,widths))+" |")
    print(sep)
    for row in rows: print("| "+" | ".join(fmt(v,w) for v,w in zip(row,widths))+" |")
    print(sep)
def markdown_table(headers, rows):
    widths=[max(len(str(h)),max((len(str(r[i])) for r in rows),default=0)) for i,h in enumerate(headers)]
    print("| "+" | ".join(str(h).ljust(w) for h,w in zip(headers,widths))+" |")
    print("| "+" | ".join("-"*w for w in widths)+" |")
    for row in rows: print("| "+" | ".join(str(v).ljust(w) for v,w in zip(row,widths))+" |")
def csv_table(headers, rows):
    out=io.StringIO(); writer=csv.writer(out)
    writer.writerow(headers)
    for row in rows: writer.writerow(row)
    print(out.getvalue().strip())
if __name__=="__main__":
    headers=["Language","Year","Paradigm"]; rows=[["Python",1991,"Multi"],["Rust",2010,"Systems"],["Haskell",1990,"Functional"]]
    fmt=sys.argv[1] if len(sys.argv)>1 else "ascii"
    if fmt=="md": markdown_table(headers,rows)
    elif fmt=="csv": csv_table(headers,rows)
    else: ascii_table(headers,rows)
