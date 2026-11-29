"""Bounded normalization of substance labels. Original labels remain in source records."""
from dataclasses import dataclass
from datetime import date, datetime
import re
import unicodedata

EMA_BRILIQUE = 'https://www.ema.europa.eu/en/medicines/human/EPAR/brilique'
ATC_INDEX = 'https://atcddd.fhi.no/atc_ddd_index/'


def normalized(text):
    return ''.join(c for c in unicodedata.normalize('NFKD', text.casefold()) if not unicodedata.combining(c))


@dataclass(frozen=True)
class ClinicalIdentity:
    key: str
    label: str
    code: str | None = None


# Bounded equivalence table: canonical key, Portuguese label, ATC code and accepted names.
# ATC codes were checked in the WHO ATC/DDD index (see ATC_INDEX). Aspirin has no code because
# its ATC class depends on the indication. Penicillin is an allergen class, so it uses the
# class-level code J01C. Names outside the table keep their own identity.
SUBSTANCES = {
    'medication': [
        ('ticagrelor', 'ticagrelor', 'B01AC24', ('ticagrelor', 'brilique')),
        ('omeprazol', 'omeprazol', 'A02BC01', ('omeprazol', 'omeprazole', 'losec')),
        ('paracetamol', 'paracetamol', 'N02BE01', ('paracetamol', 'acetaminophen', 'ben u ron')),
        ('naproxeno', 'naproxeno', 'M01AE02', ('naproxeno', 'naproxen')),
        ('ibuprofeno', 'ibuprofeno', 'M01AE01', ('ibuprofeno', 'ibuprofen', 'brufen')),
        ('clopidogrel', 'clopidogrel', 'B01AC04', ('clopidogrel', 'plavix')),
        ('prasugrel', 'prasugrel', 'B01AC22', ('prasugrel', 'efient')),
        ('metoprolol', 'metoprolol', 'C07AB02', ('metoprolol',)),
        ('rosuvastatina', 'rosuvastatina', 'C10AA07', ('rosuvastatina', 'rosuvastatin', 'crestor')),
        ('atorvastatina', 'atorvastatina', 'C10AA05', ('atorvastatina', 'atorvastatin')),
        ('lisinopril', 'lisinopril', 'C09AA03', ('lisinopril',)),
        ('amlodipina', 'amlodipina', 'C08CA01', ('amlodipina', 'amlodipine')),
        ('metformina', 'metformina', 'A10BA02', ('metformina', 'metformin')),
        ('varfarina', 'varfarina', 'B01AA03', ('varfarina', 'warfarin')),
        ('claritromicina', 'claritromicina', 'J01FA09', ('claritromicina', 'clarithromycin')),
        ('amoxicilina', 'amoxicilina', 'J01CA04', ('amoxicilina', 'amoxicillin')),
        ('morfina', 'morfina', 'N02AA01', ('morfina', 'morphine')),
        ('bivalirudina', 'bivalirudina', 'B01AE06', ('bivalirudina', 'bivalirudin')),
        ('sulfato ferroso', 'sulfato ferroso', 'B03AA07', ('sulfato ferroso', 'ferrous sulfate')),
        ('fluoreto de sodio', 'fluoreto de sódio', 'A01AA01', ('fluoreto de sodio', 'sodium fluoride')),
        ('clorfeniramina', 'clorfeniramina', 'R06AB04', ('clorfeniramina', 'chlorpheniramine')),
        ('aspirina', 'aspirina', None, ('aspirina', 'aspirin', 'acido acetilsalicilico')),
    ],
    'allergies': [
        ('latex', 'látex', None, ('latex',)),
        ('penicilina', 'penicilina', 'J01C', ('penicilina', 'penicillin')),
        ('amoxicilina', 'amoxicilina', 'J01CA04', ('amoxicilina', 'amoxicillin')),
        ('veneno de abelha', 'veneno de abelha', None, ('veneno de abelha', 'bee venom')),
    ],
}

