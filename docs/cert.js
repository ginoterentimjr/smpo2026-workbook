// Certificado de participação: pedido com autodeclaração, consulta e emissão (Scrum Master e Product Owner 2026).
(function () {
  const TURMA = "smpo2026", API = window.CERT_API;
  const $ = s => document.querySelector(s);
  const chamar = async (d) => {
    for (let t = 0; t < 4; t++) {
      try {
        const r = await fetch(API, {method: "POST", headers: {"Content-Type": "text/plain;charset=utf-8"}, body: JSON.stringify(d)});
        const j = await r.json(); if (j.ok || j.erro !== "falha") return j;
      } catch (x) {}
      await new Promise(ok => setTimeout(ok, 800 * (t + 1)));
    }
    return {ok: false, erro: "rede"};
  };
  const ls = {get: k => { try { return localStorage.getItem("smpo2026:" + k); } catch (x) { return null; } }, set: (k, v) => { try { localStorage.setItem("smpo2026:" + k, v); } catch (x) {} }};
  const form = $("#certform"); if (!form || !API) return;
  const nome = $("#cnome"), email = $("#cemail"), decl = $("#cdecl"), msg = $("#cmsg"), prev = $("#cprev");
  nome.value = ls.get("cert:nome") || ""; email.value = ls.get("cert:email") || "";
  const atualiza = () => { prev.textContent = nome.value.trim() || "Seu nome aqui"; };
  nome.addEventListener("input", atualiza); atualiza();
  const ERR = {email: "Confira o e-mail.", nome: "Escreva o nome completo, com nome e sobrenome.", declaracao: "Marque a declaração de participação.", rede: "Não foi possível conectar. Tente de novo em instantes.", dados: "Confira o e-mail."};
  function mostrar(j) {
    if (!j.ok) { msg.className = "cmsg erro"; msg.textContent = ERR[j.erro] || "Não foi possível concluir agora. Tente de novo em instantes."; return; }
    const st = j.status;
    if (st === "Aprovado") {
      msg.className = "cmsg ok";
      msg.innerHTML = `<b>Certificado liberado.</b> Código de verificação: <b>${j.codigo}</b>.<br><a class="btn-cert" style="margin-top:10px" href="certificado.html?e=${encodeURIComponent(email.value.trim().toLowerCase())}" target="_blank" rel="noopener">Abrir e baixar em PDF</a>`;
    } else if (st === "Em validação") {
      msg.className = "cmsg info";
      msg.innerHTML = `<b>Você já solicitou o certificado: o pedido está registrado.</b><br>Não é preciso pedir de novo. Aguarde até 30 dias após o término do prazo de solicitação (31/12/2026), ou seja, até 30/01/2027. Nesse período, a presença ao vivo é validada pelo Zoom. Quando o certificado for liberado, você recebe um e-mail, e o botão para baixar aparece aqui.`;
    } else if (st === "Não atende") {
      msg.className = "cmsg erro";
      msg.innerHTML = `<b>Não foi possível confirmar 80% de presença.</b> ${j.observacao ? j.observacao + " " : ""}Se houver engano, responda ao e-mail do curso.`;
    } else {
      msg.className = "cmsg info"; msg.textContent = "Ainda não há solicitação com este e-mail. Confira se é o mesmo e-mail do pedido ou preencha os campos acima e peça o seu certificado até 31/12/2026.";
    }
  }
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    ls.set("cert:nome", nome.value.trim()); ls.set("cert:email", email.value.trim());
    msg.className = "cmsg info"; msg.textContent = "Enviando o pedido...";
    mostrar(await chamar({acao: "cert_pedir", turma: TURMA, nome: nome.value.trim(), email: email.value.trim(), declaro: decl.checked}));
  });
  $("#cconsulta").addEventListener("click", async () => {
    if (!email.checkValidity() || !email.value.trim()) { msg.className = "cmsg erro"; msg.textContent = "Escreva o e-mail usado no pedido."; email.focus(); return; }
    ls.set("cert:email", email.value.trim());
    msg.className = "cmsg info"; msg.textContent = "Consultando...";
    mostrar(await chamar({acao: "cert_status", turma: TURMA, email: email.value.trim()}));
  });
  if (email.value) chamar({acao: "cert_status", turma: TURMA, email: email.value.trim()}).then(j => { if (j.ok && j.status !== "Sem pedido") mostrar(j); });
})();
