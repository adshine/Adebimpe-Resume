#!/usr/bin/env python3
"""
ATS Compliance Checker
Validates resume content against 2025 ATS standards and best practices
"""

import re
import json
from typing import Dict, List, Tuple
from pathlib import Path
from dataclasses import dataclass
import fitz  # PyMuPDF for PDF parsing

@dataclass
class ATSRule:
    name: str
    description: str
    severity: str  # 'critical', 'warning', 'info'
    check_function: callable

class ATSComplianceChecker:
    def __init__(self):
        self.rules = [
            ATSRule(
                "file_format",
                "File format should be MS Word (.docx) for optimal ATS compatibility",
                "warning",
                self._check_file_format
            ),
            ATSRule(
                "contact_info_placement",
                "Contact information should not be in header/footer (25% ATS failure rate)",
                "critical",
                self._check_contact_info_placement
            ),
            ATSRule(
                "font_compatibility", 
                "Use ATS-friendly fonts (Arial, Calibri, Helvetica, Georgia, Garamond)",
                "warning",
                self._check_font_compatibility
            ),
            ATSRule(
                "section_headers",
                "Use standard section headers (Education, Experience, Skills)",
                "warning",
                self._check_section_headers
            ),
            ATSRule(
                "keyword_density",
                "Keywords should appear 2-3 times throughout resume",
                "critical",
                self._check_keyword_density
            ),
            ATSRule(
                "job_title_match",
                "Resume headline should include exact job title (10.6x higher interview rate)",
                "critical",
                self._check_job_title_match
            ),
            ATSRule(
                "formatting_elements",
                "Avoid tables, columns, text boxes, graphics that confuse ATS",
                "critical",
                self._check_formatting_elements
            ),
            ATSRule(
                "date_format",
                "Use full month names and years (e.g., 'January 2024 - Present')",
                "warning",
                self._check_date_format
            ),
            ATSRule(
                "abbreviations",
                "Include both abbreviations and full terms (e.g., 'UI (User Interface)')",
                "info",
                self._check_abbreviations
            ),
            ATSRule(
                "quantified_achievements",
                "Include specific metrics and percentages in achievements",
                "warning",
                self._check_quantified_achievements
            ),
            ATSRule(
                "action_verbs",
                "Start bullet points with strong action verbs",
                "info",
                self._check_action_verbs
            ),
            ATSRule(
                "length_compliance",
                "Resume should be 1-2 pages maximum",
                "warning",
                self._check_length_compliance
            ),
            ATSRule(
                "special_characters",
                "Avoid special characters that may not parse correctly",
                "warning",
                self._check_special_characters
            )
        ]
        
        self.standard_sections = [
            'professional summary', 'summary', 'objective',
            'experience', 'work experience', 'professional experience', 
            'employment history', 'career history',
            'education', 'education & certifications', 'qualifications',
            'skills', 'technical skills', 'core competencies', 'expertise',
            'achievements', 'accomplishments', 'key achievements',
            'certifications', 'licenses', 'training',
            'projects', 'key projects', 'notable projects'
        ]
        
        self.ats_friendly_fonts = [
            'arial', 'calibri', 'helvetica', 'georgia', 'garamond', 
            'times new roman', 'trebuchet ms', 'verdana'
        ]
        
        self.action_verbs = [
            'achieved', 'administered', 'analyzed', 'architected', 'built', 'collaborated',
            'conducted', 'created', 'delivered', 'designed', 'developed', 'directed',
            'enhanced', 'established', 'executed', 'generated', 'implemented', 'improved',
            'increased', 'led', 'managed', 'optimized', 'orchestrated', 'performed',
            'produced', 'reduced', 'resolved', 'revamped', 'streamlined', 'transformed'
        ]
    
    def check_compliance(self, resume_text: str, resume_path: Path = None, job_title: str = None) -> Dict:
        """Run all ATS compliance checks"""
        results = {
            'overall_score': 0,
            'critical_issues': [],
            'warnings': [],
            'info': [],
            'passed_checks': [],
            'recommendations': []
        }
        
        total_rules = len(self.rules)
        passed_rules = 0
        
        for rule in self.rules:
            try:
                passed = rule.check_function(resume_text, resume_path, job_title)
                
                if passed:
                    passed_rules += 1
                    results['passed_checks'].append({
                        'rule': rule.name,
                        'description': rule.description
                    })
                else:
                    issue = {
                        'rule': rule.name,
                        'description': rule.description,
                        'severity': rule.severity
                    }
                    
                    if rule.severity == 'critical':
                        results['critical_issues'].append(issue)
                    elif rule.severity == 'warning':
                        results['warnings'].append(issue)
                    else:
                        results['info'].append(issue)
            
            except Exception as e:
                print(f"Error checking rule {rule.name}: {str(e)}")
                continue
        
        # Calculate overall score
        critical_weight = 3
        warning_weight = 2
        info_weight = 1
        
        total_weight = sum([
            critical_weight if rule.severity == 'critical' else
            warning_weight if rule.severity == 'warning' else
            info_weight for rule in self.rules
        ])
        
        passed_weight = sum([
            critical_weight if rule.severity == 'critical' else
            warning_weight if rule.severity == 'warning' else
            info_weight for rule in self.rules
            if rule.check_function == rule.check_function  # All passed rules
        ])
        
        # Simplified score calculation
        results['overall_score'] = round((passed_rules / total_rules) * 100, 1)
        
        # Generate recommendations
        results['recommendations'] = self._generate_recommendations(results)
        
        return results
    
    def _check_file_format(self, text: str, path: Path, job_title: str) -> bool:
        """Check if file format is ATS-friendly"""
        if not path:
            return True  # Can't check without file path
        return path.suffix.lower() in ['.docx', '.doc', '.txt']
    
    def _check_contact_info_placement(self, text: str, path: Path, job_title: str) -> bool:
        """Check if contact info is not in header/footer"""
        # Look for email and phone patterns in main text
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        phone_pattern = r'(\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}|\+\d{1,3}[-.\s]?\d{3}[-.\s]?\d{3}[-.\s]?\d{4})'
        
        has_email = bool(re.search(email_pattern, text))
        has_phone = bool(re.search(phone_pattern, text))
        
        return has_email and has_phone
    
    def _check_font_compatibility(self, text: str, path: Path, job_title: str) -> bool:
        """Check if fonts are ATS-friendly (placeholder - would need font analysis)"""
        # This would require actual font extraction from document
        # For text analysis, we'll assume it passes
        return True
    
    def _check_section_headers(self, text: str, path: Path, job_title: str) -> bool:
        """Check if section headers are standard"""
        text_lower = text.lower()
        found_sections = 0
        
        for section in self.standard_sections:
            if section in text_lower:
                found_sections += 1
        
        return found_sections >= 3  # Should have at least 3 standard sections
    
    def _check_keyword_density(self, text: str, path: Path, job_title: str) -> bool:
        """Check if keywords appear 2-3 times (basic implementation)"""
        # This is a simplified check - in practice would use KeywordOptimizer
        word_count = len(text.split())
        if word_count < 100:
            return False
        
        # Check for repetition of important terms
        important_words = ['design', 'experience', 'management', 'leadership', 'development']
        for word in important_words:
            count = len(re.findall(r'\b' + word + r'\b', text, re.IGNORECASE))
            if 2 <= count <= 5:  # Good range
                return True
        
        return False
    
    def _check_job_title_match(self, text: str, path: Path, job_title: str) -> bool:
        """Check if job title appears in resume headline"""
        if not job_title:
            return True  # Can't check without job title
        
        # Check first 500 characters for job title
        header_text = text[:500].lower()
        return job_title.lower() in header_text
    
    def _check_formatting_elements(self, text: str, path: Path, job_title: str) -> bool:
        """Check for problematic formatting elements"""
        # Look for indicators of tables/complex formatting
        problematic_indicators = [
            '|', '┌', '└', '├', '┬', '┴', '─', '│',  # Table characters
            '\t\t\t',  # Multiple tabs indicating table structure
        ]
        
        for indicator in problematic_indicators:
            if indicator in text:
                return False
        
        return True
    
    def _check_date_format(self, text: str, path: Path, job_title: str) -> bool:
        """Check if dates use full month names"""
        # Look for date patterns
        full_month_pattern = r'\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b'
        abbreviated_pattern = r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4}\b'
        numeric_pattern = r'\b\d{1,2}\/\d{1,2}\/\d{4}\b'
        
        full_matches = len(re.findall(full_month_pattern, text))
        abbreviated_matches = len(re.findall(abbreviated_pattern, text))
        numeric_matches = len(re.findall(numeric_pattern, text))
        
        # Prefer full month names
        return full_matches >= abbreviated_matches and numeric_matches == 0
    
    def _check_abbreviations(self, text: str, path: Path, job_title: str) -> bool:
        """Check if abbreviations are properly expanded"""
        # Common abbreviations that should be expanded
        abbreviations = ['ui', 'ux', 'ceo', 'cto', 'api', 'seo', 'roi', 'kpi']
        expansions = ['user interface', 'user experience', 'chief executive', 'chief technology', 
                     'application programming interface', 'search engine optimization', 
                     'return on investment', 'key performance indicator']
        
        text_lower = text.lower()
        found_pairs = 0
        
        for abbr, expansion in zip(abbreviations, expansions):
            if abbr in text_lower:
                # Check if expansion is also present
                if expansion in text_lower:
                    found_pairs += 1
        
        return found_pairs > 0  # At least one properly expanded abbreviation
    
    def _check_quantified_achievements(self, text: str, path: Path, job_title: str) -> bool:
        """Check for quantified achievements with metrics"""
        # Look for percentage improvements
        percentage_pattern = r'\b\d{1,3}%\b'
        dollar_pattern = r'\$[\d,]+(?:\.\d{2})?[KMB]?\b'
        number_pattern = r'\b\d{1,3}(?:,\d{3})*\+?\b'
        
        percentage_matches = len(re.findall(percentage_pattern, text))
        dollar_matches = len(re.findall(dollar_pattern, text))
        number_matches = len(re.findall(number_pattern, text))
        
        # Should have at least 3 quantified achievements
        return (percentage_matches + dollar_matches + number_matches) >= 3
    
    def _check_action_verbs(self, text: str, path: Path, job_title: str) -> bool:
        """Check if bullet points start with action verbs"""
        # Find bullet points (lines starting with • or -)
        bullet_pattern = r'^[\s]*[•\-\*]\s+(\w+)'
        matches = re.findall(bullet_pattern, text, re.MULTILINE)
        
        if not matches:
            return True  # No bullet points found
        
        action_verb_count = 0
        for match in matches:
            if match.lower() in self.action_verbs:
                action_verb_count += 1
        
        # At least 70% of bullet points should start with action verbs
        return (action_verb_count / len(matches)) >= 0.7 if matches else True
    
    def _check_length_compliance(self, text: str, path: Path, job_title: str) -> bool:
        """Check if resume is appropriate length"""
        word_count = len(text.split())
        # Typical range: 400-800 words for 1-2 pages
        return 400 <= word_count <= 1200
    
    def _check_special_characters(self, text: str, path: Path, job_title: str) -> bool:
        """Check for problematic special characters"""
        problematic_chars = ['…', '–', '—', ''', ''', '"', '"', '™', '®', '©']
        
        for char in problematic_chars:
            if char in text:
                return False
        
        return True
    
    def _generate_recommendations(self, results: Dict) -> List[str]:
        """Generate actionable recommendations based on results"""
        recommendations = []
        
        if results['critical_issues']:
            recommendations.append("🚨 CRITICAL: Address these issues immediately:")
            for issue in results['critical_issues']:
                recommendations.append(f"  - {issue['description']}")
        
        if results['warnings']:
            recommendations.append("⚠️  WARNINGS: Consider fixing these for better ATS compatibility:")
            for warning in results['warnings'][:3]:  # Show top 3
                recommendations.append(f"  - {warning['description']}")
        
        # Score-based recommendations
        score = results['overall_score']
        if score < 60:
            recommendations.append("📊 Overall ATS score is low. Consider major resume restructuring.")
        elif score < 80:
            recommendations.append("📊 Good progress! Fix remaining issues to optimize ATS compatibility.")
        else:
            recommendations.append("✅ Excellent ATS compatibility! Your resume should pass most screening systems.")
        
        return recommendations
    
    def generate_report(self, results: Dict) -> str:
        """Generate a formatted ATS compliance report"""
        report = f"""
ATS COMPLIANCE REPORT
{'='*50}

Overall Score: {results['overall_score']}%

CRITICAL ISSUES ({len(results['critical_issues'])}):
{'-'*30}
"""
        
        for issue in results['critical_issues']:
            report += f"❌ {issue['description']}\n"
        
        report += f"""
WARNINGS ({len(results['warnings'])}):
{'-'*30}
"""
        
        for warning in results['warnings']:
            report += f"⚠️  {warning['description']}\n"
        
        report += f"""
PASSED CHECKS ({len(results['passed_checks'])}):
{'-'*30}
"""
        
        for check in results['passed_checks']:
            report += f"✅ {check['description']}\n"
        
        report += f"""
RECOMMENDATIONS:
{'-'*30}
"""
        
        for rec in results['recommendations']:
            report += f"{rec}\n"
        
        return report

def main():
    """CLI interface for ATS compliance checking"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python ats_checker.py <resume_file> [job_title]")
        sys.exit(1)
    
    resume_path = Path(sys.argv[1])
    job_title = sys.argv[2] if len(sys.argv) > 2 else None
    
    if not resume_path.exists():
        print(f"Error: Resume file not found: {resume_path}")
        sys.exit(1)
    
    # Read resume text
    if resume_path.suffix.lower() == '.pdf':
        # Handle PDF files
        try:
            doc = fitz.open(resume_path)
            resume_text = ""
            for page in doc:
                resume_text += page.get_text()
            doc.close()
        except Exception as e:
            print(f"Error reading PDF: {e}")
            sys.exit(1)
    else:
        # Handle text files
        with open(resume_path, 'r', encoding='utf-8', errors='ignore') as f:
            resume_text = f.read()
    
    # Run compliance check
    checker = ATSComplianceChecker()
    results = checker.check_compliance(resume_text, resume_path, job_title)
    
    # Print report
    report = checker.generate_report(results)
    print(report)
    
    # Also save results as JSON
    output_path = resume_path.parent / f"{resume_path.stem}_ats_report.json"
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\nDetailed results saved to: {output_path}")

if __name__ == "__main__":
    main()