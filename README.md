# Reconhecimento Facial com Integração de Sistema Final

## 📌 Descrição Geral

Este projeto tem como objetivo demonstrar a integração entre **reconhecimento facial** e **automação de resposta em sistema**, utilizando Python e OpenCV.  
A aplicação é capaz de capturar imagens, treinar um modelo de reconhecimento e, ao identificar um rosto, **executar uma ação automática** no sistema final (como registrar presença, liberar acesso ou exibir uma mensagem).

---

## 🏗️ Arquitetura do Projeto

O sistema é dividido em **quatro módulos principais**:

### 1. `capture_faces.py`
Responsável pela **captura das imagens** do rosto de um usuário.  
As imagens são salvas em uma pasta local e servirão como base para o treinamento do modelo.

### 2. `train_model.py`
Treina o modelo de reconhecimento facial utilizando os dados coletados.  
O modelo é salvo e utilizado pelo módulo de reconhecimento em tempo real.

### 3. `server.py`
Simula o **sistema final** que receberá as informações do reconhecimento facial.  
Ele aguarda uma mensagem do cliente (por exemplo, o nome da pessoa reconhecida) e executa uma ação configurada.

### 4. `recognizer_client.py`
Executa o reconhecimento facial em tempo real.  
Ao identificar uma face conhecida, o módulo envia uma **mensagem para o servidor** com o nome do usuário reconhecido, demonstrando a integração entre os sistemas.

---

## 🔄 Fluxo de Funcionamento

1. **Captura:** O usuário executa `capture_faces.py` para registrar suas imagens faciais.
2. **Treinamento:** O script `train_model.py` treina o modelo com as imagens coletadas.
3. **Inicialização do Servidor:** Executa-se `server.py` para iniciar o sistema que receberá os eventos.
4. **Reconhecimento:** Por fim, `recognizer_client.py` reconhece a face e comunica-se com o servidor, gerando uma ação (mensagem, registro, etc).

---

## 🧰 Tecnologias Utilizadas

- **Python 3.10+**
- **OpenCV** – para captura e reconhecimento facial  
- **Socket** – para comunicação entre cliente e servidor  
- **NumPy** – para manipulação de dados de imagem  
- **OS / Pickle** – para gerenciamento de arquivos e salvamento do modelo

---


## Integrantes:
* Bernardo Rocha 
* Gabriel Diegues
* Luiza Cristina 
* Pedro Palladino
* Renato Izumi

---

Estamos enviando dois videos. Um com a explicação e execução do código e outro com ele projetado no app.
