""" Create fake data for testing purposes

"""

from faker import Faker

from gallagher.dto.summary.competency import CompetencySummary
from gallagher.dto.summary.elevator import ElevatorSummary
from gallagher.dto.summary.fence_zone import FenceZoneSummary
from gallagher.dto.summary.interlock_group import InterlockGroupSummary

fake = Faker()

def name_factory():
    return fake.name()

def competency_summary_factory():
    return CompetencySummary(
        name=fake.name(),
        # TODO: Placeholder
        id=fake.word(),
        href=fake.url()
    )

def elevator_summary_factory():
    return ElevatorSummary(
        # TODO: Placeholder
        name=fake.name(),
        # TODO: Placeholder
        id=fake.word(),
        href=fake.url()
    )

def interlock_group_summary_factory():
    return InterlockGroupSummary(
        # TODO: Placeholder
        name=fake.name(),
        # TODO: Placeholder
        id=fake.word(),
        href=fake.url()
    )

def fence_zone_summary_factory():
    return FenceZoneSummary(
        # TODO: Placeholder
        name=fake.name(),
        # TODO: Placeholder
        id=fake.word(),
        href=fake.url()
    )