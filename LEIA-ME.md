# Jogos do Interact

Dois em um: o **site do Interact Club de Campo Grande-Universidade** em `/`
(pasta `site/`) e o **hub de jogos** em `/jogos/` (pasta `publico/`), no
mesmo servidor. O site tem botão para os jogos; os jogos linkam de volta.

## Site do clube

`site/` nasceu como cópia do site do IC Bela Vista (`davigaborim/interactianamente-falando`)
e foi refeito em 11/10/2026: mesmas fontes do `/jogos` (Bricolage Grotesque,
Instrument Sans, DM Mono), cores do Brand Center, sem JS. Seções: hero com
foto do clube e botão "Jogar", Quem somos com o cartão "Todo sábado 16:00",
três fotos com link para `/galeria` (a galeria inteira mora lá), Jogos do
Interact e o convite para conhecer uma reunião, com mapa. Também tem `404.html` (o servidor a devolve para qualquer página que não
existe), `robots.txt` e `sitemap.xml`.

O texto só diz o que está confirmado no Instagram do clube (Distrito 4470,
gestão 2026-27, sábado 16h, lema "Crie impacto duradouro"). O que ainda falta:

| O que | Onde | Trocar por |
|---|---|---|
| Rotary padrinho | `#quem-somos` em `site/index.html` | não está no texto porque não foi confirmado |
| Data de fundação, número de membros | Quem somos | não está no texto porque não sei |

**Fotos.** As originais ficam fora do repo (`Desktop\fotos-interact-cgu`, com
`LISTA.md`). Da home: `python -P -E ferramentas/converter.py <origem> site/images/<nome>.webp <largura>`
(com `1200 630` no fim gera o JPG do `og:image`). Da página `/galeria`: editar
`ferramentas/galeria.json` e rodar `python -P -E ferramentas/galeria.py ferramentas/galeria.json <pasta-das-originais>`,
que gera `site/images/galeria/*-p.webp` e `*-g.webp` e reescreve a grade entre
os marcadores do `galeria.html`. Os dois scripts copiam só os pixels: o GPS
das fotos de celular não vai para o site. Precisa de Pillow e pillow-heif.

## Jogos

Hub de jogos diários para o Interact brasileiro. O topo segue o padrão
das barras da Vercel, Linear e Stripe: 64px, branco, linha fina embaixo, a
logo do clube (`publico/logo-ic-preta.png`, recortada do PNG que ele mandou;
a branca está ao lado) à esquerda, links pequenos e um botão. A logo leva
para o site do clube (`/`). No Trem das Raízes, o trilho de cada distrito
fica dourado do km 0 até o trem e a coluna da direita diz só `252/3.000 km`. A página abre nos **jogos**
(um cartão por jogo: ícone, nome e o botão, dourado se ainda dá para jogar,
azul se já jogou); logo abaixo vem o **Trem das Raízes** com o ranking do
lado; embaixo de tudo, o treino. Cada ponto que alguém faz é um quilômetro
para o trem do distrito rumo a Sarzedo/MG (COMIC Nossas Raízes, 14 a 17 de
janeiro de 2027). O trilho tem 3.000 km; as estações do caminho são as
últimas COMICs (Uberaba 750, Bento Gonçalves 1.500, Foz do Iguaçu 2.250,
Sarzedo 3.000).

O objetivo é que as pessoas joguem, não que disputem pontos: o cartão não
mostra quanto vale cada jogo, e o **ranking nunca é modal** — fica sempre
visível, do lado do jogo no computador e embaixo no celular. O resultado da
partida aparece no mesmo lugar, em vez de janela.

