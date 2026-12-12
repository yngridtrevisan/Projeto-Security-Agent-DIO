# DIO Agent — Mentor e Analista de Segurança da Informação

> Evolução do [**DIO Agent**](https://github.com/digitalinnovationone/dio-agent) executado no **Hermes** (via terminal do VS Code) para atuar como mentor e analista de cibersegurança: em vez de entregar respostas prontas ou comandos cegos, o agente coleta contexto, avalia **impacto**, **probabilidade** e **severidade**, fundamenta conceitos defensivos e orienta a correção segura em ambientes de laboratório.

---

## Sumário

- [Visão Geral e Motivação da Especialização](#visão-geral-e-motivação-da-especialização)
- [Arquitetura e Arquivos Criados / Alterados](#arquitetura-e-arquivos-criados--alterados)
- [Como Preparar e Rodar o Agente no Hermes](#como-preparar-e-rodar-o-agente-no-hermes)
- [Fluxo de Uso e Validação em Laboratório](#fluxo-de-uso-e-validação-em-laboratório)
- [Melhoria Escolhida para Evolução](#melhoria-escolhida-para-evolução)
- [Evidências e Boas Práticas de Segurança](#evidências-e-boas-práticas-de-segurança)
- [Checklist de Entrega](#checklist-de-entrega)

---

## Visão Geral e Motivação da Especialização

Modelos de linguagem de uso geral costumam responder de forma direta e genérica — muitas vezes sugerindo comandos destrutivos, payloads prontos ou correções superficiais sem entender o ambiente real ou o objetivo pedagógico do estudante.

Nesta evolução do **DIO Agent**, **nenhum modelo foi retreinado**: todo o comportamento especializado é definido por **arquivos de instrução, conhecimento e contexto** dentro do projeto. A especialização foi desenhada para que o agente:

1. **Entenda o contexto antes de agir:** pergunte ambiente, exposição, privilégios, criticidade dos ativos e objetivo do estudo antes de propor comandos ou mudanças.
2. **Ensine o raciocínio de segurança:** explique *por que* uma falha existe, como ela se conecta a conceitos fundamentais e como mitigar na raiz, sem apenas "colar código pronto".
3. **Avalie risco de forma estruturada:** analise **impacto**, **probabilidade** e **severidade** para priorizar correções com critério profissional.
4. **Mantenha postura estritamente defensiva e educacional:** foque em análise de vulnerabilidades, prevenção, detecção, remediação e boas práticas em ambientes controlados de laboratório.

---

## Arquitetura e Arquivos Criados / Alterados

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


## 👩‍💻 Autora

> **Yngrid Trevisan Moreno**  
> Estudante de Análise e Desenvolvimento de Sistemas | Cibersegurança & Desenvolvimento  
> *Projeto desenvolvido como parte da formação prática da Digital Innovation One (DIO).*
