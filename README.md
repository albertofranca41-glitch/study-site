# 📚 study_site

> Uma aplicação para organização de notas de estudo, desenvolvida com Python e Django.

![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)
![Python](https://img.shields.io/badge/python-3.x-blue)
![Django](https://img.shields.io/badge/framework-Django-green)
![MySQL](https://img.shields.io/badge/database-MySQL-orange)

---

## 🧭 Sobre o projeto

`study_site` é uma aplicação para organizar conhecimento em três níveis hierárquicos: **Assuntos (Subjects)**, **Tópicos (Topics)** dentro desses assuntos e **Notas (Notes)** dentro de cada tópico.

O projeto começou como uma aplicação desenvolvida inteiramente em Python puro, com implementação manual das entidades, operações CRUD, regras de negócio e camada de persistência utilizando o Repository Pattern.

Posteriormente, iniciei uma refatoração arquitetural para migrar a aplicação para o **Django**, aproveitando suas abstrações para estruturar o backend, gerenciar a persistência dos dados e disponibilizar os recursos por meio de uma API.

Atualmente, o projeto também contempla o desenvolvimento de uma aplicação cliente que consumirá os endpoints disponibilizados pelo backend.

Mais do que desenvolver uma aplicação funcional, o objetivo é utilizar o projeto como laboratório de aprendizado sobre desenvolvimento backend, arquitetura de software, APIs REST e integração entre aplicações.

---

## 🗂️ Modelo de dados

A aplicação possui três entidades principais, organizadas hierarquicamente:

- **Subject:** representa uma matéria ou área de estudo.
- **Topic:** representa um assunto pertencente a uma matéria.
- **Note:** representa uma anotação vinculada a um tópico.

```mermaid
erDiagram
    SUBJECTS ||--o{ TOPICS : contem
    TOPICS ||--o{ NOTES : contem

    SUBJECTS {
        UUID id PK
        varchar name
        datetime created_at
        datetime updated_at
    }

    TOPICS {
        UUID id PK
        varchar name
        UUID subject_id FK
        datetime created_at
        datetime updated_at
    }

    NOTES {
        UUID id PK
        varchar title
        text content
        UUID topic_id FK
        datetime created_at
        datetime updated_at
    }
```

A estrutura permite organizar as anotações de maneira contextualizada, mantendo os relacionamentos entre matérias, tópicos e notas.

---

## 🏗️ Arquitetura

O projeto está passando por uma migração de uma arquitetura implementada manualmente em Python para uma arquitetura baseada no Django.

O framework assume responsabilidades que anteriormente eram implementadas manualmente, especialmente no gerenciamento de modelos, persistência e comunicação HTTP.

A arquitetura está sendo organizada em torno de duas partes principais:

**Backend (Django)**

Responsável por:
- Modelagem dos dados.
- Persistência e consultas ao banco de dados por meio do ORM.
- Regras de negócio.
- Exposição dos recursos através de endpoints HTTP.

**Aplicação cliente**

Responsável por consumir os endpoints disponibilizados pelo backend e interagir com os recursos da aplicação.

```text
       Aplicação Cliente
              │
              │ HTTP
              ▼
         Django API
              │
              ▼
        Camada de Views
              │
              ▼
       Regras de Negócio
              │
              ▼
          Django ORM
              │
              ▼
            MySQL
```

A organização interna do backend continuará evoluindo conforme a implementação da API e das demais funcionalidades.

---

## ⚙️ Stack tecnológica

| Tecnologia | Responsabilidade |
|---|---|
| Python | Linguagem principal |
| Django | Framework backend |
| Django ORM | Mapeamento objeto-relacional e persistência |
| MySQL | Banco de dados relacional |
| API REST | Interface de comunicação entre aplicações |

---

## 🔄 Histórico de desenvolvimento

O projeto evoluiu por diferentes etapas:

1. **Modelagem em Python puro:** criação das classes de domínio `Subject`, `Topic` e `Note`.
2. **Operações in-memory:** implementação manual das operações CRUD para validar a lógica da aplicação.
3. **Persistência com MySQL:** modelagem relacional e implementação dos repositórios utilizando SQL.
4. **Refatoração com Django:** migração da estrutura original para o framework, utilizando seus recursos de modelagem, ORM e gerenciamento de requisições.
5. **Desenvolvimento da API:** construção de endpoints para disponibilizar os recursos da aplicação.
6. **Aplicação cliente:** desenvolvimento de uma nova aplicação para consumir os endpoints do backend.

---

## 📌 Status atual

O projeto encontra-se em uma etapa de refatoração arquitetural e desenvolvimento da API.

| Etapa | Status |
|---|---|
| Modelagem das entidades | Concluído na implementação original |
| CRUD em Python puro | Concluído na implementação original |
| Persistência manual com MySQL | Concluído na implementação original |
| Migração para Django | Em andamento |
| Integração com MySQL pelo Django ORM | Em andamento |
| Desenvolvimento dos endpoints da API | Em andamento |
| Aplicação cliente para consumir a API | Em desenvolvimento |
| Testes automatizados da nova arquitetura | A desenvolver |

---

## 🌿 Branches

A migração da implementação original para Django está sendo desenvolvida na branch:

- `django-migrate`: refatoração da aplicação original e migração para o framework Django.

A implementação anterior permanece como parte do histórico de desenvolvimento do projeto.

---

## 🚀 Como executar localmente

> ⚠️ Seção em construção. As instruções serão atualizadas conforme a configuração definitiva do ambiente Django e da API.

A configuração local envolve:

- Python e ambiente virtual.
- Instalação das dependências do projeto.
- Configuração das variáveis de ambiente.
- Configuração do banco de dados MySQL.
- Execução das migrações do Django.
- Inicialização do servidor de desenvolvimento.

As credenciais do banco de dados devem ser armazenadas em variáveis de ambiente, nunca diretamente no repositório.

---

## 📖 Objetivos de aprendizado

O desenvolvimento do `study_site` também acompanha minha evolução nos estudos de desenvolvimento backend.

Entre os principais conceitos explorados estão:

- Programação orientada a objetos.
- Modelagem de dados relacionais.
- Chaves primárias e estrangeiras.
- Repository Pattern e separação de responsabilidades.
- Operações CRUD e persistência de dados.
- Django e sua arquitetura MVT.
- Django ORM e migrations.
- Desenvolvimento de APIs REST.
- Comunicação HTTP entre aplicações.
- Integração entre backend e aplicações cliente.
- Autenticação e autorização em APIs.

---

## 🙋 Autor

Feito por **Alberto Franca**, como parte dos estudos em desenvolvimento backend com Python.

---

<p align="center"><i>Projeto em constante evolução — feedback e sugestões são bem-vindos! 🌱</i></p>
