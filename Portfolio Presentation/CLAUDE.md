# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is Adebimpe's resume/portfolio presentation repository containing professional materials showcasing UX design expertise in fintech and enterprise applications. The repository serves as both a portfolio showcase and resume management system.

## Repository Structure

```
Portfolio Presentation/
├── CIBC/                           # CIBC-specific application materials
│   ├── Adebimpe_CIBC_Resume.tex   # LaTeX resume tailored for CIBC
│   └── Investa_Case_Study.md       # Comprehensive fintech case study
└── CLAUDE.md                      # This file
```

## Key Portfolio Assets

### Resume Management

- **LaTeX Resume**: `CIBC/Adebimpe_CIBC_Resume.tex` - Professional resume with CIBC branding and financial services focus
- **Compilation**: Use `pdflatex` to generate PDF from LaTeX source

### Case Studies

- **Investa.ng Case Study**: Comprehensive UX/design case study demonstrating:
  - User activation improvement: 23% → 68% (+195%)
  - Time to first investment: 14 days → 3 days (-78%)
  - Support ticket reduction: 300/week → 95/week (-68%)
  - Revenue generation: $180K in 6 months

## Common Development Tasks

### LaTeX Resume Compilation

```bash
# Compile LaTeX resume to PDF
cd CIBC
pdflatex Adebimpe_CIBC_Resume.tex

# Clean auxiliary files
rm *.aux *.log *.out
```

### Content Updates

When updating portfolio content:

1. **Resume Updates**: Modify `.tex` file directly, following existing formatting
2. **Case Study Updates**: Edit markdown files using standard markdown syntax
3. **Maintain Consistency**: Keep metrics and achievements aligned across documents

## Design System & Branding

### CIBC Resume Styling

- **Primary Color**: CIBC Red (RGB: 193,0,32)
- **Typography**: Clean, professional fonts
- **Layout**: Single-page, ATS-optimized format
- **Sections**: Professional Summary, Technical Expertise, Professional Experience, Key Achievements, Education

### Content Standards

- **Metrics Focus**: Include quantifiable achievements (percentages, dollar amounts, user counts)
- **ATS Optimization**: Use standard section headers, avoid tables/graphics, include relevant keywords
- **Professional Language**: Financial services and enterprise application terminology

## ATS Resume Optimization Guidelines

Based on 2024 best practices for Applicant Tracking Systems:

### Critical Requirements

- **File Format**: Use `.pdf` for final distribution, maintain `.tex` source
- **Keywords**: Match job description terminology exactly
- **Formatting**: Avoid headers/footers, tables, fancy fonts, or graphics
- **Section Headers**: Use standard names (Education, Work Experience, Skills)
- **Date Format**: Write out months and years (e.g., "January 2024 - Present")

### AI Optimization Prompts

When using AI tools for resume optimization:

1. "Analyze this job posting and identify top 10 ATS keywords for a UX/Product Designer role"
2. "Integrate these keywords into my resume while maintaining natural readability"
3. "Review this resume for ATS compatibility and suggest improvements"
4. "Does my resume content align with this job description requirements?"

## Portfolio Context

The portfolio owner is a Senior UX/UI Designer with:

- **6+ years experience** in fintech and enterprise applications
- **Specialization**: Internal tools, back-office systems, accessibility (WCAG 2.1 AA)
- **Scale Impact**: Designed for 11M+ users across multiple platforms
- **Leadership**: Led design teams, built design systems, managed stakeholder relationships
- **Geographic Experience**: Nigeria fintech market, North American enterprises

## Technical Stack References

When working with related technologies:

- **Design Tools**: Figma (primary), Adobe Creative Cloud
- **Development**: React, React Native, Node.js, MongoDB
- **Documentation**: LaTeX for resumes, Markdown for case studies
- **Accessibility**: WCAG 2.1 AA compliance standards

## File Management Best Practices

- Keep LaTeX source files for all resume versions
- Maintain separate resume versions for different roles/companies
- Update case study metrics regularly as projects mature
- Use version control for tracking content changes
- Generate clean PDFs without auxiliary LaTeX files
