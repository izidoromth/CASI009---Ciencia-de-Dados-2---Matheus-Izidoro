import re
import pandas as pd
import os
import nltk
from nltk.corpus import stopwords
import ssl


def process_text(text):
    if text is None:
        return ""
    
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    text = text.lower().strip()

    stop_words = set(stopwords.words('portuguese'))
    words = text.split()
    words = [word for word in words if word not in stop_words and len(word) > 2]

    return " ".join(words)

def process_156(raw_data_filepaths):
    processed_df = pd.DataFrame()
    columns_to_keep = ['SOLICITACAO','DESCRICAO','SEXO','DATA','LOGRADOURO_ASS','BAIRRO_ASS']

    for filepath in raw_data_filepaths:
        df = None
        for delimiter in [";"]:
            for encoding in ["utf8","latin1"]:
                try:
                    with open(filepath, 'r', encoding=encoding) as f:
                        first_line = f.readline().strip()
                        header_cols = first_line.split(delimiter)
                        
                    df = pd.read_csv(filepath, delimiter=delimiter, encoding=encoding, on_bad_lines='skip', usecols=range(len(header_cols)))
                    df.columns = [col.upper() for col in df.columns]
                    processed_df = pd.concat([processed_df, df[columns_to_keep]])
                except:
                    continue
    processed_df = processed_df[processed_df['DESCRICAO'].notna() & (processed_df['DESCRICAO'].str.strip() != "")]
    processed_df['DESCRICAO'] = processed_df['DESCRICAO'].apply(process_text)
    processed_df = processed_df[processed_df['DESCRICAO'].notna() & (processed_df['DESCRICAO'] != "")]
    processed_df = processed_df.drop_duplicates().dropna()
    processed_df.to_csv("data/processed/156_2016-2024.csv", index=False)

if __name__ == "__main__":
    try:
        _create_unverified_https_context = ssl._create_unverified_context
    except AttributeError:
        pass
    else:
        ssl._create_default_https_context = _create_unverified_https_context

    nltk.download('stopwords', quiet=True)

    raw_data_directory = "data/raw"
    raw_data_filepaths = [f"{raw_data_directory}/{file}" for file in os.listdir(raw_data_directory)]

    process_156(raw_data_filepaths)