# Leitor de Libras

Pipeline de Visão Computacional e Machine Learning em Python para reconhecimento do alfabeto da Língua Brasileira de Sinais (Libras) em tempo real via webcam.

## Status do Projeto

Atualmente em desenvolvimento incremental (Fase 1).

- [x] **Fase 1 (Base):** Captura de webcam em tempo real com OpenCV (imagem colorida, espelhamento horizontal e preparação de frame em RGB).
- [ ] **Fase 1 (Conclusão):** Integração do MediaPipe Hands para detecção e renderização dos 21 landmarks da mão.
- [ ] **Fase 2:** Normalização espacial das coordenadas (relativas ao pulso e invariantes à escala).
- [ ] **Fase 3:** Script coletor de dataset em CSV.
- [ ] **Fase 4:** Treinamento e avaliação do classificador (`RandomForestClassifier`).
- [ ] **Fase 5:** Inferência em tempo real na webcam com suavização de saída.
- [ ] **Fase 6:** Detecção de letras dinâmicas (`H`, `J`, `K`, `X`, `Z`) via janela deslizante temporal (`collections.deque`).

## Tecnologias

- **Python 3.11**
- **OpenCV (`opencv-python`)** — captura e manipulação de frames de vídeo.
- **NumPy** — manipulação de matrizes de imagem.
- *Planejadas:* MediaPipe Hands, pandas, scikit-learn e joblib.

## Como executar localmente

1. Clone o repositório e acesse a pasta:
   ```bash
   git clone https://github.com/waldersonjr07/leitor_libras.git
   cd leitor_libras

2. Crie o ambiente virtual:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

3. Instale as dependências atuais:
   ```bash
   pip install opencv-python numpy

4. Execute o script:
   ```bash
   python main.py

5. Encerrar:
   Pressione `q` com a janela da câmera em foco para encerrar.
