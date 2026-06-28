import example_common  # noqa: F401

from common import client_from_env, example_parser, print_api_error


def main():
    parser = example_parser(
        "Stream a Chat Completions response token-by-token.",
        "Write a short checklist for debugging a Kubernetes pod.",
    )
    args = parser.parse_args()
    client = client_from_env()

    try:
        stream = client.chat.completions.create(
            model=args.model,
            messages=[
                {
                    "role": "developer",
                    "content": "You are a helpful DevOps tutor. Keep answers practical.",
                },
                {
                    "role": "user",
                    "content": args.prompt,
                },
            ],
            stream=True,
        )

        # print(f"Received stream: {stream}", flush=True)

        for chunk in stream:
            # print(f"Received chunk: {chunk}", flush=True)
            content = chunk.choices[0].delta.content
            if content:
                print(content, end="", flush=True)
        print()
    except Exception as error:
        print_api_error(error)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
