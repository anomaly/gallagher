""" Test Interlock Group endpoints

"""

import pytest

from gallagher.cc import APIClient
from gallagher.dto.detail import InterlockGroupDetail
from gallagher.dto.response import InterlockGroupResponse
from gallagher.cc.interlock_groups import InterlockGroup
from gallagher.exception import NotFoundException, UnlicensedFeatureException
from tests.data_factory import interlock_group_summary_factory, name_factory

async def test_interlock_group_create_modify_delete(api_client: APIClient):
    """Tests creating, modifying, and deleting an interlock group."""

    try:
        test_data = interlock_group_summary_factory()

        # Create the group
        await api_client.interlock_groups.create(test_data)

        # Make sure the group was successfully created
        await api_client.interlock_groups.retrieve(test_data.id)

        # Try modifying a property of the group
        test_data.name = name_factory()
        await api_client.interlock_groups.modify(test_data.id, test_data)

        # Try deleting the group
        assert api_client.interlock_groups.delete(test_data.id)
    except (UnlicensedFeatureException, NotFoundException):
        pytest.skip("Missing license")


@pytest.fixture
async def interlock_group_summary(api_client: APIClient) -> InterlockGroupResponse:
    """Makes a single call to the interlock group list"""
    
    try:
        # Fill it with dummy data
        for _ in range(1, 3):
            await api_client.interlock_groups.create(
                interlock_group_summary_factory()
            )
        response = await api_client.interlock_groups.list()
        return response
    except (UnlicensedFeatureException, NotFoundException):
        pytest.skip("Missing license")


async def test_interlock_group_list(interlock_group_summary: InterlockGroupResponse):
    """Test listing interlock groups"""
    assert type(interlock_group_summary) is InterlockGroupResponse
    assert type(interlock_group_summary.results) is list
    assert len(interlock_group_summary.results) > 0


async def test_interlock_group_detail(
    api_client: APIClient,
    interlock_group_summary: InterlockGroupResponse,
):
    """Test getting the details of an interlock group"""
    for ig_summary in interlock_group_summary.results:
        ig_detail = await api_client.interlock_groups.retrieve(ig_summary.id)
        assert type(ig_detail) is InterlockGroupDetail
        assert ig_detail.id == ig_summary.id
