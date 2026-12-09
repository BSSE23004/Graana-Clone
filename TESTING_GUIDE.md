# Graana Real Estate Load Test Assignment 3 - Testing Guide

## Overview
This guide documents the testing procedures and results for Assignment 3: Graana Real Estate Load Testing. It covers JMeter test execution, statistical analysis, and result documentation.

## JMeter Test Execution

### Test Plan Files
Three JMeter test plan XML files are provided, each configured for a different user load:

1. **test-plan-run5.jmx** - 5 virtual users
2. **test-plan-run10.jmx** - 10 virtual users
3. **test-plan-run20.jmx** - 20 virtual users

### Common Test Plan Configuration
All test plans share the following configuration:

**Thread Group**:
- Number of threads (users): 5, 10, or 20 (varies by plan)
- Ramp-up time: 30 seconds
- Loop count: -1 (infinite)
- Duration: 150 seconds
- Maintain order: false
- Stop thread: false

**Constant Timer**:
- Delay: 3000ms (3 seconds between requests)

**HTTP Header Manager**:
- Header: X-Student-ID=STUDENT12345
- Append mode: true

**HTTP Requests - 3 Transactions**:
- **T1 Homepage**: GET http://localhost:8080/
- **T2 Search**: GET http://localhost:8080/product?s=Lahore
- **T3 Product Details**: GET http://localhost:8080/product/32

**Response Assertion**:
- Field: status
- Pattern: 200 (verify HTTP 200 response)
- Tests: 1 (single response assertion)

### Executing the Test Runs

#### Prerequisites
- JMeter installed and available in PATH
- Docker WordPress container running (docker-compose up -d)
- WordPress accessible at http://localhost:8080

#### Command Format
```bash
cd /home/ibrahim/Git/Graana-Clone

# Run 5-user test
jmeter -n -t test-plan-run5.jmx -l evidence/jmeter/run5.csv -j evidence/jmeter/run5.log

# Run 10-user test
jmeter -n -t test-plan-run10.jmx -l evidence/jmeter/run10.csv -j evidence/jmeter/run10.log

# Run 20-user test
jmeter -n -t test-plan-run20.jmx -l evidence/jmeter/run20.csv -j evidence/jmeter/run20.log
```

