"""A CLI application for interacting with the Postcode API."""

from argparse import ArgumentParser

import postcode_functions as pf


def get_arguments():
    '''Creates arguments for CLI'''
    parser = ArgumentParser(description="Autocomplete or validate")
    parser.add_argument("--mode", "-m", required=True,
                        choices=["validate", "complete"], help="Enter validate or complete")
    parser.add_argument("postcode", type=str,
                        help="Enter a postcode or non-complete postcode")
    return parser.parse_args()


if __name__ == "__main__":
    '''Calls required functions based on arguments'''
    args = get_arguments()
    postcode = args.postcode.strip().upper()
    if args.mode == "validate":
        if pf.validate_postcode(postcode):
            print(f"{postcode} is a valid postcode.")
        else:
            print(f"{postcode} is not a valid postcode.")
    else:
        completions = pf.get_postcode_completions(postcode)
        if completions:
            for completion in completions[:5]:
                print(completion)
        else:
            print(f"No matches for {postcode}.")
