import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
from generate_profile import MessageInfo, FieldInfo

MESSAGE_INFO = MessageInfo(
    name='running_tolerance',
    num=473,
    group_name='',
    fields=[
        FieldInfo(
            name='seven_day_distance',
            type='uint32',
            num=2,
            scale=None,
            offset=None,
            units='m',
            components=[],
            subfields=[],
            comment='Inferred: running distance over the last 7 local days, rising by each run\'s total_distance '
                    'and falling at local midnight as a run turns 7 days old'
        ),
        FieldInfo(
            name='running_tolerance',
            type='uint32',
            num=3,
            scale=None,
            offset=None,
            units='',
            components=[],
            subfields=[],
            comment='Inferred: always equal to weekly_running_load running_tolerance of the same write'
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
    comment='Undocumented running tolerance state, found only in Metrics files of watches that rate running tolerance; '
            'fields 0, 1 and 4-8 are left undocumented'
)
