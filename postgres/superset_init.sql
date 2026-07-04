DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = 'superset') THEN
        CREATE ROLE superset WITH LOGIN PASSWORD 'superset';
    END IF;

    IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = 'examples') THEN
        CREATE ROLE examples WITH LOGIN PASSWORD 'examples';
    END IF;
END
$$;

SELECT 'CREATE DATABASE superset_db OWNER superset'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'superset_db')\gexec

SELECT 'CREATE DATABASE examples_db OWNER examples'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'examples_db')\gexec