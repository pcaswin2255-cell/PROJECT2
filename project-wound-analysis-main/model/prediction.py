import numpy as np

def predict_healing_time(features):
    """
    Predict wound healing time based on extracted features.
    Returns healing time in days and confidence score.
    """
    try:
        # Extract numeric values from feature strings for simple prediction
        # This is a placeholder model - in production, you'd use a trained ML model
        
        # Simple heuristic-based prediction
        healing_time = 14  # Default 2 weeks
        confidence = 0.75
        
        # You can enhance this with actual feature-based calculations
        # For example, larger wounds take longer to heal
        # Different colors might indicate different healing stages
        
        return healing_time, confidence
    except Exception as e:
        raise Exception(f"Prediction failed: {str(e)}")

def analyze_wound_severity(features):
    """
    Analyze wound characteristics to determine severity level.
    Returns: 'mild', 'moderate', or 'severe'
    """
    try:
        # Extract size information
        size_str = features.get('size', '0.00 pixels')
        size_value = float(size_str.split()[0])
        
        # Extract color information for inflammation indicators
        color_str = features.get('color', 'RGB(0, 0, 0)')
        
        # Extract texture information (higher variance = more irregular)
        texture_str = features.get('texture', '0.00')
        texture_value = float(texture_str)
        
        # Determine severity based on characteristics
        if size_value < 5000 and texture_value < 500:
            return 'mild'
        elif size_value < 15000 and texture_value < 1500:
            return 'moderate'
        else:
            return 'severe'
    except:
        return 'moderate'  # Default to moderate if calculation fails

def suggest_medicines(features, healing_time):
    """
    Suggest personalized medicines based on wound analysis.
    Returns a list of recommended medicines with details.
    """
    try:
        wound_severity = analyze_wound_severity(features)
        
        # Define medicine recommendations based on wound severity
        medicines = {
            'mild': get_mild_wound_medicines(),
            'moderate': get_moderate_wound_medicines(),
            'severe': get_severe_wound_medicines()
        }
        
        return medicines.get(wound_severity, medicines['moderate'])
    except Exception as e:
        raise Exception(f"Medicine suggestion failed: {str(e)}")

def get_mild_wound_medicines():
    """Medicines for mild wounds (small, clean wounds)"""
    return {
        'wound_type': 'Mild Wound',
        'severity': 'Low Priority',
        'description': 'Small, clean wounds with minimal damage',
        'pain_level': 'Minimal to Mild',
        'analgesics': [
            {
                'name': 'Acetaminophen (Tylenol)',
                'type': 'Oral Analgesic',
                'dosage': '325-650mg every 4-6 hours',
                'frequency': 'As needed',
                'max_daily': '3000mg',
                'effectiveness': 'Moderate',
                'side_effects': 'Minimal, well-tolerated',
                'best_for': 'Mild pain relief without inflammation',
                'price_range': 'Low ($2-5)',
                'warnings': 'Do not exceed daily limit'
            },
            {
                'name': 'Topical Lidocaine Spray 2-5%',
                'type': 'Topical Anesthetic',
                'dosage': 'Spray on wound area',
                'frequency': 'Before dressing change',
                'duration': 'Relief for 30-60 minutes',
                'effectiveness': 'High for localized pain',
                'side_effects': 'None to minimal',
                'best_for': 'Pain during wound care',
                'price_range': 'Low ($4-8)',
                'warnings': 'Do not use in eyes'
            }
        ],
        'antibiotic': 'Neomycin Sulfate or Bacitracin',
        'wound_care': 'Saline solution and basic dressing',
        'healing_duration': '7-10 days'
    }

