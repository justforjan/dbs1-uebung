from contextlib import contextmanager
from typing import Generator

import psycopg2
import psycopg2.extensions

from entities import ConnectionConfig, Actor, Movie


@contextmanager
def create_connection(
    config: ConnectionConfig,
) -> Generator[psycopg2.extensions.connection, None, None]:
    """
    Context manager that opens a psycopg2 connection and closes it on exit.

    Usage:
        with create_connection(config) as conn:
            ...
    """
    conn = psycopg2.connect(
        host=config.host,
        port=config.port,
        dbname=config.database,
        user=config.username,
        password=config.password,
    )
    try:
        yield conn
    finally:
        conn.close()


def _parse_genres(raw: object) -> set[str]:
    """Convert whatever the DB returns for genres into a list of strings."""
    if raw is None:
        return set()
    if isinstance(raw, (list, tuple)):
        return set(raw)
    # comma-separated text
    return set([g.strip() for g in str(raw).split(",") if g.strip()])


def query_movies(
    connection: psycopg2.extensions.connection, keywords: str
) -> list[Movie]:
    """
    Return all movies whose title contains *keywords* (case-insensitive).

    Sorted by title ASC, then year ASC (NULLs last).
    Each movie's actor_names list is sorted alphabetically.
    """
    with connection.cursor() as cur:
        cur.execute(
            """
            SELECT
                t.tconst,
                t."primaryTitle",
                t."startYear",
                t.genres,
                ARRAY_AGG(n.primaryname ORDER BY n.primaryname ASC)
                    FILTER (WHERE n.primaryname IS NOT NULL) AS actors
            FROM tmovies t
            LEFT JOIN tprincipals p
                ON t.tconst = p.tconst
                AND p.category IN ('actor', 'actress')
            LEFT JOIN nbasics n ON p.nconst = n.nconst
            WHERE t."primaryTitle" ILIKE %s
            GROUP BY t.tconst, t."primaryTitle", t."startYear", t.genres
            ORDER BY t."primaryTitle" ASC, t."startYear" ASC NULLS LAST
            """,
            (f"%{keywords}%",),
        )
        rows = cur.fetchall()

    movies: list[Movie] = []
    for tconst, title, year, genres_raw, actors in rows:
        movies.append(
            Movie(
                tconst=tconst,
                title=title,
                year=year,
                genres=_parse_genres(genres_raw),
                actor_names=actors if actors is not None else [],
            )
        )
    return movies


def query_actors(
    connection: psycopg2.extensions.connection, keywords: str
) -> list[Actor]:
    """
    Return the 5 most relevant actors/actresses whose name contains *keywords*.

    Sorted by total movie count DESC, then name ASC.
    Each actor's played_in list contains up to 5 titles (most recent first,
    NULLs last, then title ASC for ties).
    Each actor's costar_name_to_count dict contains up to 5 costars
    (most shared movies first, then name ASC).
    All limits and ordering are enforced in SQL.
    """
    with connection.cursor() as cur:
        cur.execute(
            """
            SELECT nb.nconst, nb.primaryname, COUNT(DISTINCT tp.tconst) AS movie_count
            FROM nbasics nb
            JOIN tprincipals tp ON nb.nconst = tp.nconst
            WHERE LOWER(nb.primaryname) LIKE LOWER(%s)
              AND LOWER(tp.category) IN ('actor', 'actress')
            GROUP BY nb.nconst, nb.primaryname
            ORDER BY movie_count DESC
            LIMIT 5
            """,
            (f"%{keywords}%",),
        )
        actor_rows = cur.fetchall()

    actors: list[Actor] = []
    for nconst, name, _ in actor_rows:
        with connection.cursor() as cur:
            cur.execute(
                """
                SELECT DISTINCT tm."primaryTitle", tm."startYear"
                FROM tprincipals tp
                JOIN tmovies tm ON tp.tconst = tm.tconst
                WHERE tp.nconst = %s
                  AND (tp.category = 'actor' OR tp.category = 'actress')
                  AND tm."startYear" IS NOT NULL
                ORDER BY tm."startYear" DESC, tm."primaryTitle" ASC
                LIMIT 5
                """,
                (nconst,),
            )
            played_in: list[str] = [row[0] for row in cur.fetchall()]

        with connection.cursor() as cur:
            cur.execute(
                """
                SELECT nb2.primaryname, COUNT(DISTINCT tp1.tconst) AS shared_count
                FROM tprincipals tp1
                JOIN tprincipals tp2 ON tp1.tconst = tp2.tconst
                JOIN nbasics nb2 ON tp2.nconst = nb2.nconst
                WHERE tp1.nconst = %s
                  AND tp2.nconst != tp1.nconst
                  AND (tp2.category = 'actor' OR tp2.category = 'actress')
                GROUP BY nb2.primaryname
                ORDER BY shared_count DESC, nb2.primaryname ASC
                LIMIT 5
                """,
                (nconst,),
            )
            costar_name_to_count: dict[str, int] = {
                row[0]: row[1] for row in cur.fetchall()
            }

        actors.append(
            Actor(
                nconst=nconst,
                name=name,
                played_in=played_in,
                costar_name_to_count=costar_name_to_count,
            )
        )
    return actors
