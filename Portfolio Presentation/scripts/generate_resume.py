#!/usr/bin/env python3
"""
Resume Generation Workflow
Automates the process of creating job-specific resumes from LaTeX templates
"""

import os
import sys
import json
import subprocess
import shutil
from pathlib import Path
from datetime import datetime
from typing import Dict, Any

class ResumeGenerator:
    def __init__(self, base_path: str = None):
        self.base_path = Path(base_path) if base_path else Path(__file__).parent.parent
        self.templates_dir = self.base_path / "templates"
        self.jobs_dir = self.base_path / "jobs"
        self.ensure_directories()
    
    def ensure_directories(self):
        """Create necessary directories if they don't exist"""
        self.templates_dir.mkdir(exist_ok=True)
        self.jobs_dir.mkdir(exist_ok=True)
        (self.templates_dir / "resume_base.tex").touch(exist_ok=True)
    
    def create_job_folder(self, job_info: Dict[str, Any]) -> Path:
        """Create organized folder structure for a specific job application"""
        company = job_info.get('company', 'Unknown_Company').replace(' ', '_').replace('/', '_')
        position = job_info.get('position', 'Position').replace(' ', '_').replace('/', '_')
        date_str = datetime.now().strftime('%Y_%m_%d')
        
        job_folder = self.jobs_dir / f"{company}_{position}_{date_str}"
        job_folder.mkdir(exist_ok=True)
        
        # Create subfolders
        (job_folder / "documents").mkdir(exist_ok=True)
        (job_folder / "research").mkdir(exist_ok=True)
        (job_folder / "communications").mkdir(exist_ok=True)
        
        return job_folder
    
    def generate_latex_resume(self, job_info: Dict[str, Any], template_vars: Dict[str, Any]) -> Path:
        """Generate job-specific LaTeX resume from template"""
        job_folder = self.create_job_folder(job_info)
        
        # Read base template
        template_path = self.templates_dir / "resume_base.tex"
        if not template_path.exists():
            self.create_base_template()
        
        with open(template_path, 'r', encoding='utf-8') as f:
            template_content = f.read()
        
        # Replace template variables
        for var, value in template_vars.items():
            template_content = template_content.replace(f"{{{{ {var} }}}}", str(value))
        
        # Generate resume filename
        company = job_info.get('company', 'Company').replace(' ', '_')
        resume_filename = f"{job_info.get('applicant_name', 'Adebimpe')}_{company}_Resume.tex"
        resume_path = job_folder / "documents" / resume_filename
        
        # Write customized resume
        with open(resume_path, 'w', encoding='utf-8') as f:
            f.write(template_content)
        
        # Save job info for reference
        job_info_path = job_folder / "job_info.json"
        with open(job_info_path, 'w', encoding='utf-8') as f:
            json.dump(job_info, f, indent=2, default=str)
        
        return resume_path
    
    def convert_to_pdf(self, latex_path: Path, cleanup: bool = True) -> Path:
        """Convert LaTeX resume to PDF using pdflatex"""
        if not latex_path.exists():
            raise FileNotFoundError(f"LaTeX file not found: {latex_path}")
        
        # Change to the directory containing the LaTeX file
        original_dir = Path.cwd()
        latex_dir = latex_path.parent
        os.chdir(latex_dir)
        
        try:
            # Run pdflatex
            result = subprocess.run([
                'pdflatex', 
                '-interaction=nonstopmode', 
                latex_path.name
            ], capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"LaTeX compilation error:\n{result.stdout}\n{result.stderr}")
                raise RuntimeError("LaTeX compilation failed")
            
            # Get PDF path
            pdf_path = latex_dir / latex_path.stem + '.pdf'
            
            if cleanup:
                # Clean up auxiliary files
                for ext in ['.aux', '.log', '.out', '.fls', '.fdb_latexmk']:
                    aux_file = latex_dir / (latex_path.stem + ext)
                    if aux_file.exists():
                        aux_file.unlink()
            
            return pdf_path
            
        finally:
            os.chdir(original_dir)
    
    def create_base_template(self):
        """Create base LaTeX template if it doesn't exist"""
        template_content = """\\documentclass[11pt,letterpaper]{article}
\\usepackage[left=0.75in,top=0.6in,right=0.75in,bottom=0.6in]{geometry}
\\usepackage{enumitem}
\\usepackage{hyperref}
\\usepackage{xcolor}
\\usepackage{fontawesome5}
\\usepackage{titlesec}

% Remove page numbers
\\pagestyle{empty}

% Define colors - customizable per job
\\definecolor{primarycolor}{RGB}{{ primary_color_rgb }}
\\definecolor{darkgray}{RGB}{64,64,64}

% Section formatting
\\titleformat{\\section}{\\large\\bfseries\\color{primarycolor}}{}{0em}{}[\\titlerule]
\\titlespacing{\\section}{0pt}{10pt}{8pt}

% Hyperlink setup
\\hypersetup{
    colorlinks=true,
    linkcolor=primarycolor,
    urlcolor=primarycolor,
}

% Custom commands
\\newcommand{\\resumeSubheading}[4]{
  \\vspace{-2pt}\\item
    \\begin{tabular*}{0.97\\textwidth}[t]{l@{\\extracolsep{\\fill}}r}
      \\textbf{#1} & #2 \\\\
      \\textit{\\small#3} & \\textit{\\small #4} \\\\
    \\end{tabular*}\\vspace{-7pt}
}

\\newcommand{\\resumeItem}[2]{
  \\item\\small{
    \\textbf{#1:} #2 \\vspace{-2pt}
  }
}

\\begin{document}

% Header
\\begin{center}
    {\\Huge \\textbf{{ applicant_name }}} \\\\
    \\vspace{8pt}
    \\small
    \\faEnvelope\\ \\href{mailto:{{ email }}}{{ email }} \\quad
    \\faPhone\\ {{ phone }} \\quad
    \\faLinkedin\\ \\href{https://linkedin.com/in/{{ linkedin_handle }}}{{ linkedin_display }} \\\\
    \\faGlobe\\ \\href{https://{{ website }}}{{ website }} \\quad
    \\faMapMarker\\ {{ location }}
\\end{center}

\\vspace{-10pt}

% Professional Summary
\\section{PROFESSIONAL SUMMARY}
{{ professional_summary }}

% Technical Skills
\\section{TECHNICAL EXPERTISE}
{{ technical_expertise }}

% Professional Experience
\\section{PROFESSIONAL EXPERIENCE}
{{ professional_experience }}

% Key Projects
\\section{KEY ACHIEVEMENTS}
{{ key_achievements }}

% Education & Certifications
\\section{EDUCATION \\& CERTIFICATIONS}
{{ education_certifications }}

\\end{document}"""
        
        template_path = self.templates_dir / "resume_base.tex"
        with open(template_path, 'w', encoding='utf-8') as f:
            f.write(template_content)
    
    def generate_complete_resume(self, job_info: Dict[str, Any], template_vars: Dict[str, Any]) -> Dict[str, Path]:
        """Complete workflow: Generate LaTeX resume and convert to PDF"""
        print(f"Generating resume for {job_info.get('company', 'Unknown Company')}...")
        
        # Generate LaTeX resume
        latex_path = self.generate_latex_resume(job_info, template_vars)
        print(f"LaTeX resume created: {latex_path}")
        
        # Convert to PDF
        pdf_path = self.convert_to_pdf(latex_path)
        print(f"PDF resume created: {pdf_path}")
        
        return {
            'latex': latex_path,
            'pdf': pdf_path,
            'job_folder': latex_path.parent.parent
        }

def main():
    """CLI interface for resume generation"""
    if len(sys.argv) < 2:
        print("Usage: python generate_resume.py <job_config.json>")
        sys.exit(1)
    
    config_path = Path(sys.argv[1])
    if not config_path.exists():
        print(f"Configuration file not found: {config_path}")
        sys.exit(1)
    
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    job_info = config['job_info']
    template_vars = config['template_vars']
    
    generator = ResumeGenerator()
    result = generator.generate_complete_resume(job_info, template_vars)
    
    print(f"\\nResume generation complete!")
    print(f"Job folder: {result['job_folder']}")
    print(f"LaTeX file: {result['latex']}")
    print(f"PDF file: {result['pdf']}")

if __name__ == "__main__":
    main()