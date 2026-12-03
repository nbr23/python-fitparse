#!/usr/bin/env python

import unittest
from fitparse.profile import MESSAGE_TYPES, FIELD_TYPES


class ProfilePatchesTestCase(unittest.TestCase):
    def test_patched_message_types_present(self):
        self.assertIn(29, MESSAGE_TYPES)
        self.assertEqual(MESSAGE_TYPES[29].name, 'location')

    def test_patched_location_message_fields(self):
        location = MESSAGE_TYPES[29]
        field_names = {f.name for f in location.fields.values()}

        self.assertEqual(
            field_names,
            {'name', 'position_lat', 'position_long', 'altitude', 'message_index'},
        )
        self.assertNotIn(3, location.fields)
        self.assertNotIn(8, location.fields)

    def test_patched_location_message_field_types(self):
        location = MESSAGE_TYPES[29]

        position_lat = location.fields[1]
        self.assertEqual(position_lat.name, 'position_lat')
        self.assertEqual(position_lat.units, 'semicircles')

        name = location.fields[0]
        self.assertEqual(name.name, 'name')
        self.assertEqual(name.type.name, 'string')

        altitude = location.fields[4]
        self.assertEqual(altitude.name, 'altitude')
        self.assertEqual((altitude.scale, altitude.offset, altitude.units), (5, 500, 'm'))

        message_index = location.fields[254]
        self.assertEqual(message_index.name, 'message_index')
        self.assertIs(message_index.type, FIELD_TYPES['message_index'])

    def test_patched_stress_level_body_battery_field(self):
        stress_level = MESSAGE_TYPES[227]
        field_names = {f.name for f in stress_level.fields.values()}

        self.assertIn('stress_level_value', field_names)
        self.assertIn('stress_level_time', field_names)

        body_battery = stress_level.fields[3]
        self.assertEqual(body_battery.name, 'body_battery')
        self.assertEqual(body_battery.units, 'percent')

    def test_patched_record_fields(self):
        record = MESSAGE_TYPES[20]
        expected = {
            90: ('performance_condition', 'sint8', None),
            136: ('wrist_heart_rate', 'uint8', 'bpm'),
            137: ('stamina_potential', 'uint8', 'percent'),
            138: ('stamina', 'uint8', 'percent'),
            143: ('body_battery', 'uint8', 'percent'),
        }
        for def_num, (name, base_type, units) in expected.items():
            field = record.fields[def_num]
            self.assertEqual((field.name, field.type.name, field.units), (name, base_type, units))
        self.assertEqual(record.fields[3].name, 'heart_rate')

    def test_patched_skin_temp_sample_message(self):
        sample = MESSAGE_TYPES[397]
        self.assertEqual(sample.name, 'skin_temp_sample')
        self.assertEqual(set(sample.fields), {1, 253})

        deviation = sample.fields[1]
        self.assertEqual((deviation.name, deviation.type.name, deviation.units), ('deviation', 'float32', 'C'))
        self.assertEqual(sample.fields[253].name, 'timestamp')

    def test_patched_wrist_temperature_message(self):
        message = MESSAGE_TYPES[512]
        self.assertEqual(message.name, 'wrist_temperature')
        self.assertEqual(set(message.fields), {0, 1, 253})

        start_time = message.fields[0]
        self.assertEqual((start_time.name, start_time.type.name), ('start_time', 'date_time'))

        temperature = message.fields[1]
        self.assertEqual(
            (temperature.name, temperature.type.name, temperature.scale, temperature.units),
            ('temperature', 'uint16', 1000, 'C'),
        )
        self.assertEqual(message.fields[253].name, 'timestamp')

    def test_patched_session_impact_load_field(self):
        session = MESSAGE_TYPES[18]
        impact_load = session.fields[221]
        self.assertEqual(
            (impact_load.name, impact_load.type.name, impact_load.scale, impact_load.offset),
            ('impact_load', 'uint32', None, None),
        )
        self.assertEqual(session.fields[253].name, 'timestamp')

    def test_patched_weekly_running_load_message(self):
        message = MESSAGE_TYPES[486]
        self.assertEqual(message.name, 'weekly_running_load')
        expected = {
            0: ('impact_load', 'uint32', None, ''),
            1: ('distance', 'uint32', 100, 'm'),
            2: ('running_tolerance', 'uint32', None, ''),
            3: ('week', 'uint16', None, ''),
        }
        self.assertEqual(set(message.fields), set(expected) | {253})
        for def_num, (name, base_type, scale, units) in expected.items():
            field = message.fields[def_num]
            self.assertEqual((field.name, field.type.name, field.scale, field.units or ''), (name, base_type, scale, units))
        self.assertEqual(message.fields[253].name, 'timestamp')

    def test_patched_running_tolerance_message(self):
        message = MESSAGE_TYPES[473]
        self.assertEqual(message.name, 'running_tolerance')
        self.assertEqual(set(message.fields), {2, 3, 253})

        distance = message.fields[2]
        self.assertEqual((distance.name, distance.type.name, distance.scale, distance.units), ('seven_day_distance', 'uint32', None, 'm'))

        tolerance = message.fields[3]
        self.assertEqual((tolerance.name, tolerance.type.name), ('running_tolerance', 'uint32'))
        self.assertEqual(message.fields[253].name, 'timestamp')


if __name__ == '__main__':
    unittest.main()
