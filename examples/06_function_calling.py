import json

import example_common  # noqa: F401

from common import client_from_env, example_parser, print_api_error


def get_service_status(service_name):
    statuses = {
        "frontend": "healthy",
        "backend": "degraded: high latency",
        "database": "healthy",
    }
    return statuses.get(service_name, "unknown service")


def main():
    parser = example_parser(
        "Let the model call a local function, then use the result.",
        "What is the status of the backend service?",
    )
    args = parser.parse_args()
    client = client_from_env()

    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_service_status",
                "description": "Get the current status for an internal service.",
                "parameters": {
                    "type": "object",
                    "additionalProperties": False,
                    "properties": {
                        "service_name": {
                            "type": "string",
                            "enum": ["frontend", "backend", "database"],
                        }
                    },
                    "required": ["service_name"],
                },
            },
        }
    ]

    messages = [
        {
            "role": "developer",
            "content": "Use the tool when the user asks about service status.",
        },
        {
            "role": "user",
            "content": args.prompt,
        },
    ]

    try:
        first_completion = client.chat.completions.create(
            model=args.model,
            messages=messages,
            tools=tools,
            tool_choice="auto",
        )

        assistant_message = first_completion.choices[0].message
        messages.append(assistant_message.model_dump(exclude_none=True))

        if assistant_message.tool_calls:
            for tool_call in assistant_message.tool_calls:
                arguments = json.loads(tool_call.function.arguments)
                status = get_service_status(arguments["service_name"])
                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": status,
                    }
                )

            final_completion = client.chat.completions.create(
                model=args.model,
                messages=messages,
            )
            print(final_completion.choices[0].message.content)
        else:
            print(assistant_message.content)
    except Exception as error:
        print_api_error(error)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
