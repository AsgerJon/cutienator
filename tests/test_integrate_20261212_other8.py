"""
TestIntegrate20261212Other8 checks, for the integration of 2026-12-12
(group 'other8'), that RetakeExpert leaves alone the 18 ritual files the
gap group 'sensors_remote' edited by hand on 2026-12-12 at the finishing
class run: the 16 filters of QtSensors, each with a Cute++ class written
by hand, and q_sensor and q_remote_object_node, each with rituals added
by hand. Each file is retaken in a folder of its own, by a generator
made for the test, with no header folder, no tree and no compiler, in
three ways for a filter: as CuteClassExpert decides now (no Cute++ class,
as '_findCuteClass' takes the destructor the compiler declares itself
for a private one), as it would once that destructor is skipped (a
Cute++ class taking the two functions a class of Python can write anew),
and as it would once the take says yes to the key of QSensorFilter's
'filter' as well. In each, the ritual file and its sigil file stay as
the hand left them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import re
import shutil
import sys
import tempfile
import types
from typing import TYPE_CHECKING
from unittest import TestCase, main

#  The repository, and its 'bin', where the tooling lives, beside 'src'.
REPOSITORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = os.path.join(REPOSITORY, 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling.ritual_experts import (  # noqa: E402
  ConditionExpert, CopyExpert, CuteClassExpert, ProbeExpert, RetakeExpert)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

  Record = Dict[str, Any]

RITUALS = os.path.join(
  REPOSITORY, 'src', 'cutienator', 'occult', 'rituals')
BY_HAND = os.path.join(REPOSITORY, 'bin', 'dev_tooling', 'by_hand.txt')

#  The 16 filters of QtSensors, each by its class and the stem of its
#  ritual file.
FILTERS = (
  ('QAccelerometerFilter', 'q_accelerometer_filter'),
  ('QAmbientLightFilter', 'q_ambient_light_filter'),
  ('QAmbientTemperatureFilter', 'q_ambient_temperature_filter'),
  ('QCompassFilter', 'q_compass_filter'),
  ('QGyroscopeFilter', 'q_gyroscope_filter'),
  ('QHumidityFilter', 'q_humidity_filter'),
  ('QIRProximityFilter', 'q_i_r_proximity_filter'),
  ('QLidFilter', 'q_lid_filter'),
  ('QLightFilter', 'q_light_filter'),
  ('QMagnetometerFilter', 'q_magnetometer_filter'),
  ('QOrientationFilter', 'q_orientation_filter'),
  ('QPressureFilter', 'q_pressure_filter'),
  ('QProximityFilter', 'q_proximity_filter'),
  ('QRotationFilter', 'q_rotation_filter'),
  ('QTapFilter', 'q_tap_filter'),
  ('QTiltFilter', 'q_tilt_filter'),
)

#  The two other files, each by its part, its class and its stem, with
#  the rituals a hand added, which RitualGenerator does not write.
OTHERS = (
  ('QtSensors', 'QSensor', 'q_sensor', (
    'ritual_cute_sensor_rates_size', 'ritual_cute_sensor_rate_at')),
  ('QtRemoteObjects', 'QRemoteObjectNode', 'q_remote_object_node', (
    'ritual_cute_register_external_schema',
    'ritual_cute_ro_source_location_make',
    'ritual_cute_ro_source_location_drop',
    'ritual_cute_ro_source_location_name',
    'ritual_cute_ro_source_location_info')),
)

#  The key of QSensorFilter's 'filter(QSensorReading *)', which Qt's own
#  private override in each filter hands on to the typed 'filter'.
SENSOR_FILTER_KEY = '_ZN13QSensorFilter6filterEP14QSensorReading'

#  What the generator made for the test would write as the Cute++ class:
#  where it lands in a file, the hand's Cute++ class was replaced.
WRITTEN_ANEW = '//  THE CUTE++ CLASS AS THE TEST WRITES IT'


def _kindOf(ritualName: str, className: str) -> str:
  """Gives the kind of the plan of a ritual, as RitualGenerator names
  it, by its name."""
  if ritualName.startswith('ritual_take_'):
    return 'take'
  if ritualName.startswith('ritual_own_'):
    return 'own'
  if ritualName.startswith('ritual_meta_type_'):
    return 'meta type'
  if ritualName.startswith('ritual_method_list_'):
    return 'method list'
  if re.search(r'%sC[12]E' % len(className.split('::')[-1]), ritualName):
    return 'constructor'
  return 'method'


def _generator(part: str, className: str, stem: str, text: str,
               sigils: Dict[str, List[str]], names: List[str],
               keys: List[str]) -> Any:
  """Gives a generator of one class, for RetakeExpert: it writes the
  rituals of 'names', each as the file has it, with the sigil the file
  has, and a Cute++ class taking the functions of 'keys', or none where
  'keys' is empty."""
  path = '%s.cpp' % stem
  written = []  # type: List[Record]
  for name in names:
    start, end = RetakeExpert.findRitual(text, name, path)
    written.append(dict(
      ritualName=name, kind=_kindOf(name, className),
      text=text[start:end], bare=text[start:end], arguments=(),
      giving=dict(kind='number'), sigil=sigils[name]))
  probe = types.SimpleNamespace(
    findShippedHead=lambda: None, probeText=lambda one: ({}, {}, set()))
  cute = types.SimpleNamespace(
    hasCuteClass=lambda: bool(keys),
    getOverridable=lambda: [dict(key=key) for key in keys],
    writeCuteClass=lambda: WRITTEN_ANEW, writeOwnClass=lambda owned: '')
  copy = types.SimpleNamespace(
    getSourceText=lambda: '', getRefusedAsWritten=lambda: '')
  conditions = types.SimpleNamespace(getFileConditions=lambda: ())
  experts = {
    ProbeExpert: probe, CuteClassExpert: cute, CopyExpert: copy,
    ConditionExpert: conditions}
  return types.SimpleNamespace(
    getExpert=experts.__getitem__, getFileStem=lambda: stem,
    getPartName=lambda: part, getClassName=lambda: className,
    getCuteClassName=lambda: 'Cute%s' % className.replace('::', '_'),
    getWritten=lambda: (*written,), getClosedRituals=lambda: (),
    getSigils=lambda: {plan['ritualName']: plan['sigil']
                       for plan in written})


class TestIntegrate20261212Other8(TestCase):
  """RetakeExpert leaves the 18 ritual files edited by hand on
  2026-12-12 by the gap group 'sensors_remote' as the hand left them."""

  def _retake(self, part: str, className: str, stem: str,
              leave: Tuple[str, ...], keys: List[str]) -> Record:
    """Retakes a copy of the shipped ritual file of 'stem' in a folder of
    its own, by a generator that writes every ritual of the file but
    those of 'leave', with a Cute++ class taking 'keys'. Checks that both
    files stay as they are, and gives what RetakeExpert did."""
    shipped = os.path.join(RITUALS, '%sRituals' % part)
    with open(os.path.join(shipped, '%s.cpp' % stem)) as file:
      text = file.read()
    with open(os.path.join(shipped, '%s.json' % stem)) as file:
      jsonText = file.read()
    sigils = json.loads(jsonText)['sigils']
    names = [name for name in sigils if name not in leave]
    generator = _generator(
      part, className, stem, text, sigils, names, keys)
    byHand = RetakeExpert.readByHand(BY_HAND)
    with tempfile.TemporaryDirectory() as folder:
      for ending in ('.cpp', '.json'):
        shutil.copy(os.path.join(shipped, stem + ending), folder)
      expert = RetakeExpert()
      expert.__ritual_generator__ = generator
      done = expert.retake(folder, byHand)
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        after = file.read()
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        jsonAfter = file.read()
    self.assertEqual(after, text, '%s: %r' % (stem, done))
    self.assertEqual(jsonAfter, jsonText, '%s: %r' % (stem, done))
    self.assertNotIn(WRITTEN_ANEW, after)
    self.assertTrue(done.get('byHand'), done)
    self.assertFalse(done.get('keys'), done)
    self.assertFalse(done.get('added'), done)
    self.assertFalse(done.get('anew'), done)
    self.assertFalse(done.get('closed'), done)
    return done

  @staticmethod
  def _handKeys(part: str, stem: str) -> List[str]:
    """Gives the keys the take of the Cute++ class of a shipped ritual
    file says yes to, as RetakeExpert reads them."""
    with open(os.path.join(RITUALS, '%sRituals' % part,
                           '%s.cpp' % stem)) as file:
      text = file.read()
    found = RetakeExpert.__take_key__.findall(text)
    return [''.join(re.findall(r'"([^"]*)"', one)) for one in found]

  def test_the_18_files_are_edited_by_hand(self) -> None:
    """'by_hand.txt' names each of the 18 files 'EDITED', as RetakeExpert
    reads it."""
    byHand = RetakeExpert.readByHand(BY_HAND)
    wanted = [('QtSensors', stem) for _, stem in FILTERS]
    wanted.extend((part, stem) for part, _, stem, _ in OTHERS)
    self.assertEqual(len(wanted), 18)
    for key in wanted:
      self.assertEqual(byHand.get(key), 'EDITED', key)

  def test_filter_takes_three_keys(self) -> None:
    """The take of each hand's Cute++ class says yes to the typed
    'filter', QSensorFilter's 'setSensor' and QSensorFilter's
    'filter'."""
    for className, stem in FILTERS:
      keys = self._handKeys('QtSensors', stem)
      self.assertEqual(len(keys), 3, stem)
      self.assertIn(SENSOR_FILTER_KEY, keys, stem)
      self.assertIn('_ZN13QSensorFilter9setSensorEP7QSensor', keys, stem)

  def test_filters_as_cute_class_expert_decides_now(self) -> None:
    """With no Cute++ class, as CuteClassExpert decides now, RitualGenerator
    writes neither the constructor nor the take; the hand's Cute++ class,
    constructor and take stay, as the take table would lose keys."""
    for className, stem in FILTERS:
      leave = (
        'ritual_take_%s' % className,
        'ritual_ZN%d%sC1Ev' % (len(className), className))
      done = self._retake('QtSensors', className, stem, leave, [])
      self.assertEqual(done['did'], 'kept', done)
      self.assertIn('the take table would lose', done.get('why', ''))

  def test_filters_once_the_destructor_is_skipped(self) -> None:
    """With a Cute++ class taking the typed 'filter' and 'setSensor', as
    once '_findCuteClass' skips the destructor the compiler declares
    itself, the hand's Cute++ class stays: the take table would lose the
    key of QSensorFilter's 'filter'."""
    for className, stem in FILTERS:
      keys = [one for one in self._handKeys('QtSensors', stem)
              if one != SENSOR_FILTER_KEY]
      done = self._retake('QtSensors', className, stem, (), keys)
      self.assertEqual(done['did'], 'kept', done)
      self.assertIn(SENSOR_FILTER_KEY, done.get('why', ''))

  def test_a_hand_file_with_no_cute_class_names_what_is_left(self) -> None:
    """A ritual file edited by hand that ships no Cute++ class, where
    RitualGenerator would write one, stays as it is, and what RetakeExpert
    did names the functions that class would take over, for a hand to
    add (the ledger's P27)."""
    keys = ['_ZN18QCryptographicHash5resetEv',
            '_ZN18QCryptographicHash4fakeEv']
    done = self._retake(
      'QtCore', 'QCryptographicHash', 'q_cryptographic_hash', (), keys)
    self.assertEqual(done['did'], 'kept', done)
    self.assertEqual(done.get('why'), 'no Cute++ class shipped', done)
    self.assertEqual(done.get('keysLeft'), sorted(keys), done)
    done = self._retake(
      'QtCore', 'QCryptographicHash', 'q_cryptographic_hash', (), [])
    self.assertEqual(done['did'], 'same', done)
    self.assertNotIn('keysLeft', done)

  def test_filters_once_the_take_says_yes_to_all(self) -> None:
    """With a Cute++ class whose take says yes to the three keys of the
    hand's, nothing is to be brought in."""
    for className, stem in FILTERS:
      keys = self._handKeys('QtSensors', stem)
      done = self._retake('QtSensors', className, stem, (), keys)
      self.assertEqual(done['did'], 'same', done)

  def test_rituals_added_by_hand_stay(self) -> None:
    """q_sensor and q_remote_object_node keep the rituals a hand added,
    which RitualGenerator does not write, and nothing is brought in."""
    for part, className, stem, added in OTHERS:
      keys = self._handKeys(part, stem)
      self.assertTrue(keys, stem)
      done = self._retake(part, className, stem, added, keys)
      self.assertEqual(done['did'], 'same', done)


if __name__ == '__main__':
  main()
