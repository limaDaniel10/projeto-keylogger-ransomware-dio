# Keylogger e ransomware em Python

O que mais me chamou a atenção nas aulas foi o keylogger. Achei interessante como ele pode registrar o que a gente digita sem a gente perceber. Pensa numa senha, por exemplo. Na tela só aparecem aquelas bolinhas, mas a gente precisou apertar cada tecla pra escrever a senha. É aí que o keylogger pode pegar a informação.

Neste segundo desafio do bootcamp Santander/DIO, escolhi fazer o estudo documentado. Usei dois exemplos em Python com dados inventados pra entender que sinais apareceriam nos registros. Não rodei nenhum malware. Os programas só leem os arquivos CSV do projeto.

## O que apareceu nos registros

### Keylogger

No [eventos.csv](eventos.csv) tem nove eventos. A ideia era ver se, depois de um alerta de possível captura, o mesmo programa no mesmo computador fez uma conexão externa em até um minuto.

O [analisar.py](analisar.py) encontrou um caso. No PC-B, o alerta E04 e a conexão E05 aconteceram com **38 segundos de diferença**. Dá pra dizer que alguém recebeu o que foi digitado? Só com esses dados, não. A gente sabe que houve uma conexão, mas não sabe o que passou por ela.

Nos três primeiros eventos dá pra ver por que o horário sozinho pode enganar. A conexão E02 veio de outro programa e a E03 veio de outro computador. Se eu olhasse só os segundos de diferença, ia acabar juntando coisas que talvez nem tivessem relação.

O limite de um minuto foi uma escolha pro exercício. Com três minutos, o teste também aponta E06 e E07. Nesse caso, eu procuraria saber se o programa costuma fazer essa conexão durante o uso normal.

### Ransomware

No caso do ransomware, a pessoa pode ficar sem acesso aos próprios arquivos e receber uma cobrança pra recuperá-los. O que achei curioso é que o arquivo pode continuar ali na pasta, com o mesmo nome, e mesmo assim eu não conseguir abrir. Quando o ransomware criptografa o conteúdo, o programa que eu usava pra abrir aquele arquivo já não consegue ler os dados. Pra recuperar o conteúdo, eu precisaria da chave certa pra descriptografar ou de uma cópia de segurança que não tenha sido afetada.

Pra estudar esse cenário, usei o [arquivos.csv](arquivos.csv), que mostra quantos arquivos foram alterados em cada minuto e quantos ficaram ilegíveis.

O [arquivos.py](arquivos.py) gera um alerta quando pelo menos 10 arquivos são alterados no mesmo minuto e um ou mais ficam ilegíveis.

| Caso | Alterados | Ilegíveis | Gerou alerta? |
| --- | ---: | ---: | --- |
| R01 | 25 | 0 | Não |
| R02 | 18 | 15 | Sim |
| R03 | 3 | 3 | Não |

Eu começaria investigando o R02, porque 15 arquivos ficaram ilegíveis em um minuto. Mas tem um detalhe no R03 que é fácil deixar passar. Eram só três arquivos e **nenhum dos três abriu**. E se fossem as únicas cópias de documentos importantes? Por isso, além da quantidade, eu olharia quais arquivos foram afetados e se existe backup.

Esses números também não dizem o que causou o problema. Uma falha no disco, por exemplo, precisaria ser investigada.

## Como eu me protegeria

- **Antivírus e firewall:** manteria o antivírus atualizado e usaria o firewall pra restringir conexões desnecessárias. Mesmo que o firewall bloqueie uma conexão, ainda pode haver dados gravados no próprio computador.
- **Cuidado com downloads:** antes de abrir um instalador recebido por mensagem, eu conferiria se ele veio do site oficial.
- **Sandbox:** pra analisar um programa desconhecido, usaria um ambiente isolado, sem minhas contas pessoais nem pastas compartilhadas.
- **Backup:** manteria uma cópia separada e testaria a restauração. Descobrir que o backup não abre justamente quando preciso dele seria outro problema.

## Como conferir os resultados

Na pasta do projeto, com Python 3.8 ou superior, rode os comandos abaixo. Não precisa instalar bibliotecas extras.

```text
python3 analisar.py
python3 arquivos.py
python3 testes.py
```

No Windows, se tiver o inicializador do Python, pode usar `py` no lugar de `python3`. Deixei a [saída dos dois programas](resultados.txt) pra comparação e os [sete testes](testes.py) pra conferir as regras.

## Referências

- [Material da aula da DIO](https://hermes.dio.me/files/assets/650964f8-ee9d-411f-8b6b-bcbb2c66177e.pdf)
- [MITRE ATT&CK — Keylogging](https://attack.mitre.org/techniques/T1056/001/)
- [CISA — Guia de prevenção e resposta a ransomware](https://www.cisa.gov/stopransomware/ransomware-guide)
