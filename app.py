import json

from orchestrator import HomeHunterOrchestrator


def main():

    user_request = (
        "I want a 2 bedroom apartment in California "
        "under $800,000 near good schools and public transport."
    )

    orchestrator = HomeHunterOrchestrator()

    result = orchestrator.run(user_request)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
