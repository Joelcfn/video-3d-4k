---
name: video-3d-4k
description: Cria ou continua vídeos 3D originais em 4K UHD no Blender a partir de uma ideia, de imagens, de capturas de ecrã ou de links do Adobe Stock. Usar para animações curtas, loops, explicações visuais e cenas de produto guiadas por perguntas simples, incluindo projetos diferentes a partir de referências diferentes. Também serve para voltar a renderizar uma cena existente em 4K.
---

# Vídeo 3D em 4K

Conduz a criação de uma animação original em Blender. A pessoa pode começar com uma frase, uma imagem ou apenas um link. Assume a direção visual e o trabalho técnico. Não exijas prompts estruturados nem conhecimentos de Blender. Responde na língua da pessoa.

## Começar pela informação disponível

1. Lê o pedido atual e os anexos. Se for continuação, procura ESTADO.md, PLANO.md e a versão editável na pasta indicada. Distingue «mais um vídeo» de «outra versão deste». Quando a distinção afetar ficheiros existentes e não for clara, pergunta. Mantém projetos diferentes em pastas independentes.
2. **Só perguntas.** Sem referência nem tema, começa por «O que queres ver a acontecer no vídeo? Podes responder numa frase, mandar uma imagem ou colar um link do Adobe Stock.» Quando a pessoa quer ser guiada exclusivamente por perguntas, pergunta uma coisa de cada vez. Se pediu apenas planeamento, não inicies a produção.
3. **Imagem, captura ou link.** Analisa primeiro a referência seguindo [Referências e perguntas](references/referencias.md). Identifica assunto, ação, ambiente e enquadramento numa frase. Se não conseguires observar o movimento, separa o que viste da tua proposta. Se o pedido já estiver completo, avança sem questionário.
4. Faz apenas as perguntas que mudem o resultado. Para uma decisão criativa aberta, oferece até três opções concretas A/B/C e aceita texto livre ou «decide tu». Recomenda uma e explica-a brevemente. Se a pessoa pedir perguntas em bloco, numera-as. Não perguntes por software, formatos de trabalho ou definições que possas determinar. Não repitas escolhas.
5. Se o pedido for aberto, propõe o formato inicial de **15 segundos, 4K UHD horizontal, 60 fps, loop contínuo e sem som**, ajustando ao que o utilizador e a referência indicarem. Para vertical, usa 2160 × 3840. Se o movimento tiver uma conclusão natural, dá preferência a um final legível. Não imponhas um anel, um produto, marca, cor, texto ou ação dos exemplos.

## Produção

- Usa [Produção e verificação](references/producao.md) quando houver trabalho de Blender, composição ou exportação. Confere a disponibilidade das ferramentas e usa caminhos locais. Trabalha preferencialmente com Blender em segundo plano por scripts. Cria o conteúdo solicitado, sem recorrer a geradores de vídeo.
- Se o projeto for novo, inicia uma pasta com [projeto.py](scripts/projeto.py) no local autorizado. Se já existir, preserva-a e continua com uma revisão distinta. Não uses a própria instalação da skill como pasta de produção.
- Para configurar a base no Blender ou uma cópia de uma animação, usa [preparar_blender.py](scripts/preparar_blender.py) conforme o guia de produção. Escreve um plano curto com o que aparece, o que se move, o instante de cada ação e como termina. Um loop simples pode ter um único plano. Mostra o conceito ou um fotograma representativo antes do cálculo longo quando houver escolhas em aberto, quando for pedida aprovação ou quando se estiver a interpretar uma referência ambígua. Respeita instruções como «só me mostra o quadro e espera». Com a produção já autorizada, continua até à entrega.
- Modela e anima a cena. Valida primeiro a composição e os momentos de contacto em resolução reduzida. Para uma nova versão 4K, conserva a câmara, a geometria, a duração, os fotogramas por segundo e o áudio pedidos. Gera as camadas à resolução de entrega. Comunica limitações reais, sobretudo quando só há um vídeo achatado ou uma fotografia.
- Confere o MP4 com [verificar.py](scripts/verificar.py), inspeciona imagens e testa a ligação temporal. Não confundas o sucesso de um comando com uma validação visual. Entrega ligações para o filme, o projeto editável e, quando útil, uma cópia portátil testada. Distingue o que é editável daquilo que já está composto.

## Continuidade

Atualiza ESTADO.md depois das decisões importantes, de cada prova e antes de pausar. Regista a pergunta pendente e o sentido de cada letra. Interpreta «B», «sim» ou «continua» usando o último contexto real. Em caso de dúvida, faz apenas a pergunta necessária. Uma correção prevalece sobre a aprovação anterior na parte alterada.

Se houver vários projetos, conserva o estado, referências e escolhas de cada um separados. Não publiques trabalhos, ficheiros ou referências pelo simples facto de a skill estar no GitHub. Se o pedido incluir guardar algo externamente, limita o envio ao destino e ao conteúdo autorizados.
