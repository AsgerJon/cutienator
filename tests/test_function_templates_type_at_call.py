"""
TestFunctionTemplatesTypeAtCall tests the templates of Qt that choose a
type at the call, written by hand on 2026-12-06: the type is an argument,
as 'QMetaType::fromType<QColor>()' is 'QMetaType.fromType(QColor)'. They
run against the real target files. Where a check stands on a ritual the
target files here do not have yet (MetaTypeExpert's, or one written by
hand on 2026-12-06), it is skipped, saying so: the four horsemen build
them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestFunctionTemplatesTypeAtCall(BaseTest):
  """The type chosen at the call, as an argument."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def test_meta_types_of_known_types(self) -> None:
    """Python's own types, QObjects and types Qt knows by name."""
    from cutienator.QtCore import QMetaType, QTimer, QVariant
    from cutienator.QtGui import QColor
    self.assertEqual(QMetaType.fromType(int).name(), 'int')
    self.assertEqual(QMetaType.fromType(str).name(), 'QString')
    self.assertEqual(QMetaType.fromType(QTimer).name(), 'QTimer')
    self.assertEqual(QMetaType.fromType(QVariant).name(), 'QVariant')
    self.assertEqual(QMetaType.fromType(QColor).name(), 'QColor')
    with self.assertRaises(TypeError):
      QMetaType.fromType(object)

  def test_meta_types_by_the_ritual(self) -> None:
    """A value class and a specialization Qt knows no name of, by the
    ritual MetaTypeExpert writes; a QVariant of them then works."""
    from cutienator.QtCore import QFileInfo, QList, QMetaType, QVariant
    self._orSkip(lambda: QMetaType.fromType(QFileInfo))
    self.assertEqual(QMetaType.fromType(QFileInfo).name(), 'QFileInfo')
    box = QVariant.fromValue(QFileInfo('/tmp/x.txt'))
    self.assertEqual(box.value(QFileInfo).fileName(), 'x.txt')
    listType = self._orSkip(lambda: QMetaType.fromType(QList[int]))
    self.assertEqual(listType.name(), 'QList<int>')

  def test_meta_objects_and_enums(self) -> None:
    """The meta-object of a QObject, a gadget and a namespace, and an
    enum found in it."""
    from cutienator.QtCore import (QFileInfo, QLocale, QMetaEnum,
                                   QMetaObject, QTimer, Qt)
    self.assertEqual(
        QMetaObject.staticMetaObject(QTimer).className(), 'QTimer')
    from cutienator.occult import Rituals
    if 'ritual_method_list_QLocale' not in Rituals.getSigils('QtCore'):
      self.skipTest('needs the ritual files of the finishing class run '
                    'with MetaTypeExpert')
    gadget = self._orSkip(lambda: QMetaObject.staticMetaObject(QLocale))
    self.assertEqual(gadget.className(), 'QLocale')
    with self.assertRaises(TypeError):
      QMetaObject.staticMetaObject(QFileInfo)
    space = self._orSkip(lambda: QMetaObject.staticMetaObject(Qt))
    self.assertEqual(space.className(), 'Qt')
    align = QMetaEnum.fromType(Qt.AlignmentFlag)
    self.assertTrue(align.isFlag())
    language = QMetaEnum.fromType(QLocale.Language)
    self.assertGreater(language.keyToValue('Danish')[0], 0)

  def test_containers(self) -> None:
    """What Qt knows of a specialization as a sequence or a map."""
    from cutienator.QtCore import (QList, QMap, QMetaAssociation,
                                   QMetaSequence)
    sequence = self._orSkip(lambda: QMetaSequence.fromContainer(QList[int]))
    self.assertEqual(sequence.valueMetaType().name(), 'int')
    mapped = self._orSkip(
        lambda: QMetaAssociation.fromContainer(QMap[str, str]))
    self.assertEqual(mapped.keyMetaType().name(), 'QString')

  def test_a_converter_of_python(self) -> None:
    """Qt converts by a function of Python, as registered."""
    from cutienator.QtCore import QFileInfo, QMetaType, QVariant
    done = self._orSkip(lambda: QMetaType.registerConverter(
        QFileInfo, str, lambda info: 'file:' + info.fileName()))
    self.assertTrue(done)
    box = QVariant.fromValue(QFileInfo('/tmp/abc'))
    self.assertEqual(box.value(str), 'file:abc')
    QMetaType.unregisterConverterFunction(
        QMetaType.fromType(QFileInfo), QMetaType.fromType(str))

  def test_value_in_place(self) -> None:
    """What the box holds, changed in place, as 'emplace' gives it back
    (by '_findInPlace', on Qt's public 'data')."""
    from cutienator.QtCore import QVariant
    box = QVariant(5)
    place = box._findInPlace(int)
    self.assertIsInstance(place, ctypes.c_int)
    place.value = 7
    self.assertEqual(box.value(), 7)
    with self.assertRaises(TypeError):
      box._findInPlace(float)
    with self.assertRaises(TypeError):
      box._findInPlace(str)

  def test_encoded_revision(self) -> None:
    """The class of the number as an argument; Qt's refusal too."""
    from cutienator.cute import quint8, quint16
    from cutienator.QtCore import QTypeRevision
    revision = QTypeRevision.fromVersion(1, 2)
    encoded = revision.toEncodedVersion(quint16)
    self.assertIsInstance(encoded, quint16)
    self.assertEqual(int(encoded), 258)
    self.assertEqual(
        QTypeRevision.fromVersion(3, 4).toEncodedVersion(int), 772)
    with self.assertRaises(TypeError):
      revision.toEncodedVersion(quint8)

  def test_permission_value(self) -> None:
    """Qt's public template value<T>() for a permission class: None for a
    permission of another class; what is no permission class is refused
    before C++."""
    from cutienator.QtCore import QCameraPermission, QPermission
    self.assertIsNone(
        self._orSkip(lambda: QPermission().value(QCameraPermission)))
    for wrong in (int, QPermission, 5, None):
      with self.assertRaises(TypeError):
        QPermission().value(wrong)

