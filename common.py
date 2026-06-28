import argparse
import os
import sys

from openai import APIError, AuthenticationError, BadRequestError, OpenAI, RateLimitError


def load_env_file(path=".env"):
    if not os.path.exists(path):
        return

    with open(path, encoding="utf-8") as env_file:
        for line in env_file:
            line = line.strip()

            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def model_name():
    return os.environ.get("OPENAI_MODEL", "gpt-4o-mini")


def client_from_env():
    load_env_file()

    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("Missing OPENAI_API_KEY. Add it to your environment or .env file.")

    return OpenAI()


def example_parser(description, default_prompt):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument(
        "prompt",
        nargs="?",
        default=default_prompt,
        help="Prompt to send to the model.",
    )
    parser.add_argument(
        "--model",
        default=model_name(),
        help="OpenAI model to use. Defaults to OPENAI_MODEL or gpt-4o-mini.",
    )
    return parser


def print_api_error(error):
    if isinstance(error, AuthenticationError):
        print("OpenAI authentication failed. Check your API key.", file=sys.stderr)
    elif isinstance(error, RateLimitError):
        print("OpenAI quota or rate limit reached.", file=sys.stderr)
    elif isinstance(error, BadRequestError):
        print(f"Bad request: {error.message}", file=sys.stderr)
    elif isinstance(error, APIError):
        print("OpenAI API error. Please try again.", file=sys.stderr)
    else:
        print(error, file=sys.stderr)

