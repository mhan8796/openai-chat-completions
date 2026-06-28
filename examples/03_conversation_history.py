import example_common  # noqa: F401

from common import client_from_env, example_parser, print_api_error


def main():
    parser = example_parser(
        "Pass previous messages to preserve conversation context.",
        "Now explain how this relates to Kubernetes Services.",
    )
    args = parser.parse_args()
    client = client_from_env()

    messages = [
        {
            "role": "developer",
            "content": "You are a concise cloud engineering tutor.",
        },
        {
            "role": "user",
            "content": "Explain Kubernetes Pods in one sentence.",
        },
        {
            "role": "assistant",
            "content": "A Pod is the smallest Kubernetes unit that runs one or more containers together.",
        },
        {
            "role": "user",
            "content": args.prompt,
        },
    ]

    try:
        completion = client.chat.completions.create(
            model=args.model,
            messages=messages,
        )
    except Exception as error:
        print_api_error(error)
        return 1

    print(completion.choices[0].message.content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
