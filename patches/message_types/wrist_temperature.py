import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
from generate_profile import MessageInfo, FieldInfo

MESSAGE_INFO = MessageInfo(
    name='wrist_temperature',
    num=512,
    group_name='',
    fields=[
        FieldInfo(
            name='start_time',
            type='date_time',
            num=0,
            scale=None,
            offset=None,
            units='',
            components=[],
            subfields=[],
            comment='Inferred: start of the first temperature slot, on a 30-minute boundary'
        ),
        FieldInfo(
            name='temperature',
            type='uint16',
            num=1,
            scale=1000,
            offset=None,
            units='C',
            components=[],
            subfields=[],
            comment='Inferred: 48 slots, one per 30 minutes from start_time, unused slots invalid; '
                    'overnight values track skin_temp_sample'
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
    comment='Undocumented 24/7 wrist temperature, found only in Metrics files of watches that record it'
)
