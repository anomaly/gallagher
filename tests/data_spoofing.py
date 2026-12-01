""" Create fake data for testing purposes

"""

from faker import Faker

from gallagher.dto.summary.competency import CompetencySummary
from gallagher.dto.detail.division import DivisionDetail
from gallagher.dto.utils import HrefMixin

fake = Faker()

def spoofCompetencySummary():
    return CompetencySummary(
        name=fake.department(),
        description=fake.job(),
        division=DivisionDetail(
            name=fake.department(),
            description=fake.job(),
            server_display_name=fake.building_name,
            parent=HrefMixin(href=fake.url())
        )
    )