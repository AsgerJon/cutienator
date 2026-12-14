"""
The ledger's P88: the templates of QJSEngine written by hand,
'toScriptValue', 'toPrimitiveValue', 'toManagedValue',
'fromScriptValue', 'fromManagedValue', 'fromPrimitiveValue',
'fromVariant' and 'coerceValue', called Qt's private functions, whose
cute functions left on 2026-12-08, so nearly every call raised
AttributeError or MissingVariable. Since 2026-12-14 they stand on Qt's
public templates, which have rituals for 'int', 'double', 'bool',
'QString' and 'QVariant', and on a QVariant for every other class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import re
from typing import TYPE_CHECKING
from unittest import SkipTest, TestCase, main

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestLedgerP88JSEngineTemplates(TestCase):
  """The templates of QJSEngine answer, on Qt's public API."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application and one engine for every test."""
    from cutienator.QtCore import QCoreApplication
    if QCoreApplication.instance() is None:
      cls.__application__ = QCoreApplication([])
    try:
      from cutienator.QtQml import QJSEngine
      cls.engine = QJSEngine()
      cls.engine.uglySide.getAddress()
    except NotImplementedError as error:
      raise SkipTest(' '.join(str(error).split())[:160])

  def test_to_script_value(self) -> None:
    """A QJSValue of a number, a text, a truth, a value of a class of
    Qt and a QVariant, read back as what went in."""
    from cutienator.QtCore import QPoint, QVariant
    from cutienator.QtQml import QJSValue
    engine = self.engine
    self.assertIsInstance(engine.toScriptValue(7), QJSValue)
    self.assertEqual(engine.toScriptValue(7).toInt(), 7)
    self.assertEqual(engine.toScriptValue('text').toString(), 'text')
    self.assertEqual(engine.toScriptValue(2.5).toNumber(), 2.5)
    self.assertIs(engine.toScriptValue(True).toBool(), True)
    self.assertEqual(
        engine.toScriptValue(QVariant.fromValue(9)).toInt(), 9)
    point = engine.toScriptValue(QPoint(3, 4))
    self.assertEqual(engine.fromScriptValue(point, QPoint).x(), 3)
    with self.assertRaises(TypeError):
      engine.toScriptValue(None)
    with self.assertRaises(OverflowError):
      engine.toScriptValue(2 ** 70)

  def test_to_managed_and_primitive_value(self) -> None:
    """A QJSManagedValue and a QJSPrimitiveValue of a value, each
    Python's own."""
    from cutienator.QtCore import QPoint
    from cutienator.QtQml import QJSManagedValue, QJSPrimitiveValue
    engine = self.engine
    managed = engine.toManagedValue('text')
    self.assertIsInstance(managed, QJSManagedValue)
    self.assertTrue(managed.uglySide.isOwned())
    self.assertEqual(managed.toString(), 'text')
    self.assertEqual(
        engine.toManagedValue(QPoint(1, 2)).toVariant().value().y(), 2)
    self.assertEqual(engine.toPrimitiveValue(3).toInteger(), 3)
    primitive = engine.toPrimitiveValue(QPoint(1, 2))
    self.assertIsInstance(primitive, QJSPrimitiveValue)
    self.assertIs(primitive.type(), QJSPrimitiveValue.Type.String)

  def test_the_readers(self) -> None:
    """'fromScriptValue', 'fromManagedValue' and 'fromPrimitiveValue'
    give a value of the class asked for: by Qt's template for the five
    it has a ritual of, by the QVariant of the value for another."""
    from cutienator.QtCore import QPoint, QVariant
    engine = self.engine
    seven = engine.toScriptValue(7)
    self.assertEqual(engine.fromScriptValue(seven, int), 7)
    self.assertEqual(engine.fromScriptValue(seven, float), 7.0)
    self.assertEqual(engine.fromScriptValue(seven, str), '7')
    self.assertIs(engine.fromScriptValue(seven, bool), True)
    box = engine.fromScriptValue(seven, QVariant)
    self.assertIsInstance(box, QVariant)
    self.assertEqual(box.value(), 7)
    self.assertEqual(
        engine.fromManagedValue(engine.toManagedValue(2.5), float), 2.5)
    self.assertEqual(
        engine.fromManagedValue(engine.toManagedValue('t'), str), 't')
    self.assertEqual(
        engine.fromPrimitiveValue(engine.toPrimitiveValue(8), int), 8)
    point = engine.toManagedValue(QPoint(5, 6))
    self.assertEqual(engine.fromManagedValue(point, QPoint).y(), 6)
    with self.assertRaises(TypeError):
      engine.fromScriptValue(engine.toScriptValue('text'), QPoint)

  def test_from_variant(self) -> None:
    """'fromVariant' reads a QVariant as QML converts it for the four
    plain types, gives what the box holds where it is of the class, and
    a JavaScript value of each of the three classes."""
    from cutienator.QtCore import QObject, QPoint, QVariant
    from cutienator.QtQml import QJSPrimitiveValue, QJSValue
    engine = self.engine
    five = QVariant.fromValue(5)
    self.assertEqual(engine.fromVariant(five, int), 5)
    self.assertEqual(engine.fromVariant(five, float), 5.0)
    self.assertEqual(engine.fromVariant(five, str), '5')
    self.assertEqual(engine.fromVariant(QVariant.fromValue(2.5), int), 2)
    self.assertEqual(
        engine.fromVariant(QVariant.fromValue(QPoint(1, 2)), QPoint).y(), 2)
    made = engine.fromVariant(five, QJSValue)
    self.assertIsInstance(made, QJSValue)
    self.assertEqual(made.toInt(), 5)
    self.assertIsInstance(
        engine.fromVariant(QVariant.fromValue('a'), QJSPrimitiveValue),
        QJSPrimitiveValue)
    thing = QObject()
    thing.setObjectName('named')
    said = engine.fromVariant(QVariant.fromValue(thing), str)
    self.assertIn('named', said)

  def test_coerce_value(self) -> None:
    """'coerceValue' gives a value as another class, by the same roads,
    and a date as its text, its day and its number."""
    from cutienator.QtCore import QDate, QDateTime, QObject, QTime, QTimeZone
    engine = self.engine
    self.assertEqual(engine.coerceValue(7, str), '7')
    self.assertEqual(engine.coerceValue('12', int), 12)
    self.assertEqual(engine.coerceValue(7, float), 7.0)
    thing = QObject()
    thing.setObjectName('named')
    self.assertIn('named', engine.coerceValue(thing, str))
    stamp = QDateTime(QDate(2026, 12, 14), QTime(1, 2, 3),
                      QTimeZone(QTimeZone.Initialization.UTC))
    self.assertTrue(re.search('2026', engine.coerceValue(stamp, str)))
    self.assertIsInstance(engine.coerceValue(stamp, QDate), QDate)
    self.assertEqual(engine.coerceValue(stamp, float),
                     float(stamp.toMSecsSinceEpoch()))
    self.assertTrue(math.isnan(engine.coerceValue(QDateTime(), float)))

  def test_no_name_called_is_missing(self) -> None:
    """Every name the class file calls on the engine or on the class is
    a name the class has: none of Qt's private functions is left."""
    import cutienator.QtQml._q_j_s_engine as module
    with open(module.__file__, 'r', encoding='utf-8') as file:
      text = file.read()
    called = set(re.findall(r'(?:self|QJSEngine)\.([A-Za-z_]\w*)', text))
    missing = sorted(
        name for name in called if not hasattr(module.QJSEngine, name))
    self.assertEqual(missing, [])


if __name__ == '__main__':
  main()
