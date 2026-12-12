# File Metadata and Integrity Analyzer

## Overview

The File Metadata and Integrity Analyzer is a Python-based graphical
application developed for Introduction to Computer Science II at the
University of Nebraska at Omaha.

The application examines filesystem metadata, generates SHA-256
cryptographic hashes, verifies file integrity against reference hashes,
and exports analysis results into CSV reports.

This project demonstrates the practical application of computer science
and cybersecurity concepts, particularly those associated with digital
forensics, data integrity, and defensive programming.

## Features

### Filesystem Analysis

- File name and extension identification
- Absolute file path identification
- File size measurement in bytes
- Creation, modification, and access timestamps
- Read and write accessibility checks

### Cryptographic Analysis

- SHA-256 cryptographic hash generation
- Memory-efficient, chunk-based file processing
- Reference hash validation
- File integrity verification
- Case-insensitive hexadecimal hash comparison

### Reporting

- Graphical metadata display
- CSV report generation
- Exporting calculated and reference hashes
- Exporting integrity verification results

### Defensive Programming

- Keyboard input validation
- Exception handling
- Detection of common file changes during analysis
- Protection against accidental source file overwriting
- Basic CSV formula injection mitigation
- Automatic invalidation of outdated analysis results

## Technologies

- Python 3.14
- PyQt6
- Qt Designer
- SHA-256
- CSV
- Git and GitHub

## Installation

Install the required external Python library:

    py -m pip install PyQt6

## Running the Application

Navigate to the project directory and execute:

    py main.py

## Usage

1. Select a file using Browse or manually enter its file path.
2. Select Analyze File to extract metadata and calculate its SHA-256 hash.
3. Optionally enter a trusted reference SHA-256 hash.
4. Select Verify Integrity to compare the hashes.
5. Select Export CSV Report to save the analysis results.
6. Select Clear Results to begin another analysis.

## Project Structure

| File | Purpose |
| --- | --- |
| main.py | Application initialization |
| metadata.py | Metadata extraction, hashing, and hash validation |
| storage.py | CSV generation and export sanitization |
| logic.py | GUI integration and application functionality |
| gui.py | Automatically generated graphical interface |
| gui.ui | Original Qt Designer interface |

## Cybersecurity Concepts and Further Reading

### Cryptographic Hashing

Cryptographic hashing transforms input data into a fixed-length
fingerprint. This application uses SHA-256, which produces a 256-bit
digest represented by 64 hexadecimal characters.

Unlike encryption, cryptographic hashing is not designed to be
reversible. Changes to file contents will ordinarily produce a
different cryptographic hash.

References:

- [NIST FIPS 180-4: Secure Hash Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- [NIST: Hash Functions](https://csrc.nist.gov/Projects/Hash-Functions)
- [Python: hashlib Documentation](https://docs.python.org/3.14/library/hashlib.html)

### File Integrity Verification

File integrity verification uses a calculated fingerprint and a
reference fingerprint to determine whether file contents match.

Matching SHA-256 hashes provide strong evidence that the contents
are identical. However, a matching hash does not independently
establish the authenticity, origin, or safety of a file.

The reference hash must come from a trustworthy source.

### Digital Forensics

Filesystem metadata can provide useful information during digital
investigations, including recorded timestamps, file locations,
and file sizes.

Cryptographic hashes can assist investigators in determining whether
file contents remain consistent throughout an investigation.

Preserving original evidence and accurately documenting its handling
are fundamental considerations in digital forensics.

References:

- [NIST SP 800-86: Guide to Integrating Forensic Techniques into Incident Response](https://csrc.nist.gov/pubs/sp/800/86/final)
- [Microsoft: Windows File Times](https://learn.microsoft.com/en-us/windows/win32/sysinfo/file-times)
- [Python: Operating System Interfaces](https://docs.python.org/3.14/library/os.html)

### CSV Formula Injection

CSV formula injection occurs when untrusted exported data is
interpreted as a formula by spreadsheet software rather than
ordinary text.

Because this application processes potentially untrusted filenames
and filesystem information, exported values are checked for common
formula-initiating characters.

Potentially dangerous values are prefixed with an apostrophe to
reduce the risk of unintended formula execution.

References:

- [OWASP: CSV Injection](https://owasp.org/www-community/attacks/CSV_Injection)
- [MITRE CWE-1236: Improper Neutralization of Formula Elements in a CSV File](https://cwe.mitre.org/data/definitions/1236.html)

## Limitations

This application is an educational cybersecurity utility and is not
intended to replace professional digital forensic software.

- Only filesystem metadata is extracted, not embedded metadata.
- Timestamp availability and accuracy vary between filesystems.
- Reading a file may affect its recorded last access timestamp.
- Accessibility checks do not constitute a complete permissions audit.
- Hash verification depends on the reliability of the reference hash.
- Analysis represents the file at the time it was examined.
- Large files may temporarily make the interface unresponsive.
- File modification detection is not guaranteed in all circumstances.
- Source file protection does not replace forensic write-blocking.
- CSV formula injection mitigation is not universally effective.
- Exported reports may contain sensitive filenames and file paths.

## Potential Future Improvements

- Batch file analysis
- Directory scanning
- Comparison against previously generated reports
- Additional cryptographic hashing algorithms
- Embedded metadata extraction
- Background processing for large files
- Automated integrity monitoring
- Timestamped analysis history

## AI Usage Disclosure

Artificial intelligence (AI) was used throughout the development
of this project in the following capacities:

- **Project Planning:** Assisting with conceptualization, development
  milestones, and file organization.

- **Code Generation:** Generating and assisting with implementation
  of metadata extraction, hashing, GUI integration, CSV exporting,
  input validation, and defensive programming.

- **GUI Development:** Using ChatGPT Work to construct and configure
  the graphical interface in Qt Designer.

- **Commit Messages:** Generating descriptive Git commit messages
  through AI-assisted features in Visual Studio Code.

- **Testing:** Assisting with the creation of manual testing procedures.

- **Documentation:** Assisting with comments, docstrings, project
  documentation, and identifying authoritative cybersecurity references.

- **Requirement Verification:** Providing preliminary assignment
  verification under instructions to respond exclusively with a
  "Yes" or "No" determination without identifying deficiencies
  or providing corrections during final requirement verification.

AI-assisted implementation is identified through comments in the
relevant source files.

I retain responsibility for reviewing, understanding, testing,
and submitting the application's functionality.