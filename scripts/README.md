# Scripts

Utility scripts for the Detective Inspector project.

## Available Scripts

### dataset_analysis.py
**Purpose**: Analyze the AI-generated samples dataset

**Usage**:
```bash
# From project root
python scripts/dataset_analysis.py

# Or as a module
python -m scripts.dataset_analysis
```

**Features**:
- Display dataset statistics
- Show category distribution
- Export summary to `data/dataset_summary.txt`
- Helper functions for filtering samples

**Functions**:
```python
from scripts.dataset_analysis import (
    load_dataset,
    get_samples_by_category,
    get_sample_by_id
)

# Load all samples
samples = load_dataset()

# Get specific category
cover_letters = get_samples_by_category(samples, 'cover_letter')

# Get specific sample
sample = get_sample_by_id(samples, 'ai_001')
```

### setup_repo.sh
**Purpose**: Initialize git repository and prepare for GitHub push

**Usage**:
```bash
cd /path/to/detective-inspector
bash scripts/setup_repo.sh
```

**What it does**:
- Initializes git repository
- Creates .gitignore
- Creates README.md (if not exists)
- Stages all files
- Creates initial commit
- Adds GitHub remote

**Note**: This script was already run during initial setup.

## Adding New Scripts

When adding new scripts:

1. Add them to this directory
2. Make them executable: `chmod +x script.sh`
3. Add documentation here
4. Include usage examples
5. Add to main README if user-facing

## Planned Scripts

- [ ] `collect_samples.py` - Automate sample collection from sources
- [ ] `validate_dataset.py` - Validate dataset format and quality
- [ ] `split_dataset.py` - Split into train/validation/test sets
- [ ] `run_tests.py` - Run all tests
- [ ] `deploy.sh` - Deployment script

## Contributing

Scripts should follow these conventions:
- Include docstrings/comments
- Handle errors gracefully
- Provide helpful output
- Be run from project root
- Not depend on local paths
