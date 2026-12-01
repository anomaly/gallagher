""" Test Competency endpoints

"""

import pytest

from gallagher.cc import APIClient
from gallagher.dto.utils import HrefMixin
from gallagher.dto.detail import CompetencyDetail
from gallagher.dto.response import CompetencyResponse
from gallagher.cc.competencies import Competency
from gallagher.dto.summary.competency import CompetencySummary
from tests.data_spoofing import spoofCompetencySummary


@pytest.fixture
async def competency_summary(api_client: APIClient) -> CompetencyResponse:
    """Makes a single call to the competency list"""

    # Fill it with dummy data
    for _ in range(1, 3):
        await api_client.competencies.create(
            spoofCompetencySummary()
        )

    response = await api_client.competencies.list()
    print(response)
    return response


async def test_competency_list(competency_summary: CompetencyResponse):
    """Test listing competencies"""
    assert type(competency_summary) is CompetencyResponse
    assert type(competency_summary.results) is list
    assert len(competency_summary.results) > 0


async def test_competency_detail(
    api_client: APIClient,
    competency_summary: CompetencyResponse,
):
    print(competency_summary);
    """Test getting the details of a competency"""
    for c_summary in competency_summary.results:
        if not c_summary.id:
            pytest.skip(
                'Competency summary missing id, cannot retrieve detail.')
        c_detail = await api_client.competencies.retrieve(c_summary.id)
        assert type(c_detail) is CompetencyDetail
        assert c_detail.id == c_summary.id
