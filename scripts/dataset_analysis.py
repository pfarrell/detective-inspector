#!/usr/bin/env python3
"""
Dataset Analysis Script
Provides basic statistics and insights about the AI-generated text samples.
"""

import json
from collections import Counter
from pathlib import Path


def load_dataset(filepath='data/ai_generated_samples.json'):
    """Load the JSON dataset."""
    with open(filepath, 'r') as f:
        return json.load(f)


def analyze_dataset(samples):
    """Perform comprehensive analysis of the dataset."""
    
    # Basic statistics
    total_samples = len(samples)
    word_counts = [s['length_words'] for s in samples]
    
    # Category distribution
    categories = Counter(s['category'] for s in samples)
    
    # Prompt style distribution
    prompt_styles = Counter(s['prompt_style'] for s in samples)
    
    # Word count statistics
    avg_words = sum(word_counts) / len(word_counts)
    min_words = min(word_counts)
    max_words = max(word_counts)
    
    print("=" * 60)
    print("AI-GENERATED TEXT DATASET ANALYSIS")
    print("=" * 60)
    
    print(f"\n📊 BASIC STATISTICS")
    print(f"   Total samples: {total_samples}")
    print(f"   Average words per sample: {avg_words:.1f}")
    print(f"   Word count range: {min_words} - {max_words}")
    
    print(f"\n📁 CATEGORY DISTRIBUTION")
    for category, count in categories.most_common():
        bar = "█" * count
        print(f"   {category:30s} {bar} ({count})")
    
    print(f"\n🎨 PROMPT STYLE VARIETY")
    print(f"   Unique prompt styles: {len(prompt_styles)}")
    print(f"   Most common styles:")
    for style, count in prompt_styles.most_common(5):
        print(f"     - {style}: {count}")
    
    print(f"\n🔍 AI DETECTION INSIGHTS")
    print("   Common AI signatures to look for:")
    print("     ✓ Perfect grammar/spelling (0 typos)")
    print("     ✓ Balanced paragraph structure")
    print("     ✓ Generic professional phrases")
    print("     ✓ Consistent formality level")
    print("     ✓ Template-like organization")
    
    print(f"\n📝 SAMPLE IDS")
    print(f"   Range: {samples[0]['id']} to {samples[-1]['id']}")
    
    print("\n" + "=" * 60)


def export_summary(samples, output_file='data/dataset_summary.txt'):
    """Export a text summary of the dataset."""
    categories = Counter(s['category'] for s in samples)
    
    with open(output_file, 'w') as f:
        f.write("AI-GENERATED TEXT SAMPLES - QUICK REFERENCE\n")
        f.write("=" * 60 + "\n\n")
        
        for sample in samples:
            f.write(f"ID: {sample['id']}\n")
            f.write(f"Category: {sample['category']}\n")
            f.write(f"Style: {sample['prompt_style']}\n")
            f.write(f"Length: {sample['length_words']} words\n")
            f.write(f"Preview: {sample['text'][:100]}...\n")
            f.write("-" * 60 + "\n\n")
    
    print(f"📄 Summary exported to: {output_file}")


def get_samples_by_category(samples, category):
    """Filter samples by category."""
    return [s for s in samples if s['category'] == category]


def get_sample_by_id(samples, sample_id):
    """Retrieve a specific sample by ID."""
    for sample in samples:
        if sample['id'] == sample_id:
            return sample
    return None


if __name__ == "__main__":
    # Load and analyze dataset
    samples = load_dataset()
    analyze_dataset(samples)
    
    # Export summary
    export_summary(samples)
    
    print("\n💡 TIP: Import this module to access helper functions:")
    print("   from scripts.dataset_analysis import load_dataset, get_samples_by_category")
