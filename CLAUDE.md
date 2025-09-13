# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is Adebimpe's resume/portfolio project managed using TaskMaster AI for project planning and task organization. The project contains portfolio presentation materials including detailed case studies.

## TaskMaster AI Integration

This project uses TaskMaster AI for project management and task organization. Key components:

- **Configuration**: `.taskmaster/config.json` contains model settings and project configuration
- **Tasks**: Task files will be generated in `.taskmaster/tasks/` after PRD parsing
- **Models**: Currently configured to use Claude 3.7 Sonnet for main tasks and Perplexity for research
- **MCP Integration**: Configured in `.cursor/mcp.json` with multiple AI model providers

### Common TaskMaster Commands

```bash
# After creating a PRD, parse it to generate initial tasks
mcp__taskmaster-ai__parse_prd

# Get all tasks with current status
mcp__taskmaster-ai__get_tasks

# Get next task to work on
mcp__taskmaster-ai__next_task

# Set task status (pending, in-progress, done, review, etc.)
mcp__taskmaster-ai__set_task_status

# Add new tasks
mcp__taskmaster-ai__add_task

# Update task with new information
mcp__taskmaster-ai__update_task

# Expand tasks into subtasks
mcp__taskmaster-ai__expand_task
```

## Portfolio Content Structure

