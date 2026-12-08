import csv,sys
from html import escape
def main():
    rows=list(csv.DictReader(open(sys.argv[1])));width=720;height=40+30*len(rows);maxv=max([int(r["cycles"]) for r in rows]+[1])
    print(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"><rect width="100%" height="100%" fill="white"/>')
    for i,r in enumerate(rows):
        y=20+30*i;v=int(r["cycles"]);print(f'<text x="5" y="{y+12}" font-size="12">{escape(r["trace"]+" / "+r["policy"])}</text><rect x="230" y="{y}" width="{440*v/maxv}" height="18" fill="#3978aa"/><text x="{235+440*v/maxv}" y="{y+13}" font-size="12">{v}</text>')
    print("</svg>")
if __name__=="__main__":main()
