from operator import itemgetter

from helpers import dump_utf_json, load_utf_json, order
import upd_json
import write


def main(order_synonymes=True, order_coi=True):
    upd_json.from_csv()
    write.backup(extention='json')
    print(write.json_to_txt())
    write.to_email()
    if order_synonymes:
        dump_utf_json(
            {key: order(val) for key, val in order(
                load_utf_json('synonymes.json', verbose=True).items(),
                key=itemgetter(0),
            )},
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
    main()
