import example_common  # noqa: F401

from common import client_from_env, example_parser, print_api_error


def main():
    parser = example_parser(
        "Basic Chat Completions request.",
        "Explain Kubernetes services in one friendly paragraph.",
    )
    args = parser.parse_args()
    client = client_from_env()

    try:
        completion = client.chat.completions.create(
            model=args.model,
            messages=[
                {
                    "role": "user",
                    "content": args.prompt,
                }
            ],
        )
    except Exception as error:
        print_api_error(error)
        return 1

    print(completion.choices[0].message.content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
