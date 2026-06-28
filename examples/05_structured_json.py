import json

import example_common  # noqa: F401

from common import client_from_env, example_parser, print_api_error


def main():
    parser = example_parser(
        "Request structured JSON using response_format.",
        "Create a three-step study plan for Helm.",
    )
    args = parser.parse_args()
    client = client_from_env()

    try:
        completion = client.chat.completions.create(
            model=args.model,
            messages=[
                {
                    "role": "developer",
                    "content": "Return only valid JSON matching the requested schema.",
                },
                {
                    "role": "user",
                    "content": args.prompt,
                },
            ],
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "study_plan",
                    "strict": True,
                    "schema": {
                        "type": "object",
                        "additionalProperties": False,
                        "properties": {
                            "topic": {"type": "string"},
                            "steps": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "additionalProperties": False,
                                    "properties": {
                                        "title": {"type": "string"},
                                        "goal": {"type": "string"},
                                    },
                                    "required": ["title", "goal"],
                                },
                            },
                        },
                        "required": ["topic", "steps"],
                    },
                },
            },
        )
    except Exception as error:
        print_api_error(error)
        return 1

    content = completion.choices[0].message.content
    print(json.dumps(json.loads(content), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
