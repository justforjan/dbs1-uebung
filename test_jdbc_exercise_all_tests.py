import pytest
from jdbc_exercise import (
    create_connection,
    query_actors,
    query_movies,
)

from entities import ConnectionConfig
from actor_fixtures import *
from movie_fixtures import *


# ---------------------------------------------------------------------------
# Shared connection fixture
# ---------------------------------------------------------------------------


@pytest.fixture(scope="module")
def config() -> ConnectionConfig:
    cfg = ConnectionConfig()
    assert cfg.username, 'provide your database username in ".env"'
    assert cfg.password, 'provide your database password in ".env"'
    return cfg


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


def test_connect_database(config: ConnectionConfig) -> None:
    with create_connection(config) as conn:
        assert not conn.closed, "connection should be open"


class TestMovies:

    def test_query_movies1_wolf_of_wall_street(self, config: ConnectionConfig) -> None:
        with create_connection(config) as conn:
            results = query_movies(conn, "Wolf of Wall Street")
        assert results == [WWS_1929, WWS_2013]


    def test_query_movies2_ghost_in_the_shell(self, config: ConnectionConfig) -> None:
        with create_connection(config) as conn:
            results = query_movies(conn, "Ghost in the Shell")
        assert results[0] == GITS_1995, 'first result should be "Ghost in the Shell" (1995)'
        assert results[0].actor_names == GITS_1995.actor_names, (
            '"Ghost in the Shell (1995)" did not contain the correct actors'
        )
        assert GITS_TNM_2015 in results, (
            'results should contain "Ghost in the Shell: The New Movie" (2015)'
        )

    def test_query_movies3_willkommen_in_berlin(self, config: ConnectionConfig) -> None:
        with create_connection(config) as conn:
            results = query_movies(conn, "Willkommen in Berlin")
        assert results == [WIB_2009]

    def test_query_movies4_a_new_hope(self, config: ConnectionConfig) -> None:
        with create_connection(config) as conn:
            results = query_movies(conn, "A New Hope")
        assert results == [ANH_1977]

    def test_query_movies5_ratatouille(self, config: ConnectionConfig) -> None:
        with create_connection(config) as conn:
            results = query_movies(conn, "Ratatouille")
        assert results == [RTT_2007]
        for movie in results:
            assert len(movie.actor_names) in (10, 11), (
                f"Expected 10 or 11 actors, but got {len(movie.actor_names)}"
            )

    def test_query_movies6_hypocrisy(selfs, config: ConnectionConfig) -> None:
        with create_connection(config) as conn:
            results = query_movies(conn, "Hypocrisy")
        assert results == [HYP_1916, HYP_1968]


class TestActors:

    def test_query_actors1_anne_hathaway(self, config: ConnectionConfig) -> None:
        with create_connection(config) as conn:
            results = query_actors(conn, "Anne Hathaway")
        assert len(results) == 1
        assert results[0] == ANNE_HATHAWAY

    def test_query_actors2_freeman(self, config: ConnectionConfig) -> None:
        with create_connection(config) as conn:
            results = query_actors(conn, "Freeman")
        assert results == [MORGAN_FREEMAN, FREEMAN_WOOD, KATHLEEN_FREEMAN, HOWARD_FREEMAN, MONA_FREEMAN]

    def test_query_actors3_luna(self, config: ConnectionConfig) -> None:
        with create_connection(config) as conn:
            results = query_actors(conn, "Luna")
        assert results == [ALVARO_LUNA, MANUEL_LUNA, CONSUELO_LUNA, DIEGO_LUNA, LUNA_MAYA]
        assert results[3].played_in == DIEGO_LUNA.played_in
        assert results[3].costar_name_to_count in (
            DIEGO_LUNA.costar_name_to_count,
            DIEGO_LUNA_ACTORS_ONLY.costar_name_to_count,
        ), (
            f"Expected {DIEGO_LUNA.costar_name_to_count} or "
            f"{DIEGO_LUNA_ACTORS_ONLY.costar_name_to_count} "
            f"but got {results[3].costar_name_to_count}"
        )

    def test_query_actors_jack_black(self, config: ConnectionConfig) -> None:
        with create_connection(config) as conn:
            results = query_actors(conn, "Jack Black")
        assert results == [JACK_BLACK, JACK_BLACK2]

        expected_first_four = [
            "Borderlands",
            "Kung Fu Panda 4",
            "Free LSD",
            "The Super Mario Bros. Movie",
        ]
        actual = results[0].played_in
        assert actual[:4] == expected_first_four

        last_movie = actual[-1]
        assert "Apollo 10" in last_movie, (
            f"Expected last movie to contain 'Apollo 10', but was: {last_movie}"
        )