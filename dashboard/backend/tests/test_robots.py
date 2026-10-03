"""Multi-robot registry/API contract tests."""


def test_robot_registry_lists_booster_and_unitree(
    mock_client,
):
    response = mock_client.get(
        "/api/robots"
    )

    assert response.status_code == 200

    robots = response.json()

    ids = {
        robot["id"]
        for robot in robots
    }

    assert ids == {
        "booster_t2",
        "unitree_r1",
    }


def test_booster_is_default_active_robot(
    mock_client,
):
    response = mock_client.get(
        "/api/robots/active"
    )

    assert response.status_code == 200

    assert (
        response.json()["robot"]["id"]
        == "booster_t2"
    )


def test_unitree_is_selectable_for_its_motions_path(
    mock_client,
):
    # Stage 19: selection is metadata only; it builds no Unitree runtime.
    response = mock_client.post(
        "/api/robots/active/unitree_r1"
    )

    assert response.status_code == 200

    assert (
        "unitree_r1"
        == response.json()["robot"]["id"]
    )


def test_unknown_robot_rejected(
    mock_client,
):
    response = mock_client.post(
        "/api/robots/active/not_a_robot"
    )

    assert response.status_code == 404
