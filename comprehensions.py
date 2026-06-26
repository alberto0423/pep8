sample_articles = [
    {
        "title": "Python logra nuevo éxito",
        "source": {"name": "TechNews"},
        "description": "Gran noticia",
        "category": "Tecnología",
    },
    {
        "title": "Mercado en crisis",
        "source": {"name": "Finance"},
        "description": "Análisis completo",
        "category": "Economía",
    },
    {
        "title": "Nueva tecnología",
        "source": {"name": "TechNews"},
        "description": "Innovación",
        "category": "Tecnología",
    },
    {
        "title": "Deportes hoy",
        "source": {"name": "Sports"},
        "description": "Resultados",
        "category": "Deportes",
    },
    {
        "title": "Política actual",
        "source": {"name": "News"},
        "description": "Actualidad",
        "category": "Política",
    },
    {
        "title": "Ciencia avanza",
        "source": {"name": "Science"},
        "description": "Descubrimientos",
        "category": "Ciencia",
    },
]


def extract_titles_traditional(articles):
    """Extrae solo los titulos usando un for"""
    titles = []
    for article in articles:
        if len(article["title"]) > 10:
            titles.append(article["title"])
    return titles


def extract_titles(articles):
    """Extrae solo los titulos usando un for"""
    return [article["title"] for article in articles if len(article["title"]) > 10]


def extract_article_summaries(articles):
    return {
        article["title"]: article["description"]
        for article in articles
        if len(article["description"] > 5)
    }


# PEP 8: Reto de clase -  Crear Lista sin que se repita de todas las fuentes que tienen los articulos
def extract_traditiona_source_unique(articles):
    """Extraer las fuentes únicas de los articulos"""
    sources = []
    for article in articles:
        sources.append(article["source"]["name"])
    return set(sources)


def extract_soruce_unique(articles):
    """Extraer el nombre de las fuentes únicas por comprehension"""
    return {article["source"]["name"] for article in articles}


# print(extract_titles_traditional(sample_articles))
# print("=========================================")
#  print(extract_titles(sample_articles))
# print(sample_articles)
print(extract_traditiona_source_unique(sample_articles))
print("==================================")
print(extract_soruce_unique(sample_articles))
