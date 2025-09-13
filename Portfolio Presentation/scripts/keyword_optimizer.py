#!/usr/bin/env python3
"""
Keyword Optimization Engine
Analyzes job descriptions and optimizes resume content for ATS compatibility
"""

import re
import json
from typing import Dict, List, Tuple, Set
from collections import Counter
from pathlib import Path
import spacy
from textstat import flesch_reading_ease

class KeywordOptimizer:
    def __init__(self):
        # Industry-specific keyword databases
        self.ux_keywords = {
            'core_skills': [
                'user experience', 'user research', 'usability testing', 'user interface',
                'wireframing', 'prototyping', 'user journey', 'information architecture',
                'interaction design', 'visual design', 'design thinking', 'user-centered design',
                'accessibility', 'wcag', 'inclusive design'
            ],
            'tools': [
                'figma', 'sketch', 'adobe xd', 'invision', 'principle', 'framer',
                'miro', 'whimsical', 'zeplin', 'abstract', 'marvel', 'axure'
            ],
            'methods': [
                'design sprints', 'a/b testing', 'user interviews', 'surveys',
                'card sorting', 'tree testing', 'heat mapping', 'analytics',
                'persona development', 'journey mapping', 'empathy mapping'
            ],
            'business_impact': [
                'conversion rate', 'user engagement', 'task completion', 'bounce rate',
                'user satisfaction', 'retention rate', 'roi', 'revenue growth'
            ]
        }
        
        self.pm_keywords = {
            'core_skills': [
                'product management', 'product strategy', 'roadmap planning',
                'stakeholder management', 'cross-functional collaboration',
                'agile', 'scrum', 'lean startup', 'product development'
            ],
            'ai_specific': [
                'machine learning', 'artificial intelligence', 'llm', 'nlp',
                'pytorch', 'tensorflow', 'sagemaker', 'model training',
                'prompt engineering', 'fine-tuning', 'vector databases'
            ],
            'analytics': [
                'data analysis', 'sql', 'python', 'metrics', 'kpis',
                'a/b testing', 'statistical analysis', 'business intelligence'
            ],
            'business_impact': [
                'revenue growth', 'cost reduction', 'efficiency gains',
                'user acquisition', 'market share', 'scalability'
            ]
        }
        
        # Common industry terms that should be included
        self.universal_keywords = [
            'collaboration', 'leadership', 'innovation', 'problem-solving',
            'strategic thinking', 'communication', 'project management'
        ]
        
        try:
            self.nlp = spacy.load('en_core_web_sm')
        except OSError:
            print("Warning: spaCy model not found. Install with: python -m spacy download en_core_web_sm")
            self.nlp = None
    
    def extract_keywords_from_job_description(self, job_text: str) -> Dict[str, List[str]]:
        """Extract and categorize keywords from job description"""
        # Clean and normalize text
        cleaned_text = self._clean_text(job_text.lower())
        
        # Extract different types of keywords
        extracted = {
            'required_skills': [],
            'preferred_skills': [],
            'tools_technologies': [],
            'methodologies': [],
            'business_metrics': [],
            'certifications': [],
            'education': []
        }
        
        # Define patterns for different sections
        patterns = {
            'required': r'(?:required|must have|essential)[\s\S]*?(?=preferred|nice to have|qualifications|responsibilities|$)',
            'preferred': r'(?:preferred|nice to have|bonus)[\s\S]*?(?=required|responsibilities|qualifications|$)',
            'tools': r'(?:tools|technologies|software|platforms)[\s\S]*?(?=experience|responsibilities|$)',
        }
        
        # Extract by sections
        for category, pattern in patterns.items():
            match = re.search(pattern, cleaned_text, re.IGNORECASE)
            if match:
                section_text = match.group()
                if category == 'required':
                    extracted['required_skills'] = self._extract_skills_from_text(section_text)
                elif category == 'preferred':
                    extracted['preferred_skills'] = self._extract_skills_from_text(section_text)
                elif category == 'tools':
                    extracted['tools_technologies'] = self._extract_tools_from_text(section_text)
        
        # Extract years of experience
        experience_matches = re.findall(r'(\d+)\+?\s*years?\s+(?:of\s+)?experience', cleaned_text)
        extracted['experience_years'] = [int(match) for match in experience_matches]
        
        # Extract degree requirements
        degree_matches = re.findall(r'(bachelor|master|phd|doctorate).*?degree', cleaned_text)
        extracted['education'] = degree_matches
        
        return extracted
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        # Remove special characters but keep important punctuation
        text = re.sub(r'[^\w\s\-\+\(\)\/\.]', ' ', text)
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    def _extract_skills_from_text(self, text: str) -> List[str]:
        """Extract skills from text using NLP and keyword matching"""
        skills = []
        
        # Check against known skill databases
        for category in [self.ux_keywords, self.pm_keywords]:
            for skill_type, skill_list in category.items():
                for skill in skill_list:
                    if skill.lower() in text.lower():
                        skills.append(skill)
        
        # Use spaCy for entity recognition if available
        if self.nlp:
            doc = self.nlp(text)
            for ent in doc.ents:
                if ent.label_ in ['ORG', 'PRODUCT', 'GPE']:  # Organizations, products, places
                    skills.append(ent.text.lower())
        
        return list(set(skills))  # Remove duplicates
    
    def _extract_tools_from_text(self, text: str) -> List[str]:
        """Extract tools and technologies from text"""
        tools = []
        
        # Common tool patterns
        tool_patterns = [
            r'\b(?:figma|sketch|adobe\s+xd|invision|framer|principle)\b',
            r'\b(?:python|sql|r|javascript|react|angular|vue)\b',
            r'\b(?:aws|azure|gcp|kubernetes|docker)\b',
            r'\b(?:jira|confluence|slack|teams|notion)\b'
        ]
        
        for pattern in tool_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            tools.extend([match.lower() for match in matches])
        
        return list(set(tools))
    
    def analyze_keyword_density(self, resume_text: str, target_keywords: List[str]) -> Dict[str, float]:
        """Analyze keyword density in resume text"""
        cleaned_resume = self._clean_text(resume_text.lower())
        word_count = len(cleaned_resume.split())
        
        density_analysis = {}
        for keyword in target_keywords:
            count = len(re.findall(r'\b' + re.escape(keyword.lower()) + r'\b', cleaned_resume))
            density = (count / word_count) * 100 if word_count > 0 else 0
            density_analysis[keyword] = {
                'count': count,
                'density': round(density, 2),
                'optimal_range': (0.5, 2.5),  # 0.5% to 2.5% is generally good
                'status': self._evaluate_density(density)
            }
        
        return density_analysis
    
    def _evaluate_density(self, density: float) -> str:
        """Evaluate if keyword density is optimal"""
        if density == 0:
            return 'missing'
        elif density < 0.5:
            return 'low'
        elif 0.5 <= density <= 2.5:
            return 'optimal'
        elif 2.5 < density <= 4.0:
            return 'high'
        else:
            return 'excessive'
    
    def suggest_optimizations(self, resume_text: str, job_keywords: Dict[str, List[str]]) -> Dict[str, any]:
        """Suggest resume optimizations based on job keywords"""
        suggestions = {
            'missing_keywords': [],
            'underused_keywords': [],
            'overused_keywords': [],
            'optimization_score': 0,
            'recommendations': []
        }
        
        # Combine all job keywords
        all_keywords = []
        for category, keywords in job_keywords.items():
            if isinstance(keywords, list):
                all_keywords.extend(keywords)
        
        # Analyze current keyword usage
        density_analysis = self.analyze_keyword_density(resume_text, all_keywords)
        
        for keyword, analysis in density_analysis.items():
            if analysis['status'] == 'missing':
                suggestions['missing_keywords'].append(keyword)
            elif analysis['status'] == 'low':
                suggestions['underused_keywords'].append(keyword)
            elif analysis['status'] in ['high', 'excessive']:
                suggestions['overused_keywords'].append(keyword)
        
        # Calculate optimization score
        total_keywords = len(all_keywords)
        optimal_keywords = len([k for k, v in density_analysis.items() if v['status'] == 'optimal'])
        suggestions['optimization_score'] = round((optimal_keywords / total_keywords) * 100, 1) if total_keywords > 0 else 0
        
        # Generate recommendations
        suggestions['recommendations'] = self._generate_recommendations(suggestions)
        
        return suggestions
    
    def _generate_recommendations(self, suggestions: Dict) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        if suggestions['missing_keywords']:
            recommendations.append(f"Add these missing keywords: {', '.join(suggestions['missing_keywords'][:5])}")
        
        if suggestions['underused_keywords']:
            recommendations.append(f"Use these keywords more frequently (2-3 times): {', '.join(suggestions['underused_keywords'][:3])}")
        
        if suggestions['overused_keywords']:
            recommendations.append(f"Reduce usage of these overused keywords: {', '.join(suggestions['overused_keywords'][:3])}")
        
        if suggestions['optimization_score'] < 70:
            recommendations.append("Consider restructuring content to better align with job requirements")
        
        recommendations.append("Use Action→Outcome→Metric format for all bullet points")
        recommendations.append("Include exact job title in resume headline for 10.6x higher interview rate")
        
        return recommendations
    
    def optimize_resume_content(self, resume_text: str, job_description: str, role_type: str = 'ux') -> Dict[str, any]:
        """Complete optimization workflow"""
        # Extract keywords from job description
        job_keywords = self.extract_keywords_from_job_description(job_description)
        
        # Analyze current resume
        optimization_analysis = self.suggest_optimizations(resume_text, job_keywords)
        
        # Generate role-specific suggestions
        role_keywords = self.ux_keywords if role_type == 'ux' else self.pm_keywords
        
        return {
            'job_keywords': job_keywords,
            'optimization_analysis': optimization_analysis,
            'role_specific_keywords': role_keywords,
            'ats_compliance_score': optimization_analysis['optimization_score'],
            'readability_score': flesch_reading_ease(resume_text) if resume_text else 0
        }

def main():
    """CLI interface for keyword optimization"""
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python keyword_optimizer.py <resume_file> <job_description_file> [role_type]")
        sys.exit(1)
    
    resume_path = Path(sys.argv[1])
    job_desc_path = Path(sys.argv[2])
    role_type = sys.argv[3] if len(sys.argv) > 3 else 'ux'
    
    if not resume_path.exists() or not job_desc_path.exists():
        print("Error: File not found")
        sys.exit(1)
    
    with open(resume_path, 'r', encoding='utf-8') as f:
        resume_text = f.read()
    
    with open(job_desc_path, 'r', encoding='utf-8') as f:
        job_description = f.read()
    
    optimizer = KeywordOptimizer()
    results = optimizer.optimize_resume_content(resume_text, job_description, role_type)
    
    print(json.dumps(results, indent=2, default=str))

if __name__ == "__main__":
    main()