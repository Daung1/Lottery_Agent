# 🎲 Lottery Agent

An AI-powered lottery system that randomly selects winners from an Excel participant list while ensuring **no duplicates** across prize tiers.

## 📋 What is This?

This is a lottery drawing system built with ConnectOnion AI framework that helps you:
- Randomly select winners from an Excel file
- Ensure each person can only win **one** prize (no duplicates)
- Track all winners automatically
- Display results clearly with winner IDs

## 🎯 Prize System

The lottery has **12 total winners** across 3 prize tiers:

| Prize Tier | Number of Winners | Order |
|------------|-------------------|-------|
| 🥉 Third Prize | 6 winners | Draw first |
| 🥈 Second Prize | 4 winners | Draw second (excludes third prize winners) |
| 🥇 First Prize (Grand Prize) | 2 winners | Draw last (excludes all previous winners) |

**Key Feature**: Once someone wins a prize, they are **automatically excluded** from future draws!

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install connectonion openpyxl pandas python-dotenv
```

### 2. Setup Your Excel File

Create a file named `participants.xlsx` with this format:

| ID | 
|----|
| 199.196.120.1 |
| 199.196.120.2 |
| ... |

**Note**: The system uses the `ID` column to identify and track winners.

### 3. Configure Environment

Create a `.env` file:

```bash
MODEL=co/o4-mini
OPENAI_API_KEY=your_api_key_here
```

### 4. Run the Agent

```bash
python agent.py
```

## 💡 How to Use

Once the agent starts, you can interact with it using natural language:

### Draw Winners

**For Third Prize (6 winners):**
```
You: Please select 6 participants for third prize
```

**For Second Prize (4 winners):**
```
You: Select 4 different participants for second prize
```

**For First Prize (2 winners):**
```
You: Select 2 different participants for first prize
```

### Other Commands

**View All Winners:**
```
You: Show all winners
```

**Check Status:**
```
You: Status
```

**Reset and Start Over:**
```
You: Reset
```

**Exit:**
```
You: quit
```

## 📊 Example Output

When you request a prize draw, you'll see:

```
🥉 Third Prize Winners (6 selected):
============================================================

   🆔 ID: 199.196.120.9
   🆔 ID: 199.196.120.38
   🆔 ID: 199.196.120.19
   🆔 ID: 199.196.120.47
   🆔 ID: 199.196.120.16
   🆔 ID: 199.196.120.31

✅ Total Third Prize Winners: 6
```

## ✨ Key Features

### 1. No Duplicate Winners
Once someone wins any prize, they cannot win another prize. The system automatically tracks all winners.

### 2. Random & Fair Selection
Uses Python's `random.sample()` for unbiased random selection from available participants.

### 3. Sequential Drawing
Recommended flow:
1. Draw Third Prize → 6 winners selected
2. Draw Second Prize → 4 new winners (excludes the 6 third prize winners)
3. Draw First Prize → 2 new winners (excludes all 10 previous winners)

### 4. Automatic Tracking
The system maintains state throughout your session, remembering all winners across all prize tiers.

### 5. Natural Language Interface
Just tell the agent what you want in plain English - no complex commands needed!

## 🔧 Project Structure

```
Lottery_Agent/
├── agent.py                    # Main application
├── lottery_tools.py            # Lottery manager class with all logic
├── lottery_prompt.md           # AI agent system prompt
├── participants.xlsx           # Your participant list (Excel file)
├── create_sample_data.py       # Script to create sample data
└── README.md                  # This file
```

## 🎲 How It Works

1. **Load Participants**: Reads your Excel file with participant IDs
2. **Track Winners**: Maintains a set of all winner IDs across all draws
3. **Filter Available**: Each draw only selects from participants who haven't won yet
4. **Random Selection**: Uses `pandas.sample()` for fair random selection
5. **Display Results**: Shows winner IDs clearly for each prize tier

## 📝 Customization

### Change Number of Winners Per Tier

Edit `lottery_tools.py`:

```python
def draw_third_prize(self, num_winners: int = 6):  # Change default here
def draw_second_prize(self, num_winners: int = 4):  # Change default here
def draw_first_prize(self, num_winners: int = 2):   # Change default here
```

### Use Different Excel File

Option 1 - Rename your file to `participants.xlsx`

Option 2 - Edit `agent.py`:
```python
lottery = LotteryManager("your_file_name.xlsx")
```

### Change Excel Column Names

If your Excel has different column names, edit the formatting sections in `lottery_tools.py` to match your columns.


## ❓ FAQ

**Q: Can I draw prizes in any order?**
A: Yes! You can draw first prize before third prize if you want. The system tracks winners regardless of order.

**Q: What happens if I run out of participants?**
A: The system will show an error message if there aren't enough participants remaining.

**Q: Can I draw the same prize tier multiple times?**
A: The system will keep adding winners, but it's designed for one-time draws per tier.

**Q: How do I start over?**
A: Type "reset" to clear all winners and start fresh, or restart the program.

**Q: Can winners win multiple prizes?**
A: **No!** This is the key feature - once someone wins, they're automatically excluded from all future draws.

## 🛠️ Technical Details

**Built with:**
- [ConnectOnion](https://github.com/openonion/connectonion) - AI agent framework
- pandas - Excel file processing
- openpyxl - Excel file handling
- Python 3.10+

**Key Design:**
- **Stateful Class**: `LotteryManager` maintains winner state across draws
- **Set-Based Tracking**: Uses Python sets for O(1) winner lookup
- **DataFrame Filtering**: Efficiently excludes winners using pandas boolean indexing

## 🎉 Ready to Draw!

Start your lottery event:

```bash
python agent.py
```

Good luck to all participants! 🍀

---

**Need Help?** Check the examples above or run `python quick_demo.py` to see the system in action.