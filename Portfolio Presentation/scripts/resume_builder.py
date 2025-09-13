#!/usr/bin/env python3
"""
Intelligent Resume Builder
Combines keyword optimization, ATS compliance, and industry-specific content generation
"""

import argparse
import json
from pathlib import Path
from typing import Dict, Any
from datetime import datetime
import random

from generate_resume import ResumeGenerator
from keyword_optimizer import KeywordOptimizer
from ats_checker import ATSComplianceChecker

class IntelligentResumeBuilder:
    def __init__(self, base_path: str = None):
        self.base_path = Path(base_path) if base_path else Path(__file__).parent.parent
        self.templates_dir = self.base_path / "templates"
        self.content_modules_dir = self.templates_dir / "content_modules"
        
        self.resume_generator = ResumeGenerator(str(self.base_path))
        self.keyword_optimizer = KeywordOptimizer()
        self.ats_checker = ATSComplianceChecker()
        
        self.content_modules = self._load_content_modules()
    
    def _load_content_modules(self) -> Dict[str, Any]:
        """Load industry-specific content modules"""
        modules = {}
        
        if not self.content_modules_dir.exists():
            return modules
        
        for module_file in self.content_modules_dir.glob("*.json"):
            with open(module_file, 'r', encoding='utf-8') as f:
                module_data = json.load(f)
                modules[module_data['role_type']] = module_data
        
        return modules
    
    def build_smart_resume(self, 
                          company: str,
                          position: str,
                          job_description: str = "",
                          role_type: str = "ux_designer",
                          experience_level: str = "senior",
                          customizations: Dict[str, Any] = None) -> Dict[str, Any]:
        """Build optimized resume using AI and industry best practices"""
        
        print(f"🚀 Building smart resume for {company} - {position}")
        
        # Step 1: Generate job configuration
        job_config = self._create_intelligent_job_config(
            company, position, job_description, role_type, experience_level, customizations
        )
        
        # Step 2: Optimize content for keywords if job description provided
        if job_description:
            print("🔍 Analyzing job description for keyword optimization...")
            optimization_results = self.keyword_optimizer.optimize_resume_content(
                job_config['template_vars']['professional_summary'],
                job_description,
                role_type
            )
            
            # Apply keyword optimizations
            job_config = self._apply_keyword_optimizations(job_config, optimization_results)
        
        # Step 3: Generate LaTeX resume and PDF
        print("📄 Generating LaTeX resume and PDF...")
        resume_paths = self.resume_generator.generate_complete_resume(
            job_config['job_info'],
            job_config['template_vars']
        )
        
        # Step 4: Run ATS compliance check
        print("✅ Running ATS compliance check...")
        with open(resume_paths['latex'], 'r', encoding='utf-8') as f:
            latex_content = f.read()
        
        ats_results = self.ats_checker.check_compliance(
            latex_content, 
            resume_paths['latex'],
            position
        )
        
        # Step 5: Generate analysis report
        analysis_report = self._generate_analysis_report(
            job_config, optimization_results if job_description else None, ats_results
        )
        
        # Step 6: Save analysis to job folder
        self._save_analysis_report(resume_paths['job_folder'], analysis_report)
        
        return {
            'resume_paths': resume_paths,
            'job_config': job_config,
            'optimization_results': optimization_results if job_description else None,
            'ats_results': ats_results,
            'analysis_report': analysis_report
        }
    
    def _create_intelligent_job_config(self, 
                                     company: str,
                                     position: str, 
                                     job_description: str,
                                     role_type: str,
                                     experience_level: str,
                                     customizations: Dict[str, Any]) -> Dict[str, Any]:
        """Create intelligent job configuration using content modules"""
        
        # Load role-specific content module
        content_module = self.content_modules.get(role_type, self.content_modules.get('ux_designer'))
        
        # Extract company-specific branding
        company_colors = self._get_company_colors(company)
        
        # Generate dynamic content
        job_config = {
            "job_info": {
                "company": company,
                "position": position,
                "job_id": f"REQ-{datetime.now().strftime('%Y-%m-%d')}",
                "application_date": datetime.now().strftime('%Y-%m-%d'),
                "applicant_name": "Adebimpe Daniel Omolaso",
                "hiring_manager": "",
                "department": self._infer_department(position, role_type),
                "location": self._infer_location(company),
                "job_description_keywords": self._extract_basic_keywords(job_description, role_type)
            },
            "template_vars": self._generate_template_vars(
                content_module, experience_level, company, position, customizations
            )
        }
        
        # Apply company-specific customizations
        job_config['template_vars']['primary_color_rgb'] = company_colors
        
        return job_config
    
    def _generate_template_vars(self, 
                               content_module: Dict[str, Any], 
                               experience_level: str,
                               company: str,
                               position: str,
                               customizations: Dict[str, Any]) -> Dict[str, Any]:
        """Generate template variables using content module"""
        
        # Base template variables
        template_vars = {
            "applicant_name": "Adebimpe Daniel Omolaso",
            "email": "danieladebimpe@gmail.com", 
            "phone": "4375522882",
            "linkedin_handle": "adebimpeomolaso",
            "linkedin_display": "linkedin.com/in/adebimpeomolaso",
            "website": "adebimpeomolaso.com",
            "location": "Toronto, ON (Available for hybrid work)",
            "primary_color_rgb": "193,0,32"  # Default CIBC red
        }
        
        # Generate professional summary
        summary_template = content_module['professional_summaries'][experience_level]
        experience_data = content_module['experience_levels'][experience_level]
        
        # Fill in summary variables
        summary_vars = {
            'experience_years': experience_data['years'],
            'user_scale': experience_data['impact_scale'], 
            'industry_focus': self._get_industry_focus(company),
            'specialization': self._get_role_specialization(position),
            'key_methodology': self._select_random_methodology(content_module),
            'value_proposition': self._get_value_proposition(company, position)
        }
        
        template_vars['professional_summary'] = summary_template.format(**summary_vars)
        
        # Generate technical expertise section
        template_vars['technical_expertise'] = self._generate_technical_expertise(content_module)
        
        # Generate professional experience (using existing structure as base)
        template_vars['professional_experience'] = self._customize_experience_section(
            content_module, experience_level, company, position
        )
        
        # Generate achievements
        template_vars['key_achievements'] = self._generate_key_achievements(content_module)
        
        # Education (keep existing)
        template_vars['education_certifications'] = self._get_education_section()
        
        # Apply any custom overrides
        if customizations:
            template_vars.update(customizations)
        
        return template_vars
    
    def _get_company_colors(self, company: str) -> str:
        """Get company-specific brand colors"""
        company_colors = {
            'cibc': '193,0,32',
            'rbc': '0,82,147',
            'td': '0,121,52',
            'bmo': '15,106,180',
            'scotiabank': '204,9,47',
            'google': '66,133,244',
            'microsoft': '0,120,212',
            'apple': '29,29,31',
            'meta': '24,119,242',
            'amazon': '255,153,0'
        }
        
        company_key = company.lower().replace(' ', '').replace('.', '')
        return company_colors.get(company_key, '64,64,64')  # Default dark gray
    
    def _infer_department(self, position: str, role_type: str) -> str:
        """Infer department based on position and role type"""
        if 'product' in position.lower():
            return 'Product'
        elif 'design' in position.lower() or role_type == 'ux_designer':
            return 'Design & User Experience'
        elif 'ai' in position.lower() or 'ml' in position.lower():
            return 'Artificial Intelligence'
        elif 'digital' in position.lower():
            return 'Digital Experience'
        else:
            return 'Technology'
    
    def _infer_location(self, company: str) -> str:
        """Infer primary location based on company"""
        locations = {
            'cibc': 'Toronto, ON',
            'rbc': 'Toronto, ON', 
            'google': 'Mountain View, CA',
            'microsoft': 'Redmond, WA',
            'meta': 'Menlo Park, CA',
            'apple': 'Cupertino, CA'
        }
        
        return locations.get(company.lower(), 'Remote')
    
    def _extract_basic_keywords(self, job_description: str, role_type: str) -> List[str]:
        """Extract basic keywords from job description"""
        if not job_description:
            return []
        
        # Use keyword optimizer to extract keywords
        extracted = self.keyword_optimizer.extract_keywords_from_job_description(job_description)
        
        # Combine all keyword types
        all_keywords = []
        for category, keywords in extracted.items():
            if isinstance(keywords, list):
                all_keywords.extend(keywords)
        
        return all_keywords[:10]  # Return top 10
    
    def _get_industry_focus(self, company: str) -> str:
        """Determine industry focus based on company"""
        industry_map = {
            'cibc': 'fintech and banking applications',
            'rbc': 'financial services platforms', 
            'td': 'digital banking solutions',
            'google': 'consumer and enterprise technology',
            'microsoft': 'enterprise software and cloud services',
            'meta': 'social media and virtual reality',
            'apple': 'consumer electronics and services'
        }
        
        return industry_map.get(company.lower(), 'enterprise and consumer applications')
    
    def _get_role_specialization(self, position: str) -> str:
        """Determine specialization based on position"""
        position_lower = position.lower()
        
        if 'senior' in position_lower or 'lead' in position_lower:
            return 'enterprise application design and team leadership'
        elif 'product' in position_lower:
            return 'product strategy and user experience optimization'
        elif 'ai' in position_lower or 'ml' in position_lower:
            return 'AI-powered product development and machine learning integration'
        else:
            return 'user experience design and interface development'
    
    def _select_random_methodology(self, content_module: Dict[str, Any]) -> str:
        """Select appropriate methodology from content module"""
        methodologies = content_module['technical_expertise']['methodologies']
        return random.choice(methodologies)
    
    def _get_value_proposition(self, company: str, position: str) -> str:
        """Generate value proposition aligned with company values"""
        company_values = {
            'cibc': 'empower both employees and clients in the financial services sector',
            'rbc': 'help clients thrive and communities prosper through innovative banking solutions',
            'google': 'organize the world\'s information and make it universally accessible',
            'microsoft': 'empower every person and organization on the planet to achieve more'
        }
        
        return company_values.get(company.lower(), 'drive business growth through exceptional user experiences')
    
    def _generate_technical_expertise(self, content_module: Dict[str, Any]) -> str:
        """Generate technical expertise section"""
        expertise = content_module['technical_expertise']
        
        # Create three-column layout
        latex_content = """\\begin{tabular}{p{0.32\\textwidth} p{0.32\\textwidth} p{0.32\\textwidth}}
\\textbf{Design \\& Tools} & \\textbf{Methodologies} & \\textbf{Specialized Skills} \\\\
\\small
\\begin{itemize}[leftmargin=*, nosep]"""
        
        # Add design tools
        for tool in expertise['design_tools'][:5]:  # Top 5 tools
            latex_content += f"\n    \\item {tool}"
        
        latex_content += """
\\end{itemize} &
\\small
\\begin{itemize}[leftmargin=*, nosep]"""
        
        # Add methodologies
        for method in expertise['methodologies'][:5]:  # Top 5 methodologies
            latex_content += f"\n    \\item {method}"
        
        latex_content += """
\\end{itemize} &
\\small
\\begin{itemize}[leftmargin=*, nosep]"""
        
        # Add specialized skills
        for skill in expertise['specialized_skills'][:5]:  # Top 5 skills
            latex_content += f"\n    \\item {skill}"
        
        latex_content += """
\\end{itemize}
\\end{tabular}"""
        
        return latex_content
    
    def _customize_experience_section(self, 
                                    content_module: Dict[str, Any],
                                    experience_level: str, 
                                    company: str,
                                    position: str) -> str:
        """Customize experience section with role-appropriate achievements"""
        # For now, return the existing experience section
        # In a full implementation, this would dynamically generate experience
        # based on the content module templates
        
        return """\\begin{itemize}[leftmargin=0.15in, label={}]

\\resumeSubheading
{Senior Product Designer - Enterprise Applications}{LandNest Homes \\& Properties}
{Remote}{Jan 2024 - Present}
\\begin{itemize}
    \\resumeItem{Enterprise Tool Design}{Architected Partner Platform and internal tools serving 1,000+ users, reducing onboarding time by 85\\% through intuitive self-service workflows}
    \\resumeItem{Accessibility Leadership}{Implemented WCAG 2.1 AA standards across all designs, achieving 100\\% compliance for enterprise applications}
    \\resumeItem{Design System Excellence}{Built comprehensive component library with 50+ reusable components, accelerating development by 30\\%}
    \\resumeItem{Cross-functional Collaboration}{Partnered with process engineering and development teams to streamline back-office workflows, improving efficiency by 65\\%}
    \\resumeItem{Stakeholder Management}{Presented designs to C-suite executives and integrated feedback from Sales, Marketing, and Operations teams}
\\end{itemize}

\\resumeSubheading
{Lead Product Designer - Fintech Platform}{Reeple.ai}
{Remote}{Mar 2023 - Dec 2023}
\\begin{itemize}
    \\resumeItem{Financial Services Design}{Led UX/UI design for AI-powered fintech platform serving 100K+ users, achieving 95\\% satisfaction score}
    \\resumeItem{Internal Tools Innovation}{Designed admin dashboards and support tools that reduced customer service response time by 40\\%}
    \\resumeItem{Data-Driven Design}{Conducted usability testing and A/B testing, iterating designs based on quantitative insights}
    \\resumeItem{Responsive Excellence}{Created responsive web applications optimized for desktop, tablet, and mobile experiences}
\\end{itemize}

\\end{itemize}"""
    
    def _generate_key_achievements(self, content_module: Dict[str, Any]) -> str:
        """Generate key achievements section"""
        return """\\begin{itemize}[leftmargin=0.15in, label=$\\bullet$]
    \\item \\textbf{Enterprise Design Systems:} Built 3 scalable design systems used by 50+ developers, ensuring consistency across enterprise applications
    \\item \\textbf{Accessibility Excellence:} Achieved WCAG 2.1 AA compliance across all products, making financial services accessible to diverse users
    \\item \\textbf{User Research Impact:} Conducted 200+ user interviews and usability tests, consistently achieving 90\\%+ satisfaction scores
    \\item \\textbf{Process Optimization:} Streamlined workflows for back-office tools, reducing operational costs by 40\\% across multiple organizations
    \\item \\textbf{Cross-functional Leadership:} Successfully managed stakeholder relationships at all levels, from developers to C-suite executives
\\end{itemize}"""
    
    def _get_education_section(self) -> str:
        """Get education section"""
        return """\\textbf{3D Visual Effects Certificate} \\hfill Humber College, Toronto | 2023 - 2024 \\\\
\\textbf{Master of Business Administration (MBA)} \\hfill Lagos State University | 2021 - 2024 \\\\
\\textbf{Bachelor of Arts - English Language} \\hfill Obafemi Awolowo University | 2013 - 2017 \\\\
\\textbf{Google UX Design Professional Certificate} \\hfill 2022"""
    
    def _apply_keyword_optimizations(self, 
                                   job_config: Dict[str, Any], 
                                   optimization_results: Dict[str, Any]) -> Dict[str, Any]:
        """Apply keyword optimizations to job config"""
        # Extract missing and underused keywords
        missing_keywords = optimization_results['optimization_analysis']['missing_keywords']
        underused_keywords = optimization_results['optimization_analysis']['underused_keywords']
        
        # Priority keywords to integrate
        priority_keywords = (missing_keywords + underused_keywords)[:5]
        
        # Update professional summary with priority keywords
        if priority_keywords:
            current_summary = job_config['template_vars']['professional_summary']
            
            # Simple integration - append key skills
            keyword_phrase = f" Specialized in {', '.join(priority_keywords[:3])} with expertise in {', '.join(priority_keywords[3:5]) if len(priority_keywords) > 3 else 'emerging technologies'}."
            job_config['template_vars']['professional_summary'] = current_summary + keyword_phrase
        
        return job_config
    
    def _generate_analysis_report(self, 
                                job_config: Dict[str, Any],
                                optimization_results: Dict[str, Any],
                                ats_results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive analysis report"""
        
        report = {
            'generation_timestamp': datetime.now().isoformat(),
            'job_info': job_config['job_info'],
            'ats_compliance': {
                'score': ats_results['overall_score'],
                'critical_issues': len(ats_results['critical_issues']),
                'warnings': len(ats_results['warnings']),
                'status': 'PASS' if ats_results['overall_score'] >= 80 else 'NEEDS_IMPROVEMENT'
            },
            'recommendations': [],
            'next_steps': []
        }
        
        if optimization_results:
            report['keyword_optimization'] = {
                'score': optimization_results['optimization_analysis']['optimization_score'],
                'missing_keywords': optimization_results['optimization_analysis']['missing_keywords'][:5],
                'recommendations': optimization_results['optimization_analysis']['recommendations'][:3]
            }
        
        # Generate overall recommendations
        if ats_results['overall_score'] < 80:
            report['recommendations'].append("🚨 Improve ATS compliance before submitting")
        
        if optimization_results and optimization_results['optimization_analysis']['optimization_score'] < 70:
            report['recommendations'].append("🔍 Integrate more job-specific keywords")
        
        report['recommendations'].extend([
            "✅ Review generated resume for accuracy and personalization",
            "📄 Test resume with Jobscan or similar ATS checking tools",
            "💼 Customize cover letter using same keyword strategy"
        ])
        
        report['next_steps'] = [
            "Save resume in both LaTeX and PDF formats",
            "Update LinkedIn profile with consistent messaging", 
            "Prepare for interviews by reviewing highlighted achievements",
            "Track application response rates to measure effectiveness"
        ]
        
        return report
    
    def _save_analysis_report(self, job_folder: Path, analysis_report: Dict[str, Any]):
        """Save analysis report to job folder"""
        report_path = job_folder / "resume_analysis.json"
        
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(analysis_report, f, indent=2, default=str)
        
        # Also create a markdown summary
        md_path = job_folder / "README.md"
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(self._generate_markdown_summary(analysis_report))
    
    def _generate_markdown_summary(self, analysis_report: Dict[str, Any]) -> str:
        """Generate markdown summary of the resume generation process"""
        company = analysis_report['job_info']['company']
        position = analysis_report['job_info']['position']
        
        md_content = f"""# Resume Generation Summary

**Company:** {company}  
**Position:** {position}  
**Generated:** {analysis_report['generation_timestamp'][:10]}

## Results Overview

### ATS Compliance Score: {analysis_report['ats_compliance']['score']}%
- Status: {analysis_report['ats_compliance']['status']}
- Critical Issues: {analysis_report['ats_compliance']['critical_issues']}
- Warnings: {analysis_report['ats_compliance']['warnings']}

### Recommendations

"""
        
        for rec in analysis_report['recommendations']:
            md_content += f"- {rec}\n"
        
        md_content += """
### Next Steps

"""
        
        for step in analysis_report['next_steps']:
            md_content += f"1. {step}\n"
        
        md_content += f"""
### Files Generated

- `documents/{analysis_report['job_info']['applicant_name'].replace(' ', '_')}_{company}_Resume.tex` - LaTeX source
- `documents/{analysis_report['job_info']['applicant_name'].replace(' ', '_')}_{company}_Resume.pdf` - PDF resume  
- `resume_analysis.json` - Detailed analysis results
- `job_info.json` - Job application tracking information

---
*Generated by Intelligent Resume Builder*
"""
        
        return md_content

def main():
    """CLI interface for intelligent resume builder"""
    parser = argparse.ArgumentParser(description='Build optimized resumes for specific job applications')
    parser.add_argument('--company', required=True, help='Target company name')
    parser.add_argument('--position', required=True, help='Target position title')
    parser.add_argument('--job-description', help='Path to job description file')
    parser.add_argument('--role-type', default='ux_designer', 
                       choices=['ux_designer', 'ai_product_manager', 'product_manager'],
                       help='Role type for content optimization')
    parser.add_argument('--experience-level', default='senior',
                       choices=['junior', 'mid_level', 'senior'],
                       help='Experience level')
    parser.add_argument('--output-dir', help='Custom output directory')
    
    args = parser.parse_args()
    
    # Read job description if provided
    job_description = ""
    if args.job_description:
        with open(args.job_description, 'r', encoding='utf-8') as f:
            job_description = f.read()
    
    # Build smart resume
    builder = IntelligentResumeBuilder()
    results = builder.build_smart_resume(
        company=args.company,
        position=args.position,
        job_description=job_description,
        role_type=args.role_type,
        experience_level=args.experience_level
    )
    
    # Print results summary
    print(f"""
✅ Resume generation complete!

📁 Job Folder: {results['resume_paths']['job_folder']}
📄 PDF Resume: {results['resume_paths']['pdf']}
📋 ATS Score: {results['ats_results']['overall_score']}%

🎯 Top Recommendations:
""")
    
    for rec in results['analysis_report']['recommendations'][:3]:
        print(f"   {rec}")
    
    print(f"\n📊 Full analysis saved to: {results['resume_paths']['job_folder']}/resume_analysis.json")

if __name__ == "__main__":
    main()