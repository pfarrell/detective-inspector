# Data Collection Guide

## Goal
Build a comprehensive labeled dataset for training and testing the AI detection system.

## Current Status
✅ **Complete**: 30 AI-generated samples (ai_001 to ai_030)
⏳ **Needed**: Human-written, hybrid, and edge case samples

---

## Collection Plan

### 1. Human-Written Samples (25-30 samples)

**Where to find them:**

#### Personal Sources
- Your own cover letters (you already have 2!)
- Your emails to colleagues/friends
- Your social media posts
- Your blog posts or articles
- Your code comments/documentation

#### Public Sources
- **Medium/Substack**: Personal blogs (look for authentic voice)
- **Reddit**: r/resumes, r/careerguidance, r/writing (archived posts from 2019-2021)
- **GitHub**: README files, commit messages
- **Academic preprints**: arXiv papers from before 2022
- **Personal websites**: Author bios, about pages
- **Stack Overflow**: Questions and answers with personality

**What to prioritize:**
- ✅ Contains typos or grammatical quirks
- ✅ Has personal voice and informal elements
- ✅ Shows tangential thoughts or digressions
- ✅ Varies in sentence structure and length
- ✅ Includes domain-specific jargon naturally
- ✅ Has inconsistent formality

**How to collect:**
1. Copy the text
2. Add to `human_samples.json`
3. Document the source
4. Note any distinctive features
5. Count words
6. Categorize by type

---

### 2. Hybrid Samples (15-20 samples)

**How to create them:**

#### Light Edits (5-7 samples)
Take AI samples and make minimal changes:
- Fix one or two phrases that sound too formal
- Add a personal anecdote
- Insert a casual aside
- Change 5-10% of the content

#### Medium Edits (5-7 samples)
Make substantial changes:
- Rewrite entire paragraphs
- Change the structure
- Add personality and voice
- Change 25-40% of the content

#### Heavy Edits (5-7 samples)
Use AI as a starting point only:
- Keep only the basic ideas
- Completely rewrite in your voice
- Add significant new content
- Change 60-80% of the content

**Document for each:**
- Base AI sample ID
- Percentage edited (estimate)
- What you changed and why
- How "AI-like" it still feels

---

### 3. Edge Cases (10-15 samples)

#### Very Polished Human Writing
- Professional editor work
- Published magazine articles
- Corporate communications
- Academic papers (well-edited)

These should be hard to distinguish from AI!

#### Very Casual AI Writing
- Generate with prompts like "write this super casually"
- Ask AI to include typos or slang
- Request informal structure

#### Non-Native English Speakers
- Writing by ESL speakers (be respectful in sourcing)
- May have grammatical quirks but be authentic

#### Domain-Heavy Technical Writing
- Highly specialized jargon
- Could be either human or AI
- Tests if detector relies too heavily on "complexity = AI"

---

## Labeling Schema

Each sample should include:

```json
{
  "id": "string (human_001, hybrid_001, edge_001)",
  "category": "string (cover_letter, email, etc.)",
  "text": "string (the actual content)",
  "source": "string (manually_written, ai_with_edits, public_source, etc.)",
  "length_words": integer,
  "notes": "string (observations about the text)",
  "ground_truth": "string (human, ai, hybrid)",
  
  // Optional fields
  "source_url": "string (if from public source)",
  "edit_percentage": integer (for hybrid samples),
  "base_ai_sample_id": "string (for hybrid samples)",
  "distinctive_features": ["array of notable characteristics"]
}
```

---

## Quality Checklist

Before adding a sample, verify:

- [ ] Text is 100-500 words (similar to AI samples)
- [ ] Category is specified and matches existing categories
- [ ] Ground truth label is correct and honest
- [ ] Notes capture what makes it human/AI/hybrid
- [ ] Word count is accurate
- [ ] No personally identifiable information (PII)
- [ ] Source is documented (if public)
- [ ] Text is clean (no formatting artifacts)

---

## Recommended Collection Order

1. **Start with your own writing** (easy, authentic, you control rights)
   - Your cover letters (2 done already!)
   - Your emails
   - Your social media posts
   
2. **Create hybrid samples** (use the AI samples you just generated)
   - Light edits of ai_001, ai_004, ai_007
   - Medium edits of ai_002, ai_005, ai_010
   - Heavy edits of ai_003, ai_006, ai_013
   
3. **Mine Reddit/forums** (authentic, casual, typos common)
   - Search for archived posts from 2019-2021
   - Look for distinctive voices
   
4. **Find polished human writing** (edge cases)
   - Published articles
   - Well-edited blogs
   
5. **Collect technical content** (both human and AI edge cases)
   - GitHub READMEs
   - Technical blog posts

---

## Tools & Commands

After collecting samples, validate them:

```bash
# Count words in a text file
wc -w sample.txt

# Validate JSON format
python3 -m json.tool human_samples.json

# Merge datasets
python3 merge_datasets.py
```

---

## Tips for Maintaining Quality

- **Be honest with labels**: Don't force something to be "human" if you're unsure
- **Diversify sources**: Don't get all samples from one place
- **Match distributions**: Try to match categories with AI samples
- **Document everything**: Future you will thank you
- **Preserve authenticity**: Don't "fix" human samples to make them cleaner

---

## Next Steps After Collection

Once you have ~75-80 total samples:

1. Merge into single dataset
2. Split into train/validation/test sets (60/20/20)
3. Calculate baseline statistics
4. Begin building detection tools
5. Iterate based on what the tools struggle with

---

## Questions to Consider

- Do you have permission to use public texts?
- Should you anonymize any personal information?
- How will you handle ambiguous cases?
- What defines "hybrid" vs "human" or "AI"?

## Resources

- Reddit archive: https://redditsearch.io/
- Archive.org: For older blog posts
- GitHub search: For README files and documentation
- Your own writing history: Emails, docs, social media exports
