# Outputs Directory

This directory stores all generated visualizations and charts from the Text Summarization application.

## Output Files

### Chart Files Generated

1. **word_count_comparison.png**
   - Bar chart comparing original vs summary word counts
   - Updated with each summarization session
   - Useful for tracking compression across multiple summaries

2. **compression_ratio.png**
   - Line chart showing compression ratio trends
   - Bar chart showing reduction percentages
   - Helpful for analyzing summarization efficiency

3. **text_statistics_dashboard.png**
   - 4-panel dashboard showing:
     - Word count comparison
     - Character count comparison
     - Sentence count comparison
     - Average word length comparison
   - Provides comprehensive text metrics

4. **summary_metrics_card.png**
   - Visual card showing key metrics:
     - Original word count
     - Summary word count
     - Compression ratio
     - Reduction percentage
   - Professional presentation format

5. **statistics_heatmap.png**
   - Normalized heatmap of all statistics
   - Shows relationships between metrics
   - Color-coded for easy interpretation

## File Organization

```
outputs/
├── word_count_comparison.png
├── compression_ratio.png
├── text_statistics_dashboard.png
├── summary_metrics_card.png
├── statistics_heatmap.png
└── summary_TIMESTAMP.txt         # Saved summaries
```

## Visualization Features

### High Resolution
- **DPI**: 300 (Publication quality)
- **Format**: PNG with white background
- **Size**: Suitable for presentations and portfolios

### Professional Styling
- Dark theme matching application
- Color-coded metrics
- Clear labels and legends
- Value annotations on charts

### Automatic Generation
- Charts update automatically on each summarization
- Multiple summaries create trend charts
- No manual intervention required

## Saving Summaries

### Automatic Save
Summaries are automatically saved when you click "💾 Save Summary" in the app:
- File name: `summary_[TIMESTAMP].txt`
- Location: `outputs/` directory
- Format: Text file with original, summary, and statistics

### File Content Example
```
ORIGINAL TEXT
================================================================================
[Original text content here...]

SUMMARY
================================================================================
[Generated summary here...]

STATISTICS
================================================================================
Original Word Count: 500
Summary Word Count: 150
Compression Ratio: 3.33
Reduction Percentage: 70.00%
```

## Managing Output Files

### View Files
```bash
# Windows
dir outputs/

# Linux/macOS
ls -la outputs/
```

### Clear Old Outputs
```bash
# Windows
del outputs\*.png

# Linux/macOS
rm outputs/*.png
```

### Archive Files
```bash
# Create backup
tar -czf outputs_backup.tar.gz outputs/
```

## Using Outputs in Portfolio

### LinkedIn
1. Take screenshots of key visualizations
2. Include in project description
3. Upload to your portfolio

### Portfolio Website
```html
<img src="outputs/word_count_comparison.png" alt="Summarization Results">
<img src="outputs/compression_ratio.png" alt="Compression Analysis">
<img src="outputs/text_statistics_dashboard.png" alt="Statistics">
```

### GitHub README
```markdown
## Sample Results

### Word Count Analysis
![Word Count Comparison](outputs/word_count_comparison.png)

### Compression Analysis
![Compression Ratio](outputs/compression_ratio.png)

### Statistics Dashboard
![Statistics Dashboard](outputs/text_statistics_dashboard.png)
```

## Chart Customization

### Colors Used
- **Primary**: #2E86AB (Blue)
- **Secondary**: #A23B72 (Purple)
- **Accent**: #F18F01 (Orange)
- **Success**: #06A77D (Green)

### Modify Colors (Advanced)
Edit `src/visualization.py`:
```python
COLORS = {
    'primary': '#2E86AB',
    'secondary': '#A23B72',
    'accent': '#F18F01',
    'success': '#06A77D',
    'danger': '#D62828',
}
```

## Output Examples

### Example 1: Single Document Summary
```
Files generated:
- word_count_comparison.png (bar chart)
- compression_ratio.png (dual chart)
- text_statistics_dashboard.png (4-panel)
- summary_metrics_card.png (info card)
```

### Example 2: Multiple Summaries (Trend Analysis)
```
Files generated:
- word_count_comparison.png (shows all summaries)
- compression_ratio.png (trend over time)
- statistics_heatmap.png (comparative metrics)
- summary_metrics_card.png (latest summary)
```

## Technical Details

### Image Generation
- **Library**: Matplotlib + Seaborn
- **Backend**: Agg (non-interactive)
- **Format**: PNG with transparency support
- **Resolution**: 300 DPI (high quality)

### Data Encoding
- **Encoding**: UTF-8
- **Text Format**: Plain text
- **Statistics**: JSON-compatible format

## Troubleshooting

### Issue: Charts not saving
**Solution**:
1. Check `outputs/` directory exists
2. Ensure write permissions
3. Check disk space available

### Issue: Charts look blurry
**Solution**:
- Charts are at 300 DPI (high quality)
- Check image viewer zoom level
- Charts are suitable for professional use

### Issue: Missing visualizations
**Solution**:
1. Ensure at least one summarization completed
2. Check outputs/ directory
3. Restart application

## File Format Specifications

### PNG Image Files
- **Color Mode**: RGB
- **Bit Depth**: 8-bit
- **Compression**: Lossless
- **Metadata**: Chart title and generation date

### Text Summary Files
- **Encoding**: UTF-8
- **Line Endings**: LF (Unix style)
- **Format**: Plain text with sections
- **Encoding**: Human-readable format

## Storage Recommendations

### Regular Cleanup
- Archive old summaries monthly
- Keep recent outputs for portfolio
- Remove duplicate entries

### Backup Strategy
```bash
# Weekly backup
tar -czf backups/outputs_$(date +%Y%m%d).tar.gz outputs/
```

---
**Outputs Directory Documentation**
**Last Updated: June 2026**
