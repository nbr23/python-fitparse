import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
from generate_profile import MessageInfo, FieldInfo

MESSAGE_INFO = MessageInfo(
    name='weekly_running_load',
    num=486,
    group_name='',
    fields=[
        FieldInfo(
            name='impact_load',
            type='uint32',
            num=0,
            scale=None,
            offset=None,
            units='',
            components=[],
            subfields=[],
            comment='Inferred: week-to-date sum of session impact_load, each run adding exactly its own value; '
                    'resets to 0 at local midnight starting Monday'
        ),
        FieldInfo(
            name='distance',
            type='uint32',
            num=1,
            scale=100,
            offset=None,
            units='m',
            components=[],
            subfields=[],
            comment='Inferred: week-to-date running distance, each run adding its session total_distance; '
                    'resets with impact_load'
        ),
        FieldInfo(
            name='running_tolerance',
            type='uint32',
            num=2,
            scale=None,
            offset=None,
            units='',
            components=[],
            subfields=[],
            comment='Inferred: always equal to running_tolerance field 3 of the same write; '
                    'in impact_load units, the weekly load the watch rates as tolerable'
        ),
        FieldInfo(
            name='week',
            type='uint16',
            num=3,
            scale=None,
            offset=None,
            units='',
            components=[],
            subfields=[],
            comment='Inferred: whole weeks from Monday 1990-01-01 to the local day the totals belong to'
        ),
        FieldInfo(
            name='timestamp',
            type='date_time',
            num=253,
            scale=None,
            offset=None,
            units='s',
            components=[],
            subfields=[],
            comment=''
        ),
    ],
    comment='Undocumented week-to-date running totals, found only in Metrics files of watches that rate running tolerance'
)
