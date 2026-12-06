# Privacidade

**Resumo:** o Stack Atlas roda inteiro no seu navegador. As respostas não saem do seu computador, não existe conta nem servidor, e o site não usa cookies, analytics ou rastreamento de nenhum tipo.

*[English](PRIVACY.md)*

## O que acontece com as suas respostas

- **Ficam no seu navegador.** Seus mapas são salvos no `localStorage` do navegador, como uma biblioteca, na chave `stack-atlas:maps:v1`, para você poder fechar a página e continuar depois. (Versões antigas usavam `stack-atlas:v1`; esse mapa passa para a biblioteca e a chave antiga é removida.) A escolha de idioma fica na chave `stack-atlas:lang`, e se a tela "Meus mapas" estava aberta, na chave `stack-atlas:screen`. Esse armazenamento fica no seu dispositivo e só esta página, neste navegador, consegue ler.
- **Exportar e importar são locais.** **Exportar** cria um arquivo Markdown, JSON ou `.zip` no seu navegador e o salva no seu dispositivo, e **Importar** lê um arquivo que você escolhe, também no seu dispositivo. Nada é enviado; levar um mapa para outro navegador ou computador fica por sua conta.
- **Não são enviadas para lugar nenhum.** O projeto não tem backend, banco de dados nem API. Não existe código que envie dados para fora.
- **A própria página impede envios.** O `index.html` declara uma Content Security Policy com `connect-src 'none'` e `form-action 'none'`. Na prática, o navegador bloqueia qualquer tentativa da página de mandar dados pela rede, mesmo que alguém altere o código por engano.
- **Nada de terceiros.** As fontes (Playfair Display e Rubik) e a biblioteca de visualização (d3) são servidas pelo próprio site, a partir da pasta `vendor/`. Abrir a página não gera requisições para Google Fonts, CDNs ou qualquer outro serviço.

## Como apagar seus dados

- Em **Meus mapas**, use **Excluir** num mapa para removê-lo do navegador. Dentro de um mapa, **Limpar este mapa** apaga as respostas dele.
- Ou apague os dados do site nas configurações do navegador. Uma janela anônima também funciona: ao fechá-la, tudo some.

## Copiar resumo e dados

Os botões **Copiar resumo** e **Copiar dados (JSON)** só colocam o conteúdo na sua área de transferência. O que você faz com ele depois é decisão sua.

## Sem integração com as ferramentas

O questionário **não se conecta** a nenhuma das ferramentas do catálogo (Figma, Jira, GitHub, Claude etc.). Ele não pede login, não lê suas contas e não acessa seus arquivos. As informações sobre integrações e suporte a MCP (Model Context Protocol) são só informativas: vêm de uma pesquisa pública e servem para desenhar o mapa.

## Hospedagem

O site é hospedado no **GitHub Pages**. Como qualquer servidor web, o GitHub pode registrar dados técnicos de acesso (como endereço IP) para segurança e operação do serviço. Isso é responsabilidade do GitHub e segue a [Declaração de Privacidade do GitHub](https://docs.github.com/pt/site-policy/privacy-policies/github-general-privacy-statement). Este projeto não tem acesso a esses registros. Se preferir, você pode baixar o repositório e abrir o `index.html` direto no seu computador, sem internet.

## Marcas

Os nomes das ferramentas pertencem aos seus donos e aparecem só para identificá-las. O projeto não tem afiliação com nenhuma delas, e os ícones são genéricos, por tipo de ferramenta.

## Mudanças

Qualquer mudança nesta política fica registrada no histórico do repositório. Dúvidas: abra uma issue.