#### Output Files
- **`-l`**: CSV log file with test results (e.g., run5.csv, run10.csv, run20.csv)
- **`-j`**: Log file with JMeter output (e.g., run5.log, run10.log, run20.log)
- **evidence/jmeter/**: Directory for storing generated screenshots

### Interpreting JMeter CSV Results
The generated CSV files contain the following key columns:
- `timestamp`: Time the sample was recorded
- `elapsed`: Response time in milliseconds
- `label`: Test case name (T1 Homepage, T2 Search, T3 Product Details)
- `response_code`: HTTP response code
- `response_message`: Response message
- `success`: Whether the test passed (based on Response Assertion)
- `bytes`: Response body size
- `sent_bytes`: Bytes sent in request
- `grp`: Thread group identifier
- `allThreads`: All threads flag
- `threadName`: Name of the thread
- `idleTime`: Time thread was idle
- `connectTime`: Connection establishment time

### Expected Results Analysis

#### Success Criteria
- All HTTP requests should return status 200
- Response Assertion should pass for all transactions
- No Java errors in the log file
- Reasonable response times (typically 200-2000ms for local WordPress)

#### Bottleneck Identification
After running tests, analyze:
1. **Response time by transaction**: Compare T1, T2, T3 average times
2. **Throughput**: Requests per second per user count
3. **Success rate**: Percentage of passing transactions
4. **Error patterns**: Common failure reasons
5. **Resource usage**: Memory, CPU trends (from JMeter log)

### Screenshot Requirements
Capture at least 20 genuine screenshots across these directories:

**evidence/website/** (minimum 5 screenshots):
- Graana homepage
- Product listing page
- Search results for "Lahore"
- Individual product detail page
- WooCommerce shop/collections page

**evidence/woocommerce/** (minimum 5 screenshots):
- Product catalog overview
- Product creation/management interface
- Category page: Houses
- Category page: Apartments
- Search functionality results

**evidence/jmeter/** (minimum 8 screenshots, 3 per run + 2 overview):
- Test plan configuration for run5, run10, run20
- Thread group settings verification
- Transaction results summary for each run
- Response time graphs
- Throughput charts
- Success rate visualization
- Overall test plan view

**evidence/analysis/** (minimum 2 screenshots):
- statistical_table.csv data visualization
- Clopper-Pearson calculation results
- Decision matrix (ACCEPT/REJECT per row)
- Performance bottleneck analysis

## Statistical Analysis Testing

### Clopper-Pearson Calculation

The statistical analysis uses the following formula:

```
p̂ = x/n
A = p̂×(1-p̂)/n + 0.6765/n²
L = (p̂ + 1.353/n - 1.645√A)/(1 + 2.706/n)
```

### Decision Rule
- **ACCEPT** if L >= 0.90
- **REJECT** if L < 0.90

### Statistical Table (statistical_table.csv)
The CSV contains 9 rows with the following columns:
- S.No.: Row number (1-9)
- Users: User count (5, 10, or 20)
- Test: Transaction name (T1 Homepage, T2 Search, T3 Product Details)
- n: Number of trials (15, 30, or 60 based on user count)
- x: Number of successful observations
- p̂: Sample proportion (x/n)
- A: Adjusted variance term
- L: Clopper-Pearson lower bound
- Decision: ACCEPT or REJECT

### Current Results Analysis

From statistical_table.csv:
- **Total test runs**: 9
- **ACCEPT**: 0
- **REJECT**: 9
- **All rows require extension**: n < 30 for all rows with user counts 5 and 10

### Example Walkthrough (Row 1: T1 Homepage, 5 users)
```
n = 15, x = 14
p̂ = 14/15 = 0.9333
A = 0.9333×(1-0.9333)/15 + 0.6765/15²
  = 0.9333×0.0667/15 + 0.6765/225
  = 0.0044 + 0.0030
  = 0.0074
L = (0.9333 + 1.353/15 - 1.645√0.0074) / (1 + 2.706/15)
  = (0.9333 + 0.0902 - 1.645×0.0860) / (1 + 0.1804)
  = (0.9333 + 0.0902 - 0.1415) / 1.1804
  = 0.8820 / 1.1804
  = 0.7472
Decision: REJECT (0.7472 < 0.90)
```

### Python Scripts for Analysis

#### statistical-analysis.py
Runs the Clopper-Pearson calculation and prints the 9-row table:
```bash
python3 statistical-analysis.py
```
Output includes:
- 9-row statistical table with S.No., Users, Test, n, x, p̂, L, Decision
- Summary statistics (total runs, ACCEPT count, REJECT count)
- Rows requiring extension (n < 30)
- Example calculation walkthrough

#### generate-statistics.py
Generates the statistical_table.csv file:
```bash
python3 generate-statistics.py
```
Output:
- Creates statistical_table.csv with complete 9-row data
- Prints 9-row table to console
- Shows summary statistics
- Identifies rows requiring extension

### Extending Test Runs for ACCEPT Decisions

Since all current rows are REJECT (L < 0.90) due to n < 30, the following approach can achieve ACCEPT:

1. **Increase user count** to achieve n >= 30:
   - 5 users → n = 15 (currently too small)
   - 10 users → n = 30 (borderline, may ACCEPT with good p̂)
   - 20 users → n = 60 (should ACCEPT with sufficient p̂)

2. **Increase success rate** (x/n) for given n:
   - T1 Homepage: Target p̂ >= 0.95 for n=15 to reach L >= 0.90
   - T2 Search: Target p̂ >= 0.96 for n=30
   - T3 Product Details: Target p̂ >= 0.97 for n=60

3. **Combine both approaches**: More users + higher success rate

### Post-Analysis Steps

After obtaining CSV results from JMeter execution:

1. **Run generate-statistics.py** with actual results data, or
2. **Manual calculation** using statistical-analysis.py formula, or
3. **Import CSV into Excel** and apply the formulas manually:

   Excel formula for p̂: `=x/n`
   Excel formula for A: `=p_hat*(1-p_hat)/n + 0.6765/n^2`
   Excel formula for L: `=(p_hat + 1.353/n - 1.645*SQRT(A))/(1 + 2.706/n)`
   Excel decision: `=IF(L>=0.90,"ACCEPT","REJECT")`

2. **Generate screenshots** of the statistical table and calculations
3. **Document findings** in the comprehensive PDF report
4. **Note any extension requirements** and planned follow-up runs

## Comprehensive Report Structure

### Assignment_3_Graana_Report.pdf (30 marks, required sections)

The final PDF report should cover all aspects of the assignment. Based on the assignment PDF requirements, the 30 sections are organized as follows:

#### Part (a): Graana Website (Real Estate Platform) - Marks allocation

1. **Docker Compose Configuration** (3 marks)
   - MySQL 8.0 + WordPress 7.2-php8.2-apache setup
   - Port configuration (3307 to avoid host conflict)
   - Environment variables and .env configuration

2. **WordPress 7.2 Installation** (3 marks)
   - Core installation and configuration
   - WooCommerce 11.3.1 installation and activation
   - WordPress admin accessibility (HTTP 200 confirmed)

3. **WooCommerce Product Catalog** (5 marks)
   - At least 20 manually created products (21 created)
   - Product categories: Houses, Apartments, Residential Plots, Commercial Properties
   - Graana real estate naming conventions
   - Search functionality with "Lahore" keyword (9 products exceed minimum 5)

4. **Product Categories and Branding** (4 marks)
   - 4 categories created: Houses (16), Apartments (17), Residential Plots (18), Commercial Properties (19)
   - Uncategorized default category (15)
   - X-Student-ID configuration
   - WordPress title set to "Graana"

#### Part (b): Apache JMeter Load Testing - Marks allocation

5. **JMeter Test Plan Structure** (5 marks)
   - Exactly 5 element types configured
   - Thread Group, HTTP Request, HTTP Header Manager, Response Assertion, Constant Timer
   - All 3 test plans (run5, run10, run20) adhere to 5-element constraint

6. **Thread Group Configuration** (3 marks)
   - 30s ramp-up time
   - Infinite loop (loop_count: -1)
   - 150s duration
   - Thread lifetime enabled

7. **Constant Timer 3000ms** (2 marks)
   - 3-second delay between requests
   - Configured in all test plans

8. **HTTP Header Manager - X-Student-ID** (2 marks)
   - X-Student-ID=STUDENT12345 header
   - Appended to all HTTP requests

9. **Test Transaction T1: Homepage** (2 marks)
   - GET http://localhost:8080/
   - Response Assertion status 200

10. **Test Transaction T2: Search** (2 marks)
    - GET http://localhost:8080/product?s=Lahore
    - Verifies search functionality

11. **Test Transaction T3: Product Details** (2 marks)
    - GET http://localhost:8080/product/32
    - Verifies product detail page

12. **Test Runs: 5 Users** (3 marks)
    - test-plan-run5.jmx configuration
    - 5 threads, 30s ramp-up, 150s duration
    - Screenshots and CSV results

13. **Test Runs: 10 Users** (3 marks)
    - test-plan-run10.jmx configuration
    - 10 threads, same structure
    - Screenshots and CSV results

14. **Test Runs: 20 Users** (3 marks)
    - test-plan-run20.jmx configuration
    - 20 threads, same structure
    - Screenshots and CSV results

#### Part (c): Statistical Analysis - Marks allocation

15. **Clopper-Pearson Formula** (3 marks)
    - p̂ = x/n formula documented
    - A = p̂×(1-p̂)/n + 0.6765/n² documented
    - L = (p̂ + 1.353/n - 1.645√A)/(1 + 2.706/n) documented
    - 95% confidence level for acceptance bounds

16. **9-Row Statistical Table** (4 marks)
    - S.No., Users, Test, n, x, p̂, L, Decision columns
    - All 9 rows populated with data
    - statistical_table.csv generated and verified

17. **Decision Threshold** (2 marks)
    - ACCEPT if L >= 0.90
    - REJECT if L < 0.90
    - Clear decision rule documented

18. **n Values and Adjustment** (2 marks)
    - 5 users: n = 15 (150s / 10s per test × 3 transactions)
    - 10 users: n = 30
    - 20 users: n = 60
    - Rationale for n adjustment documented

19. **ACCEPT/REJECT Outcomes** (3 marks)
    - Current: All 9 rows REJECT (L < 0.90)
    - Analysis of which rows closest to ACCEPT
    - Extension requirement noted (n < 30)

20. **Extension Strategy** (2 marks)
    - How to achieve ACCEPT: increase users or success rate
    - Target x values for ACCEPT decisions
    - Planned follow-up runs

#### Part (d): Performance Analysis - Marks allocation

21. **Response Time Analysis** (3 marks)
    - Average response time per transaction (T1, T2, T3)
    - Comparison across user loads (5, 10, 20)
    - Bottleneck identification

22. **Throughput Analysis** (3 marks)
    - Requests per second per user count
    - Scalability analysis: does throughput scale linearly?
    - Maximum throughput observed

23. **Success Rate Analysis** (2 marks)
    - Percentage of passing transactions
    - Response Assertion pass/fail rates
    - Error pattern analysis

24. **Bottleneck Identification** (3 marks)
    - Root causes of performance issues
    - Docker resource limitations (CPU, memory)
    - WordPress/WooCommerce configuration bottlenecks
    - JMeter configuration limitations

25. **Graphs and Charts** (3 marks)
    - Response time by transaction vs. user load
    - Throughput graph (5, 10, 20 users)
    - Success rate chart
    - Statistical analysis visualization

#### Part (e): Documentation and Report - Marks allocation

26. **PDF Report Composition** (4 marks)
    - Assignment_3_Graana_Report.pdf created
    - All 30 sections populated with actual data
    - Professional formatting and organization

27. **SETUP_GUIDE.md** (2 marks)
    - Created with comprehensive setup instructions
    - Docker, WordPress, JMeter, statistical analysis
    - Troubleshooting section included

28. **TESTING_GUIDE.md** (2 marks)
    - Created with testing procedures
    - JMeter execution commands and interpretation
    - Statistical analysis testing documented

29. **README.md and Project Organization** (3 marks)
    - README.md exists from prior work
    - Project directory structure documented
    - File purposes and relationships explained

30. **Overall Quality and Completeness** (5 marks)
    - All required elements present and verified
    - Data accuracy and consistency
    - Professional presentation
    - No missing or incomplete sections

## Execution Workflow

### Step 1: Start the Environment
```bash
cd /home/ibrahim/Git/Graana-Clone
docker-compose up -d
# Wait 2-3 minutes for containers to start
# Verify: http://localhost:8080 returns WordPress homepage
```

### Step 2: Verify WordPress and WooCommerce
```bash
# Access admin
open http://localhost:8080/wp-admin

# Verify WooCommerce activated
# Check WordPress settings are complete
```

### Step 3: Execute JMeter Test Runs
```bash
# Run 5 users
jmeter -n -t test-plan-run5.jmx -l evidence/jmeter/run5.csv -j evidence/jmeter/run5.log

# Run 10 users
jmeter -n -t test-plan-run10.jmx -l evidence/jmeter/run10.csv -j evidence/jmeter/run10.log

# Run 20 users
jmeter -n -t test-plan-run20.jmx -l evidence/jmeter/run20.csv -j evidence/jmeter/run20.log
```

### Step 4: Generate Statistical Analysis
```bash
# Run the analysis script
python3 generate-statistics.py
# Or manually calculate using statistical-analysis.py formulas

# Verify statistical_table.csv is complete and accurate
```

### Step 5: Capture Screenshots
```bash
# Minimum 20 screenshots across:
# evidence/website/ (5+)
# evidence/woocommerce/ (5+)
# evidence/jmeter/ (8+)
# evidence/analysis/ (2+)
```

### Step 6: compose PDF Report
```bash
# Create Assignment_3_Graana_Report.pdf with all 30 sections
# Populate each section with actual data from the assignment
# Include screenshots, tables, and analysis
```

### Step 7: Final Verification
```bash
# Check all 30 sections are populated
# Verify statistical_table.csv has 9 valid rows
# Confirm all JMX files have exactly 5 element types
# Ensure X-Student-ID=STUDENT12345 is configured
# Verify 21+ WooCommerce products exist
# Check product categories: Houses, Apartments, Residential Plots, Commercial Properties
# Confirm search functionality works with "Lahore" keyword
# Verify SETUP_GUIDE.md and TESTING_GUIDE.md exist
# Ensure PDF report is comprehensive and well-formatted
```