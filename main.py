#!/usr/bin/env python
import sys
from travel_preference_parser.crew import TravelPreferenceParserCrew

# This main file is intended to be a way for your to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'origin_location': 'sample_value',
        'budget': 'sample_value',
        'currency': 'sample_value',
        'travel_dates': 'sample_value',
        'trip_duration': 'sample_value',
        'travelers': 'sample_value',
        'children_ages': 'sample_value',
        'destination_preference': 'sample_value',
        'interests': 'sample_value',
        'adventure_level': 'sample_value',
        'luxury_level': 'sample_value',
        'hotel_preference': 'sample_value',
        'transport_preference': 'sample_value',
        'restrictions': 'sample_value',
        'additional_preferences': 'sample_value'
    }
    TravelPreferenceParserCrew().crew().kickoff(inputs=inputs)


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        'origin_location': 'sample_value',
        'budget': 'sample_value',
        'currency': 'sample_value',
        'travel_dates': 'sample_value',
        'trip_duration': 'sample_value',
        'travelers': 'sample_value',
        'children_ages': 'sample_value',
        'destination_preference': 'sample_value',
        'interests': 'sample_value',
        'adventure_level': 'sample_value',
        'luxury_level': 'sample_value',
        'hotel_preference': 'sample_value',
        'transport_preference': 'sample_value',
        'restrictions': 'sample_value',
        'additional_preferences': 'sample_value'
    }
    try:
        TravelPreferenceParserCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        TravelPreferenceParserCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        'origin_location': 'sample_value',
        'budget': 'sample_value',
        'currency': 'sample_value',
        'travel_dates': 'sample_value',
        'trip_duration': 'sample_value',
        'travelers': 'sample_value',
        'children_ages': 'sample_value',
        'destination_preference': 'sample_value',
        'interests': 'sample_value',
        'adventure_level': 'sample_value',
        'luxury_level': 'sample_value',
        'hotel_preference': 'sample_value',
        'transport_preference': 'sample_value',
        'restrictions': 'sample_value',
        'additional_preferences': 'sample_value'
    }
    try:
        TravelPreferenceParserCrew().crew().test(n_iterations=int(sys.argv[1]), openai_model_name=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: main.py <command> [<args>]")
        sys.exit(1)

    command = sys.argv[1]
    if command == "run":
        run()
    elif command == "train":
        train()
    elif command == "replay":
        replay()
    elif command == "test":
        test()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
