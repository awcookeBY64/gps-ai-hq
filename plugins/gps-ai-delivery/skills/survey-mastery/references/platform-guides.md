# Platform Conversion Guides

How to build an approved survey design on a platform. Google Forms is the default. Microsoft Forms only when Andrew or a client names it (typically a Microsoft 365 client); other platforms (Typeform, SurveyMonkey, Qualtrics) only when Andrew or a client names one, and no guide is kept for them. GPS-AI scored diagnostics are built in Netlify with `netlify-diagnostic-app-builder`, not in a forms tool. Give Andrew hands-on steps one at a time.

## Contents

- Google Forms
- Microsoft Forms
- Platform Selection
- Cross-Platform Best Practices

---

## Google Forms

### Setup and Configuration

**Initial Setup:**
1. Create new form: forms.google.com → Blank form
2. Add title and description
3. Enable settings:
   - Limit to 1 response (if needed)
   - Shuffle question order (rarely recommended)
   - Show progress bar (always for surveys >15 questions)
   - Response validation as needed

**Anonymity Configuration:**
- Settings → Responses → Uncheck "Collect email addresses"
- Do not require sign-in unless it is genuinely needed
- Communicate anonymity guarantee in introduction

### Question Type Mapping

| Survey Design | Google Forms Type | Notes |
|--------------|-------------------|-------|
| 5-point Likert | Multiple choice grid | Create grid with statements as rows, scale as columns |
| Yes/No | Multiple choice | Two options only |
| Multiple choice | Multiple choice | Allow single selection |
| Select all that apply | Checkboxes | Allow multiple selections |
| Dropdown list | Dropdown | For >5 options |
| Ranking (Top 3) | Multiple choice grid | Three rows: "First choice", "Second choice", "Third choice" |
| Open-ended short | Short answer | Single line text |
| Open-ended long | Paragraph | Multiple line text |
| Rating scale | Linear scale | Configure 1-5 or 1-10 |

### Likert Scale Implementation

**Best Practice: Multiple Choice Grid**

Rows (questions/statements):
- [Statement 1]
- [Statement 2]
- [Statement 3]

Columns (scale):
- Strongly Disagree
- Disagree
- Neither Agree nor Disagree
- Agree
- Strongly Agree

**Settings:**
- ✓ Require a response in each row
- ✓ Limit to one response per column (if forcing distribution)

**Alternative: Individual Linear Scales**
- Use when each question needs different scale
- More scroll-heavy but clearer for respondents
- Good for mixed frequency/agreement scales

### Conditional Logic (Branching)

**How to Implement:**
1. Click three dots menu (⋮) on question
2. Select "Go to section based on answer"
3. Create sections for each path
4. Configure routing

**Example: Role-Based Routing**

Question 1: "What is your role?"
- Executive → Section 2 (Executive Questions)
- Manager → Section 3 (Manager Questions)  
- Individual Contributor → Section 4 (IC Questions)

Each section can have different questions, then all converge to final section.

**Best Practices:**
- Keep branching simple (max 3 paths)
- Test all paths before deployment
- Provide "Return to main path" options where logical
- Document logic externally for reference

### Response Validation

**When to Use:**
- Email format verification
- Numeric range constraints (e.g., "Enter number between 1-100")
- Required response enforcement
- Custom regex patterns for specific formats

**How to Implement:**
1. Click three dots menu (⋮) on question
2. Select "Response validation"
3. Configure rule (Number, Text, Regular expression)

**Example Validations:**
- Email: Text → Email address
- Percentage: Number → Between 0 and 100
- Phone: Regular expression → Custom pattern

### Section Management

**Use sections to:**
- Group related questions
- Implement conditional branching
- Add context between question groups
- Control progress bar segments

**Best Practice:**
- 3-5 questions per section
- Add section descriptions for context
- Use descriptive section titles
- Balance section length

### Design and Formatting

**Header/Banner:**
- Add organisation logo (Settings → Presentation → Header)
- Use consistent brand colours (Settings → Theme)
- Keep banner image professional and relevant

**Question Formatting:**
- Use bold for key terms
- Add helper text below question for clarity
- Include examples in parentheses where helpful
- Keep question text concise

