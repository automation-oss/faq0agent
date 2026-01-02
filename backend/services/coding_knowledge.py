"""
Medical coding and modifier knowledge base for comprehensive answers.
This provides detailed context for medical coding questions when web search doesn't find specific content.
"""

CODING_KNOWLEDGE_BASE = {
    'modifier 25': {
        'name': 'Significant, Separately Identifiable E/M Service',
        'description': 'Modifier 25 indicates that an Evaluation & Management (E/M) service was provided on the same date as another procedure and was separate and distinct from that procedure.',
        'when_to_use': [
            'Patient comes in for office visit AND receives a procedure on the same day',
            'The E/M service is significant and separate from the procedure',
            'Different clinical problem addressed in the E/M vs the procedure',
            'Example: Patient visits for annual physical (99213) and has skin lesion removed (11400) same day'
        ],
        'example': '99213-25 + 11400 (Office visit with lesion removal)',
        'common_mistakes': [
            'Using 25 when E/M is just part of procedure (would be bundled)',
            'Using 25 for routine pre-operative visit (usually bundled)',
            'Forgetting to append 25 when billing separately identifiable E/M'
        ],
        'payer_specific': {
            'medicare': 'Medicare requires modifier 25 when E/M meets "significant, separately identifiable" criteria',
            'other': 'Some commercial payers may have different bundling rules - always verify with specific payer contracts'
        }
    },
    'modifier 26': {
        'name': 'Professional Component',
        'description': 'Modifier 26 is appended to a code to indicate only the professional (physician interpretation) component is being billed, not the technical component.',
        'when_to_use': [
            'Billing for physician interpretation only (not equipment/facility)',
            'When technical component is billed separately',
            'Common with imaging, pathology, and diagnostic studies',
            'Example: Radiologist interprets CT scan (70553-26) taken elsewhere'
        ],
        'example': '70553-26 (CT head - professional component only)',
        'paired_with': 'Modifier TC (Technical Component) - 70553-TC for facility/equipment'
    },
    'modifier 59': {
        'name': 'Distinct Procedural Service',
        'description': 'Modifier 59 indicates that a service/procedure is distinct from other services normally bundled together.',
        'when_to_use': [
            'Two procedures normally bundled need to be reported separately',
            'Distinct anatomical sites or different sessions',
            'Different operative fields',
            'Example: Bilateral procedures on same date'
        ],
        'example': '25644-59 (Different knee procedure when already doing another knee procedure)',
        'alternatives': 'Consider X{E,S,X,P} modifiers as more specific alternatives'
    },
    'modifier 91': {
        'name': 'Repeat Clinical Diagnostic Laboratory Test',
        'description': 'Modifier 91 indicates a clinical lab test was repeated multiple times on the same date due to circumstances.',
        'when_to_use': [
            'Same lab test repeated multiple times same day',
            'Quality control testing',
            'Suspected error in previous result',
            'Medically necessary repeat during same patient encounter'
        ],
        'example': '80053-91 (Comprehensive metabolic panel repeated same day)',
        'important': 'Most payers now require modifier 91 - do NOT repeat the code without modifier'
    },
    'cpt code basics': {
        'overview': 'CPT (Current Procedural Terminology) codes describe medical services and procedures',
        'structure': '5-digit numeric codes (sometimes with modifiers)',
        'categories': {
            'E/M codes': '99201-99215 (office), 99232-99239 (hospital), 99291-99292 (critical care)',
            'Surgery codes': '10000-69999',
            'Radiology codes': '70000-79999',
            'Pathology/Lab': '80000-89999',
            'Medicine codes': '90000-99607'
        }
    },
    'modifier 76': {
        'name': 'Repeat Procedure by the Same Physician',
        'description': 'Modifier 76 indicates a procedure was repeated by the same physician on the same day for the same patient.',
        'when_to_use': [
            'Same procedure performed again on same date',
            'By the same physician',
            'For the same patient',
            'Example: Two separate dental procedures same day by same dentist'
        ],
        'example': '99214-76 (Second office visit by same provider same day)',
        'difference_from_91': 'Modifier 91 is for lab tests; Modifier 76 is for any procedure'
    },
    'modifier 77': {
        'name': 'Repeat Procedure by Different Physician',
        'description': 'Modifier 77 indicates a procedure was repeated on the same day but by a different physician.',
        'when_to_use': [
            'Same procedure performed again on same date',
            'By a different physician',
            'Example: Imaging interpreted by second radiologist'
        ],
        'example': '70553-77 (CT scan re-interpreted by different radiologist)'
    },
    'modifier 62': {
        'name': 'Two Surgeons',
        'description': 'Modifier 62 indicates two surgeons worked together as co-surgeons, each performing distinct parts of a procedure.',
        'when_to_use': [
            'Two surgeons perform same procedure together',
            'Each surgeon performs part of procedure',
            'Each bills with modifier 62',
            'Example: Complex spinal surgery requiring two specialists'
        ],
        'example': '63003-62 (Vertebral body debridement - two surgeons)',
        'billing': 'Both surgeons bill with 62; each gets percentage of fee (usually 50%)'
    },
    'modifier 66': {
        'name': 'Surgical Team',
        'description': 'Modifier 66 indicates a surgical procedure was performed by a team of surgeons.',
        'when_to_use': [
            'Complex procedure requires team of surgeons',
            'More than two surgeons involved',
            'Each surgeon bills with modifier 66'
        ],
        'example': '63004-66 (Complex vertebral body repair with surgical team)'
    },
    'modifier tc': {
        'name': 'Technical Component',
        'description': 'Modifier TC indicates billing for only the technical/facility component of a service (equipment, supplies, facility).',
        'when_to_use': [
            'Technical component billed separately from professional',
            'Facility bills for equipment/supplies',
            'Used with diagnostic tests and imaging',
            'Example: Facility bills for CT scan, radiologist bills separately for interpretation'
        ],
        'example': '70553-TC (CT head - technical component only)',
        'paired_with': 'Modifier PC/26 for Professional Component'
    },
    'modifier gp': {
        'name': 'Physical Therapy Procedure for Acute Post-Op Situation',
        'description': 'Modifier GP indicates PT was medically necessary immediately post-operation.',
        'when_to_use': [
            'Physical therapy performed post-operatively',
            'Essential to recovery from surgery',
            'Example: PT day of surgery for post-op mobility'
        ]
    },
    'coding audit red flags': {
        'common_audit_triggers': [
            'Modifier 25 without supporting documentation of separate E/M service',
            'Modifiers 76/77 without medical justification for repeat',
            'High volume of modifier 59 (may indicate unbundling)',
            'Modifiers 62/66 without matching claims from other surgeon',
            'Inconsistent use of modifiers (sometimes used, sometimes not for same scenarios)'
        ],
        'how_to_prevent': [
            'Document medical necessity in patient chart',
            'Ensure documentation supports code/modifier choice',
            'Code consistently - same scenario should use same codes/modifiers',
            'Train coders on payer-specific modifier policies',
            'Audit your own claims before submission'
        ]
    },
    'e/m codes (office visits)': {
        'overview': 'E/M codes (99201-99215) describe office visits based on complexity, history, exam, medical decision-making',
        'levels': {
            '99201': 'Straightforward problem, minimal exam',
            '99202': 'Low to moderate complexity',
            '99203': 'Moderate complexity',
            '99204': 'Moderate to high complexity, comprehensive exam',
            '99205': 'High complexity, comprehensive exam and extensive MDM'
        },
        'key_factors': [
            'History level: Problem focused, expanded, detailed, comprehensive',
            'Exam level: Problem focused, expanded, detailed, comprehensive',
            'Medical Decision Making (MDM): Number of diagnoses, complexity of data, risk'
        ],
        'common_mistake': 'Coding based on time alone - should be based on complexity and MDM'
    },
    'icd-10 vs cpt': {
        'overview': 'ICD-10 codes diagnoses; CPT codes describe services/procedures',
        'icd-10': {
            'definition': 'International Classification of Diseases - describes WHY service was done',
            'structure': 'Alphanumeric, hierarchical (A00 to Z99)',
            'examples': 'E11.9 (Type 2 diabetes without complications), I10 (Essential hypertension)'
        },
        'cpt': {
            'definition': 'Current Procedural Terminology - describes WHAT service was done',
            'structure': '5-digit numeric codes',
            'examples': '99213 (Office visit), 70553 (CT head)'
        },
        'relationship': 'You bill both: CPT for the service + ICD-10 for the reason'
    },
    'bundling': {
        'definition': 'When two services are normally considered part of the same service and only one code is reimbursed',
        'common_bundles': [
            'E/M service with preventive medicine code',
            'Procedure code includes pre and post-operative care',
            'Related lab tests done together'
        ],
        'when_to_unbundle': 'When services are distinct (different anatomical site, different problem, different session)',
        'why_modifiers_matter': 'Proper modifiers help override bundling rules when services are legitimately separate'
    },
    'documentation requirements': {
        'modifier 25': 'Must document that E/M service addresses different medical problem from procedure',
        'modifier 59': 'Document distinct anatomical site or different session/timing',
        'audit risk': 'Improper modifier use is common audit trigger - documentation must support code choice'
    }
}

