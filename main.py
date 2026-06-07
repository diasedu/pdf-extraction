import pypdf
import re

def data_extract() -> str:
    """
    Extração de texto de um PDF.
    """
    reader = pypdf.PdfReader('data/iPad.pdf')

    if not reader:
        raise Exception('Infelizmente não conseguimos localizar o arquivo informado. Verifique e tente novamente :)')

    fulltext = ''
    for page in reader.pages:
        fulltext += page.extract_text()

    if fulltext == '':
        raise Exception('Infelizmente não conseguimos extrair nenhum texto do documento. Verifique e tente novamente :)')


    return fulltext

def search_individual_field(pattern: str, text: str) -> str|None:
    """
    Busca por determinado dado de acordo com o padrão informado.
    """

    if not pattern:
        raise Exception('Infelizmente não localizamos nenhum padrão REGEX. Verifique e tente novamente :)')
    
    if not text:
        raise Exception('Infelizmente não localizamos o texto principal. Verifique e tente novamente :)')
    
    search = re.search(pattern=pattern, string=text)
    return search.group(1) if search else None

def normalize(extracted_text: str) -> dict:
    """
    Retorna os dados organizados em formato de dicionário a partir de um texto bruto.
    """
    if not extracted_text:
        raise Exception('Infelizmente não localizamos o texto extraído. Verifique e tente novamente')
    
    nf         = search_individual_field(r'NOTA:(\d+)', extracted_text)
    serie      = search_individual_field(r'SERIE: (\d+)', extracted_text)
    issue_date = search_individual_field(r'EMISSAO:\s*([\d/]+)', extracted_text)

    pattern = r'(AA\d+)\s+(MD[\w/]+)\s+([A-Z0-9]{10,12})'

    data = [
        {
            'sku': sku,
            'part_number': part,
            'serial_number': serial
        }
        for sku, part, serial in re.findall(pattern, extracted_text)
    ]

    return {
        'nf'        : nf,
        'serie'     : serie,
        'issue_date': issue_date,
        'items'     : data
    }

