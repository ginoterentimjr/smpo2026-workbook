// Workbook digital · Scrum Master e Product Owner 2026
// As respostas ficam apenas neste navegador (localStorage). Nada é enviado a servidor algum.
(function () {
  const CH = "smpo2026:";
  const ler = k => { try { return localStorage.getItem(CH + k); } catch (e) { return null; } };
  const gravar = (k, v) => { try { localStorage.setItem(CH + k, v); return true; } catch (e) { return false; } };
  const agora = () => new Date();

  // paradas do mapa abrem na data do encontro
  document.querySelectorAll("[data-abre]").forEach(el => {
    const abre = new Date(el.dataset.abre);
    if (agora() < abre) {
      el.classList.add("fechada");
      const st = el.querySelector(".st");
      if (st) st.textContent = "Abre em " + abre.toLocaleDateString("pt-BR", { day: "2-digit", month: "2-digit" });
      el.addEventListener("click", ev => { ev.preventDefault(); });
      el.setAttribute("aria-disabled", "true");
    }
  });

  // campos de registro
  const aviso = document.querySelector(".salvo");
  const campos = document.querySelectorAll("[data-campo]");
  campos.forEach(el => {
    const k = el.dataset.campo;
    if (el.type === "radio") {
      if (ler(k) === el.value) el.checked = true;
      el.addEventListener("change", () => { gravar(k, el.value); marcar(); });
    } else {
      const v = ler(k); if (v !== null) el.value = v;
      el.addEventListener("input", () => { gravar(k, el.value); marcar(); });
    }
  });
  function marcar() {
    if (aviso) aviso.textContent = "Salvo neste navegador às " + agora().toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" }) + ".";
  }

  // conferência das respostas (casos e mito ou fato)
  document.querySelectorAll("[data-conferir]").forEach(bt => {
    bt.addEventListener("click", () => {
      const grupo = document.getElementById(bt.dataset.conferir);
      grupo.querySelectorAll("[data-certo]").forEach(item => {
        const marcado = item.querySelector("input:checked");
        const saida = item.querySelector(".res");
        if (!saida) return;
        if (!marcado) { saida.innerHTML = '<span class="nao">Sem resposta marcada.</span> ' + item.dataset.expl; return; }
        const ok = marcado.value === item.dataset.certo;
        saida.innerHTML = (ok ? '<span class="ok">Resposta certa.</span> ' : '<span class="nao">Resposta: ' + item.dataset.rot + '.</span> ') + item.dataset.expl;
      });
    });
  });

  // revisão espaçada: cada rodada abre na sua data (horário de Brasília)
  document.querySelectorAll("[data-libera]").forEach(b => {
    if (new Date() < new Date(b.dataset.libera + "T00:00:00-03:00")) b.classList.add("travado");
  });

  // exportar e imprimir
  const exp = document.getElementById("exportar");
  if (exp) exp.addEventListener("click", () => {
    const dados = {};
    campos.forEach(el => { const k = el.dataset.campo; if (el.type === "radio") { if (el.checked) dados[k] = el.value; } else if (el.value) dados[k] = el.value; });
    const blob = new Blob([JSON.stringify({ curso: "Scrum Master e Product Owner 2026", pagina: document.title, exportado_em: agora().toISOString(), respostas: dados }, null, 2)], { type: "application/json" });
    const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = "minhas-respostas-" + (document.body.dataset.pagina || "workbook") + ".json"; a.click();
  });
  const imp = document.getElementById("imprimir");
  if (imp) imp.addEventListener("click", () => window.print());
})();
