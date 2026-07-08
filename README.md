# lab-la-vida-bela

Pequeno experimento de visão computacional para detectar uma mão pela webcam e estimar quantos dedos estão levantados usando OpenCV e MediaPipe.

## O que o projeto entrega hoje

- abre a webcam padrão;
- detecta uma mão por frame;
- desenha landmarks e pontas dos dedos;
- mostra FPS e a contagem de dedos na tela.

## Requisitos

- Python 3
- webcam local
- ambiente gráfico para abrir a janela do OpenCV

> Observação: a compatibilidade exata do `mediapipe` depende da plataforma e da versão do Python disponível no seu ambiente.

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Execução

```bash
python /home/runner/work/lab-la-vida-bela/lab-la-vida-bela/fingers_up.py
```

Pressione `q` para encerrar.

## Testes

Os testes cobrem a lógica pura de contagem de dedos, sem depender de webcam.

```bash
python -m unittest discover -s tests -v
```

## Estrutura

```text
lab_la_vida_bela/
  app.py
  config.py
  finger_counter.py
fingers_up.py
tests/
```

## Limitações atuais

- a contagem foi mantida simples, baseada em comparação de landmarks;
- o projeto ainda depende de teste manual para validar a integração com webcam;
- o suporte de handedness e threshold pode exigir ajuste fino conforme câmera, distância e iluminação.
