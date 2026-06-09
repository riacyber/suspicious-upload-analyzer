# Suspicious Upload Analyzer

## Overview

The Suspicious Upload Analyzer is a Flask-based web application that performs basic security analysis on files uploaded to it. It examines several characteristics of a file and provides a risk assessment based on predefined security rules.

The goal of this project is to demonstrate fundamental cybersecurity concepts such as file validation, hashing, and risk analysis in a practical web application.

## Features

* Upload files through a web interface
* Detect dangerous file extensions (e.g. `.exe`, `.bat`, `.scr`, `.msi`)
* Detect double extensions such as `invoice.pdf.exe`
* Generate a SHA-256 hash for uploaded files
* Calculate and display file size
* Display the file's MIME type
* Assign a risk score based on detected indicators
* Provide a human-readable risk assessment and analysis results

## Technologies Used

* Python
* Flask
* hashlib
* HTML

## Security Concepts Demonstrated

* File upload handling
* Secure file analysis
* SHA-256 hashing
* MIME type inspection
* Extension validation
* Risk scoring
* Basic threat detection logic

## Disclaimer

This project is intended for educational purposes and demonstrates basic static analysis techniques. It does not perform malware execution, sandboxing, or antivirus scanning.
