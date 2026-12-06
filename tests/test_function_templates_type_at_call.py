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

  def test_typed_data_in_place(self) -> None:
    """What the box holds, changed in place."""
    from cutienator.QtCore import QVariant
    box = QVariant(5)
    place = box.typedData(int)
    self.assertIsInstance(place, ctypes.c_int)
    place.value = 7
    self.assertEqual(box.value(), 7)
    with self.assertRaises(TypeError):
      box.typedData(float)
    with self.assertRaises(TypeError):
      box.typedData(str)

  def test_encoded_revision(self) -> None:
    """The class of the number as an argument; Qt's refusal too."""
    from cutienator.cute import quint8, quint16
    from cutienator.QtCore import QTypeRevision
    revision = QTypeRevision(1, 2)
    encoded = revision.toEncodedVersion(quint16)
    self.assertIsInstance(encoded, quint16)
    self.assertEqual(int(encoded), 258)
    self.assertEqual(QTypeRevision(3, 4).toEncodedVersion(int), 772)
    with self.assertRaises(TypeError):
      revision.toEncodedVersion(quint8)

  def test_the_result_store(self) -> None:
    """A result in, read through an iterator, canceled ones, all
    cleared."""
    from cutienator.QtCore import QMetaType, QtPrivate
    store = QtPrivate.ResultStoreBase()
    number = ctypes.c_int(41)
    made = QMetaType.fromType(int).create(ctypes.addressof(number))
    store.addResult(0, made)
    first = self._orSkip(lambda: store.resultAt(0).value(int))
    self.assertEqual(first, 41)
    self.assertEqual(store.resultAt(0).pointer(int).value, 41)
    store.addCanceledResults(1, 2, int)
    self._orSkip(lambda: store.clear(int))
    self.assertEqual(store.count(), 0)

  def test_javascript_values(self) -> None:
    """QJSEngine's readers, as Qt's qjsvalue_cast and fromVariant."""
    from cutienator.QtCore import QObject, QVariant
    from cutienator.QtQml import QJSEngine, QJSPrimitiveValue
    engine = QJSEngine()
    self.assertEqual(engine.fromScriptValue(engine.evaluate('6*7'), int), 42)
    self.assertEqual(
        engine.fromScriptValue(engine.evaluate('"a"+"b"'), str), 'ab')
    self.assertIs(
        engine.fromScriptValue(engine.newQObject(engine), QObject), engine)
    self.assertEqual(engine.fromVariant(QVariant(3.7), int), 3)
    self.assertEqual(engine.fromVariant(QVariant(3), float), 3.0)
    primitive = QJSPrimitiveValue(2.9)
    self.assertEqual(engine.fromPrimitiveValue(primitive, int), 2)
    self.assertIsNone(engine.fromPrimitiveValue(primitive, QObject))

  def test_javascript_operators(self) -> None:
    """The four structs of operators, and 'to'."""
    from cutienator.QtQml import QJSPrimitiveValue as P
    added = self._orSkip(lambda: P.operate(P(2), P(3), P.AddOperators))
    self.assertEqual(added.toInteger(), 5)
    self.assertEqual(
        P.operate(P('a'), P(3), P.AddOperators).toString(), 'a3')
    self.assertEqual(P.operate(P(7), P(2), P.DivOperators).toDouble(), 3.5)
    big = P.operateOnIntegers(P(2 ** 30), P(4), P.MulOperators, int, int)
    self.assertEqual(big.type(), P.Type.Double)
    with self.assertRaises(TypeError):
      P.operate(P(1), P(1), object)
    with self.assertRaises(TypeError):
      P.operateOnIntegers(P(1), P(1), P.AddOperators, float, int)
    self.assertEqual(P(12).to(P.Type.String).toString(), '12')
    self.assertEqual(P('7').to(P.Type.Integer).toInteger(), 7)
    self.assertEqual(P(1).to(P.Type.Null).type(), P.Type.Null)

  def test_qml_singletons_and_records(self) -> None:
    """A singleton by number, a permission held, a record's type."""
    from cutienator.QtCore import QCameraPermission, QFileInfo, QObject
    from cutienator.QtCore import QPermission
    from cutienator.QtQml import QQmlEngine
    qml = QQmlEngine()
    self.assertIsNone(qml.singletonInstance(-1, QObject))
    with self.assertRaises(TypeError):
      qml.singletonInstance(-1, QFileInfo)
    self.assertIsNone(self._orSkip(
        lambda: QPermission().value(QCameraPermission)))
    from cutienator.QtNfc import QNdefNfcTextRecord, QNdefNfcUriRecord
    text = QNdefNfcTextRecord()
    self.assertTrue(text.isRecordType(QNdefNfcTextRecord))
    self.assertFalse(text.isRecordType(QNdefNfcUriRecord))

  def test_wayland_roles_by_name(self) -> None:
    """A role Qt's Wayland code never gives is refused before C++."""
    from cutienator.QtGui import QNativeInterface
    window = QNativeInterface.Private.QWaylandWindow
    holder = type('Holder', (), {
        '__surface_roles__': window.__surface_roles__})()
    with self.assertRaises(ValueError):
      window.surfaceRole(holder, 'nope')
