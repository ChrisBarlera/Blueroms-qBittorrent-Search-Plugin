#VERSION: 1.00
#AUTHORS: Christian Barlera (christian.barlera2@gmail.com)
#LICENSING INFORMATION: GPLv2
#SUPPORTED CATEGORIES: all games


from html.parser import HTMLParser
from helpers import retrieve_url
from novaprinter import prettyPrinter
import base64
from urllib.request import urlopen

class blueroms(object):
    url = 'https://www.blueroms.ws'
    name = 'Blueroms'
    supported_categories = {'all': '0', 'games': '2'}

    @staticmethod
    def get_html_from_url(url):
        url_response = urlopen(url)
        html = url_response.read().decode('utf-8')
        return html

    class BlueromsParser(HTMLParser):

        def __init__(self, res, url):
            super().__init__()
            self.res = res
            self.data_dict = dict()
            self.url = url
            self.in_strong = False
            self.size_prev = False
            self.name_prev = False
            self.platform_prev = False

        def handle_starttag(self, tag, attr):
            if tag == 'a':
                self.start_a_tag(attr)
            if tag == 'strong':
                self.in_strong = True

            if all(k in self.data_dict for k in ('desc_link', 'size', 'name', 'platform')):
                self.data_dict['name'] += f" [{self.data_dict['platform']}]"
                self.res.append(self.data_dict)
                self.data_dict = dict()

        def handle_data(self, data):
            if self.in_strong:
                if data.strip() == "Size:":
                    self.size_prev = True
                if data.strip() == "Platform:":
                    self.platform_prev = True
                self.in_strong = False
                return
            if self.size_prev:
                self.data_dict['size'] = data.strip()
                self.size_prev = False
                return
            if self.name_prev:
                name = data.strip()
                self.data_dict['name'] = name
                self.name_prev = False
                return
            if self.platform_prev:
                platform = data.strip()
                if platform == '':
                    return
                self.data_dict['platform'] = platform
                self.platform_prev = False
                return

        def start_a_tag(self, attr):
            params = dict(attr)
            href = params.get('href', '')
            if "/game/" in href:
                self.name_prev = True

            a_class = params.get('class', '')

            if a_class == "btn btn-sm btn-primary":
                desc_link = "https://www.blueroms.ws" + href

                self.data_dict['desc_link'] = desc_link

    class BlueromsGameParser(HTMLParser):
        def __init__(self, url):
            super().__init__()
            self.url = url
            self.magnet_link = ""

        def decode_base64(self, s):
            return base64.b64decode(s).decode("utf-8")

        def handle_starttag(self, tag, attr):
            if tag == 'button':
                self.dl_button_handle(attr)

        def dl_button_handle(self, attr):
            params = dict(attr)
            bt_id = params.get('id', '')
            if bt_id == "magnet-button":
                self.magnet_link = self.decode_base64(params['data-link'])

    def search(self, what, cat='all'):
        hits = []
        parser = self.BlueromsParser(hits, self.url)
        parser.feed(self.get_html_from_url(
            f"{self.url}/search?g=0&p=0&q={what}"
        ))
        parser.close()

        for result_dict in hits:
            desc_link = result_dict['desc_link']
            game_html = self.get_html_from_url(desc_link)
            game_parser = self.BlueromsGameParser(desc_link)
            game_parser.feed(game_html)
            magnet_link = game_parser.magnet_link
            game_parser.close()

            prettyPrinter({
                'link': magnet_link,
                'name': result_dict['name'],
                'size': result_dict['size'],
                'seeds': 0,
                'leech': 0,
                'engine_url': self.url,
                'desc_link': desc_link
            })
