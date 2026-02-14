from .api import translate_text


def build_parser():
    p = argparse.ArgumentParser(prog="translator", description="Translate text using MyMemory API")
    p.add_argument("--text", "-t", help="Text to translate", required=True)
    p.add_argument("--source", "-s", help="Source language (or 'auto')", default="auto")
    p.add_argument("--target", "-l", "--to", help="Target language (e.g. 'es')", required=True)
    p.add_argument("--engine", "-e", help="Translation engine", default="mymemory")
    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    result = translate_text(args.text, source=args.source, target=args.target, engine=args.engine)
    print(result)


if __name__ == "__main__":
    main()
