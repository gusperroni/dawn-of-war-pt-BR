# Contribuindo

Obrigado por ajudar a melhorar a tradução! Toda sugestão é bem-vinda, de um erro de digitação a um diálogo inteiro.

## Reportando um erro

Abra uma [issue de correção](https://github.com/gusperroni/dawn-of-war-pt-BR/issues/new?template=correcao.yml) com o texto como aparece no jogo, onde ele aparece e a sua sugestão. Uma captura de tela ajuda muito.

## Propondo a correção diretamente

1. Gere uma planilha com o inglês e o português lado a lado. O inglês é lido do jogo no seu computador, porque não fica no repositório:
   ```
   python dow_ptbr.py exportar revisao.csv
   ```
   > A planilha contém textos do jogo. Não a inclua no pull request.
2. Localize a linha pelo `id` em `traducao/engine.jsonl`, `w40k.jsonl` ou `wxp.jsonl` e edite só o campo `texto`.
   - Para traduzir um texto que ainda não está lá, acrescente uma linha no mesmo formato. O `antes_sha1` são os 12 primeiros caracteres do SHA-1 (UTF-8) do texto em inglês.
3. Rode os testes e instale para ver o resultado no jogo:
   ```
   python -m unittest discover -s tests
   python dow_ptbr.py instalar
   ```
   O instalador avisa se algum texto não puder ser usado.
4. Abra um _pull request_ explicando o motivo da mudança.

### Regras de estilo

- Siga o [GLOSSARIO.md](GLOSSARIO.md). Se a correção mudar um termo, proponha a mudança no glossário também.
- Mantenha os códigos do jogo intactos: `%1PLAYERNAME%`, `%%`, `<calm>` e afins.
- Cada texto ocupa uma linha só, sem quebras.
- Botões e menus têm pouco espaço: prefira redações curtas.

## Publicando uma versão (mantenedores)

1. Atualize `VERSAO` em `dow_ptbr.py` e o [CHANGELOG.md](CHANGELOG.md).
2. Envie a _tag_: `git tag vX.Y.Z && git push origin vX.Y.Z`. O GitHub Actions gera o `.exe` e publica a release.

| Tipo | Quando usar |
|---|---|
| **Major** | Muda o que o usuário precisa ter instalado. |
| **Minor** | Acompanha uma mudança no jogo ou acrescenta uma função ao instalador. |
| **Patch** | Correções de texto ou do instalador. |
