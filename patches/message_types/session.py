import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
from generate_profile import MessageInfo, FieldInfo

MESSAGE_INFO = MessageInfo(
    name='session',
    num=18,
    group_name='',
    fields=[
        FieldInfo(
            name='impact_load',
            type='uint32',
            num=221,
            scale=None,
            offset=None,
            units='',
            components=[],
            subfields=[],
            comment='Inferred: present on runs only, roughly proportional to distance and varying with intensity; '
                    'a weekly running load metric accumulates exactly these values. Base type unconfirmed, uint32 assumed'
        ),
    ],
    comment=''
)
