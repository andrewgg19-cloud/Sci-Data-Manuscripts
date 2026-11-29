import pathlib,json,hashlib,subprocess,csv
from urllib.parse import quote
R=pathlib.Path(__file__).resolve().parents[1]
info=json.loads((R/"_transferencia_csv_2026-11-28/manifest.json").read_text())
item=info["items"][1]
out=R/item["path"]
out.parent.mkdir(parents=True,exist_ok=True)
with out.open("wb") as f:
 for p in info["parts"]: f.write((R/p["path"]).read_bytes())
for it in info["items"]:
 data=(R/it["path"]).read_bytes()
 assert len(data)==it["size"],it["path"]
 assert hashlib.sha256(data).hexdigest()==it["sha256"],it["path"]
with out.open(newline="") as f:
 reader=csv.reader(f)
 assert next(reader)==["n","gamma","w_re","w_im","r","theta_rad","K","reflection_error"]
 assert sum(1 for _ in reader)==1000000
mp=R/"catalogo/manifest.json"
records=json.loads(mp.read_text())
known={x["path"]:x for x in records}
for it in info["items"]:
 if it["path"] in known:
  known[it["path"]].update(it)
 else: records.append(it)
mp.write_text(json.dumps(records,ensure_ascii=False,indent=2)+"\n")
index=R/"catalogo/ENTREGA_RIEMANN_2026-11-28.md"
lines=["# Archivos de Riemann: entrega del 28 de noviembre de 2026","","Autor de la colección: Andrés Germán García; también firmado Germán García Andrés.","","Se conservan íntegros los archivos recibidos. Los dos PDF ya estaban publicados; el CSV se incorpora como archivo directo con 1 000 000 de filas. Esta publicación conserva el contenido original y no constituye una evaluación de sus resultados.","","| Archivo | Tamaño (bytes) | Descargar |","| --- | ---: | --- |"]
for it in info["items"]:
 u=quote(it["path"],safe="/")
 lines.append("| ["+pathlib.Path(it["path"]).name+"](../"+u+") | "+str(it["size"])+" | [Descarga](https://github.com/andrewgg19-cloud/Sci-Data-Manuscripts/raw/refs/heads/main/"+u+") |")
lines.extend(["","## Integridad",""])
for it in info["items"]: lines.extend(["- "+pathlib.Path(it["path"]).name+": `"+it["sha256"]+"`"])
index.write_text("\n".join(lines)+"\n")
(R/"catalogo/entrega_riemann_2026-11-28.json").write_text(json.dumps({"fecha":"2026-11-28","archivos":info["items"],"csv_filas":1000000,"sha256_verificados":True},ensure_ascii=False,indent=2)+"\n")
readme=R/"README.md"
txt=readme.read_text()
link="[Entrega de Riemann: dos manuscritos y datos de un millón de filas](catalogo/ENTREGA_RIEMANN_2026-11-28.md)"
if link not in txt: readme.write_text(txt.rstrip()+"\n\n"+link+"\n")
for p in info["parts"]: subprocess.run(["git","rm","-f","--",p["path"]],cwd=R,check=True)
subprocess.run(["git","rm","-f","--","_transferencia_csv_2026-11-28/manifest.json"],cwd=R,check=True)
subprocess.run(["git","add","-f","--",item["path"],"catalogo/manifest.json","catalogo/ENTREGA_RIEMANN_2026-11-28.md","catalogo/entrega_riemann_2026-11-28.json","README.md"],cwd=R,check=True)
print("Verificados tres originales y 1000000 filas CSV.")
