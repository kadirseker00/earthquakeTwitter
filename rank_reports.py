"""Apply the address-candidate filter in Eq. (1) and rank by retweet count.

Input: a local JSON file with text and retweets columns. Only counts are printed.
The pattern is a screening heuristic; it does not confirm an address or damage.
"""

import argparse
import re

import pandas as pd


address_pattern = r'\b\d+\s+((?:\w+\.?\s?)+),?\s?((?:\w+\s?)+),?\s?((?:\w+\s?)+)?'


def rank_reports(df0):
    """Return candidate rows, with the most retweeted reports first."""
    filtered_df = df0[df0['text'].str.contains(address_pattern, flags=re.IGNORECASE, regex=True, na=False)]
    sorted_df = filtered_df.sort_values(by='retweets', ascending=False)
    return sorted_df


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Path to a local JSON file")
    data = pd.read_json(parser.parse_args().input)
    candidates = rank_reports(data)
    print(f"Posts: {len(data):,}")
    if "username" in data:
        print(f"Accounts: {data['username'].nunique():,}")
    print(f"Address candidates: {len(candidates):,}")
    print(f"Highest-ranked sample: {len(candidates.head(100)):,}")
