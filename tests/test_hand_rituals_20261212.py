"""
TestHandRituals20261212 tests the rituals rewritten by hand on
2026-12-12 (core review of 2026-12-12, findings 5 and 28): the setter
rituals of the 'const char *' data members give the member a copy of the
letters that lives as long as the program, and the ritual of
'QAspectEngine::setRootEntity' takes no address as a pointer to none.
The texts of the ritual files are checked here; what the setters keep
is checked against the real QtCore target file, and skipped, saying so,
where that file still has the old rituals: Summon builds the new ones.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os

from worktoy.work_test import BaseTest

import cutienator

_RITUALS = os.path.join(
  os.path.dirname(os.path.abspath(cutienator.__file__)), 'occult',
  'rituals')
#  (stem, cute class, member, setter ritual, getter ritual)
_KEPT = (
  ('q_message_log_context', 'QMessageLogContext', 'file',
   'ritual_set_18QMessageLogContext4file',
   'ritual_get_18QMessageLogContext4file'),
  ('q_message_log_context', 'QMessageLogContext', 'function',
   'ritual_set_18QMessageLogContext8function',
   'ritual_get_18QMessageLogContext8function'),
  ('q_message_log_context', 'QMessageLogContext', 'category',
   'ritual_set_18QMessageLogContext8category',
   'ritual_get_18QMessageLogContext8category'),
  ('q_meta_method_argument', 'QMetaMethodArgument', 'name',
   'ritual_set_19QMetaMethodArgument4name',
   'ritual_get_19QMetaMethodArgument4name'),
  ('q_meta_method_return_argument', 'QMetaMethodReturnArgument', 'name',
   'ritual_set_25QMetaMethodReturnArgument4name',
   'ritual_get_25QMetaMethodReturnArgument4name'),
  ('q_property_binding_source_location',
   'QPropertyBindingSourceLocation', 'fileName',
   'ritual_set_30QPropertyBindingSourceLocation8fileName',
   'ritual_get_30QPropertyBindingSourceLocation8fileName'),
  ('q_property_binding_source_location',
   'QPropertyBindingSourceLocation', 'functionName',
   'ritual_set_30QPropertyBindingSourceLocation12functionName',
   'ritual_get_30QPropertyBindingSourceLocation12functionName'),
  ('q_string_converter__interface', 'QStringConverter.Interface',
   'name', 'ritual_set_16QStringConverter9Interface4name',
   'ritual_get_16QStringConverter9Interface4name'),
)
_ROOT_ENTITY = (
  'ritual_ZN8Qt3DCore13QAspectEngine13setRootEntityE14QSharedPointer'
  'INS_7QEntityEE')


def _ritualText(part: str, stem: str, name: str) -> str:
  """Gives the text of the ritual 'name' of a ritual file, from its
  'extern' line to its closing '}'."""
  path = os.path.join(_RITUALS, '%sRituals' % part, '%s.cpp' % stem)
  with open(path) as file:
    text = file.read()
  at = text.index(' %s(' % name)
  start = text.rindex('\nextern "C"', 0, at)
  return text[start + 1:text.index('\n}\n', at) + 2]


def _cuteObject(dotted: str) -> object:
  """Gives a new object of the cute class of QtCore named, as
  'QStringConverter.Interface'."""
  from cutienator import QtCore
  found = QtCore
  for name in dotted.split('.'):
    found = getattr(found, name)
  return found()


class TestHandRituals20261212(BaseTest):
  """The rituals rewritten by hand on 2026-12-12."""

  def test_setters_keep_a_copy_in_text(self) -> None:
    """Each setter of a 'const char *' member gives the member the kept
    copy, never the address Python hands over."""
    for stem, _, member, setter, _ in _KEPT:
      with self.subTest(setter=setter):
        body = _ritualText('QtCore', stem, setter)
        self.assertIn('static QAtomicPointer<Kept> keptFirst;', body)
        self.assertIn('char *copy = new char[size + 1];', body)
        self.assertTrue(body.endswith('  self->%s = kept;\n}' % member))
        self.assertNotIn('self->%s = value;' % member, body)

  def test_setters_keep_the_letters(self) -> None:
    """A text made for the call reads back after many allocations of
    the same size, where the freed letters would have been taken."""
    for _, className, member, setter, getter in _KEPT:
      with self.subTest(setter=setter):
        target = _cuteObject(className)
        probe = b'probe of the target file'
        target.uglySide.call(setter, probe)
        given = ctypes.cast(ctypes.c_char_p(probe), ctypes.c_void_p).value
        if target.uglySide.call(getter) == given:
          self.skipTest('needs %s as it is since 2026-12-12: the QtCore '
                        'target file here has the setter of before; '
                        'Summon builds the new' % setter)
        text = '%s_' % member + 'x' * 40
        setattr(target, member, ''.join(text))
        junk = [bytes([65]) * (len(text) + 1) for _ in range(20000)]
        self.assertEqual(getattr(target, member), text)
        del junk
        setattr(target, member, ''.join(text))
        self.assertEqual(getattr(target, member), text)

  def test_set_root_entity_takes_none_in_text(self) -> None:
    """The ritual of 'setRootEntity' takes the address of the shared
    pointer the class file hands over, and none as a pointer to none."""
    body = _ritualText('Qt3DCore', 'qt3_d_core__q_aspect_engine',
                       _ROOT_ENTITY)
    self.assertIn('const QSharedPointer<Qt3DCore::QEntity> *root)', body)
    self.assertIn(
      'root ? *root : QSharedPointer<Qt3DCore::QEntity>()', body)
    self.assertNotIn('setRootEntity(*root)', body)
