import base64
import math

from cable_span_calc.cable import Cable
from cable_span_calc.plotting import generate_span_plot
from cable_span_calc.web.schemas import CableParameters, CableResults, CalculationResponse


def build_cable(params: CableParameters) -> Cable:
    return Cable(
        weight=params.weight,
        diametr=params.diameter,
        height=params.height,
        radius_sqr=params.radius_sqr,
        step_sqr=params.step_sqr,
        r_delta=params.r_delta,
        e_izb=params.e_izb,
        e_ov=params.e_ov,
        d_scr=params.d_scr,
        h_int=params.h_int,
        h_out=params.h_out,
        h_th=params.h_th,
        e_ost=params.e_ost,
        length=params.length,
        area_wind=params.area_wind,
        area_ice=params.area_ice,
        type_area=params.type_area,
    )


def calculate(params: CableParameters) -> CalculationResponse:
    cable = build_cable(params)
    cable.calc_method()

    if not math.isfinite(cable.MDRN) or cable.MDRN <= 0:
        raise ValueError("The selected geometry does not produce a valid tensile-load result.")

    plot_bytes = generate_span_plot(cable.L, cable.height, cable.S).getvalue()
    plot_data_url = "data:image/png;base64," + base64.b64encode(plot_bytes).decode("ascii")

    return CalculationResponse(
        input=params,
        results=CableResults(
            elastic_modulus=cable.Ecab,
            cable_cross_section=cable.Scab,
            max_tensile_load=cable.MDRN,
            max_permissible_elongation=cable.e_dop,
            sag=cable.S,
            suspended_length=cable.L_cab,
            cable_weight=cable.Weight,
            ice_weight=cable.Weight_ice,
            wind_load=cable.Weight_wind,
            ice_wall_thickness=cable.C,
        ),
        plot_data_url=plot_data_url,
    )
