from classes_bluerom import BlueromsParser, BlueromsGameParser, get_html_from_url
from novaprinter import prettyPrinter

what = "resident+evil+4"

url = 'https://www.blueroms.ws'
hits = []
parser = BlueromsParser(hits, url)
parser.feed(get_html_from_url(
    f"{url}/search?g=0&p=0&q={what}"
))
parser.close()

for i, result_dict in enumerate(hits):
    desc_link = result_dict['desc_link']
    game_html = get_html_from_url(desc_link)
    game_parser = BlueromsGameParser(desc_link)
    game_parser.feed(game_html)
    magnet_link = game_parser.magnet_link
    game_parser.close()
    print(f"\n//// Result {i+1} ////")
    prettyPrinter({
        'link': magnet_link,
        'name': result_dict['name'],
        'size': result_dict['size'],
        'seeds': 0,
        'leech': 0,
        'engine_url': url,
        'desc_link': desc_link
    })