**Visual Consistency:**
- Choose one theme and stick with it
- Use consistent language across all questions
- Align scale direction throughout
- Use same response format for similar questions

### Pre-Deployment Checklist

**Test Mode:**
- [ ] Complete survey as different respondent types
- [ ] Verify all branching logic works
- [ ] Check response validation
- [ ] Confirm required questions are marked
- [ ] Test on mobile device
- [ ] Verify completion time
- [ ] Review confirmation message

**Settings:**
- [ ] Anonymity configured correctly
- [ ] Email collection off (unless justified)
- [ ] Progress bar enabled (if >15 questions)
- [ ] Response limits set (if applicable)
- [ ] Edit after submit off (to protect data integrity)

**Content:**
- [ ] All questions have clear labels
- [ ] Scale orientations are consistent
- [ ] Section headers provide context
- [ ] Introduction explains purpose and time
- [ ] Closing message thanks and explains next steps

### Data Export

**Download Responses:**
1. Responses tab → Link to Sheets (create a new spreadsheet or link an existing one)
2. The Sheet has a timestamp column and one column per question, one row per respondent
3. For analysis, download the responses as CSV (Responses tab → More (three dots) → Download responses (.csv)) and run `scripts/analyze_survey.py`

**Response Analysis:**
- Individual: View individual responses in Responses tab
- Summary: Automatic charts in Responses → Summary
- Linked Sheet: full data for analysis

**Best Practices:**
- Link to Google Sheets for real-time monitoring
- Set up automatic email notifications for responses
- Download as CSV for `scripts/analyze_survey.py`; results go back to Andrew as a Sheets artifact by default
- Protect response data with appropriate sharing settings

---

## Microsoft Forms

### Setup and Configuration

**Initial Setup:**
1. Create new form: forms.microsoft.com → New Form
2. Add title and description
3. Configure settings:
   - Response options
   - Timing settings
   - Who can respond

**Anonymity Configuration:**
- Settings → Only people in my organisation can respond (OFF for external)
- Settings → Record name (OFF for anonymity)
- Settings → One response per person (Configure as needed)
- Communicate anonymity in introduction

### Question Type Mapping

| Survey Design | Microsoft Forms Type | Notes |
|--------------|---------------------|-------|
| 5-point Likert | Likert | Native Likert support (better than Google Forms) |
| Yes/No | Choice | Configure as two options |
| Multiple choice | Choice | Single selection |
| Select all that apply | Choice | Enable "Multiple answers" |
| Dropdown list | Choice | Not available - use Choice with many options |
| Ranking | Ranking | Native ranking support (top N) |
| Open-ended short | Text | Single line |
| Open-ended long | Text | Enable "Long answer" |
| Rating | Rating | Star or number rating |
| Date selection | Date | Calendar picker |
| File upload | File upload | For document collection (use sparingly) |

### Likert Scale Implementation

**Use Native Likert Question Type:**

Settings:
- Statement: [Your question/statement]
- Scale: Choose from predefined or custom
  - Agreement (Strongly disagree → Strongly agree)
  - Satisfaction (Not at all satisfied → Extremely satisfied)
  - Frequency (Never → Always)
  - Custom labels

**Advantages over Google Forms:**
- Purpose-built for Likert scales
- Cleaner visual presentation
- Easier multi-statement implementation
- Single question type for multiple statements

**Configuration:**
- Add multiple statements in one question
- All use same scale automatically
- Visually cleaner than grid format
- Better mobile experience

### Branching Logic

**How to Implement:**
1. Click "..." on question
2. Select "Add branching"
3. Configure paths based on response

**Example: Function-Based Routing**

Question: "What is your primary function?"
- Sales → Section 2
- Marketing → Section 3
- Operations → Section 4
- Finance → Section 5

**Branching Options:**
- Branch to another question
- Branch to section
- Branch to end of form
- Skip questions based on response

**Best Practices:**
- Preview all branches before deploying
- Keep paths straightforward
- Provide clear path back to main flow
- Document complex branching externally

### Section Management

**Creating Sections:**
1. Add new section from toolbar
2. Name section descriptively
3. Configure section settings

**Section Best Practices:**
- Group conceptually related questions
- Add section descriptions for context
- Use sections for branching endpoints
- Maintain logical flow between sections

