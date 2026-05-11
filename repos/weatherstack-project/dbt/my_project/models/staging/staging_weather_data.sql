{{
    config (
        materialized='table',
        unique_key='id'
    )
}}

WITH source AS (
    SELECT * 
    FROM {{ source ('dev', 'weather_data')}}
),

De_duplicated AS (
    SELECT
        *,
        ROW_NUMBER() OVER (PARTITION BY time ORDER BY inserted_at) AS ROW_NUMBER
    FROM
        source
)

SELECT
    id, 
    country, 
    city,
    weather_description,
    temperature,
    humidity,
    wind_speed,
    time AS weather_time_local,
    (inserted_at + (utc_offset || 'hours')::interval) as inserted_at_local
FROM 
    De_duplicated
WHERE ROW_NUMBER = 1