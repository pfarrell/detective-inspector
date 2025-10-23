# AI-Generated Text Samples Dataset

## Overview
This dataset contains 30 AI-generated text samples across multiple categories and writing styles. These samples were created to train and test an AI detection system.

## Dataset Statistics

### By Category
- Cover Letters: 3 samples
- Blog Posts: 3 samples
- Product Descriptions: 3 samples
- Social Media Posts: 3 samples
- Technical Documentation: 3 samples
- Emails: 3 samples
- Article Excerpts: 2 samples
- Academic Style: 2 samples
- Creative Writing: 2 samples
- Reviews: 2 samples
- Business Memo: 1 sample
- Forum Posts: 2 samples
- How-to Guide: 1 sample

### By Prompt Style
- professional_standard
- casual_enthusiastic
- formal_technical
- thought_leadership
- personal_conversational
- technical_tutorial
- marketing_copy
- saas_marketing
- eco_conscious_marketing
- linkedin_professional
- twitter_thread_style
- instagram_food
- api_documentation
- tutorial_documentation
- operational_documentation
- professional_email
- networking_email
- casual_work_email
- journalism_balanced
- pop_culture_analysis
- academic_abstract
- academic_introduction
- short_fiction
- poetry
- restaurant_review
- book_review
- business_memo
- forum_discussion
- reddit_update
- how_to_guide

### Length Distribution
- Mean: 174 words
- Median: 178 words
- Range: 103-254 words

## Dataset Structure

Each sample includes:
- `id`: Unique identifier (ai_001 through ai_030)
- `category`: Content type
- `text`: The generated text
- `prompt_style`: The approach used to generate the text
- `length_words`: Word count
- `notes`: Observations about the sample's characteristics

## AI Signatures to Note

These samples exhibit common AI tells:
1. **Perfect grammar and spelling** - No typos or errors
2. **Balanced structure** - Consistent paragraph lengths
3. **Generic professional language** - "delighted to," "excited to," "looking forward to"
4. **Smooth transitions** - No tangents or off-topic diversions
5. **Metric formatting** - Numbers and achievements presented cleanly
6. **Template-like organization** - Predictable flow and structure
7. **Lack of personality quirks** - No unique voice or idiosyncrasies
8. **Complete sentences** - No fragments or run-ons
9. **Even tone** - Consistent formality level throughout
10. **Comprehensive coverage** - Addresses topics thoroughly without rambling

## Usage

This dataset should be combined with:
1. Human-written samples (to create positive/negative examples)
2. Hybrid samples (AI-generated with human edits)
3. Edge cases (polished human writing, casual AI writing)

## Next Steps

To complete the dataset:
1. Add 25-30 human-written samples
2. Add 15-20 hybrid samples (AI + edits)
3. Add 10-15 edge cases
4. Label all samples with ground truth
5. Split into training/validation/test sets

## File Format

The dataset is stored in JSON format with the following schema:

```json
{
  "id": "string",
  "category": "string",
  "text": "string",
  "prompt_style": "string",
  "length_words": integer,
  "notes": "string"
}
```

## Notes

- All samples were generated in a single session to maintain consistency
- Prompt styles were varied to capture different AI "signatures"
- Length was kept relatively consistent (100-250 words) to match typical use cases
- Categories reflect common real-world scenarios for AI text generation