- **Portfolio Presentation/**: Contains case studies and presentation materials
  - **CIBC/**: Contains Investa.ng case study - a comprehensive UX/design case study for a Nigerian fintech investment platform

## Next Steps for Development

1. Create a Product Requirements Document (PRD) in `.taskmaster/docs/prd.txt` based on the project requirements
2. Use `parse_prd` tool to generate initial tasks from the PRD
3. Begin implementing tasks using the TaskMaster workflow

## Project Context

The main portfolio piece is a detailed case study of the Investa.ng project, showcasing:

- User research and discovery process
- Design thinking and problem-solving approach
- Quantifiable business impact (23% to 68% activation rate improvement)
- Technical implementation details
- Comprehensive UX design process from research to delivery

This suggests the project owner is a UX/Product Designer with experience in financial technology and emerging markets.

## Writing a Winning Resume: Best Practices

Based on industry insights from Lightspeed's Talent Acquisition Team, here are the key principles for crafting an effective resume:

### Core Principles

- **Purpose**: Your resume's primary function is to capture attention and earn an interview, not to secure the job itself
- **Think of it as a ticket**: It grants access to the interview where you prove your suitability
- **Keep it concise**: Don't detail every task; highlight key work, projects, and achievements
- **It's not a job description**: Focus on what you delivered and achieved, not just your role
- **Keep design classic**: Unless applying for design roles, avoid fancy layouts, excessive colors, or artistic elements

### Step 1: Build Concise Content

- Use maximum 5-6 bullet points per role
- Be concise, avoid first/third person
- Fit everything onto 1-2 pages maximum
- Put current experience first, work backwards chronologically
- Don't include references' contact details (provide when requested)

### Step 2: Showcase Achievements with Metrics

- Illustrate experience with specific achievements
- Add metrics and specifics to quantify performance
- Mention any promotions received
- Use action verbs, avoid "responsible for"
- Include relevant skills and keywords
- Be specific about technical expertise

### Step 3: Create a Strong Career Overview

Place at the top of your resume:

- Contact details (email, phone)
- Key links (portfolio, LinkedIn, blog)
- Brief career overview (1-2 paragraphs)

Your career overview should:

- Act like a movie trailer for your career
- Provide a snapshot of background and skills
- Include personal attributes that describe you
- State your career goal
- Make recruiters curious to read more

### Step 4: Format for Readability

- Use modern fonts (Avenir, Candara, Corbel, Helvetica)
- 9-12 point font size for body text
- Use bold, caps, and italics consistently
- Use shades of grey instead of pure black for lighter look
- Avoid fancy layouts with headers, footers, or tables
- Create margins for easy reading
- Balance text with white spaces
- Keep it modern, neat, and classic

### Step 5: Proofread Thoroughly

- Double-check all dates in experience and education
- Verify email address and phone number accuracy
- Remove unnecessary info (age, marital status, religion, nationality)
- Use proofreading tools like Grammarly
- Have someone else review your resume
- Convert to PDF before sending

### Key Takeaway

Remember: Your resume opens doors to interviews. Make every word count, quantify your impact, and present yourself professionally. The goal is to make recruiters eager to learn more about you in person.

## Job Application Resume Creation Rules

When creating tailored resumes for specific job applications, follow these strict guidelines:

### Data Source Requirements

- **ONLY use real information** from `AdebimpePersonal/old resumes.md`
- **NEVER guess, fabricate, or create fictional information**
- All experience, metrics, skills, and achievements must be verifiable from the existing resume data
- If information doesn't exist in the source file, do not include it

### Job Matching Process

1. **Analyze the job description** thoroughly to identify:
   - Required skills and qualifications
   - Preferred experience levels
   - Key responsibilities
   - Company values and culture fit indicators

2. **Map existing experience** from `AdebimpePersonal/old resumes.md` to job requirements:
   - Select most relevant roles and achievements
   - Highlight matching technical skills
   - Emphasize compatible soft skills
   - Choose quantifiable results that align with job goals

3. **Tailor content strategically**:
   - Reorder experience to prioritize most relevant roles
   - Adjust language to match job description terminology
   - Emphasize achievements that demonstrate required competencies
   - Customize career summary to align with position

### File Organization Structure

For each job application, create the following structure:

```
Portfolio Presentation/jobs/[Company Name] - [Position Title]/
├── job_description.txt (original job posting)
├── resume.tex (LaTeX source)
├── resume.pdf (compiled PDF)
├── cover_letter.tex (if requested)
├── cover_letter.pdf (if requested)
└── application_notes.md (strategy and customization notes)
```

### Technical Implementation

1. **Create job-specific folder** in `Portfolio Presentation/jobs/`
2. **Generate LaTeX resume** using professional template
3. **Compile to PDF** using LaTeX processor
4. **Save job description** for reference
5. **Document customization strategy** in application notes

### Quality Assurance Checklist

Before finalizing any resume:

- [ ] All information sourced from `AdebimpePersonal/old resumes.md`
- [ ] No fabricated or guessed content
- [ ] Job description requirements addressed
- [ ] Relevant experience prioritized
- [ ] Metrics and achievements included
- [ ] Professional formatting maintained
- [ ] PDF generated successfully
- [ ] Files organized in correct folder structure

### Prohibited Actions

- **Never invent** job titles, companies, or dates
- **Never fabricate** metrics or achievements
- **Never create** skills or experience not documented
- **Never guess** at technical competencies
- **Never make up** educational credentials or certifications

This ensures all resume content is truthful, verifiable, and strategically aligned with job opportunities while maintaining professional integrity.

## Cover Letter Creation Rules

When creating cover letters for job applications, follow these formatting and content guidelines:

### Length Requirements

- **Maximum length**: Cover letters must NEVER exceed one page
- **Optimal length**: 3-4 paragraphs, approximately 250-400 words
- **Conciseness**: Every sentence must add value; eliminate redundant content

### Formatting Standards

#### Address Block Alignment
- **Company address**: Must be LEFT-aligned, not centered
- **Date**: LEFT-aligned above company address
- **Salutation**: LEFT-aligned ("Dear Hiring Manager,")
- **Header**: Can be centered (matching resume header)

#### Professional Layout
```
[Centered Header with contact info]

[Date - Left aligned]

[Company Name - Left aligned]
[Department/Team - Left aligned]
[Company Address - Left aligned]

Dear Hiring Manager, [Left aligned]

[Body paragraphs...]

Sincerely, [Left aligned]
[Signature] [Left aligned]
```

### Content Structure

1. **Opening Paragraph** (2-3 sentences):
   - State the position you're applying for
   - Brief connection to company/role
   - Hook that demonstrates fit

2. **Body Paragraph(s)** (1-2 paragraphs):
   - 2-3 key qualifications with specific examples
   - Quantified achievements from real experience
   - Direct connection to job requirements

3. **Closing Paragraph** (1-2 sentences):
   - Express interest in interview
   - Professional closing statement

### Content Guidelines

- **Use real data only**: All achievements must come from `AdebimpePersonal/old resumes.md`
- **Match job language**: Use terminology from job description
- **Show don't tell**: Use specific examples rather than generic statements
- **Demonstrate research**: Reference company values, mission, or specific challenges
- **Avoid redundancy**: Don't repeat resume content verbatim

### Quality Checklist

Before finalizing any cover letter:

- [ ] Does not exceed one page
- [ ] Company address is left-aligned
- [ ] Salutation is left-aligned  
- [ ] All content sourced from real experience data
- [ ] Directly addresses 2-3 key job requirements
- [ ] Includes quantified achievements
- [ ] Shows genuine interest in company/role
- [ ] Professional tone throughout
- [ ] Error-free grammar and spelling
- [ ] PDF generated successfully

### Technical Implementation

- **Use standard margins**: 1-inch margins on all sides
- **Professional font**: Same as resume (11-12pt)
- **Consistent formatting**: Match resume header style
- **Clean PDF output**: No auxiliary files in final package