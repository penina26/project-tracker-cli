from app.cli import build_parser


def main():
    # Build the command-line parser
    parser = build_parser()

    # Read arguments entered by the user in the terminal
    args = parser.parse_args()

    # If the user selected a valid command, run its function
    if hasattr(args, "func"):
        args.func(args)
    else:
        # If no command was given, show help message
        parser.print_help()


if __name__ == "__main__":
    # Run the program only when this file is executed directly
    main()