def get_moderate_wound_medicines():
    """Medicines for moderate wounds (medium size, some inflammation)"""
    return {
        'wound_type': 'Moderate Wound',
        'severity': 'Medium Priority',
        'description': 'Medium-sized wounds with some inflammation or infection risk',
        'pain_level': 'Mild to Moderate',
        'analgesics': [
            {
                'name': 'Ibuprofen (Advil, Motrin)',
                'type': 'Oral NSAID Analgesic',
                'dosage': '200-400mg every 4-6 hours',
                'frequency': 'Every 4-6 hours as needed',
                'max_daily': '1200-1600mg (without prescription)',
                'effectiveness': 'High',
                'side_effects': 'May cause stomach upset, take with food',
                'best_for': 'Pain with inflammation reduction',
                'price_range': 'Low ($3-7)',
                'warnings': 'Take with food, avoid if allergic to NSAIDs'
            },
            {
                'name': 'Naproxen (Aleve)',
                'type': 'Oral NSAID Analgesic',
                'dosage': '220mg every 8-12 hours',
                'frequency': 'Long-lasting, twice daily',
                'max_daily': '660mg (without prescription)',
                'effectiveness': 'High',
                'side_effects': 'Longer lasting, may cause stomach issues',
                'best_for': 'Sustained pain relief with inflammation',
                'price_range': 'Low ($4-8)',
                'warnings': 'Take with full glass of water'
            },
            {
                'name': 'Topical Diclofenac Gel',
                'type': 'Topical NSAID',
                'dosage': 'Apply directly to wound area',
                'frequency': '3-4 times daily',
                'duration': 'Local pain relief',
                'effectiveness': 'High for localized pain',
                'side_effects': 'Minimal, some skin irritation possible',
                'best_for': 'Localized pain without systemic effects',
                'price_range': 'Moderate ($8-15)',
                'warnings': 'Do not use on broken skin without guidance'
            }
        ],
        'antibiotic': 'Mupirocin 2% or Triple Antibiotic Ointment',
        'wound_care': 'Hydrogel dressings or Silver Alginate',
        'healing_duration': '10-14 days'
    }

def get_severe_wound_medicines():
    """Medicines for severe wounds (large, deep, infected)"""
    return {
        'wound_type': 'Severe Wound',
        'severity': 'High Priority',
        'description': 'Large, deep wounds with significant damage or signs of infection',
        'pain_level': 'Moderate to Severe',
        'analgesics': [
            {
                'name': 'Tramadol (Ultram)',
                'type': 'Opioid Analgesic (Prescription Required)',
                'dosage': '50-100mg every 4-6 hours',
                'frequency': 'Every 4-6 hours as needed',
                'max_daily': '400mg',
                'effectiveness': 'Very High',
                'side_effects': 'Drowsiness, dizziness, nausea, constipation',
                'best_for': 'Moderate to severe pain',
                'price_range': 'Moderate ($10-30 with insurance)',
                'warnings': 'Prescription only, risk of dependence, do not operate machinery'
            },
            {
                'name': 'Codeine + Acetaminophen (Tylenol #3)',
                'type': 'Opioid Combination (Prescription Required)',
                'dosage': '15-30mg codeine every 4-6 hours',
                'frequency': 'Every 4-6 hours as needed',
                'max_daily': '3000mg acetaminophen equivalent',
                'effectiveness': 'High',
                'side_effects': 'Drowsiness, constipation, dizziness',
                'best_for': 'Moderate pain when over-the-counter insufficient',
                'price_range': 'Moderate ($8-25 with insurance)',
                'warnings': 'Prescription only, may cause drowsiness'
            },
            {
                'name': 'Morphine',
                'type': 'Opioid Analgesic (Prescription Required)',
                'dosage': '10-30mg every 4 hours',
                'frequency': 'Every 4 hours as needed',
                'delivery': 'Oral, IV, or injected',
                'effectiveness': 'Very High',
                'side_effects': 'Strong side effects including drowsiness, nausea, constipation',
                'best_for': 'Severe pain in hospital/medical settings',
                'price_range': 'High (varies with insurance)',
                'warnings': 'Hospital use only, serious side effects, highly controlled'
            },
            {
                'name': 'Lidocaine Patch (5%)',
                'type': 'Topical Anesthetic',
                'dosage': 'Apply patch to wound area',
                'frequency': '12 hours on, 12 hours off',
                'duration': 'Up to 12 hours of pain relief',
                'effectiveness': 'High for localized pain',
                'side_effects': 'Minimal',
                'best_for': 'Localized severe pain without systemic effects',
                'price_range': 'Moderate ($10-20 per patch)',
                'warnings': 'Do not apply to broken skin longer than recommended'
            }
        ],
        'antibiotic': 'Prescription antibiotics (Mupirocin, Cephalexin, or others)',
        'wound_care': 'Advanced wound dressings, possible wound vac therapy',
        'healing_duration': '14-28+ days',
        'recommendation': '⚠️ SEEK IMMEDIATE MEDICAL ATTENTION - Consider hospitalization'
    }