def get_coding_knowledge(topic: str) -> dict:
    """Get coding knowledge by topic."""
    topic_lower = topic.lower()
    
    # Direct lookup
    if topic_lower in CODING_KNOWLEDGE_BASE:
        return CODING_KNOWLEDGE_BASE[topic_lower]
    
    # Keyword search
    for key, value in CODING_KNOWLEDGE_BASE.items():
        if topic_lower in key or any(topic_lower in str(v).lower() for v in str(value).split()):
            return value
    
    return None


def format_coding_knowledge(knowledge: dict) -> str:
    """Format coding knowledge for display."""
    if not knowledge:
        return ""
    
    output = []
    
    if 'name' in knowledge:
        output.append(f"**{knowledge['name']}**")
    
    if 'description' in knowledge:
        output.append(f"\n{knowledge['description']}")
    
    if 'when_to_use' in knowledge:
        output.append("\n**When to Use:**")
        for item in knowledge['when_to_use']:
            output.append(f"• {item}")
    
    if 'example' in knowledge:
        output.append(f"\n**Example:** {knowledge['example']}")
    
    if 'common_mistakes' in knowledge:
        output.append("\n**Common Mistakes to Avoid:**")
        for mistake in knowledge['common_mistakes']:
            output.append(f"• {mistake}")
    
    if 'paired_with' in knowledge:
        output.append(f"\n**Usually Paired With:** {knowledge['paired_with']}")
    
    if 'important' in knowledge:
        output.append(f"\n⚠️ **Important:** {knowledge['important']}")
    
    return "\n".join(output)
