# Produção e verificação

## Criar o projeto

O utilizador não precisa de correr comandos. Executa os exemplos a partir da pasta da skill com os caminhos de produção absolutos adequados à máquina. Usa Python 3 e substitui caminhos e parâmetros pelo que foi decidido. Os valores do exemplo produzem 900 fotogramas.

~~~sh
python scripts/projeto.py "/caminho/dos/videos" "Orbita" --duracao 15 --fps 60 --formato horizontal --loop --som silencio
~~~

O script apenas prepara a pasta, o estado, o plano e a configuração. Não produz uma cena. Um nome já usado gera outra pasta, sem substituir a anterior. Para uma retomada, usa a pasta existente. Os valores aceites para formato são horizontal, vertical e quadrado. Ajusta manualmente o plano em caso de outras especificações.

## Configurar o Blender

[preparar_blender.py](../scripts/preparar_blender.py) ajuda a aplicar o plano uma vez. Para uma cena nova, cria uma base vazia com os tempos, a resolução e a pasta de saída corretos. Em seguida, cria a geometria e a animação específicas. Para uma conversão, abre o original em segundo plano e prepara uma cópia numerada da cena 3D já animada. Escolhe apenas um dos caminhos abaixo.

~~~sh
blender -b --factory-startup --python-exit-code 1 --python scripts/preparar_blender.py -- "/projeto" --nova
blender -b "/origem/modelo.blend" --python-exit-code 1 --python scripts/preparar_blender.py -- "/projeto" --cena "Nome da cena 3D"
~~~

O assistente recusa alterar o tempo de uma montagem existente silenciosamente. O comando configura uma sequência PNG RGB de 8 bits para um vídeo opaco. Para transparência, HDR, outros espaços de cor ou outros motores de composição, adapta a cópia. Verifica as imagens externas, máscaras, nós de saída de ficheiros, caches, fontes e caminhos antes de renderizar. Uma base vazia ainda não contém o vídeo.

## Preparar a animação

- Confere Blender, Python, FFmpeg e ffprobe. Verifica GPU, memória, espaço e o custo de um fotograma representativo. Evita prometer tempos com base apenas na resolução. Testa amostras após o aquecimento. Se uma ferramenta faltar, procura uma instalação local utilizável antes de pedir uma ação. Não alteres definições globais do utilizador.
- Se já houver uma cena, abre uma cópia e preserva os originais. Para uma nova cena, escreve um script específico no projeto com coleções, câmara, materiais, luzes e movimentos. Salva o .blend e o script. Um comando típico é `blender -b --factory-startup --python-exit-code 1 --python criar.py`. Não uses factory startup depois de carregar uma cena que pretendes editar.
- Modela volumes, espessuras, arestas, interfaces, pivôs e profundidade. Usa contacto, sombras, oclusão e reflexos coerentes. Evita deformar uma fotografia plana para simular rotação 3D. Quando necessário, identifica no estado as dimensões que estimaste.
- Usa cortes cumulativos em fotogramas e fps exatos. Para um loop com N fotogramas, anima os instantes 0 a N, usando os quadros 1 a N+1 no Blender. Faz coincidir a posição e a velocidade nos extremos. Exporta só 1 a N. Verifica também partículas, luzes, ruído, sombras e áudio. Num ciclo com objetos repetidos, conserva o intervalo entre entradas e deixa sair cada objeto fora do campo de visão ou atrás de uma oclusão.
- Antes da resolução de entrega, verifica pelo menos um plano geral, um instante de maior movimento e os contactos. Na triagem, por exemplo, a cor só deve mudar ao atravessar o leitor e o objeto deve chegar à categoria correspondente.

## 4K e exportação

Para UHD horizontal usa 3840 × 2160 e 100% de escala. Em vertical usa 2160 × 3840. A 60 fps e 15 s são 900 quadros. Confere a proporção dos píxeis. Preserva a geometria projetada ao mudar a resolução. Recalcula espessuras em píxeis, brilhos, sombras, letras, máscaras e antisserrilhamento. Se o único material disponível for um MP4 de menor resolução, distingue claramente ampliação de reconstrução 3D e renderização nativa.

Escolhe Cycles, Eevee ou uma composição apropriada ao projeto. Para uma câmara imóvel, uma opção é calcular a base em Cycles e compor as malhas animadas em 4K com profundidade, câmara e matrizes do Blender. Só reutilizes a base quando as interações de luz, reflexo e sombra se mantiverem corretas. Se houver uma etapa externa, guarda o código, as dependências e os dados de composição. Identifica o que muda ao renderizar diretamente do Blender.

Para cálculos longos, prefere PNG ou EXR numerados, ou segmentos independentes se o espaço for limitado. Valida cada saída antes de a considerar completa. Não sobrescrevas uma revisão aprovada. Retoma as lacunas da mesma versão. Para uma sequência silenciosa com quatro dígitos, um exemplo de codificação é

~~~sh
ffmpeg -n -framerate 60 -start_number 1 -i "/projeto/quadros/%04d.png" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset veryfast -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart "/projeto/entrega/filme.mp4"
python scripts/verificar.py "/projeto" "/projeto/entrega/filme.mp4"
~~~

Respeita as características reais da fonte, incluindo espaço de cor, índice inicial e fps. Com som, utiliza a mistura aprovada uma única vez e verifica a sincronia e a duração. Se o utilizador pedir MOV ou outro formato, adapta a codificação.

O verificador usa ffprobe para comparar resolução, duração, fps, contagem descodificada e presença de áudio com a configuração. Faz também um teste de descodificação integral com FFmpeg e, para loops, mede as mudanças visuais na junção. Uma mudança grande é um aviso para inspeção, não uma prova de falha. Revê o vídeo e compara quatro imagens seguidas na transição. Escuta a junção se houver som. Verifica a leitura dos símbolos e das letras a 100% e em miniatura. Reabre o .blend e verifica caminhos relativos. Para portabilidade, inclui só os ficheiros necessários e autorizados e testa o ZIP.
