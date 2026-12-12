# 🛡️ DIO Agent — Mentor e Analista de Segurança da Informação

> Evolução do [**DIO Agent**](https://github.com/digitalinnovationone/dio-agent) executado no **Hermes** (via terminal do VS Code) para atuar como mentor e analista de cibersegurança: em vez de entregar respostas prontas ou comandos cegos, o agente coleta contexto, avalia **impacto**, **probabilidade** e **severidade**, fundamenta conceitos defensivos e orienta a correção segura em ambientes de laboratório.

---

## 📑 Sumário

- [Visão Geral e Motivação da Especialização](#visão-geral-e-motivação-da-especialização)
- [Arquitetura e Arquivos Criados / Alterados](#arquitetura-e-arquivos-criados--alterados)
- [Como Preparar e Rodar o Agente no Hermes](#como-preparar-e-rodar-o-agente-no-hermes)
- [Fluxo de Uso e Validação em Laboratório](#fluxo-de-uso-e-validação-em-laboratório)
- [Melhoria Escolhida para Evolução](#melhoria-escolhida-para-evolução)
- [Evidências e Boas Práticas de Segurança](#evidências-e-boas-práticas-de-segurança)
- [Checklist de Entrega](#checklist-de-entrega)

---

## 🎯 Visão Geral e Motivação da Especialização

Modelos de linguagem de uso geral costumam responder de forma direta e genérica — muitas vezes sugerindo comandos destrutivos, payloads prontos ou correções superficiais sem entender o ambiente real ou o objetivo pedagógico do estudante.

Nesta evolução do **DIO Agent**, **nenhum modelo foi retreinado**: todo o comportamento especializado é definido por **arquivos de instrução, conhecimento e contexto** dentro do projeto. A especialização foi desenhada para que o agente:

1. **Entenda o contexto antes de agir:** pergunte ambiente, exposição, privilégios, criticidade dos ativos e objetivo do estudo antes de propor comandos ou mudanças.
2. **Ensine o raciocínio de segurança:** explique *por que* uma falha existe, como ela se conecta a conceitos fundamentais e como mitigar na raiz, sem apenas "colar código pronto".
3. **Avalie risco de forma estruturada:** analise **impacto**, **probabilidade** e **severidade** para priorizar correções com critério profissional.
4. **Mantenha postura estritamente defensiva e educacional:** foque em análise de vulnerabilidades, prevenção, detecção, remediação e boas práticas em ambientes controlados de laboratório.

---

## 🖥️ Arquitetura e Arquivos Criados / Alterados

Abaixo está a organização das modificações adicionadas sobre a base do `dio-agent`:

```text
dio-agent/
├── AGENTS.md                                  # Atualizado: registra a nova skill na tabela de roteamento
├── agent/
│   ├── persona.md                             # Atualizado: define postura de mentor/analista AppSec & SecOps
│   └── knowledge/
│       └── security-basics.md                 # Criado: base conceitual (CIA, risco, ameaça, vulnerabilidade)
└── skills/
    └── vulnerability-analysis/
        ├── SKILL.md                           # Criado: roteiro operacional seguido pelo agente passo a passo
        └── README.md                          # Criado: documentação humana explicando a skill e seus exemplos
```

---
### 📊 Papel de Cada Arquivo Criado ou Alterado

| Caminho | Tipo | Responsabilidade no Projeto |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | Criado | Define `name`, `description` e o roteiro passo a passo que o agente segue: triagem de contexto, perguntas obrigatórias antes de sugerir comandos, avaliação de **impacto**, **probabilidade** e **severidade**, análise defensiva e orientação de correção e validação. |
| `skills/vulnerability-analysis/README.md` | Criado | Explica a skill para leitores humanos (estudantes, avaliadores e recrutadores), detalhando quando ela é acionada, como funciona o fluxo de análise e exemplos práticos em laboratório. |
| `agent/knowledge/security-basics.md` | Criado | Reúne a base conceitual consultada pelo agente: tríade **CIA** (**Confidencialidade**, **Integridade** e **Disponibilidade**), diferença entre **ativo**, **vulnerabilidade**, **ameaça**, **exposição** e **risco**, critérios de severidade e boas práticas defensivas. |
| `agent/persona.md` | Alterado | Estabelece a postura do agente como mentor e analista de segurança da informação: didático, criterioso com o contexto do ambiente, focado em defesa, remediação na causa raiz e boas práticas. |
| `AGENTS.md` | Alterado | Registra a skill `vulnerability-analysis` na tabela de skills disponíveis para que o agente identifique quando acioná-la em solicitações de análise de vulnerabilidades ou cenários de segurança. |

---

## 📌 Fundamentos de Segurança Aplicados pelo Agente

Para que a análise vá além de respostas genéricas, o agente opera apoiado em conceitos fundamentais de Segurança da Informação e Application Security (AppSec):

* **Tríade CIA:**
  * **Confidencialidade:** proteção de dados e informações sensíveis contra acesso ou exposição não autorizada (ex.: credenciais, dados pessoais, segredos de aplicação).
  * **Integridade:** garantia de que dados, comandos e fluxos não sejam alterados ou forjados indevidamente (ex.: evitar quebra da separação entre código SQL e dados fornecidos pelo usuário).
  * **Disponibilidade:** manutenção do acesso e funcionamento legítimo dos sistemas e serviços diante de falhas, bloqueios ou sobrecarga.
* **Ativo, Vulnerabilidade, Ameaça, Exposição e Risco:**
  * **Ativo:** recurso de valor que precisa ser protegido (aplicação, banco de dados, servidor, credenciais, repositório).
  * **Vulnerabilidade:** fraqueza ou falha em código, configuração, arquitetura ou processo que pode ser explorada.
  * **Ameaça:** agente ou condição com potencial de explorar uma vulnerabilidade e gerar um evento adverso.
  * **Exposição:** grau em que um ativo ou serviço está acessível ou visível (ex.: porta ou serviço exposto na internet sem controles adequados).
  * **Risco:** resultado da combinação entre **probabilidade** de exploração/ocorrência e **impacto** caso o evento se concretize.
* **Avaliação de Impacto, Probabilidade e Severidade:** o agente avalia o **impacto** (técnico, operacional e sobre os dados/negócio), a **probabilidade** (facilidade de exploração, exposição e pré-requisitos) e a **severidade** geral para ajudar a priorizar o que corrigir primeiro.
* **Análise Defensiva e Referências:** na investigação de falhas como *SQL Injection* em rotas de autenticação, o agente explica o mecanismo da falha, correlaciona com a técnica correspondente no **MITRE ATT&CK** sob perspectiva analítica e defensiva e orienta correções na raiz (como consultas parametrizadas, menor privilégio e validação de entradas).

---

## 👩‍💻 Autora

> **Yngrid Trevisan Moreno**  
> Estudante de Análise e Desenvolvimento de Sistemas | Cibersegurança & Desenvolvimento  
> *Projeto desenvolvido como parte da formação prática da Digital Innovation One (DIO).*
