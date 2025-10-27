#!/usr/bin/env python3
"""Lottery tools for selecting winners from an Excel participant list with winner tracking."""

import pandas as pd
import random
from typing import List, Dict, Set


class LotteryManager:
    """Manages lottery draws with winner tracking to prevent duplicates across prize tiers."""

    def __init__(self, excel_file: str = "participants.xlsx"):
        """Initialize the lottery manager.

        Args:
            excel_file: Path to the Excel file containing participants
        """
        self.excel_file = excel_file
        self.all_winners: Set[int] = set()  # Track all winner IDs across all draws
        self.tier_winners: Dict[str, List[Dict]] = {
            "third": [],   # 6 winners
            "second": [],  # 4 winners
            "first": []    # 2 winners
        }
        self._df = None

    def _load_participants(self) -> pd.DataFrame:
        """Load participants from Excel file."""
        if self._df is None:
            try:
                self._df = pd.read_excel(self.excel_file)
            except FileNotFoundError:
                raise FileNotFoundError(f"Excel file '{self.excel_file}' not found.")
            except Exception as e:
                raise Exception(f"Error reading Excel file: {str(e)}")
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
