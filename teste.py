import FPDF

# Criar uma classe PDF personalizada
class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Resumo de Arquitetura e Comunicação de Sistemas', ln=True, align='C')
        self.ln(5)

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, ln=True)
        self.ln(2)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 10, body)
        self.ln()

pdf = PDF()
pdf.add_page()

# Conteúdo das questões
questoes = [
    {
        "title": "Questão 17 - Comunicação",
        "content": """
Associações:
- Tipo de comunicação em que não existe o clock para validar os bits de dados [...] “bit de parada”: **Assíncrono**
- Tipo de comunicação em que existe um sinal que marca o instante [...] chamado de relógio (clock): **Síncrono**
- Tipo de transmissão em que os dados são enviados todos de uma vez: **Paralelo**

Justificativas:
- Assíncrono: Não usa clock contínuo, usa bits de início/fim para sincronização.
- Síncrono: Usa clock contínuo que acompanha os dados, garantindo sincronismo.
- Paralelo: Transfere vários bits ao mesmo tempo, em canais separados.
"""
    },
    {
        "title": "Questão 19 - Desempenho da Memória",
        "content": """
Associações:
- Taxa em que os dados podem ser transferidos: **Taxa de transferência**
- Tempo gasto para leitura ou escrita: **Tempo de acesso (latência)**
- Tempo de acesso mais qualquer tempo adicional antes de novo acesso: **Tempo de ciclo de memória**

Justificativas:
- Taxa de transferência: Mede a velocidade efetiva de envio/recepção de dados.
- Tempo de acesso (latência): Tempo até os dados estarem disponíveis.
- Tempo de ciclo: Tempo entre dois acessos consecutivos à memória.
"""
    },
    {
        "title": "Questão 20 - Execução em Paralelo",
        "content": """
Alternativa correta: **c. Pipeline**

Justificativas:
- a. RAID: Técnica de armazenamento, não execução paralela de instruções.
- b. SISD: Processador com um único fluxo de instrução e dados (sem paralelismo).
- c. Pipeline: Divide execução em etapas paralelas. Correta!
- d. Multithread: Executa múltiplos threads, mas não descreve divisão de instrução.
- e. Memória Cache: Usada para acelerar acesso à memória, não execução paralela.
"""
    },
    {
        "title": "Questão 23 - Modos de Comunicação",
        "content": """
Associações:
- Dados enviados todos de uma vez: **Paralelo**
- Comunicação com relógio (clock): **Serial Síncrono**
- Transmissão e recepção simultâneas: **Full Duplex**
- Sem clock, usa bits de partida/parada: **Serial Assíncrono**
- Mesmo canal para recepção/transmissão, não simultânea: **Half Duplex**

Justificativas:
- Paralelo: Bits trafegam em vários fios ao mesmo tempo.
- Serial Síncrono: Bits vão um por um, com sinal de sincronismo.
- Full Duplex: Envia e recebe simultaneamente.
- Serial Assíncrono: Não tem clock externo, usa bits de controle.
- Half Duplex: Alterna entre envio e recepção no mesmo canal.
"""
    },
    {
        "title": "Questão - Taxonomia de Flynn",
        "content": """
Resposta: A taxonomia de Flynn se baseia em **fluxos de instruções** e **fluxos de dados** para classificar as arquiteturas de computadores em **4 tipos**.

Justificativas:
- Flynn propôs a classificação: SISD, SIMD, MISD, MIMD com base nesses dois critérios.
"""
    }
]

# Adicionar conteúdo ao PDF
for q in questoes:
    pdf.chapter_title(q["title"])
    pdf.chapter_body(q["content"])

# Salvar PDF
pdf_output_path = "/mnt/data/Resumo_Arquitetura_Comunicacao.pdf"
pdf.output(pdf_output_path)

pdf_output_path
 