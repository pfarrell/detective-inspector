# Pre-2023 Human-Written Content Sources

## Challenge
Web search engines prioritize recent content, making it hard to find old forum posts directly. Here's a better approach.

---

## BEST SOURCES (Easiest to Access)

### 1. **Internet Archive (Wayback Machine)**
URL: https://web.archive.org/

**How to use:**
1. Go to specific forum URLs you know
2. Enter them in Wayback Machine
3. Browse snapshots from 2019-2022
4. Copy the text directly

**Example searches:**
- https://web.archive.org/web/20210*/reddit.com/r/resumes
- https://web.archive.org/web/20200*/news.ycombinator.com
- https://web.archive.org/web/20190*/stackoverflow.com

---

### 2. **Reddit Archive Search**
URL: https://redditsearch.io/

**How to use:**
1. Search by keywords + date range
2. Set date to: 2019-01-01 to 2022-12-31
3. Filter by subreddit
4. Copy interesting posts/comments

**Recommended subreddits for variety:**
- r/careerguidance
- r/resumes  
- r/programming
- r/AskReddit
- r/cooking
- r/relationship_advice

**Example search:**
- Keywords: "job interview nervous"
- Subreddit: r/careerguidance
- Date: 2020-01-01 to 2021-12-31

---

### 3. **GitHub Commits & READMEs**
URL: https://github.com/search/advanced

**How to use:**
1. Search for repos created before 2023
2. Look at commit messages (very human!)
3. Read README files
4. Check issue discussions

**Search parameters:**
- created:<2023-01-01
- language:Python (or any language)
- stars:>10 (quality filter)

**What to collect:**
- Commit messages (authentic, casual)
- Issue discussions
- README introductions
- Code comments

---

### 4. **Stack Overflow Specific Questions**
URL: https://stackoverflow.com/search

**Advanced search syntax:**
```
created:2019-01-01..2022-12-31 [python]
```

**How to find good human content:**
1. Look for questions with typos
2. Find answers that are conversational
3. Check comments (very human, often informal)
4. Look for "edit" histories

**Direct URLs to try:**
- https://stackoverflow.com/questions?tab=newest&page=1000
- Sort by: newest, then filter by date

---

### 5. **Hacker News Archive**
URL: https://hn.algolia.com/

**Search features:**
- Filter by date range (2019-2022)
- Search stories OR comments
- Filter by points (quality)

**Best content types:**
- "Ask HN" posts (very conversational)
- "Show HN" posts (personal projects)
- Comment discussions (authentic voice)

**Example searches:**
- "Ask HN: Career advice" from:2021
- "Show HN: I built" from:2020

---

## MANUAL COLLECTION TIPS

### Quick Win Sources (Your Own Content)
1. **Your email** - Search for emails from 2019-2022
   - Responses to colleagues
   - Casual work discussions
   - Personal emails to friends

2. **Your documents** - Old files from Google Drive/Dropbox
   - Notes from meetings
   - Draft documents
   - Personal writing

3. **Your social media exports** - Download your data
   - Twitter/X archive
   - Facebook posts export
   - LinkedIn posts

---

## SPECIFIC COLLECTION WORKFLOW

### Step 1: Start with Easy Wins (30 minutes)
1. Search your own emails from 2020-2022
2. Export 5-10 casual work emails
3. Find any old blog posts you wrote
4. Pull from your own documents

**Expected yield: 10-15 human samples**

### Step 2: Mine GitHub (45 minutes)
1. Go to: https://github.com/search/advanced
2. Search: created:<2023-01-01 stars:>50
3. Open 10-15 interesting repos
4. Copy commit messages (casual, typos, personality)
5. Copy sections from READMEs

**Expected yield: 15-20 samples**

### Step 3: Reddit Archive (45 minutes)
1. Go to: https://redditsearch.io/
2. Set dates: 2019-2022
3. Search multiple subreddits:
   - r/careerguidance (career questions)
   - r/cooking (casual how-tos)
   - r/programming (technical discussions)
4. Look for posts with personality/typos
5. Copy 10-15 posts

**Expected yield: 10-15 samples**

### Step 4: Stack Overflow (30 minutes)
1. Go to SO search with date filter
2. Look for questions with:
   - Typos
   - Conversational tone
   - Personal context
3. Check comments (often very casual)
4. Copy 5-10 examples

**Expected yield: 5-10 samples**

---

## RED FLAGS (Content to Avoid)

❌ **Avoid collecting:**
- Content that might be copyrighted
- Personal information (PII) - anonymize if needed
- Content where you can't verify it's human
- Anything from 2023 onwards (might be AI)
- Professionally edited content (too polished)

✅ **Look for:**
- Typos and grammar mistakes
- Casual language and slang
- Personal anecdotes
- Tangential thoughts
- Inconsistent formatting
- Emotional language

---

## QUALITY CHECKLIST

Before adding to dataset, verify:
- [ ] Content is from before 2023
- [ ] Has authentic human markers (typos, casual tone, etc.)
- [ ] You have permission/rights to use it
- [ ] No PII included
- [ ] Matches length requirements (100-500 words)
- [ ] Fits into one of your categories

---

## AUTOMATION OPTION

If you want to automate collection, you could use:
- **Pushshift API** (Reddit archives)
- **GitHub API** (commit messages)
- **HN Algolia API** (Hacker News)
- **Stack Exchange API** (Stack Overflow)

I can help you write scripts for these if needed!

---

## ESTIMATED TIME

- **Quick collection (own content)**: 1-2 hours → 15-20 samples
- **Medium effort (Reddit + GitHub)**: 3-4 hours → 30-40 samples  
- **Deep dive (all sources)**: 6-8 hours → 50-70 samples

---

## NEXT STEPS

1. Start with your own content (easiest)
2. Move to GitHub (authentic, casual)
3. Then Reddit via redditsearch.io
4. Finally Stack Overflow and HN

Want me to help you write scripts to automate any of these collections?
