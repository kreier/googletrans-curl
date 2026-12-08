import argparse
import asyncio
import sys
import typing

from googletrans.client import Translator


def _resolve_text(
    text_arg: typing.Optional[str],
    stdin: typing.Optional[typing.TextIO] = None,
) -> str:
    """Resolve input text from CLI positional argument or standard input."""
    stream = sys.stdin if stdin is None else stdin
    if text_arg is not None and text_arg != "-":
        return text_arg

    if text_arg is None and stream.isatty():
        raise ValueError(
            "the following arguments are required: text (or pipe input via stdin)"
        )

    raw = stream.read()
    text = raw.rstrip("\r\n")
    if not text:
        raise ValueError("Input text from stdin is empty.")
    return text


async def _run_cli(args: argparse.Namespace) -> None:
    text = (
        _resolve_text(args.text)
        if args.text is None or args.text == "-"
        else args.text
    )
    ipv4 = getattr(args, "ipv4", False)
    async with Translator(ipv4=ipv4) as translator:
        if args.detect:
            result = await translator.detect(text)
            print(f"[{result.lang}, {result.confidence}] {text}")
            return

        result = await translator.translate(text, dest=args.dest, src=args.src)
        output = f"""[{result.src}] {result.origin}
    ->
[{result.dest}] {result.text}
[pron.] {result.pronunciation}"""
        print(output)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Python Google Translator as a command-line tool"
    )
    parser.add_argument(
        "text",
        nargs="?",
        default=None,
        help="The text you want to translate. Use '-' or pipe via stdin to read from standard input.",
    )
    parser.add_argument(
        "-d",
        "--dest",
        default="en",
        help="The destination language you want to translate. (Default: en)",
    )
    parser.add_argument(
        "-s",
        "--src",
        default="auto",
        help="The source language you want to translate. (Default: auto)",
    )
    parser.add_argument(
        "-c", "--detect", action="store_true", default=False, help="Detect language"
    )
    parser.add_argument(
        "-4",
        "--ipv4",
        action="store_true",
        default=False,
        help="Force IPv4 resolution to prevent DNS timeout on networks with broken IPv6",
    )
    args = parser.parse_args()
    try:
        args.text = _resolve_text(args.text)
    except ValueError as exc:
        parser.error(str(exc))
    asyncio.run(_run_cli(args))


if __name__ == "__main__":
    main()
