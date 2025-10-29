#!/usr/bin/env python3
"""Lottery tools for selecting winners from a CSV participant list with winner tracking."""

import pandas as pd
import random
from typing import List, Dict, Set


class LotteryManager:
    """Manages lottery draws with winner tracking to prevent duplicates across prize tiers."""

    def __init__(self, csv_file: str = "participants.csv"):
        """Initialize the lottery manager.

        Args:
            csv_file: Path to the CSV file containing participants
        """
        self.csv_file = csv_file
        self.all_winners: Set[int] = set()  # Track all winner IDs across all draws
        self.tier_winners: Dict[str, List[Dict]] = {
            "third": [],   # 6 winners
            "second": [],  # 4 winners
            "first": []    # 2 winners
        }
        self._df = None

    def _load_participants(self) -> pd.DataFrame:
        """Load participants from CSV file."""
        if self._df is None:
            try:
                self._df = pd.read_csv(self.csv_file)
            except FileNotFoundError:
                raise FileNotFoundError(f"CSV file '{self.csv_file}' not found.")
            except Exception as e:
                raise Exception(f"Error reading CSV file: {str(e)}")
        return self._df

    def _get_available_participants(self) -> pd.DataFrame:
        """Get participants who haven't won yet."""
        df = self._load_participants()
        # Filter out participants who have already won
        available = df[~df['ID'].isin(self.all_winners)]
        return available

    def draw_third_prize(self, num_winners: int = 6) -> str:
        """Draw winners for third prize (6 participants).

        Args:
            num_winners: Number of winners to select (default 6)

        Returns:
            Formatted string with winner details
        """
        available = self._get_available_participants()

        if len(available) < num_winners:
            return f"Error: Not enough participants available. Need {num_winners}, but only {len(available)} remain."

        # Randomly select winners
        winners = available.sample(n=num_winners, replace=False)

        # Store winners
        for _, winner in winners.iterrows():
            winner_dict = winner.to_dict()
            self.tier_winners["third"].append(winner_dict)
            self.all_winners.add(winner['ID'])

        # Format output
        result = f"\n🥉 Third Prize Winners ({num_winners} selected):\n"
        result += "=" * 60 + "\n\n"

        for idx, (_, winner) in enumerate(winners.iterrows(), 1):
            result += f"   🆔 ID: {winner['ID']}\n\n"

        result += f"✅ Total Third Prize Winners: {num_winners}\n"


        return result

    def draw_second_prize(self, num_winners: int = 4) -> str:
        """Draw winners for second prize (4 participants), excluding third prize winners.

        Args:
            num_winners: Number of winners to select (default 4)

        Returns:
            Formatted string with winner details
        """
        available = self._get_available_participants()

        if len(available) < num_winners:
            return f"Error: Not enough participants available. Need {num_winners}, but only {len(available)} remain."

        # Randomly select winners
        winners = available.sample(n=num_winners, replace=False)

        # Store winners
        for _, winner in winners.iterrows():
            winner_dict = winner.to_dict()
            self.tier_winners["second"].append(winner_dict)
            self.all_winners.add(winner['ID'])

        # Format output
        result = f"\n🥈 Second Prize Winners ({num_winners} selected):\n"
        result += "=" * 60 + "\n\n"

        for idx, (_, winner) in enumerate(winners.iterrows(), 1):
            result += f"   🆔 ID: {winner['ID']}\n\n"

        result += f"✅ Total Second Prize Winners: {num_winners}\n"


        return result

    def draw_first_prize(self, num_winners: int = 2) -> str:
        """Draw winners for first prize (2 participants), excluding all previous winners.

        Args:
            num_winners: Number of winners to select (default 2)

        Returns:
            Formatted string with winner details
        """
        available = self._get_available_participants()

        if len(available) < num_winners:
            return f"Error: Not enough participants available. Need {num_winners}, but only {len(available)} remain."

        # Randomly select winners
        winners = available.sample(n=num_winners, replace=False)

        # Store winners
        for _, winner in winners.iterrows():
            winner_dict = winner.to_dict()
            self.tier_winners["first"].append(winner_dict)
            self.all_winners.add(winner['ID'])

        # Format output
        result = f"\n🥇 First Prize Winners ({num_winners} selected):\n"
        result += "=" * 60 + "\n\n"

        for idx, (_, winner) in enumerate(winners.iterrows(), 1):
            result += f"   🆔 ID: {winner['ID']}\n\n"

        result += f"✅ Total First Prize Winners: {num_winners}\n"

        return result

    def show_all_winners(self) -> str:
        """Display all winners across all prize tiers."""
        result = "\n🎉 ALL LOTTERY WINNERS\n"
        result += "=" * 60 + "\n\n"

        total_winners = 0

        # First Prize
        if self.tier_winners["first"]:
            result += "🥇 FIRST PRIZE (Grand Prize) - 2 Winners:\n"
            result += "-" * 60 + "\n"
            for idx, winner in enumerate(self.tier_winners["first"], 1):
                result += f"{idx}.(ID: {winner['ID']})\n"
            result += "\n"
            total_winners += len(self.tier_winners["first"])

        # Second Prize
        if self.tier_winners["second"]:
            result += "🥈 SECOND PRIZE - 4 Winners:\n"
            result += "-" * 60 + "\n"
            for idx, winner in enumerate(self.tier_winners["second"], 1):
                result += f"{idx}.(ID: {winner['ID']})\n"
            result += "\n"
            total_winners += len(self.tier_winners["second"])

        # Third Prize
        if self.tier_winners["third"]:
            result += "🥉 THIRD PRIZE - 6 Winners:\n"
            result += "-" * 60 + "\n"
            for idx, winner in enumerate(self.tier_winners["third"], 1):
                result += f"{idx}.(ID: {winner['ID']})\n"
            result += "\n"
            total_winners += len(self.tier_winners["third"])

        if total_winners == 0:
            result += "No winners selected yet.\n\n"
        else:
            result += "=" * 60 + "\n"
            result += f"📊 TOTAL WINNERS: {total_winners} / 12\n"

        return result

    def reset_lottery(self) -> str:
        """Reset the lottery and clear all winners."""
        self.all_winners.clear()
        self.tier_winners = {
            "third": [],
            "second": [],
            "first": []
        }
        return "✅ Lottery reset! All winners cleared. Ready for new draws."

    def draw_all_prizes(self) -> str:
        """Draw all prizes at once (third, second, and first) and display complete results.

        This is a convenience method that:
        1. Draws 6 third prize winners
        2. Draws 4 second prize winners (excludes third prize winners)
        3. Draws 2 first prize winners (excludes all previous winners)
        4. Displays the complete list of all 12 winners

        Returns:
            Formatted string with all winners organized by prize tier
        """
        # Check if we have enough participants
        total_participants = len(self._load_participants())
        if total_participants < 12:
            return f"Error: Not enough participants. Need 12 participants, but only {total_participants} available."

        # Draw third prize (6 winners)
        third_result = self.draw_third_prize(6)
        if third_result.startswith("Error"):
            return third_result

        # Draw second prize (4 winners)
        second_result = self.draw_second_prize(4)
        if second_result.startswith("Error"):
            return second_result

        # Draw first prize (2 winners)
        first_result = self.draw_first_prize(2)
        if first_result.startswith("Error"):
            return first_result

        # Combine all results
        result = "\n" + "=" * 60 + "\n"
        result += "🎉 COMPLETE LOTTERY DRAW RESULTS 🎉\n"
        result += "=" * 60 + "\n"
        result += third_result + "\n"
        result += second_result + "\n"
        result += first_result + "\n"
        result += "=" * 60 + "\n"
        result += "✅ ALL 12 WINNERS HAVE BEEN SELECTED!\n"
        result += "=" * 60 + "\n"

        return result

    def get_status(self) -> str:
        """Get current lottery status."""
        total_participants = len(self._load_participants())
        winners_selected = len(self.all_winners)
        remaining = total_participants - winners_selected

        result = "\n📊 Lottery Status:\n"
        result += "=" * 60 + "\n"
        result += f"Total Participants: {total_participants}\n"
        result += f"Winners Selected: {winners_selected} / 12\n"
        result += f"Remaining Available: {remaining}\n\n"

        result += "Prize Draws Completed:\n"
        result += f"  🥉 Third Prize (6 winners): {'✅ Done' if self.tier_winners['third'] else '⏳ Pending'}\n"
        result += f"  🥈 Second Prize (4 winners): {'✅ Done' if self.tier_winners['second'] else '⏳ Pending'}\n"
        result += f"  🥇 First Prize (2 winners): {'✅ Done' if self.tier_winners['first'] else '⏳ Pending'}\n"

        return result
