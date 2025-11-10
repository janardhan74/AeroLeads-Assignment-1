# LinkedIn Profile Scraper

A Python-based web scraping tool that extracts profile information from LinkedIn profiles using Selenium and Microsoft Edge WebDriver. This project is designed to collect structured data from multiple LinkedIn profiles including names, descriptions, about sections, work experience, and education details.

## Features

- 🔐 **Automated Login**: Logs into LinkedIn using credentials
- 🍪 **Cookie Management**: Saves and reuses session cookies to avoid repeated logins
- 📊 **Profile Data Extraction**: Extracts the following information from LinkedIn profiles:
  - Full Name
  - Profile Description/Headline
  - About Section
  - Work Experience (Company and Role)
  - Education (School and Degree)
- 💾 **CSV Export**: Automatically exports all scraped data to a CSV file
- 🔄 **Batch Processing**: Processes multiple profiles in a single run

## Prerequisites

- Python 3.7 or higher
- Microsoft Edge browser installed
- Microsoft Edge WebDriver (`msedgedriver.exe`) - must be compatible with your Edge version
- LinkedIn account credentials

## Installation

1. **Clone or download this repository**

2. **Install required Python packages**:
   ```bash
   pip install selenium pandas
   ```

   Or if using a virtual environment (recommended):
   ```bash
   python -m venv scrape_env
   scrape_env\Scripts\activate  # On Windows
   pip install selenium pandas
   ```

3. **Download Microsoft Edge WebDriver**:
   - Download `msedgedriver.exe` from [Microsoft Edge WebDriver](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/)
   - Place it in the project root directory
   - Ensure the version matches your Edge browser version

## Configuration

1. **Set up credentials**:
   - Edit `scrape/creds.py` and add your LinkedIn email and password:
     ```python
     email = "your-email@example.com"
     password = "your-password"
     ```

2. **Add profile URLs**:
   - Edit `scrape/data.py` and add the LinkedIn profile URLs you want to scrape:
     ```python
     profiles = [
         "https://www.linkedin.com/in/profile1/",
         "https://www.linkedin.com/in/profile2/",
         # ... add more profiles
     ]
     ```

3. **Update WebDriver path** (if needed):
   - If `msedgedriver.exe` is not in the project root, update the path in `scrape/driver.py`:
     ```python
     service = Service(r"path\to\msedgedriver.exe")
     ```

## Usage

### Option 1: Using the Driver Script (Recommended)

Run the main driver script:
```bash
cd scrape
python driver.py
```

This will:
1. Log into LinkedIn
2. Save session cookies
3. Scrape all profiles listed in `data.py`
4. Export results to `linkedin_profiles.csv`

### Option 2: Using Jupyter Notebook

Open `scrape.ipynb` in Jupyter Notebook for interactive development and testing.

## Project Structure

```
.
├── README.md
├── scrape.ipynb                 # Jupyter notebook for experimentation
├── msedgedriver.exe             # Edge WebDriver executable
├── linkedin_cookies.pkl         # Saved session cookies
├── linkedin_profiles.csv        # Exported profile data
└── scrape/
    ├── driver.py                # Main driver script
    ├── creds.py                # LinkedIn credentials
    ├── data.py                 # List of profile URLs to scrape
    ├── profile.py              # Main profile extraction function
    ├── profile_name.py         # Extract profile name
    ├── profile_desc.py         # Extract profile description
    ├── profile_about.py        # Extract about section
    ├── profile_experience.py   # Extract work experience
    └── profile_education.py    # Extract education details
```

## Output Format

The scraper exports data to `linkedin_profiles.csv` with the following columns:
- `name`: Full name of the profile
- `desc`: Profile description/headline
- `about`: About section text
- `experience`: Work experience (format: "Company - Role; Company - Role")
- `education`: Education details (format: "School - Degree; School - Degree")

## Important Notes

⚠️ **Legal and Ethical Considerations**:
- This tool is for educational and research purposes only
- Ensure you comply with LinkedIn's Terms of Service
- Respect rate limits and don't overload LinkedIn's servers
- Only scrape public profile information
- Consider using LinkedIn's official API for production use

⚠️ **Technical Notes**:
- LinkedIn's HTML structure may change, requiring XPath updates
- The scraper includes delays to avoid being flagged as a bot
- Headless mode is commented out but can be enabled for background operation
- Cookie-based authentication helps maintain sessions but may expire

## Troubleshooting

1. **WebDriver Issues**:
   - Ensure `msedgedriver.exe` version matches your Edge browser version
   - Check that the WebDriver path is correct

2. **Login Failures**:
   - Verify credentials in `creds.py`
   - LinkedIn may require additional verification (CAPTCHA, 2FA)
   - Delete `linkedin_cookies.pkl` and try logging in again

3. **Element Not Found Errors**:
   - LinkedIn may have updated their HTML structure
   - XPath selectors in the profile modules may need to be updated
   - Check browser console for current element structure

4. **Rate Limiting**:
   - Add longer delays between profile requests
   - Reduce the number of profiles processed per session

## Dependencies

- `selenium`: Web automation and browser control
- `pandas`: Data manipulation and CSV export
- `pickle`: Cookie serialization (built-in)

## License

This project is provided as-is for educational purposes. Use responsibly and in accordance with LinkedIn's Terms of Service.

## Disclaimer

This tool is not affiliated with LinkedIn. Use at your own risk. The authors are not responsible for any misuse or violations of LinkedIn's Terms of Service.

