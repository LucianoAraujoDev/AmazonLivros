import scrapy


class AmazonlivrosSpider(scrapy.Spider):
    name = "amazonLivros"
    allowed_domains = ["www.amazon.com.br"]
    start_urls = ["https://www.amazon.com.br/gp/bestsellers/books/?ie=UTF8"]

    def parse(self, response):
        livros = response.css("div.zg-grid-general-faceout")

        self.logger.info(f"TOTAL DE LIVROS: {len(livros)}")

        for livro in livros:
            titulo = livro.css(
                "div.p13n-sc-truncate-desktop-type2::text"
            ).get()

            if not titulo:
                titulo = livro.css("img::attr(alt)").get()

            avaliacao = livro.css("span.a-icon-alt::text").get()

            qtd_avaliacoes = livro.xpath(
                './/span[contains(@class,"a-size-small") and normalize-space(text())!=""]/text()'
            ).get()

            preco = livro.xpath(
                './/span[contains(@class,"p13n-sc-price")]/text()'
            ).get()

            yield {
                "titulo": titulo.strip() if titulo else None,
                "avaliacao": avaliacao,
                "qtd_avaliacoes": qtd_avaliacoes,
                "preco": preco,
            }