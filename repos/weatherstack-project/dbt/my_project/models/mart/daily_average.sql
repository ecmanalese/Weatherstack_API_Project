{{
    config(
        materialized='table'
    )
}}

SELECT
    country,
    city, 
    DATE(weather_time_local) AS date,
    ROUND(AVG(temperature)::NUMERIC, 2) AS avg_temperature,
    ROUND(AVG(wind_speed)::NUMERIC, 2) AS avg_windspeed
FROM
    {{ ref('staging_weather_data')}}
GROUP BY
    country,
    city,
    date
ORDER BY
    country,
    city,
    date