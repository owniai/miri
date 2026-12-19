"""MSC 2020 vocabulary and validation. Assignments live only on the mathematical pages."""
import re
from model import require

# Short display labels for the branches in use. Verify additions against
# https://msc2020.org/MSC_2020.pdf (Mathematical Reviews and zbMATH).
LABELS = {
    '14C17': 'Intersection theory and characteristic classes',
    '14H': 'Curves in algebraic geometry',
    '14H10': 'Families and moduli of algebraic curves',
    '32G': 'Deformations of analytic structures',
    '32G15': 'Moduli of Riemann surfaces and Teichmüller theory',
    '05': 'Combinatorics', '05D': 'Extremal combinatorics',
    '05D15': 'Transversals and matchings',
    '11': 'Number theory', '11G': 'Arithmetic algebraic geometry', '11G50': 'Heights',
    '13': 'Commutative algebra', '13A': 'General commutative ring theory',
    '13A02': 'Graded rings', '13A18': 'Valuations on rings',
    '13H': 'Local and semilocal rings', '13H15': 'Multiplicity theory',
    '14': 'Algebraic geometry', '14B': 'Local theory in algebraic geometry',
    '14B05': 'Algebraic singularities', '14B07': 'Deformations of singularities',
    '14C': 'Cycles and subschemes', '14C20': 'Divisors and linear systems',
    '14D': 'Families and fibrations', '14D06': 'Fibrations and degenerations',
    '14E': 'Birational geometry', '14E07': 'Birational automorphisms and Cremona groups',
    '14E18': 'Arcs and motivic integration', '14F': 'Cohomology in algebraic geometry',
    '14F18': 'Multiplier ideals', '14G': 'Arithmetic and Diophantine geometry',
    '14G40': 'Arakelov theory and heights', '14J': 'Surfaces and higher-dimensional varieties',
    '14J10': 'Families, moduli and classification', '14J35': 'Fourfolds', '14J45': 'Fano varieties',
    '14K': 'Abelian varieties and schemes', '14K05': 'Algebraic theory of abelian varieties',
    '14L': 'Algebraic groups', '14L24': 'Geometric invariant theory', '14L30': 'Group actions and quotients',
    '14M': 'Special varieties', '14M25': 'Toric varieties and Newton polyhedra',
    '14T': 'Tropical geometry', '14T10': 'Foundations of tropical geometry',
    '15': 'Linear and multilinear algebra', '15A': 'Linear algebra', '15A15': 'Determinants and matrix functions',
    '28': 'Measure and integration', '28A': 'Classical measure theory', '28A33': 'Convergence of measures',
    '30': 'Functions of one complex variable', '30C': 'Geometric function theory', '30C15': 'Zeros of analytic functions',
    '30F': 'Riemann surfaces', '30F45': 'Conformal metrics',
    '32': 'Several complex variables and analytic spaces', '32P': 'Non-Archimedean analysis',
    '32P05': 'Non-Archimedean analysis', '32Q': 'Complex manifolds',
    '32Q20': 'Kähler–Einstein manifolds', '32Q26': 'Stability of complex manifolds',
    '32S': 'Complex singularities', '32S05': 'Local complex singularities',
    '32S20': 'Global and cohomological aspects of complex singularities',
    '32U': 'Pluripotential theory', '32U05': 'Plurisubharmonic functions',
    '32U15': 'General pluripotential theory', '32U25': 'Lelong numbers',
    '32U35': 'Extremal functions and pluricomplex Green functions', '32U40': 'Currents',
    '32W': 'Differential operators in several variables', '32W20': 'Complex Monge–Ampère operators',
    '35': 'Partial differential equations', '35J': 'Elliptic equations and systems',
    '35J20': 'Variational methods for second-order elliptic equations',
    '39': 'Difference and functional equations', '39A': 'Difference equations', '39A06': 'Linear difference equations',
    '52': 'Convex and discrete geometry', '52B': 'Polytopes and polyhedra', '52B20': 'Lattice polytopes',
    '53': 'Differential geometry', '53D': 'Symplectic and contact geometry',
    '53D20': 'Moment maps and symplectic reduction',
    '55': 'Algebraic topology', '55N': 'Homology and cohomology', '55N31': 'Persistent homology',
    '60': 'Probability theory and stochastic processes', '60B': 'Probability on algebraic and topological structures',
    '60B10': 'Convergence of probability measures', '60F': 'Limit theorems in probability', '60F10': 'Large deviations',
    '81': 'Quantum theory', '81T': 'Quantum field theory', '81T40': 'Two-dimensional and conformal field theories',
    '82': 'Statistical mechanics and structure of matter', '82B': 'Equilibrium statistical mechanics',
    '82B05': 'Classical equilibrium statistical mechanics', '82B21': 'Continuum particle models',
    '82C': 'Time-dependent statistical mechanics', '82C22': 'Interacting particle systems',
}

FIELD = '**MSC 2020** · '
CODE = r'`([0-9]{2}[A-Z][0-9]{2})`'
SECONDARY = r'Secondary: '+CODE+r'(?:, '+CODE+r')*'
PRIMARY = r'Primary: '+CODE+r'(?: · '+SECONDARY+r')?'


def read_codes(text, key, inherited=None):
    """Topics require one primary; results may add only new secondary codes."""
    rows = [line for line in text.splitlines() if line.lstrip().lower().startswith('**msc')]
    if inherited is not None and not rows:
        return []
    pattern = PRIMARY if inherited is None else SECONDARY
    require(len(rows) == 1 and re.fullmatch(re.escape(FIELD)+pattern, rows[0]),
            'Missing or malformed MSC 2020 field: '+key)
    codes = re.findall(CODE, rows[0])
    combined = [*(inherited or []), *codes]
    require(len(combined) == len(set(combined)), 'Duplicate MSC code: '+key)
    for c in codes:
        require(all(c[:i] in LABELS for i in (2, 3, 5)), 'Unknown MSC code '+c+': '+key)
    if '32P05' in combined:
        require(any(c.startswith('32') and c != '32P05' for c in combined),
                '32P05 needs another code in section 32: '+key)
    return codes


def labels_for(assignments):
    used = {c[:i] for codes in assignments for c in codes for i in (2, 3, 5)}
    return {k: LABELS[k] for k in sorted(used)}