def suggest_medicines_old(features, healing_time):
    """
    Suggest appropriate medicines and treatments based on wound analysis.
    Returns a list of medicine recommendations.
    """
    try:
        suggestions = {
            'antibiotics': [],
            'topical_treatments': [],
            'pain_management': [],
            'wound_care': [],
            'supplements': []
        }
        
        # Analyze wound characteristics and suggest medicines
        # These are general recommendations - always consult a healthcare professional
        
        # Antibiotic suggestions
        suggestions['antibiotics'] = [
            {
                'name': 'Neomycin Sulfate',
                'description': 'Broad-spectrum antibiotic ointment',
                'application': 'Apply topically 2-3 times daily',
                'effectiveness': 'High'
            },
            {
                'name': 'Bacitracin',
                'description': 'First-aid antibiotic ointment',
                'application': 'Apply thin layer 1-3 times daily',
                'effectiveness': 'High'
            },
            {
                'name': 'Mupirocin 2%',
                'description': 'Prescription antibiotic for wound infections',
                'application': 'Apply 3 times daily for 10 days',
                'effectiveness': 'Very High'
            }
        ]
        
        # Topical treatments
        suggestions['topical_treatments'] = [
            {
                'name': 'Hydrogel Dressings',
                'description': 'Maintains moisture, promotes healing',
                'application': 'Change every 1-3 days',
                'effectiveness': 'Very High'
            },
            {
                'name': 'Silver Alginate Dressing',
                'description': 'Antimicrobial wound dressing',
                'application': 'Apply when wound is moist',
                'effectiveness': 'Very High'
            },
            {
                'name': 'Honey-based Dressing (Medihoney)',
                'description': 'Natural antimicrobial properties',
                'application': 'Apply daily or as directed',
                'effectiveness': 'High'
            }
        ]
        
        # Pain management
        suggestions['pain_management'] = [
            {
                'name': 'Ibuprofen (Advil, Motrin)',
                'description': 'Anti-inflammatory pain reliever',
                'dosage': '200-400mg every 4-6 hours',
                'effectiveness': 'High'
            },
            {
                'name': 'Acetaminophen (Tylenol)',
                'description': 'Pain reliever and fever reducer',
                'dosage': '325-650mg every 4-6 hours',
                'effectiveness': 'Moderate'
            },
            {
                'name': 'Topical Lidocaine Spray',
                'description': 'Local anesthetic for pain relief',
                'application': 'Spray on wound before dressing change',
                'effectiveness': 'High'
            }
        ]
        
        # Wound care products
        suggestions['wound_care'] = [
            {
                'name': 'Saline Solution',
                'description': 'Sterile wound cleaning solution',
                'application': 'Rinse wound 2-3 times daily',
                'effectiveness': 'High'
            },
            {
                'name': 'Antibiotic Ointment (Triple Antibiotic)',
                'description': 'Combination antibiotic cream',
                'application': 'Apply after cleaning, 1-3 times daily',
                'effectiveness': 'High'
            },
            {
                'name': 'Hydrogen Peroxide 3%',
                'description': 'Antiseptic wound cleaner',
                'application': 'Use for initial wound cleaning only',
                'effectiveness': 'Moderate'
            }
        ]
        
        # Nutritional supplements
        suggestions['supplements'] = [
            {
                'name': 'Vitamin C (Ascorbic Acid)',
                'description': 'Promotes collagen formation',
                'dosage': '500-1000mg daily',
                'duration': f'{healing_time} days or longer'
            },
            {
                'name': 'Zinc Supplements',
                'description': 'Supports immune function and healing',
                'dosage': '15-30mg daily',
                'duration': f'{healing_time} days or longer'
            },
            {
                'name': 'Protein Supplements',
                'description': 'Essential for wound repair',
                'dosage': 'Follow product instructions',
                'duration': f'{healing_time} days or longer'
            }
        ]
        
        return suggestions
    except Exception as e:
        raise Exception(f"Medicine suggestion failed: {str(e)}")