| Jogo | Endereço | Regra | Km |
|---|---|---|---|
| **Termo Interactiano** | `/jogos/termo` | palavra de 5 letras do universo Interact, 6 tentativas | 10, 8, 6, 5, 4, 3 por tentativa; 1 se errar |
| **Mais ou Menos do Censo** | `/jogos/censo` | dez duplas, "qual tem mais interactianos?", números reais do Censo 2023-24 | 1 por acerto |
| **Vagalumes** | `/jogos/vagalumes` | Semana Mundial de Interact (30/10 a 05/11): antes, "meu clube vai participar" acende um vagalume fraco; na semana, uma frase por dia acende um forte no mapa do Brasil | 2 km pelo compromisso, 5 km por dia |
| **Memória das Raízes** | `/jogos/memoria` | 4x4, oito pares de termos do Interact, ordem sorteada a cada partida; as cartas são reveladas pelo servidor, uma a uma, para o tempo valer | até 30 s vale 10; perde 1 a cada 8 s; mínimo 2. Uma por dia; "jogar de novo" é treino local |
| **Treino de Oratória** | `/jogos/oratoria` | as duas etapas do CNO: **Stan Lee** (tema é um objeto; 1 min para pensar, até 2 min de fala) e **Relâmpago**, a final (tema é o Interact; 45 s para pensar, de 3 a 5 min de fala). Grava em vídeo ou áudio no próprio aparelho (MediaRecorder), com "Salvar" e "Encaminhar" (Web Share); nada sobe para o servidor | **não vale ponto**, é treino para o CNO |

Sem dependência nenhuma: só Node 18 ou mais novo. Sem `npm install`, sem
build, sem banco. Mesmo padrão do `velo-reservas`, pelo mesmo motivo: é o que
menos dá errado na Hostinger.

Identidade visual: cores do Brand Center do Rotary (Azure `#0067C8`, Royal
Blue `#17458F`, Gold `#F7A81B`). Tipografia da casa, a mesma da Velo:
**Bricolage Grotesque** nos títulos, **Instrument Sans** no corpo, **DM Mono**
nos números (o Brand Center pede Open Sans; o Davi achou feio e trocou em
20/09). Pouco texto: cartão é ícone + título + botão. Os ícones são SVG de
linha em `comum.js` (`Jogos.icone`). A abertura tem bolinhas em canvas que
fogem do dedo, os cartões inclinam com o mouse e as seções aparecem ao rolar
(`.revelar`); tudo desliga com `prefers-reduced-motion`. **Nenhum emoji** em lugar
nenhum, nem no texto de compartilhar (usa blocos `▓▒░`). **Nenhum
mini-título em cima do título** (o "eyebrow"): o Davi cortou em 20/09. O logo oficial do
**WhatsApp.** O número fica só em `servidor.js` (`WHATSAPP`). Todo botão do
site aponta para `/whatsapp?de=<lugar>` (`site`, `reuniao`, `galeria`,
`perdido`), que soma o clique em `cliques` no `estado.json` e redireciona
para o `wa.me` com a mensagem daquele lugar (`MENSAGENS_DO_ZAP`). O único
botão verde é a bolinha; "Mandar mensagem antes de ir" é link de texto.

**Cabeçalhos.** Toda resposta leva nosniff, Referrer-Policy, X-Frame-Options,
Permissions-Policy (câmera e microfone liberados para o treino de oratória)
e HSTS. As páginas de `site/` levam também uma CSP (`CSP_DO_SITE`): sem
script nem estilo inline, fontes do Google, `frame-src` do Google Maps. Os
jogos ficam sem CSP porque montam HTML com `style=""`.

Interact não está no site; se for entrar, é pelas regras do Brand Center.

## Versão COMIC (branch `comic-simples`, 23/12/2026)

Menos coisa até a COMIC (14/01/2027), para quem chega pelo grupo do WhatsApp
jogar logo:

- **Entrada em um passo**: só nome e distrito. O clube saiu do formulário;
  quem já tinha clube não perde (o servidor só troca o clube se ele vier).
- **"Como jogar" não abre sozinho** no Termo, no Mais ou Menos e na
  Memória. O botão continua no topo.
