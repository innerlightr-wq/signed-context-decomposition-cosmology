"""Exact, independently specified checks for the fourth-revision formulas."""
from fractions import Fraction as F
import math
import random

import pytest
import signedctx as s


@pytest.mark.parametrize('d,c,f,p,b,coef', [
    (1, 0, 5, F(25,144), F(-20,3), F(125,108)),
    (3, 2, 3, F(19,48), F(10,3), F(-95,72)),
    (8, 3, 3, F(7,6), F(7), F(-49,6)),
])
def test_independently_specified_coefficients(d,c,f,p,b,coef):
    assert s.group_factor(d,c,f) == p
    assert s.group_beta(c,f) == b
    assert s.channel_coefficient(d,c,f) == coef


def test_factorization_survives_zero_beta_and_zero_factor():
    assert s.channel_coefficient(3, 4, 11) == 0
    assert s.group_factor(3, 4, 11) == F(21,16)
    assert s.group_factor(1, 0, 0) == 0


def test_production_does_not_recover_factor_from_tabulated_coefficient(monkeypatch):
    expected = s.level1().values.copy()
    monkeypatch.setitem(s.TB_COEF, 'U(1)_Y', 999)
    assert s.positive_factors()['U(1)_Y'] == float(F(25,144))
    assert s.level1().values == pytest.approx(expected)


def test_hypercharge_normalization_invariance():
    alpha = F(181,10000)
    for lam in (F(1,3), F(2), F(5,3)):
        f = 5 / lam**2
        assert s.group_factor(1,0,f) == F(25,144)/lam**2
        assert s.group_beta(0,f) == F(-20,3)/lam**2
        assert s.channel_coefficient(1,0,f)*(lam**2*alpha)**2 == F(125,108)*alpha**2


def test_exact_reference_is_decimal_exact_and_matches_floating_api():
    r = s.exact_reference()
    values = (F(125,108)*F('0.0181')**2,
              -F(95,72)*F('0.0203')**2,
              -F(49,6)*F('0.0189')**2)
    assert r['level1']['values'] == values
    assert r['level1']['net'] == r['level2']['net'] == -F(66566159,21600000000)
    assert r['level1']['gross'] == F(82946659,21600000000)
    assert r['level2']['gross'] == F(183147151,21600000000)
    for level, fn in (('level1', s.level1), ('level2', s.level2)):
        d = fn()
        for field in ('net', 'gross', 'kappa'):
            assert getattr(d,field) == pytest.approx(float(r[level][field]),rel=1e-14)
    assert s.exact_descriptors([0,0])['kappa'] is None


def test_rational_grid_fibers_bounds_and_invisible_direction():
    rng = random.Random(20270101)
    for _ in range(400):
        m,z,t = [F(rng.randrange(0,25),rng.randrange(1,13)) for _ in range(3)]
        for sigma in (-1,1):
            x,y,zz = s.fiber_point(m,z,sigma,t)
            assert min(x,y,zz) >= 0 and zz == z and x-y-z == sigma*m
            assert s.fiber_point(m,z,sigma,t+1) == (x+1,y+1,z)
            g1,g2 = s.gross_levels(x,y,z)
            assert g1 == x+y+z
            assert g2 == x+F(17,5)*y+F(15,7)*z
            for level, gross, slope in ((1,g1,F(2)),(2,g2,F(22,5))):
                bounds = s.fiber_bounds(m,z,level)
                branch = bounds['branch_gross_min'][sigma]
                assert gross == branch + slope*t
                assert gross >= bounds['gross_min']
                if gross:
                    kappa = 1-m/gross
                    assert bounds['kappa_min'] <= kappa <= bounds['kappa_sup']
                boundary = s.fiber_point(m,z,sigma)
                assert s.gross_levels(*boundary)[level-1] == branch
        b = s.fiber_bounds(m,z)
        assert b['branch_gross_min'][1] == m+F(22,7)*z
        assert b['branch_gross_min'][-1] == (F(22,7)*z-m if z>=m else F(17,5)*m-F(44,35)*z)
        assert s.fiber_bounds(m,z,1)['gross_min'] == (m if z <= m else 2*z-m)


@pytest.mark.parametrize('z,branches', [(F(0),(1,)),(F(5,11),(1,)),(F(6,11),(1,-1)),(F(7,11),(-1,)),(F(1),(-1,)),(F(2),(-1,))])
def test_exact_branch_switch(z,branches):
    assert s.fiber_bounds(1,z)['minimizing_branches'] == branches


def test_all_edge_and_attainment_conventions():
    for level in (1,2):
        b = s.fiber_bounds(0,0,level)
        assert b['contains_undefined_origin']
        assert b['gross_min'] == 0
        assert b['kappa_min'] == b['kappa_sup'] == 1
        assert s.exact_descriptors(s.fiber_point(0,0))['kappa'] is None
        assert s.exact_descriptors([1,-1,0])['kappa'] == 1
        for m in (0,1):
            b = s.fiber_bounds(m,1,level,strict_positive=True)
            assert not b['gross_min_attained']
            assert b['kappa_min_attained'] == (m==0)
            assert b['kappa_sup_attained'] == (m==0)
        with pytest.raises(ValueError):
            s.fiber_bounds(1,0,level,strict_positive=True)
    assert s.fiber_bounds(1,1)['gross_min'] == F(15,7)
    assert s.fiber_bounds(1,0)['gross_min'] == 1


