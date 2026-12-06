# Stack Atlas

Um questionário guiado que mapeia as ferramentas que você usa no trabalho e desenha o seu ecossistema: o que cada ferramenta faz, em que etapa do processo ela entra, como elas se conectam e quais a sua IA já alcança.

**Acesse:** https://atempel.github.io/stack-atlas/

Disponível em português e inglês (troque pelas bandeiras no topo). Tudo roda no seu navegador. As respostas não saem do seu computador. Veja [PRIVACY.pt-BR.md](PRIVACY.pt-BR.md).

*[English](README.md)*

![Mapa de ecossistema do Stack Atlas](docs/images/map.png)

## Como funciona

1. **Papéis.** Você marca o que faz: gestão de projeto, produto, design, design ops, conteúdo e UX writing, desenvolvimento, QA, DevOps, arquitetura, dados, game dev, IA e automação. Cada papel abre as categorias de ferramentas daquela área. Comunicação, documentação e assistentes de IA são perguntados para todo mundo.
2. **Ferramentas.** Em cada categoria, você marca as que usa. Dá para filtrar, ver só as que têm MCP e adicionar uma que não está no catálogo.
3. **Detalhes.** Para cada ferramenta marcada: frequência, para que você usa, em que etapas do ciclo e se ela é essencial ou se você quer trocar.
4. **Conexões.** O questionário mostra as duplas que têm integração conhecida e pergunta se você usa essa ligação, passa as coisas à mão ou se elas não conversam.
5. **Camada de IA.** Você escolhe quais IAs são o centro do seu trabalho e diz quais ferramentas elas acessam (por MCP, por integração, ou se você quer conectar).
6. **Vários mapas.** Guarde um mapa por situação (um emprego, um projeto pessoal, um cliente, um time) em **Meus mapas**: crie, renomeie, duplique, troque e exclua, e exporte um mapa em Markdown (resumo legível para colar em um chat de IA) ou JSON, exporte todos os mapas em um `.zip` e importe um `.json` ou `.zip` para restaurar ou levar para outro lugar.

| Questionário | Meus mapas |
| --- | --- |
| ![Escolhendo ferramentas numa categoria](docs/images/questionnaire.png) | ![A biblioteca Meus mapas](docs/images/library.png) |

No fim, o mapa tem seis abas:

- **Ecossistema:** as suas IAs no centro, cada área como um bloco de ferramentas, com as ligações entre áreas agrupadas e o detalhe quando você seleciona uma ferramenta.
- **Áreas:** cada área como uma ilha com as suas ferramentas, a camada de IA no topo e o alcance da IA desenhado por cima.
- **Alcance da IA:** uma órbita em volta da sua IA. O anel de dentro tem o que ela já alcança, o seguinte as ferramentas com MCP ainda não conectadas, o de fora o resto.
- **Fluxo:** áreas por etapa (descoberta, planejamento, design, construção, testes, entrega, operação, análise, colaboração), mostrando etapas sem ferramenta.
- **Diagnóstico:** sobreposições, trabalho manual que poderia ser integração, ferramentas prontas para conectar à IA, alternativas para as que você quer trocar e ferramentas sem nenhuma conexão.
- **Lista:** tabela com tudo, mais botões para copiar o resumo em Markdown ou os dados em JSON.

| Áreas | Alcance da IA |
| --- | --- |
| ![Visão de áreas](docs/images/areas.png) | ![Visão de alcance da IA](docs/images/ai-reach.png) |
| **Fluxo** | **Diagnóstico** |
| ![Visão de fluxo](docs/images/workflow.png) | ![Visão de diagnóstico](docs/images/diagnosis.png) |

## O catálogo

- 325 ferramentas, 42 categorias, 10 áreas e 12 papéis.
- Cada ferramenta tem descrição, usos, etapas do ciclo, integrações conhecidas e status de MCP (Model Context Protocol).
- Status de MCP: 213 com servidor oficial, 90 só com servidores da comunidade. Nos assistentes e editores, MCP quer dizer que eles se conectam a outras ferramentas (cliente MCP).

**De onde vêm os dados:** pesquisa web por área feita em novembro de 2026. O status de MCP de 101 ferramentas foi conferido de novo em dezembro de 2026, com uma busca por ferramenta. As integrações e a marcação de "mais usada" são estimativas e não foram verificadas uma a uma. Isso muda rápido: correções são bem-vindas (veja [CONTRIBUTING.md](CONTRIBUTING.md), em inglês).

## Privacidade

- Sem conta, sem servidor, sem cookies, sem analytics.
- Mapas salvos só no `localStorage` do seu navegador. **Excluir** em Meus mapas remove um mapa; exporte um arquivo para fazer backup.
- A página declara `connect-src 'none'`: o navegador bloqueia qualquer envio de dados.
- Fontes e bibliotecas servidas pelo próprio site, sem requisições a terceiros.
- Nenhuma integração com as ferramentas do catálogo.

Detalhes em [PRIVACY.pt-BR.md](PRIVACY.pt-BR.md).

## Rodar no seu computador

Não precisa instalar nada. Baixe o repositório e abra o `index.html` no navegador, ou sirva a pasta:

```bash
python3 -m http.server 8000
# abra http://localhost:8000
```

## Estrutura

```
index.html                 a página pronta (gerada)
src/template.html          código da página: questionário, mapa e estilos
data/sources/*.json        catálogo por área, em inglês e português (fonte de verdade)
data/sources/SCHEMA.md     formato de cada ferramenta
data/verification/*.json   correções de status de MCP
data/catalog.json          catálogo consolidado (gerado)
scripts/build_catalog.py   junta as áreas, aplica correções e resolve integrações
scripts/build_page.py      injeta o catálogo no template e gera o index.html
scripts/check.py           valida o catálogo e os arquivos gerados (roda também no CI)
vendor/                    d3 e fontes, servidos localmente
```

Para atualizar depois de editar o catálogo ou o template:

```bash
python3 scripts/build_catalog.py
python3 scripts/build_page.py
```

## Publicar no GitHub Pages

1. No repositório, vá em **Settings → Pages**.
2. Em **Build and deployment → Source**, escolha **Deploy from a branch**.
3. Escolha a branch `main` e a pasta `/ (root)` e salve.
4. Em um ou dois minutos o site fica no endereço mostrado na própria página de configuração.

O arquivo `.nojekyll` faz o GitHub servir os arquivos como estão, sem processamento.

## Créditos e licenças

- Código e catálogo: [MIT](LICENSE), © 2026 Stack Atlas contributors.
- [d3](https://d3js.org) 7.9.0, licença ISC (`vendor/LICENSE-d3.txt`).
- Fontes [Playfair Display](https://github.com/clauseggers/Playfair) e [Rubik](https://github.com/googlefonts/rubik), SIL Open Font License 1.1 (`vendor/fonts/`).
- Visual do design system do Working Illusion. O símbolo e a marca Working Illusion não estão cobertos pela licença MIT.
- Os nomes das ferramentas pertencem aos seus donos; o projeto não tem afiliação com nenhuma delas.
