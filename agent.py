#!/usr/bin/env python3
"""Lottery Agent - Manages lottery draws with winner tracking to prevent duplicates."""

import os
from dotenv import load_dotenv
from connectonion import Agent
from lottery_tools import LotteryManager

# Load environment variables from .env file
load_dotenv()


def main():
    """Run the lottery agent with interactive conversation."""

    # Create lottery manager instance (maintains state across draws)
    lottery = LotteryManager("participants.csv")

    # Create agent with lottery manager tools
    # Pass the class instance directly - ConnectOnion discovers all methods automatically
    agent = Agent(
        name="lottery-agent",
        tools=[lottery],  # Pass the entire instance!
        system_prompt="lottery_prompt.md",
        model=os.getenv("MODEL", "co/o4-mini")
    )

    print("🎲 Lottery Event Manager Started!")
    print("=" * 60)
    print("\n📋 Prize System (Total: 12 Winners):")
    print("   1️⃣  Third Prize: 6 winners")
    print("   2️⃣  Second Prize: 4 winners (excludes third prize winners)")
    print("   3️⃣  First Prize: 2 winners (excludes all previous winners)")
    print("\n" + "=" * 60)
    print("\n💡 How to Use:")
    print("   • 'Please select 6 participants for third prize'")
    print("   • 'Select 4 different participants for second prize'")
    print("   • 'Select 2 different participants for first prize'")
    print("   • 'Draw all prizes at once' - Select all 12 winners instantly")
    print("   • 'Show all winners' - Display complete winner list")
    print("   • 'Status' - Check draw progress")
    print("   • 'Reset' - Start over (clear all winners)")
    print("   • 'quit' - Exit program\n")
    print("=" * 60)
    print("\n✨ The system automatically ensures no duplicate winners!")
    print("   Each person can only win ONE prize.\n")
    print("=" * 60 + "\n")

    # Interactive conversation loop
    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Thank you for using Lottery Event Manager!")
            print("🎉 Good luck to all participants!\n")
            break

        if not user_input:
            continue

        # Get response from agent
        response = agent.input(user_input)
        print(f"\n{response}\n")


if __name__ == "__main__":
    main()
