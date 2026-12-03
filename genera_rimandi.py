import os, sys
NUOVO = "https://officine-venete.github.io/autilo-dati/"
radice = sys.argv[1] if len(sys.argv) > 1 else "."

def pagina(dest):
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Autilo si è spostato</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{dest}">
<meta property="og:url" content="{dest}">
<meta http-equiv="refresh" content="0; url={dest}">
<script>location.replace("{dest}" + location.search + location.hash);</script>
<style>body{{font-family:system-ui,sans-serif;max-width:32rem;margin:4rem auto;padding:0 1rem;line-height:1.5;color:#1C2127}}a{{color:#1C2127}}</style>
</head>
<body>
<p>Autilo ha un nuovo indirizzo: <a href="{dest}">{dest}</a></p>
</body>
</html>
"""

pagine = {
    "index.html": NUOVO,
    "autilo-dati/index.html": NUOVO,
    "autilo-dati/app/index.html": NUOVO + "app/",
    "autilo-dati/note-legali.html": NUOVO + "note-legali.html",
}
for nome, dest in pagine.items():
    p = os.path.join(radice, nome)
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    open(p, "w").write(pagina(dest))

# Ogni altro indirizzo sotto /autilo-dati/ va alla stessa pagina nel nuovo sito.
open(os.path.join(radice, "404.html"), "w").write(f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Autilo si è spostato</title>
<meta name="robots" content="noindex">
<noscript><meta http-equiv="refresh" content="0; url={NUOVO}"></noscript>
<script>
(function () {{
  var nuovo = "{NUOVO}";
  var p = location.pathname;
  var dest = p.indexOf("/autilo-dati/") === 0 ? nuovo + p.slice("/autilo-dati/".length) : nuovo;
  location.replace(dest + location.search + location.hash);
}})();
</script>
<style>body{{font-family:system-ui,sans-serif;max-width:32rem;margin:4rem auto;padding:0 1rem;line-height:1.5;color:#1C2127}}a{{color:#1C2127}}</style>
</head>
<body>
<p>Autilo ha un nuovo indirizzo: <a href="{NUOVO}">{NUOVO}</a></p>
</body>
</html>
""")
open(os.path.join(radice, ".nojekyll"), "w").write("")
