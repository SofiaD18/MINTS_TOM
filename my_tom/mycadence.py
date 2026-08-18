from datetime import datetime, timedelta
from dateutil.parser import parse

from tom_observations.cadences.resume_cadence_after_failure import (
    ResumeCadenceAfterFailureStrategy,
)


class MyCadenceStrategy(ResumeCadenceAfterFailureStrategy):
    name = 'TDE Adaptive Cadence'

    description = """
    Adaptive cadence for TDE follow-up observations:

    - First 24 hours: every 2 hours
    - Days 2-3: every 6 hours
    - After 3 days: every 24 hours
    """

    def advance_window(
        self,
        observation_payload,
        start_keyword='start',
        end_keyword='end',
    ):
        """
        Determine the next observation time based on the elapsed
        time since the start of the TDE follow-up.
        """

        # For now, use the start time of the previous observation
        # as the reference point.
        previous_start = parse(observation_payload[start_keyword])

        # Determine how long ago the previous observation occurred.
        elapsed = datetime.now(previous_start.tzinfo) - previous_start

        if elapsed < timedelta(hours=24):
            cadence_hours = 2

        elif elapsed < timedelta(hours=72):
            cadence_hours = 6

        else:
            cadence_hours = 24

        window_length = (
            parse(observation_payload[end_keyword])
            - parse(observation_payload[start_keyword])
        )

        new_start = previous_start + timedelta(hours=cadence_hours)

        # Don't schedule something in the past.
        now = datetime.now(previous_start.tzinfo)

        if new_start < now:
            new_start = now

        new_end = new_start + window_length

        observation_payload[start_keyword] = new_start.isoformat()
        observation_payload[end_keyword] = new_end.isoformat()

        return observation_payload

    def update_observation_payload(self, observation_payload):
        """
        Final customization hook before the observation is submitted.
        """

        return observation_payload