# Source descriptions carry strengths, dose forms and SNOMED semantic tags that do not
# change the substance. They are removed before the table lookup only.
DESCRIPTION_NOISE = {
    'mg', 'ml', 'mcg', 'g', 'hr', 'iu', 'unt', 'oral', 'tablet', 'capsule', 'injection', 'solution', 'gel',
    'extended', 'release', 'cream', 'ointment', 'spray', 'suspension', 'patch', 'topical', 'nasal',
    'inhalation', 'powder', 'drops', 'ophthalmic', 'chewable', 'delayed', 'film', 'coated', 'prefilled', 'syringe',
}
SALT_WORDS = {'sulfate', 'maleate', 'calcium', 'succinate', 'tartrate', 'hydrochloride', 'sodium', 'potassium',
              'mesylate', 'besylate', 'phosphate'}


SEMANTIC_TAG = re.compile(
    r'\((?:substance|finding|disorder|procedure|environment|situation|event|product|medicinal product|'
    r'body structure|observable entity|qualifier value|physical object|organism|regime/therapy)\)'
)


def singular(token):
    return token[:-1] if len(token) > 4 and token.endswith('s') else token


def tokens(text):
    # Only a SNOMED semantic tag such as (substance) is dropped. Other parentheses keep their words.
    text = SEMANTIC_TAG.sub(' ', normalized(text))
    return [singular(t) for t in re.findall(r'[a-z]+', text)]


def contains(haystack, phrase):
    return any(haystack[i:i + len(phrase)] == phrase for i in range(len(haystack) - len(phrase) + 1))


def table_entry(category, name):
    words = tokens(name)
    if not words:
        return None
    # Only a whole name matches. Strengths, dose forms and salts may be dropped, but a remaining
    # extra word (as in a combination such as amoxicillin with clavulanic acid) keeps the name apart.
    reduced = [w for w in words if w not in DESCRIPTION_NOISE]
    for candidate in (words, reduced, [w for w in reduced if w not in SALT_WORDS]):
        for entry in SUBSTANCES.get(category, ()):
            if any(candidate == tokens(alias) for alias in entry[3]):
                return entry
    return None


def is_recognized(category, name):
    """True when the name is in the equivalence table. Others keep their own identity."""
    return table_entry(category, name) is not None


def clinical_identity(category, name):
    entry = table_entry(category, name)
    if entry:
        return ClinicalIdentity(entry[0], entry[1], entry[2])
    # Preserve unfamiliar names and formulations instead of guessing an equivalence.
    return ClinicalIdentity(' '.join(normalized(name).split()), name)


def identity_aliases(category, name):
    entry = table_entry(category, name)
    if entry:
        return (entry[1], *[alias for alias in entry[3] if normalized(alias) != normalized(entry[1])])
    return (name,)


def atc_levels(code):
    """ATC classes from the broadest to the code itself, using the 1, 3, 4, 5 and 7 character levels."""
    return [code[:n] for n in (1, 3, 4, 5, 7) if n <= len(code)]


def cited_start(text):
    """Extract a literal 'desde' date without inventing a day or a month."""
    match = re.search(r'\bdesde\s+(?:(?:o ano de\s+)?)(\d{4}-\d{2}-\d{2}|\d{2}/\d{2}/\d{4}|\d{4})(?![\d/-])', text, re.I)
    if not match:
        return None
    raw = match[1]
    try:
        if len(raw) == 4:
            date(int(raw), 1, 1)  # Validate the year without imputing this date to the record.
            return {'value': raw, 'precision': 'year', 'quote': match[0]}
        value = datetime.strptime(raw, '%d/%m/%Y').date() if '/' in raw else date.fromisoformat(raw)
        return {'value': value.isoformat(), 'precision': 'date', 'quote': match[0]}
    except ValueError:
        return None
