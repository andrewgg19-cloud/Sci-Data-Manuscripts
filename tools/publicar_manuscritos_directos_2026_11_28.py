"""Publica los PDF originales del catálogo como archivos directos."""
import hashlib,json,pathlib,subprocess
from urllib.parse import quote
ROOT=pathlib.Path(__file__).resolve().parents[1]
subprocess.run(["python3",str(ROOT/"restaurar_archivos_grandes.py")],check=True,cwd=ROOT)
records=json.loads((ROOT/"catalogo/manifest.json").read_text())
paths=[]
for record in records:
    if not record["path"].lower().endswith(".pdf"):
        continue
    path=ROOT/record["path"]
    data=path.read_bytes()
    if len(data)!=record["size"] or hashlib.sha256(data).hexdigest()!=record["sha256"]:
        raise RuntimeError("PDF distinto del original: "+record["path"])
    if b"%PDF-" not in data[:1024]:
        raise RuntimeError("Cabecera PDF ausente: "+record["path"])
    subprocess.run(["git","add","-f","--",record["path"]],check=True,cwd=ROOT)
    record["storage"]="direct"
    record.pop("parts",None)
    paths.append(record["path"])
(ROOT/"catalogo/manifest.json").write_text(json.dumps(records,ensure_ascii=False,indent=2)+"\n")
lines=["# Manuscritos y documentos PDF","",
       "Autor de la colección: Andrés Germán García, también firmado Germán García Andrés.","",
       "Los documentos conservan sus bytes originales. Los enlaces siguientes abren directamente los PDF en GitHub; cada archivo dispone de descarga. El catálogo puede incluir versiones repetidas de un trabajo.",""]
for path in sorted(paths):
    lines.append("- ["+path.replace("]","\\]")+"](../"+quote(path,safe="/")+")")
(ROOT/"catalogo/MANUSCRITOS_PDF.md").write_text("\n".join(lines)+"\n")
report={"fecha":"2026-11-28","pdf_del_catalogo":len(paths),"sha256_y_tamanos_verificados":True,"cabeceras_pdf_verificadas":True,"paths":sorted(paths)}
(ROOT/"catalogo/publicacion_directa_2026-11-28.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
for folder in sorted({p.split("/")[0] for p in paths}):
    index=ROOT/folder/"INDICE_PUBLICACION.md"
    if not index.exists():continue
    text=index.read_text()
    for path in paths:
        if not path.startswith(folder+"/"):continue
        relative=path[len(folder)+1:]
        old="- `"+relative+"` — archivo completo disponible mediante `python restaurar_archivos_grandes.py`."
        new="- ["+relative.replace("]","\\]")+"]("+quote(relative,safe="/")+")"
        text=text.replace(old,new)
    index.write_text(text)
readme=ROOT/"README.md"
text=readme.read_text()
notice="## PDF de acceso directo\n\n[Consultar y descargar los manuscritos y documentos PDF](catalogo/MANUSCRITOS_PDF.md). Los PDF del catálogo original se publican también como archivos directos, con tamaño y SHA-256 comprobados.\n\n"
if "## PDF de acceso directo" not in text:text=text.replace("## Explorar los trabajos",notice+"## Explorar los trabajos",1)
readme.write_text(text)
subprocess.run(["git","add","--","README.md","catalogo/manifest.json","catalogo/MANUSCRITOS_PDF.md","catalogo/publicacion_directa_2026-11-28.json"],check=True,cwd=ROOT)
for folder in sorted({p.split("/")[0] for p in paths}):
    if (ROOT/folder/"INDICE_PUBLICACION.md").exists():
        subprocess.run(["git","add","--",folder+"/INDICE_PUBLICACION.md"],check=True,cwd=ROOT)
print("PDF originales verificados y preparados:",len(paths))
