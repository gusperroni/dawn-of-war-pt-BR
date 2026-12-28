<div align="center">

# Dawn of War — Tradução PT-BR

**Tradução não oficial de _Warhammer 40,000: Dawn of War_ e _Winter Assault_ para o português do Brasil.**

Menus, unidades, pesquisas, objetivos e diálogos da campanha, no tom sombrio do universo — sem distribuir nenhum arquivo do jogo.

[![Release](https://img.shields.io/github/v/release/gusperroni/dawn-of-war-pt-BR?label=vers%C3%A3o)](https://github.com/gusperroni/dawn-of-war-pt-BR/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/gusperroni/dawn-of-war-pt-BR/total?label=downloads)](https://github.com/gusperroni/dawn-of-war-pt-BR/releases)
[![Testes](https://github.com/gusperroni/dawn-of-war-pt-BR/actions/workflows/testes.yml/badge.svg)](https://github.com/gusperroni/dawn-of-war-pt-BR/actions/workflows/testes.yml)
[![Código: MIT](https://img.shields.io/badge/c%C3%B3digo-MIT-blue)](LICENSE)
[![Tradução: CC BY-NC-SA 4.0](https://img.shields.io/badge/tradu%C3%A7%C3%A3o-CC%20BY--NC--SA%204.0-lightgrey)](LICENSE-CONTEUDO.md)

[**⬇️ Baixar**](https://github.com/gusperroni/dawn-of-war-pt-BR/releases/latest) · [Instalação](#instalação) · [O que está traduzido](#o-que-está-traduzido) · [Contribuir](CONTRIBUTING.md) · [Créditos](#créditos)

</div>

---

> [!NOTE]
> **Tradução feita por IA.** Os textos e o instalador foram produzidos com o [Claude](https://www.anthropic.com/claude), modelo de IA da Anthropic, num trabalho conduzido e testado no jogo por [Gustavo Perroni Mota](https://github.com/gusperroni). Não houve revisão humana linha a linha. Se encontrar algo estranho, [avise](#encontrou-um-erro): toda correção é bem-vinda.

## Sumário

- [O que está traduzido](#o-que-está-traduzido)
- [Requisitos](#requisitos)
- [Instalação](#instalação)
- [Desinstalação](#desinstalação)
- [Compatibilidade](#compatibilidade)
- [Perguntas frequentes](#perguntas-frequentes)
- [Como funciona](#como-funciona)
- [Encontrou um erro?](#encontrou-um-erro)
- [Créditos](#créditos)
- [Aviso legal e licenças](#aviso-legal-e-licenças)

## O que está traduzido

Cerca de **12 mil textos** do jogo base e da expansão Winter Assault:

- Menus, opções, tutoriais e mensagens
- Unidades, construções, pesquisas, armas e habilidades
- Objetivos, legendas e diálogos das campanhas

As **vozes continuam em inglês**, com legendas em português.

**Escolhas da tradução:**

- Português formal e simples, no tom sombrio, fanático e brutal de Warhammer 40,000.
- Nomes consagrados ficam em inglês: Space Marines, Orks, Eldar, Chaos, Bolter, Dreadnought.
- O resto é traduzido: Guarda Imperial, Esquadrão de Batedores, Ponto Estratégico, Névoa de Guerra.
- Os Orks falam um português errado de propósito: _"Vamu pegá eles!"_

Todos os termos estão no [GLOSSARIO.md](GLOSSARIO.md).

## Requisitos

- **[Warhammer 40,000: Dawn of War – Anniversary Edition](https://store.steampowered.com/app/4570/)** (também chamado de Gold), versão 1.51, para Windows. O [Winter Assault](https://store.steampowered.com/app/9310/) também é traduzido, se estiver instalado.
- O jogo instalado **em inglês**.

## Instalação

1. Feche o jogo.
2. Baixe o `.zip` da [versão mais recente](https://github.com/gusperroni/dawn-of-war-pt-BR/releases/latest) e extraia em qualquer pasta.
3. Execute o `DawnOfWar-PTBR.exe` e escolha **1 (Instalar a tradução)**.

O instalador procura o jogo nas bibliotecas da Steam. Se não encontrar, ele pergunta a pasta, que é a do `W40k.exe`.

> [!TIP]
> Execute de novo depois de uma atualização do jogo ou de **Verificar integridade dos arquivos** na Steam: os dois trazem o inglês de volta. Para atualizar a tradução, basta executar a versão nova.

<details>
<summary><b>Linha de comando e Python</b></summary>

```
DawnOfWar-PTBR.exe instalar | desinstalar | verificar [--jogo "C:\caminho\do\Dawn of War Gold"]
```

Com Python 3.9 ou superior, sem instalar mais nada, baixe o repositório e use os mesmos comandos:

```
python dow_ptbr.py instalar
```

</details>

## Desinstalação

Execute o `DawnOfWar-PTBR.exe` e escolha **2 (Desinstalar)**. Os textos em inglês voltam a partir da cópia guardada em `_backup_ptbr`, na pasta do jogo. Depois disso, você pode apagar essa pasta.

## Compatibilidade

| Item | Situação |
|---|---|
| Dawn of War – Anniversary Edition / Gold, Steam, v1.51 | ✅ Testado |
| Winter Assault, Steam, v1.51 | ✅ Testado |
| [Widescreen 16:9](https://github.com/gusperroni/dawn-of-war-widescreen) e [câmera com WASD](https://github.com/gusperroni/dawn-of-war-wasd-camera) | ✅ Podem ser instalados e removidos em qualquer ordem |
| Versões da GOG ou em disco | ❔ Não testado. Se o texto original for diferente, ele fica em inglês |
| Dark Crusade e Soulstorm | ❌ Não suportado: são jogos separados, com os próprios textos |

## Perguntas frequentes

<details>
<summary><b>Funciona no multiplayer?</b></summary>

Não foi testado. A tradução só troca arquivos de texto, não os executáveis. Use por sua conta e risco.

</details>

<details>
<summary><b>O instalador diz que o arquivo "não está no inglês original".</b></summary>

O jogo já tem outra tradução, ou os textos foram alterados por outro mod. Na Steam, use **Propriedades > Arquivos instalados > Verificar integridade** e instale de novo. Nada é alterado enquanto isso.

</details>

<details>
<summary><b>Alguns textos continuam em inglês.</b></summary>

Nomes de pessoas, cores de tintas e textos internos ficam como no original. Se o instalador mostrar avisos, o texto do seu jogo é diferente do que foi traduzido. [Abra uma issue](https://github.com/gusperroni/dawn-of-war-pt-BR/issues/new/choose) com a mensagem.

</details>

<details>
<summary><b>O antivírus ou o SmartScreen reclamou do .exe.</b></summary>

O executável não é assinado e é gerado com o PyInstaller, o que às vezes causa alarme falso. Ele é [montado pelo GitHub Actions](.github/workflows/release.yml) a partir do código deste repositório. Se preferir, [rode pelo Python](#instalação).

</details>

## Como funciona

A tradução fica em texto puro em [`traducao/`](traducao/), uma linha por texto:

```json
{"id": "301", "antes_sha1": "…", "texto": "Resolução"}
```

- **`id`:** o número do texto no jogo.
- **`antes_sha1`:** uma assinatura do texto em inglês, para conferir que o texto certo está sendo trocado. O inglês em si **não** fica no repositório.
- **`texto`:** a tradução.

O instalador lê os arquivos `Engine.ucs`, `W40k.ucs` e `WXP.ucs` da **sua cópia** do jogo, guarda um backup, troca os textos cuja assinatura confere e regrava os arquivos. O que não confere fica em inglês, com um aviso.

## Encontrou um erro?

- **Tradução:** [abra uma issue de correção](https://github.com/gusperroni/dawn-of-war-pt-BR/issues/new?template=correcao.yml) com o texto, onde ele aparece e a sua sugestão.
- **Instalador:** [abra uma issue de problema técnico](https://github.com/gusperroni/dawn-of-war-pt-BR/issues/new?template=problema.yml).

Para propor a correção diretamente, veja o [CONTRIBUTING.md](CONTRIBUTING.md).

## Créditos

| | |
|---|---|
| **Jogo** | _Warhammer 40,000: Dawn of War_ e _Winter Assault_, da Relic Entertainment |
| **Direção e testes no jogo** | [Gustavo Perroni Mota](https://github.com/gusperroni) (@gusperroni) |
| **Tradução e instalador (IA)** | [Claude](https://www.anthropic.com/claude) (Anthropic) |

## Aviso legal e licenças

Projeto de fãs, não oficial e sem fins lucrativos. Não é afiliado à Games Workshop, Relic Entertainment, SEGA ou THQ, nem endossado por elas. Warhammer 40,000, Dawn of War e todo o conteúdo original pertencem aos respectivos donos. É preciso ter uma cópia legítima do jogo. Se você representa um detentor de direitos e quer que algo seja alterado ou removido, [abra uma issue](https://github.com/gusperroni/dawn-of-war-pt-BR/issues).

- Código: [MIT](LICENSE).
- Tradução (`traducao/` e `GLOSSARIO.md`): [CC BY-NC-SA 4.0](LICENSE-CONTEUDO.md). Cobre apenas o trabalho de tradução.
