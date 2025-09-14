from rest_framework import serializers
from rest_framework.response import Response



class AirQualityRequestSerializer(serializers.Serializer):
    latitude = serializers.CharField()
    longitude = serializers.CharField()
    current = serializers.CharField(
        help_text="Comma-separated list of pollutants (e.g., nitrogen_dioxide,ozone,carbon_monoxide)"
    )
    forecast_days = serializers.IntegerField(default=1, min_value=1, max_value=7)
    timezone = serializers.CharField(default="auto")

    def validate_current(self, value):
        """Check if pollutants are valid"""
        allowed = [
            "nitrogen_dioxide",
            "ozone",
            "carbon_monoxide",
            "sulphur_dioxide",
            "dust",
            "uv_index",
            "uv_index_clear_sky",
            "ammonia",
        ]

        missing_fields = []

        pollutants = [p.strip() for p in value.split(",")]

        for a in allowed:
            if a not in pollutants:
                missing_fields.append(a)

        if len(missing_fields) > 0:
            raise serializers.ValidationError({"missing_fields": missing_fields})
        
        return value
    


class ClimateSerializer(serializers.Serializer):
    latitude = serializers.FloatField()
    longitude = serializers.FloatField()
    start_date = serializers.DateField()
    end_date = serializers.DateField()
    models = serializers.CharField(
        help_text="Comma-separated list of climate models (e.g., CMCC_CM2_VHR4,FGOALS_f3_H)"
    )
    timezone = serializers.CharField(default="auto")
    daily = serializers.CharField(
        help_text="Comma-separated list of daily climate variables (e.g., temperature_2m_mean,wind_speed_10m_mean)"
    )

    def validate_models(self, value):
        """Check if all models are valid"""
        allowed_models = {
            "CMCC_CM2_VHR4",
            "FGOALS_f3_H",
            "HiRAM_SIT_HR",
            "MRI_AGCM3_2_S",
            "EC_Earth3P_HR",
            "MPI_ESM1_2_XR",
            "NICAM16_8S",
        }
        
        models = [m.strip() for m in value.split(",")]
        invalid = [m for m in models if m not in allowed_models]

        if invalid:
            raise serializers.ValidationError(
                {
                    "message": f"Invalid climate models: {', '.join(invalid)}",
                    "allowed": list(allowed_models),
                }
            )
        return value

    def validate_daily(self, value):
        """Check if all daily variables are valid"""
        allowed_daily = {
            "temperature_2m_mean",
            "wind_speed_10m_mean",
            "relative_humidity_2m_mean",
            "temperature_2m_max",
            "temperature_2m_min",
            "wind_speed_10m_max",
            "cloud_cover_mean",
            "shortwave_radiation_sum",
            "relative_humidity_2m_max",
            "relative_humidity_2m_min",
            "dew_point_2m_mean",
            "dew_point_2m_min",
            "dew_point_2m_max",
            "rain_sum",
            "snowfall_sum",
            "soil_moisture_0_to_10cm_mean",
        }

        variables = [v.strip() for v in value.split(",")]
        invalid = [v for v in variables if v not in allowed_daily]

        if invalid:
            raise serializers.ValidationError(
                {
                    "message": f"Invalid daily variables: {', '.join(invalid)}",
                    "allowed": list(allowed_daily),
                }
            )
        
        return value
    



class FloodRequestSerializer(serializers.Serializer):

    latitude = serializers.FloatField()
    longitude = serializers.FloatField()

    daily = serializers.CharField(
        help_text="Comma-separated flood variables (e.g., river_discharge,river_discharge_mean)"
    )

    forecast_days = serializers.IntegerField(
        min_value=1, max_value=30, help_text="Number of forecast days (1–30)"
    )

    timezone = serializers.CharField(default="auto", required=False)

    # --- Custom validation for daily ---
    def validate_daily(self, value):

        allowed = {
            "river_discharge",
            "river_discharge_mean",
            "river_discharge_median",
            "river_discharge_max",
        }

        requested = {v.strip() for v in value.split(",")}

        invalid = requested - allowed
        
        if invalid:
            raise serializers.ValidationError(
                {"daily": f"Invalid variables: {', '.join(invalid)}. "
                          f"Allowed: {', '.join(sorted(allowed))}"}
            )
        
        return value

