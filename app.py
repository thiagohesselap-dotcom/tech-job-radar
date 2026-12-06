import urllib.request
import json
import csv
from collections import Counter
from datetime import datetime

MEU_PERFIL = {
    "python", "aws", "sql", "excel", "power bi",
    "java", "git", "linux", "api", "inteligencia artificial"
}

def buscar_vagas_remotas(termo="python"):
    url = f"https://remotive.com/api/remote-jobs?search={termo}&limit=30"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            dados = json.loads(response.read().decode("utf-8"))
            return dados.get("jobs", [])
    except Exception as e:
        print(f"Aviso: falha ao conectar na API ({e}).")
        return []

def analisar_mercado(vagas):
    tecnologias_alvo = [
        "python", "aws", "docker", "sql", "java",
        "javascript", "react", "linux", "git", "ci/cd", "power bi", "excel"
    ]
    contagem_tech = Counter()
    vagas_analisadas = []

    for vaga in vagas:
        titulo = vaga.get("title", "N/A")
        empresa = vaga.get("company_name", "N/A")
        descricao = vaga.get("description", "").lower()
        link = vaga.get("url", "")

        techs_encontradas = [tech for tech in tecnologias_alvo if tech in descricao]
        contagem_tech.update(techs_encontradas)

        match_skills = MEU_PERFIL.intersection(set(techs_encontradas))
        score = int((len(match_skills) / len(techs_encontradas)) * 100) if techs_encontradas else 0

        vagas_analisadas.append({
            "Titulo": titulo,
            "Empresa": empresa,
            "Match (%)": f"{score}%",
            "Skills Identificadas": ", ".join(techs_encontradas).upper(),
            "Link": link
        })

    vagas_analisadas.sort(
        key=lambda x: int(x["Match (%)"].replace("%", "")),
        reverse=True
    )
    return vagas_analisadas, contagem_tech

def exportar_relatorio(vagas_analisadas, contagem_tech, nome_arquivo="exemplo_relatorio_vagas.csv"):
    colunas = ["Titulo", "Empresa", "Match (%)", "Skills Identificadas", "Link"]

    with open(nome_arquivo, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=colunas)
        writer.writeheader()
        writer.writerows(vagas_analisadas)

    print("\n" + "=" * 52)
    print("RADAR DE MERCADO TECH - RESUMO EXECUTIVO")
    print("=" * 52)
    print(f"Data da coleta: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print(f"Total de vagas analisadas: {len(vagas_analisadas)}")

    print("\nTop Tecnologias mais exigidas:")
    for tech, qtd in contagem_tech.most_common(5):
        print(f"  - {tech.upper()}: {qtd} menções")

    print("\nTop 3 Vagas com maior compatibilidade:")
    for v in vagas_analisadas[:3]:
        print(f"  * {v['Titulo']} ({v['Empresa']}) -> Match: {v['Match (%)']}")

    print(f"\nArquivo '{nome_arquivo}' exportado com sucesso.")

if __name__ == "__main__":
    print("Iniciando coleta de vagas em tempo real...")
    vagas_brutas = buscar_vagas_remotas("developer")
    if vagas_brutas:
        vagas_processadas, ranking_tech = analisar_mercado(vagas_brutas)
        exportar_relatorio(vagas_processadas, ranking_tech)