def test_upper_supremum_is_not_attained_for_nonzero_net():
    for t in (1,100,10000):
        x,y,z = s.fiber_point(1,2,-1,t)
        g = s.gross_levels(x,y,z)[1]
        assert 1-1/g < 1
    assert 1-1/g > F(999,1000)


def test_zero_net_refinement_has_kappa_equality_without_gross_equality():
    p = s.analyze(['a','b'],[1,-1])
    c = s.refine(p.channels,p.values,0,[2,-1])
    r = s.refinement_report(p,c,[[0,1],[2]])
    assert not r['equality_holds'] and not r['sign_homogeneous']
    assert r['kappa_equality_holds'] and r['kappa_equality_matches_condition']
    assert r['kappa_non_decreasing']


def test_zero_context_refinement_comparison_is_undefined():
    p = s.analyze(['a'],[0])
    c = s.refine(p.channels,p.values,0,[1,-1])
    r = s.refinement_report(p,c,[[0,1]])
    assert r['kappa_non_decreasing'] is None
    assert r['kappa_equality_holds'] is None
    assert 'undefined' in s.classify_structure([0,0])
    assert s.net_gross_kappa([1e-310])[2] == 0


def test_report_rejects_invalid_assignment_even_if_total_net_matches():
    p = s.analyze(['a','b'],[2,-1])
    c = s.analyze(['u','v'],[3,-2])
    with pytest.raises(ValueError):
        s.refinement_report(p,c,[[0],[1]])


def test_higher_order_extension_is_not_refinement_and_can_lower_kappa():
    # Appending a correction changes the total, so refinement monotonicity
    # says nothing about increasing perturbative order.
    assert s.net_gross_kappa([2,-1])[2] == pytest.approx(2/3)
    assert s.net_gross_kappa([2,-1,1])[2] == pytest.approx(1/2)


def test_amplitude_normalization_regression():
    net = float(-F(66566159,21600000000))
    expected = 1125*net**2/(7*(2*math.pi)**4*106.25**2)
    assert s.amplitude() == pytest.approx(expected,rel=1e-14)
    assert s.amplitude(-net) == s.amplitude(net)
    old = 759*net**2/(7*(2*math.pi)**4*106.25**2)
    assert s.amplitude()/old == pytest.approx(1125/759)
    assert s.amplitude(0) == 0
    with pytest.raises(ValueError):
        s.amplitude(N_eff=0)


def test_undefined_kappa_is_not_reported_as_failed_invariance():
    zero = s.analyze(['zero'],[0])
    assert s.sign_blindness(zero)['kappa_invariant_under_flip'] is None
    assert s.kappa_span([0],Xs=[1])[0]['kappa_unchanged'] is None
    valid = s.analyze(['one'],[1])
    stats = s.ensemble([zero,valid])
    assert stats['n'] == 1 and stats['gross_range'] == (1,1)


def test_branch_extremizers_and_cancellation_endpoints():
    for m in (F(0),F(1,3),F(1),F(5)):
        for z in (F(0),F(1,5),F(1),F(6)):
            for level in (1,2):
                b = s.fiber_bounds(m,z,level)
                for sigma in (-1,1):
                    endpoint = b['branch_extremizers'][sigma]
                    assert endpoint == s.fiber_point(m,z,sigma,t=0)
                    x,y,zz = endpoint
                    assert x-y-zz == sigma*m
                    assert x == 0 or y == 0
                    g = s.gross_levels(*endpoint)[level-1]
                    assert g == b['branch_gross_min'][sigma]
                    assert b['branch_kappa_min'][sigma] == (1-m/g if g else None)
                    assert b['branch_kappa_inf'][sigma] == (1-m/g if m else 1)
                    for t in (F(1,1000),F(1),F(100)):
                        g_t = s.gross_levels(*s.fiber_point(m,z,sigma,t))[level-1]
                        assert 1-m/g_t >= b['branch_kappa_inf'][sigma]


def test_refinement_tolerance_does_not_accept_small_absolute_net_changes():
    with pytest.raises(ValueError):
        s.refine(['a'],[1e-15],0,[2e-15])
    p = s.analyze(['a'],[1e-15])
    c = s.analyze(['a'],[2e-15])
    assert not s.refinement_report(p,c)['net_invariant']
    assert not s.refinement_report(p,c)['equality_holds']
    c = s.refine(['a'],[1e-15],0,[2e-15,-1e-15])
    r = s.refinement_report(p,c,[[0,1]])
    assert r['net_invariant'] and not r['equality_holds']
    assert r['equality_matches_homogeneity']


def test_coarsening_requires_a_nonempty_partition_and_matching_labels():
    with pytest.raises(ValueError):
        s.coarsen(['a'],[1],[[0],[]])
    with pytest.raises(ValueError):
        s.coarsen(['a','extra'],[1],[[0]])


def test_negative_refinement_displacement_uses_actual_signs():
    row = s.kappa_span([1], Xs=[-2])[0]
    assert row['crosses_sign_boundary']
    assert row['kappa'] == pytest.approx(2/3)
