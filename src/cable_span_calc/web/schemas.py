from pydantic import BaseModel, Field


class CableParameters(BaseModel):
    weight: float = Field(100.0, gt=0)
    diameter: float = Field(10.0, gt=0)
    height: float = Field(20.0, gt=0)
    radius_sqr: float = Field(2.0, gt=0)
    step_sqr: float = Field(4.0, gt=0)
    r_delta: float = Field(0.1, ge=0)
    e_izb: float = Field(0.01, ge=0)
    e_ov: float = Field(0.02, ge=0)
    d_scr: float = Field(8.0, gt=0)
    h_int: float = Field(1.0, ge=0)
    h_out: float = Field(1.0, ge=0)
    h_th: float = Field(1.0, ge=0)
    e_ost: float = Field(0.005, ge=0)
    length: float = Field(100.0, gt=0)
    area_wind: int = Field(2, ge=1, le=7)
    area_ice: int = Field(2, ge=1, le=7)
    type_area: int = Field(1, ge=1, le=3)


class CableResults(BaseModel):
    elastic_modulus: float
    cable_cross_section: float
    max_tensile_load: float
    max_permissible_elongation: float
    sag: float
    suspended_length: float
    cable_weight: float
    ice_weight: float
    wind_load: float
    ice_wall_thickness: float


class CalculationResponse(BaseModel):
    input: CableParameters
    results: CableResults
    plot_data_url: str
