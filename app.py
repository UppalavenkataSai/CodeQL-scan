
name: CodeQL Security Scans

on:
  push:
    branches:
      - main

  workflow_dispatch:

permissions:
  contents: read
  security-events: write

jobs:
  codeql-analysis:
    name: Analyze Python Application

    runs-on: ubuntu-latest

    steps:
      # Step 1: Download repository source code
      - name: Checkout Repository
        uses: actions/checkout@v6

      # Step 2: Initialize CodeQL
      - name: Initialize CodeQL
        uses: github/codeql-action/init@v4
        with:
          languages: python
          build-mode: none
          queries: security-extended

      # Step 3: Analyze source code and upload results
      - name: Perform CodeQL Analysis
        uses: github/codeql-action/analyze@v4
        with:
          category: "/language:python"
