# 📊 Análise de Clientes com Conjuntos em Python

Projeto desenvolvido como parte do bootcamp **Construindo Soluções com Funções em Python** da DIO.

---

## 🚀 Descrição

Este projeto tem como objetivo organizar e analisar listas de clientes provenientes de diferentes projetos, identificando nomes **exclusivos** entre eles.

Utilizando conceitos de **conjuntos (sets)** em Python, o sistema elimina duplicidades e retorna apenas os clientes que aparecem em **apenas uma das listas**, garantindo dados mais limpos e confiáveis.

---

## 🧠 Problema Resolvido

Empresas frequentemente lidam com dados inconsistentes entre sistemas diferentes.  
Neste desafio, o sistema:

- Remove nomes duplicados
- Compara listas de clientes
- Identifica dados exclusivos
- Organiza os resultados em ordem alfabética

---

## 💻 Tecnologias Utilizadas

- Python
- Estrutura de dados: `set`
- Entrada e saída de dados (`input` / `print`)

---

## ⚙️ Como Funciona

1. O programa recebe duas listas de nomes (uma por linha)
2. Converte cada lista em um conjunto (`set`)
3. Aplica a **diferença simétrica**
4. Exibe os nomes exclusivos em ordem alfabética

---

## 🧩 Código

```python
# Leitura das listas de clientes de cada projeto
linha1 = input().strip()
linha2 = input().strip()

# Converte para conjuntos (tratando listas vazias)
clientes_projeto1 = set(linha1.split()) if linha1 else set()
clientes_projeto2 = set(linha2.split()) if linha2 else set()

# Diferença simétrica (nomes exclusivos)
exclusivos = clientes_projeto1.symmetric_difference(clientes_projeto2)

# Saída
if exclusivos:
    print(' '.join(sorted(exclusivos)))
else:
    print("Nenhum")

## 📌 Exemplos de Entrada e Saída

### 🔹 Exemplo 1
**Entrada:**ana bruno carla
carla diego


**Saída:**
ana bruno diego