### Themes and Branding

**Customisation Options:**
- Theme: Choose from presets or upload image
- Background: Solid colour or image
- Logo: Upload in top-right corner
- Font: Limited options but ensure readability

**Consistency:**
- Use organisational brand colours
- Include company logo
- Maintain professional appearance
- Test visual hierarchy

### Advanced Features

**Rating Question:**
- Star rating (1-5 or 1-10)
- Number rating
- Symbol rating
- Good for satisfaction or quality questions

**Ranking Question:**
- Native support for ranking items
- Specify how many to rank (e.g., "Select top 3")
- Drag-and-drop interface
- Better UX than Google Forms for rankings

**Date Picker:**
- Calendar interface
- Date range restrictions possible
- Time selection available
- Useful for scheduling or event surveys

**File Upload:**
- Allow respondents to upload files
- Set file type restrictions
- Use sparingly (increases completion friction)

### Response Options

**Settings to Configure:**

**Timing:**
- Start date/time
- End date/time
- Automatic closure

**Access:**
- Anyone can respond
- Only people in my organisation
- Specific people

**Response Limits:**
- One response per person
- Multiple responses allowed

**Additional Options:**
- Shuffle questions
- Show results automatically
- Customise thank you message

### Quiz Mode

**When to Use:**
- Training assessments
- Knowledge checks (course knowledge checks follow the course-production-engine standard; see SKILL.md)
- Diagnostic tests with right/wrong answers

**Configuration:**
1. Settings → Quiz toggle ON
2. Assign points to each question
3. Provide correct answer feedback
4. Set pass/fail threshold

**Not Recommended for:**
- Opinion surveys
- Organisational assessments
- Feedback collection
- Research instruments

### Pre-Deployment Checklist

**Test Mode:**
- [ ] Complete survey as respondent
- [ ] Test all branching paths
- [ ] Verify mobile experience
- [ ] Check timing (complete within estimate)
- [ ] Review data export format
- [ ] Test with different browsers

**Settings:**
- [ ] Response options configured
- [ ] Timing set correctly
- [ ] Access permissions appropriate
- [ ] Anonymity settings correct
- [ ] Thank you message customised

**Content:**
- [ ] All questions clear and unambiguous
- [ ] Required questions marked
- [ ] Likert scales consistent
- [ ] Branching logic verified
- [ ] Sections organised logically

### Data Export and Analysis

**View Responses:**
- Responses tab shows summary and individual responses
- Real-time updates
- Filter and sort capabilities

**Export:**
- Responses tab → Open results in Excel, then save or download as CSV
- Run `scripts/analyze_survey.py` on the CSV; results go back to Andrew as a Sheets artifact by default

**Best Practices:**
- Monitor responses in real time through the Responses tab
- Protect data with appropriate permissions

---

## Platform Selection

### Google Forms (default)
- Free, and suits internal and client surveys of simple to moderate complexity
- Linked Google Sheet for responses
- Easy to share with collaborators while drafting

### Microsoft Forms (when Andrew or a client names it)
- Native Likert and ranking questions
- OneDrive and SharePoint integration

### Other platforms
Typeform, SurveyMonkey, Qualtrics and others exist. Use one only when Andrew or a client names it, and check its current help pages when building.

---

## Cross-Platform Best Practices

**Regardless of Platform:**

1. **Test thoroughly** before deployment
2. **Pilot with representative users** to catch issues
3. **Time the completion** to verify estimates
4. **Test on mobile** devices (50%+ responses often mobile)
5. **Verify data export** format meets analysis needs
6. **Document branching logic** externally
7. **Configure anonymity** settings correctly
8. **Customise confirmation message** to set expectations

**Platform Limitations to Watch:**

**Google Forms:**
- No native Likert (use grid)
- Basic theming only
- Limited question types
- Simple branching only

**Microsoft Forms:**
- Cannot specify dropdown vs choice for long lists
- Limited theme customisation
- Branching less visual than Google
- Quiz mode can confuse non-assessment users

**Both Platforms:**
- Limited piping/variable insertion
- No quota management
- Basic randomisation only
- Cannot prevent ballot-box stuffing easily

If a survey needs features these forms lack, tell Andrew and ask which platform he wants.