- **Jogos no hub**: Termo (cartão largo, o jogo do dia), Mais ou Menos e
  Memória. O cartão dos Vagalumes saiu (a Semana Mundial passou; a página
  `/jogos/vagalumes` continua no ar e os km dela continuam contando). A
  lista "Na fila" saiu. O treino de Oratória ficou.
- **Contagem para a COMIC** na abertura ("Faltam N dias para a COMIC
  Nossas Raízes"), pela data de Brasília que vem do `/api/dia`. Some
  depois de 17/01.
- **Ranking**: um seletor só (Distritos | Interactianos), sempre o
  acumulado. O "Hoje/Geral" saiu. Nas páginas dos jogos abre em
  Distritos e é o ranking de todos os jogos (antes era o de cada jogo).
- **Convite do Instagram** abre só na primeira partida do aparelho
  (`localStorage`, chave `jogos-interact.instagram-convidado`).

O primeiro commit da branch (`ed63be3`) é o que estava sem commit na
master e já está no ar desde 12/10; o segundo é a versão COMIC.

**No ar desde 26/12/2026**, já juntada na master, com o placar zerado (ver
"Zerar o placar" abaixo). Os passos abaixo ficam como registro.

**Publicar a branch** (só com o ok do Davi):

1. Na pasta principal, guardar o que está sem commit (é igual ao primeiro
   commit da branch, `ed63be3`) e trocar de branch. Antes, o
   `git diff --stat ed63be3` deve listar só
   os 6 arquivos que na master ainda não estão no git (`ferramentas/*.py`,
   `ferramentas/galeria.json`, `site/galeria.*`), como se apagados. As
   fotos de `site/images/` ficam, porque o git as ignora:
   ```
   git stash push -u -m "estado de 12/10, igual ao ed63be3"
   git checkout comic-simples
   ```
2. `node servidor.js` e conferir `/jogos/` e um jogo no celular.
3. Seguir "Publicar na Hostinger" abaixo, a partir dessa pasta.
4. Depois de no ar: `git checkout master && git merge comic-simples`, e o
   push só se ele pedir (o repo é público). O stash pode ser apagado.

O MCP da Hostinger pede login de novo de tempos em tempos
(`authenticate`/`complete_authentication`); sem ele não há upload.

## Publicar na Hostinger

No ar em **interact.velocg.com.br** desde 20/09/2026, como um site à parte
no mesmo plano (`order 1009837828`, usuário `u692531946`). O `velocg.com.br`
não foi tocado; para desfazer tudo é apagar o site
`interact.velocg.com.br` no hPanel (ou `hosting_deleteWebsiteV1`).

Cada publicação é um zip da pasta, montado por `ferramentas/empacotar.py`:
o que o git conhece (com as mudanças ainda sem commit) mais as fotos de
`site/images/`, que o git ignora. `git archive HEAD` não serve mais, porque
sairia sem as fotos. Fica de fora tudo que o `.gitignore` ignora
(`dados/estado.json`, `rascunhos/`, `.env`). O zip vai por TUS e um build
Node "other" com entrada `servidor.js`, Node 22, sem script de build:

```
python -P -E ferramentas/empacotar.py
# hosting_generateUploadURLV1 -> url, auth_key, rest_auth_key; POST + PATCH TUS de app.zip
# hosting_startNode_jsBuildV1: app_type other, entry_file servidor.js, node 22, root ".", output ".", build_script ""
```

**O build apaga a pasta do site inteira.** Por isso o placar mora fora
dela: variável de ambiente `ESTADO_ARQUIVO=/home/u692531946/domains/interact.velocg.com.br/dados/estado-comic.json`
(definida com `hosting_nodejs_replace-environment-variables`; ela é
substituição total, mandar sempre o conjunto inteiro). Sem essa variável
um deploy zera jogadores e partidas.

### Zerar o placar

Apagar ou esvaziar o arquivo com o app rodando não funciona: cada processo
guarda o placar na memória e o grava de novo na próxima jogada ou ao
desligar. O jeito seguro, usado em 26/12/2026:

1. Subir um arquivo novo em `dados/` (fora do `public_html`) só com
   `{"jogadores":{},"partidas":{},"cliques":{...}}`, copiando os `cliques`
   do arquivo velho para não perder a contagem dos botões de WhatsApp. O
   TUS aceita outra pasta trocando `/api/tus/public_html` por `/api/tus/dados`.
2. Trocar `ESTADO_ARQUIVO` para o arquivo novo. O app reinicia, e os
   processos velhos gravam o placar antigo no arquivo antigo ao desligar.
3. Fazer o build.

O placar de teste de antes da COMIC (4 jogadores, 69 km, distrito 4470)
ficou em `dados/estado.json`, no servidor. Para voltar a ele, basta apontar
`ESTADO_ARQUIVO` de novo para esse arquivo.

## Rodar

```
node servidor.js          # http://localhost:3210 (site) e /jogos/ (jogos)
PORT=4000 node servidor.js
```

## Arquivos

| Arquivo | O que é |
|---|---|
| `servidor.js` | HTTP: serve `site/` em `/`, `publico/` em `/jogos/` (resolve `/jogos/termo` etc.; `/jogos` sem barra redireciona) e tem toda a API. Jogador, partida e placar são comuns; cada jogo tem suas rotas em `/api/<jogo>/` |
| `lib/calendario.js` | Dia de hoje em Brasília, número do dia desde `DATA_INICIAL`, embaralhador com semente. **`DATA_INICIAL`** é o dia 1: trocar depois de publicado reembaralha tudo |
| `lib/termo.js` | Palavra do dia, avaliação do palpite, pontos |
| `lib/oratoria.js` | As duas etapas (tempos e lista de temas de cada uma), tema do dia e tema aleatório por etapa (sem partida, sem pontos) |
| `lib/memoria.js` | Termos, tabuleiro sorteado, km pelo tempo |
| `lib/vagalumes.js` | Datas e lemas dos 7 dias da SMI 2026, fase (antes/durante/depois), km |
| `lib/trem.js` | Estações do trilho e a corrida (todos os 31 distritos ordenados por km) |
| `lib/censo.js` | As dez comparações do dia (dez grupos diferentes, nunca empate) |
| `lib/armazem.js` | Jogadores e partidas em `dados/estado.json` (grava 300 ms depois de cada mudança e no `SIGTERM`) |
| `dados/palavras.json` | As palavras do Termo, com forma acentuada (`mostra`) e `dica`. **É aqui que se adiciona palavra** |
| `dados/dicionario-5.txt` | 13.130 palavras de 5 letras aceitas como palpite (união da lista da IME-USP com `pythonprobr/palavras`, sem acento). As de `palavras.json` entram sozinhas |
| `dados/temas.json` | Os temas da etapa Relâmpago. Regra: sempre sobre o Interact, com amor no meio, **nunca com dois-pontos** |
| `dados/objetos.json` | Os temas da etapa Stan Lee: objetos do dia a dia ("Um guarda-chuva"). Lista minha, para o Davi cortar ou completar |
| `dados/censo.json` | Os números do censo em grupos comparáveis |
| `dados/distritos.json` | Os 31 distritos; `onde` só preenchido onde tinha fonte; `lat`/`lon` da cidade de referência, **`aprox: true` onde foi chute** (usado só para pôr o vagalume no mapa) |
| `dados/brasil.json` | Contorno do Brasil já projetado em SVG 400x400 (de johan/world.geo.json, equiretangular) |
| `publico/comum.js` | O que toda página usa: jogador (localStorage), chamada à API, diálogo de entrada, o ranking (qualquer `<div data-ranking>` vira um painel com Distritos/Interactianos, acumulado; `data-ranking-jogo` filtra um jogo e `data-ranking-grupo` escolhe a aba inicial), ícones, `mostrarResultado` (mostra o resultado e, na primeira partida do aparelho, abre o convite do Instagram `#dlg-instagram`), `compartilhar`, contagem |
| `publico/index.html` + `hub.js` | O hub: os cartões dos jogos com o estado do dia, a corrida (`/api/trem`) com o seu trem e o ranking do lado, o treino e a fila. As bolinhas, a inclinação dos cartões e os números que contam também moram aqui |
| `publico/termo.*`, `censo.*`, `memoria.*`, `vagalumes.*`, `oratoria.*` | Cada jogo: uma página e um script |
| `ferramentas/semear-teste.js` | Enche o banco com 15 jogadores fictícios para demo (apaga o que existia; nunca no servidor publicado) |
| `ferramentas/limpar-controle.js` | Troca caracteres de controle crus por `\uXXXX` num arquivo |

`dados/estado.json` é o banco. **Não vai pro git** (`.gitignore`) e não se
apaga sem querer: apagou, zera o placar e todo mundo entra de novo.

## Como funciona por dentro

- Tudo vira à **meia-noite de Brasília**. O número do dia é o mesmo para os
  três jogos.
- Palavra, tema e perguntas do dia são deterministas (lista embaralhada com
  semente fixa + número do dia). Reiniciar o servidor não muda nada.
- O navegador **nunca recebe a resposta antes da hora**: o Termo avalia cada
  palpite no servidor; o Censo manda os dois nomes e nenhum número. O placar
  e a corrida nascem dessas partidas registradas.
- Ninguém precisa entrar para olhar o hub: corrida e ranking são públicos.
  O "Quem é você?" só abre ao entrar num jogo (ou no botão Entrar).
- No Termo, tocar na grade abre o teclado do próprio celular (campo
  invisível `#entrada-movel`; acento e ç viram a letra base) e o botão
  "Usar o teclado do celular" esconde o da tela (preferência no
  `localStorage`, chave `jogos-interact.teclado-do-celular`).
- Identidade: nome + distrito (o clube saiu da entrada na versão COMIC; o
  campo continua no servidor). O servidor devolve um `id`
  que fica no `localStorage`. Sem senha. Quem limpar o navegador vira outra
  pessoa no placar.
- Distrito **soma** os pontos de todo mundo (de propósito: premia quem traz
  gente, que é o que a COMIC precisa). Empate desempata por número de
  jogadores.
- Uma partida por jogo por dia. O Treino de Oratória não fala com o servidor
  além de pedir os temas.

## Mudar conteúdo

- Palavra de um dia específico: `FIXAS` em `lib/termo.js` (dia 1 = COMIC). Troca de lugar com a que cairia ali, sem repetir.
- Palavra nova: item em `dados/palavras.json`, `p` sem acento e em
  maiúsculas. Adicionar muda a ordem embaralhada; antes de publicar tanto
  faz, depois evitar mexer durante o dia.
- Tema novo: linha em `dados/temas.json`. Mesma observação.
- Número novo do censo: item dentro de um grupo em `dados/censo.json`, ou
  grupo novo com `pergunta` no formato "interactianos que ...".

## Deploy na Hostinger

1. Criar um aplicativo Node.js apontando para esta pasta.
2. Só uma variável: `PORT`, que a Hostinger define sozinha.
3. Garantir que `dados/` seja gravável e **não seja apagada no redeploy** (é
   o banco). Se o redeploy limpar a pasta, apontar `ARQUIVO` em
   `lib/armazem.js` para um caminho persistente.
4. Antes do primeiro deploy, conferir `DATA_INICIAL` em `lib/calendario.js`.

## Pendências

- [ ] Preencher o `onde` dos distritos que faltam.
- [ ] Lista de clubes por distrito (hoje é texto livre).
- [ ] Sequência (streak) de dias seguidos.
- [ ] Conferir as coordenadas marcadas `aprox` em `distritos.json` com alguém de cada distrito.
- [ ] Próximos: Monta a Mesa, De Que Distrito É?, Lema Certo, Bingo da COMIC.
