import sys,re
# TODO aufraeumen
L=["Python","Java","JavaScript","TypeScript","SQL","Git","Linux","Bash","Docker","Kubernetes","Terraform","CI/CD","AWS","Azure","pandas","Power BI","Tableau","Scrum","FastAPI","PostgreSQL","MySQL"]
def f(t):
    r=[]
    for x in L:
        if re.search(r"(?<![\w])"+re.escape(x)+r"(?![\w])",t,re.IGNORECASE):
            r.append(x)
    return r
def main():
    a=sys.argv[1]
    p="profil.md"
    if len(sys.argv)>3 and sys.argv[2]=="--profil": p=sys.argv[3]
    t=open(a,encoding="utf-8").read()
    t2=open(p,encoding="utf-8").read()
    g=f(t)
    v=[]
    for x in L:
        if re.search(r"(?<![\w])"+re.escape(x)+r"(?![\w])",t2,re.IGNORECASE):
            v.append(x)
    e=[]
    fe=[]
    for x in g:
        if x in v: e.append(x)
        else: fe.append(x)
    if len(g)>0: pz=round(100*len(e)/len(g))
    else: pz=0
    print("Stelle:   "+t.splitlines()[0])
    print("Passung:  "+str(pz)+" %")
    print("Erfüllt:  "+(", ".join(sorted(e)) if e else "-"))
    print("Fehlt:    "+(", ".join(sorted(fe)) if fe else "-"))
main()
