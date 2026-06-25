from cable_span_calc.cable import Cable
from cable_span_calc.plotting import generate_span_plot


def make_cable():
    return Cable(
        weight=100,
        diametr=10,
        height=20,
        radius_sqr=2,
        step_sqr=4,
        r_delta=0.1,
        e_izb=0.01,
        e_ov=0.02,
        d_scr=8,
        h_int=1,
        h_out=1,
        h_th=1,
        e_ost=0.005,
        length=100,
        area_wind=2,
        area_ice=2,
        type_area=1,
    )


def test_cable_calculation_smoke():
    cable = make_cable()

    cable.calc_method()

    assert cable.Ecab > 0
    assert cable.Scab > 0
    assert cable.MDRN > 0
    assert cable.S > 0
    assert cable.L_cab >= cable.L
    assert cable.Weight_ice > cable.Weight
    assert cable.Weight_wind > 0


def test_span_plot_returns_png_buffer():
    buffer = generate_span_plot(span_length=100, pole_height=20, sag=2)

    assert buffer.getvalue().startswith(b"\x89PNG")
    assert len(buffer.getvalue()) > 1000
