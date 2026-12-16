<p align="center">
  <img src="assets/demo.gif" width="820" alt="ARA 198 Carreira em Tecnologia em ação">
</p>

<p align="center">
  <img src="assets/logo.svg" width="96" alt="Logo do ARA 198 Carreira em Tecnologia">
</p>

# ARA 198 · Carreira em Tecnologia

**Trilhas, portfólio e primeiras vagas — um plano de 12 semanas do tamanho das suas horas reais.**

O ARA 198 organiza a entrada (ou a virada) para tecnologia: **5 trilhas** descritas sem romantização — desenvolvimento, dados, suporte/infraestrutura, design/produto e qualidade — cada uma com fundamentos, **projetos de portfólio** sugeridos, **vagas-alvo** e o "sinal de pronto". Você informa as horas semanais reais e o que já tem pronto; ele devolve o **plano de 12 semanas em 4 fases**, a **nota de prontidão** do portfólio e exatamente o que falta. Python só com biblioteca padrão, na sua máquina.

![Interface do ARA 198](assets/print.png)

## O que ele faz

- **5 trilhas comparáveis** — fundamentos, projetos, vagas e sinal de pronto de cada caminho.
- **Plano de 12 semanas** — 4 fases (fundamentos → 1º projeto → vitrine → candidatura) dimensionadas pelas suas horas.
- **Nota de prontidão ponderada** — portfólio publicado e READMEs valem mais que perfil bonito.
- **Trilha na tela** — a UI escura coral acende os marcos-pílula conforme sua prontidão sobe.
- **Alertas honestos** — poucas horas, portfólio fraco e expectativa ajustada, sem promessa milagrosa.

## Demo (saída real, determinística)

```text
ARA 198 — Carreira em Tecnologia (demo determinística, 2026-12-16)
Trilhas: Desenvolvimento de software, Dados e análise, Suporte e infraestrutura, Design e produto, Qualidade e testes (QA)

Plano de exemplo: Desenvolvimento de software, 10 h/semana (120 h em 12 semanas — ritmo sólido de quem trabalha/estuda junto)
  Semanas 1–3 · Fundamentos (30 h): Estude a base da trilha com exercícios diários curtos. Meta: vocabulário e primeiros programas/peças funcionando.
  Semanas 4–6 · Primeiro projeto (30 h): Construa o projeto nº 1 do portfólio, pequeno e terminado. Terminado vale mais que ambicioso pela metade.
  Semanas 7–9 · Segundo projeto + vitrine (30 h): Segundo projeto um degrau acima e a vitrine pública: perfil, READMEs e apresentação.
  Semanas 10–12 · Candidatura ativa (30 h): Aplique para vagas toda semana, peça retorno, ajuste o material e treine entrevistas com o que aprendeu.

Prontidão do portfólio: nota 50 — construa a vitrine antes de aplicar muito
Falta: Cada projeto com README: problema, solução, como rodar; Carta/apresentação curta adaptável por vaga; Lista de 15 empresas-alvo pesquisadas; Treinei responder 'fale de você' em 2 minutos; Tenho quem indique ou revise meu material
Vagas-alvo: desenvolvedor(a) júnior, estágio em desenvolvimento, trainee de tecnologia

Ressalva: Orientação educacional geral: mercado, salários e requisitos variam por cidade e momento. Nenhum plano garante vaga — ele organiza o esforço onde ele rende mais.
```

![Gráfico do ARA 198](assets/grafico.svg)

## Como rodar

```bash
./bin/ara198 demo
./bin/ara198 plano exemplo/plano.json
./bin/ara198 serve
```

Depois abra `http://127.0.0.1:1980` — só nesta máquina.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara198","porta":1980}`
- `GET /api/demo` → trilhas, checklist e plano de exemplo
- `POST /api/plano` → `{trilha, horas_semana, nivel, marcados}` devolve plano, fases e prontidão

> **Ressalva honesta:** orientação educacional geral — mercado, salários e requisitos variam por cidade e momento, e nenhum plano garante vaga. Ele organiza o esforço onde rende mais: projeto terminado e vitrine visível.

## Testes

```bash
make check   # testes + gráfico determinístico (diff) + demo + exemplo
```

## Privacidade

Local e privado: servidor só em `127.0.0.1:1980`, sem rede externa, sem CDN,
sem telemetria e zero dependências — só a biblioteca padrão. Nenhum dado sai
da sua máquina.

## Licença

MIT © 2026 allyxzs. Família ARA 1xx — Fundamentos & Aprendizado.
