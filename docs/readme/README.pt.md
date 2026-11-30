<div align="center">

# Foxi · فوكسي

**Um companheiro de IA animado para o ChatGPT Work**

<img src="../../mudaqqiq-idle-preview.gif" alt="Repouso" width="240">

[Baixar sprite V2](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png)

[English](../../README.md) · [العربية](./README.ar.md) · [简体中文](./README.zh-CN.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · **Português** · [Русский](./README.ru.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [हिन्दी](./README.hi.md) · [Türkçe](./README.tr.md) · [Bahasa Indonesia](./README.id.md)

</div>

## Sobre

Foxi é uma pequena raposa animada e curiosa para o ChatGPT Work. É um companheiro visual, não um modelo de IA independente, plugin ou mecanismo de execução de tarefas.

| Especificação | Valor |
| --- | --- |
| Versão do sprite | V2 |
| Formato | PNG transparente |
| Dimensões | 1536 × 2288 pixels |
| Tamanho do arquivo | 3,117,916 bytes (aprox. 2,97 MiB) |
| Estados de animação | 9 |
| Direções do olhar | 16 |

## Instalação

### ChatGPT Work na web

1. [foxi-v2.png](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png) — Baixe o PNG original sem redimensionar nem converter.
2. [ChatGPT](https://chatgpt.com/) — Abra o ChatGPT e entre na sua conta.
3. Acesse as configurações indicadas abaixo. **Settings → Personalization → Pet → Select pet → Upload pet**.
4. Na janela de envio, informe Foxi como nome, a descrição opcional abaixo e selecione o arquivo sprite.

   - **Pet name:** Foxi
   - **Pet description (optional):** Foxi é uma raposa animada e brincalhona para o ChatGPT Work, criada por ABINADWAN, com nove estados de animação e dezesseis direções do olhar.
   - **Sprite sheet:** `foxi-v2.png`

5. Clique em Upload e selecione Foxi no seletor de mascotes.
6. Abra uma conversa Work compatível para ver o mascote.

> Compatibilidade: a janela observada durante o projeto aceita PNG ou WebP transparentes de 1536 × 1872 (V1) ou 1536 × 2288 (V2), até 20 MiB. Algumas versões da documentação oficial da web mencionam apenas V1. Confirme se a sua janela aceita explicitamente V2; caso contrário, o arquivo pode ser rejeitado. Não altere suas dimensões arbitrariamente. A disponibilidade depende da conta, do espaço de trabalho e da interface. A instalação bem-sucedida não foi testada de forma independente aqui.

Não é necessário extrair ZIP, programar ou instalar plugins para enviar o mascote.

### Aplicativo ChatGPT para desktop

A instalação local é recomendada no desktop. O mantenedor confirmou o carregamento local no Windows; os novos instaladores usam esse método. O carregamento no aplicativo macOS ainda não foi testado. Baixe e revise o script do seu sistema, abra PowerShell ou Terminal na pasta de download e execute o comando correspondente. Reinicie o aplicativo, escolha Foxi em Settings → Pets, se disponível, e use /pet. Mascotes existentes não são sobrescritos. As instalações web e desktop podem não sincronizar.

Foxi antes se chamava Mudaqqiq. O sprite principal agora se chama `foxi-v2.png`; o ID local é mantido por compatibilidade. Instalações existentes não são sobrescritas e podem manter o nome de exibição anterior.

- [Instalador para Windows](../../scripts/install-windows.ps1) — `.\install-windows.ps1`
- [Instalador para macOS](../../scripts/install-macos.sh) — `bash ./install-macos.sh`

[Instalação detalhada e solução de problemas](../../docs/installation.md) · [OpenAI Pets](https://learn.chatgpt.com/docs/pets)

## Prévia

| Movimento | Repouso |
| --- | --- |
| <img src="../../mudaqqiq-motion.gif" alt="Movimento" width="320"> | <img src="../../mudaqqiq-idle-preview.gif" alt="Repouso" width="160"> |

- [Painel de quadros de animação](../../mudaqqiq-contact-sheet.png)
- [Dezesseis direções do olhar](../../mudaqqiq-directions.png)
- [Quadros estáticos](../../mudaqqiq-stills.png)
- [Folha de sprites V2 completa](../../foxi-v2.png)

## Arquivos do projeto

Os sete arquivos originais foram extraídos para pastas navegáveis; os ZIP originais continuam disponíveis para download. Contêm recursos finais, arte de origem, instruções de geração, quadros, prévias e relatórios de validação.

| Parte | Arquivos extraídos | Arquivo original |
| --- | --- | --- |
| 1 | [Explorar](../../extracted/mudaqqiq-project-01/) | [ZIP](../../mudaqqiq-project-01.zip) |
| 2 | [Explorar](../../extracted/mudaqqiq-project-02/) | [ZIP](../../mudaqqiq-project-02.zip) |
| 3 | [Explorar](../../extracted/mudaqqiq-project-03/) | [ZIP](../../mudaqqiq-project-03.zip) |
| 4 | [Explorar](../../extracted/mudaqqiq-project-04/) | [ZIP](../../mudaqqiq-project-04.zip) |
| 5 | [Explorar](../../extracted/mudaqqiq-project-05/) | [ZIP](../../mudaqqiq-project-05.zip) |
| 6 | [Explorar](../../extracted/mudaqqiq-project-06/) | [ZIP](../../mudaqqiq-project-06.zip) |
| 7 | [Explorar](../../extracted/mudaqqiq-project-07/) | [ZIP](../../mudaqqiq-project-07.zip) |

## Qualidade e validação

[Relatório local de qualidade](../../mudaqqiq-quality.json)

O relatório registra validação bem-sucedida, sem erros, com avisos sobre transições do olhar e transparência. O SHA-256 do sprite validado consta abaixo. O relatório não garante aceitação por todos os clientes do ChatGPT.

```text
88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee
```

## Desenvolvimento e validação

Execute as verificações somente leitura abaixo na raiz do repositório com Python 3. Elas verificam o PNG publicado, a soma de verificação, os pixels alfa, os metadados de layout e a correspondência dos sete arquivos com as cópias extraídas. Não reproduzem o controle visual histórico nem testam a instalação real.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_project.py
```

[Arquitetura](../../ARCHITECTURE.md) · [Histórico de alterações](../../CHANGELOG.md) · [Contribuição](../../CONTRIBUTING.md) · [Acessibilidade](../../ACCESSIBILITY.md) · [Segurança](../../SECURITY.md) · [Lista de publicação](../../docs/release-checklist.md)

## Licença

O software original usa MIT; a arte original usa CC BY 4.0 quando o criador tem autoridade para licenciá-la. Consulte os detalhes da licença e atribuição para o escopo e as exclusões de terceiros. [Licença e atribuição](../../LICENSING.md).

## Solução de problemas

| Problema | O que verificar |
| --- | --- |
| Envio rejeitado | Suporte a V2, dimensões originais, PNG e limite de 20 MiB. |
| Opção de mascote ausente | Disponibilidade de Pets e Work para a conta e espaço. |
| Animação invisível | Abra uma conversa Work compatível; no desktop, desperte o mascote e verifique as opções de redução de movimento. |
| Arquivo errado | Baixe a folha de sprites original, não GIF ou ZIP. |

## Créditos

Criado por [ABINADWAN](https://github.com/abinadwan).

Projeto independente de mascote personalizado; não é produto oficial da OpenAI.

[Guia oficial de mascotes](https://learn.chatgpt.com/docs/pets) · [Relatar problema](https://github.com/abinadwan/Foxi-pet/issues)
