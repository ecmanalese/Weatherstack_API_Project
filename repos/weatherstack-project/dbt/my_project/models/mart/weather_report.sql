{{
    config(
        materialized='table',
        unique_key='id'
    )
}}

SELECT 
    country,
    city, 
    weather_description,
    wind_speed,
    weather_time_local
FROM {{ ref('staging_weather_data')}}