# Endereços antigos do certificado: levam à página permanente, em ginoterentim.com/certificados/.
for arq, alvo in (("certificado.html", "#email"), ("verificar.html", "")):
    (DOCS / arq).write_text(f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Certificados · Gino Terentim</title>
<script>var c=new URLSearchParams(location.search).get("c");location.replace("https://ginoterentim.com/certificados/"+(c?"?c="+encodeURIComponent(c):"{alvo}"))</script><meta http-equiv="refresh" content="2;url=https://ginoterentim.com/certificados/{alvo}"></head>
<body style="font-family:sans-serif;padding:40px"><a href="https://ginoterentim.com/certificados/{alvo}">Abrir a página de certificados</a></body></html>''', encoding="utf-8")
