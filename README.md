# Biblioteca Fóvea

Livros da **Fóvea Editorial** para o aplicativo **Fóvea: leia, estude e evolua!**
(Google Play e oftalmorondonia.com.br/leitor).

> Não existe mérito na ignorância. Leia, estude e evolua.

## Como os livros chegam até você

Os livros desta biblioteca aparecem no app, em **☰ › 📚 Biblioteca Fóvea**. Cada um se abre de duas formas:

- com **1 chave 🔑**, que você ganha lendo (dias seguidos, capítulos, níveis, desafios); ou
- como **prêmio** ao concluir um livro da Fóvea: *O Êxodo da Servidão*, que já vem no app, ou qualquer livro desta biblioteca.

O livro aberto é baixado uma vez e fica na sua estante para ler sem internet, com voz, destaques, estudo e tudo o mais que o app oferece.

## A proteção da Fóvea (e por que ela não impede você de compartilhar)

Os arquivos daqui estão **embaralhados**: só o app Fóvea os abre. Não é para esconder o conhecimento; é o contrário.
A proteção existe para que cada livro chegue ao leitor **dentro de um ambiente de leitura e estudo**, com a voz, as fichas, as perguntas por capítulo e a companhia de quem lê junto, e para manter o trabalho da editora (tradução, revisão, ilustração) reconhecido e livre de cópias alteradas ou vendidas.

**Compartilhe. A Fóvea existe para difundir o conhecimento.**

- **Indique o app** a amigos, alunos, pacientes e família. Ele é gratuito, não tem anúncios e não coleta dados.
- **Leia com alguém**: os grupos de leitura do app (*Leia com Alguém*) valem bônus para todos.
- **Cite e espalhe os trechos** que tocarem você, em aulas, homilias, conversas, redes sociais e trabalhos, sempre com o nome do livro e do autor.
- **Presenteie**: quem conclui um livro da Fóvea ganha outro; incentive alguém a começar.

O que pedimos é apenas: **não venda, não altere e não redistribua os arquivos fora do app.**

## Mais procurados

O app mostra os livros mais procurados com base nos downloads anônimos do jsDelivr, contados uma vez por dia. Ninguém é identificado. Os números estão em [estatisticas](estatisticas/).

## Direitos

- *Medicina e Fé* e *Dor, Fé e Glória*: © 2026 Cleiton Cassio Bach e Pe. Geraldo Siqueira de Almeida. Leitura livre pelo app Fóvea.
- Originais em inglês: o texto de Belloc, Chesterton, Roosevelt e Osler está em domínio público; as ilustrações e a apresentação são da Fóvea Editorial. Leia junto com a tradução para estudar inglês.
- Original em italiano: o Compendio della Dottrina Cristiana (São Pio X, 1905) está em domínio público; as ilustrações são da Fóvea Editorial.
- Originais em francês: o texto de Constant Fouard (Saint Paul, ses missions; Saint Paul, ses dernières années; Saint Pierre et les premières années du christianisme; La Vie de Notre-Seigneur Jésus-Christ) está em domínio público; as notas e as ilustrações são da Fóvea Editorial.
- *O poeta que morreu de amor*: © 2016 Júlio Olivar Benedito. Distribuição gratuita autorizada pelo autor, que pode retirar o livro do catálogo quando quiser.
- Traduções da Fóvea Editorial: as obras originais estão em domínio público; a **tradução, as notas e as ilustrações** são da Fóvea Editorial, com leitura livre pelo app Fóvea. Trechos podem ser citados livremente com indicação da fonte.

## Para a editora

Cada livro novo: EPUB embaralhado em `livros/` (ferramenta no repositório privado do app), capa em `capas/` e uma entrada em `catalogo.json`.
Para corrigir um livro já publicado, envie o arquivo novo com a versão no nome (ex.: `medicina-e-fe-v8.fovea`) e aumente o número `versao` no catálogo: quem já tem o livro recebe a nova edição mantendo o progresso e os destaques.
