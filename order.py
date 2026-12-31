import locale
from operator import itemgetter

from helpers import dump_utf_json, load_utf_json

locale.setlocale(locale.LC_COLLATE, "fr_FR.UTF-8")


def order(iterable, key=None, reverse=False):
    if key is None:
        order_by = locale.strxfrm
    else:
        order_by = lambda x: locale.strxfrm(key(x))
    return sorted(iterable, key=order_by, reverse=reverse)


def main(order_collocations=True, order_synonymes=True, order_coi=True):
    if order_collocations:
        dump_utf_json(
            {key: order(
                val,
                key=itemgetter('mot'),
            ) for key, val in load_utf_json('collocations.json', verbose=True).items()},
            'collocations.json',
        )
    if order_synonymes:
        dump_utf_json(
            {key: order(val) for key, val in load_utf_json('synonymes.json', verbose=True).items()},
            'synonymes.json',
        )
    if order_coi:
        dump_utf_json(
            order(
                load_utf_json('coi.json', verbose=True),
                key=itemgetter('verbe'),
            ),
            'coi.json',
        )


if __name__ == '__main__':
    main(
        order_collocations=False,
        # order_synonymes=False,
        # order_coi=False,
    )
