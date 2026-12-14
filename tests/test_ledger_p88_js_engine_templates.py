"""
The ledger's P88: the templates of QJSEngine written by hand,
'toScriptValue', 'toPrimitiveValue', 'toManagedValue',
'fromScriptValue', 'fromManagedValue', 'fromPrimitiveValue',
'fromVariant' and 'coerceValue', called Qt's private functions, whose
cute functions left on 2026-12-08, so nearly every call raised
AttributeError or MissingVariable. Since 2026-12-14 they stand on Qt's
public templates, which have rituals for 'int', 'double', 'bool',
'QString' and 'QVariant'. For any other class they do what Qt's template
does, step by step, and call the six private functions of QJSEngine the
template calls: his exception of 2026-12-14 to Qt's public API alone
("Implement the QML necessary privates like for Signal/Slot"), rituals
'ritual_cute_js_engine_convert_...'. A test standing on one of the six
skips where the target file of QtQml was made before they were written.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import re
from typing import TYPE_CHECKING
from unittest import SkipTest, TestCase, main, mock

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


class TestLedgerP88JSEngineTemplates(TestCase):
  """The templates of QJSEngine answer: on Qt's public templates for
  the five types they have rituals of, in Qt's order for another."""

  #  The six rituals of his exception of 2026-12-14.
  __private_rituals__ = (
      'ritual_cute_js_engine_convert_v2',
      'ritual_cute_js_engine_convert_managed',
      'ritual_cute_js_engine_convert_primitive',
      'ritual_cute_js_engine_convert_string',
      'ritual_cute_js_engine_convert_variant',
      'ritual_cute_js_engine_convert_meta_type',
  )

  #  What 'Rituals' says of a ritual the target files here do not offer;
  #  see 'tests/test_gaps_20261212_designer.py'. Nothing else skips.
  __not_here_yet__ = (
      'is not offered by',
      'which is not installed here',
      'was not built here',
      "between Qt's own '#if' lines",
  )

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test, naming the ritual,
    where it stands on a ritual the target files here do not offer. Any
    other NotImplementedError is raised."""
    try:
      return call()
    except NotImplementedError as missing:
      said = ' '.join(str(missing).split())
      if not any(words in said for words in self.__not_here_yet__):
        raise
      found = re.search(r"ritual '(ritual_\w+)'", said)
      if found is None:
        raise
      self.skipTest(
          "needs the ritual '%s' of the next Summon of QtQml: %s" % (
              found.group(1), said[:160]))

  def _sayingNo(self, asked: List[str]) -> Any:
    """Gives a patch of 'Rituals.callFrom' under which each of the six
    private rituals says it wrote nothing, and is noted in 'asked': so
    the order of the roads is seen on a machine whose target file does
    not offer them, and what follows a no is seen on every machine."""
    from cutienator.occult import Rituals
    real = Rituals.callFrom
    names = self.__private_rituals__

    def fake(partName: str, name: str, *args: Any) -> Any:
      """The ritual, or a no for one of the six."""
      if name in names:
        asked.append(name)
        return False
      return real(partName, name, *args)

    return mock.patch.object(Rituals, 'callFrom', side_effect=fake)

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
    self.assertEqual(point.toVariant().value().x(), 3)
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
    give a value of the class asked for, by Qt's template for the five
    it has a ritual of."""
    from cutienator.QtCore import QVariant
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

  def test_the_six_rituals_are_listed(self) -> None:
    """The sigil file of QJSEngine lists the six rituals of the private
    functions, each giving a truth."""
    from cutienator.occult import Rituals
    sigils = Rituals.getSigils('QtQml')
    for name in self.__private_rituals__:
      self.assertIn(name, sigils)
      self.assertEqual(sigils[name][0], 'bool')

  def test_qt_s_order_for_another_class(self) -> None:
    """For a class that is none of the five, a reader asks Qt's private
    conversion first, and the QVariant of the value where that says no,
    as Qt's 'qjsvalue_cast'. Seen with the six rituals saying no."""
    from cutienator.QtCore import QPoint
    engine = self.engine
    asked = []
    with self._sayingNo(asked):
      point = engine.toScriptValue(QPoint(3, 4))
      self.assertEqual(engine.fromScriptValue(point, QPoint).x(), 3)
      managed = engine.toManagedValue(QPoint(5, 6))
      self.assertEqual(engine.fromManagedValue(managed, QPoint).y(), 6)
      with self.assertRaises(TypeError):
        engine.fromScriptValue(engine.toScriptValue('text'), QPoint)
      self.assertEqual(engine.fromScriptValue(point, int), 0)
    self.assertEqual(asked, [
        'ritual_cute_js_engine_convert_v2',
        'ritual_cute_js_engine_convert_managed',
        'ritual_cute_js_engine_convert_v2'])

  def test_qt_s_order_at_the_end_of_from_variant(self) -> None:
    """'fromVariant' and 'coerceValue' end as Qt's templates: Qt's
    private conversion, of a text or of another value, then Qt's public
    'QMetaType.convert'. Seen with the six rituals saying no."""
    from cutienator.QtCore import QDate, QPoint, QPointF, QVariant
    engine = self.engine
    asked = []
    day = QDate(2026, 12, 14)
    with self._sayingNo(asked):
      text = QVariant.fromValue('2026-12-14')
      self.assertEqual(engine.fromVariant(text, QDate), day)
      point = QVariant.fromValue(QPoint(1, 2))
      self.assertEqual(engine.fromVariant(point, QPointF).y(), 2.0)
      self.assertEqual(engine.coerceValue('2026-12-14', QDate), day)
      self.assertEqual(engine.coerceValue(QPoint(1, 2), QPointF).x(), 1.0)
      with self.assertRaises(TypeError):
        engine.fromVariant(text, QPoint)
      self.assertEqual(engine.coerceValue('12', int), 12)
    self.assertEqual(asked, [
        'ritual_cute_js_engine_convert_string',
        'ritual_cute_js_engine_convert_variant',
        'ritual_cute_js_engine_convert_string',
        'ritual_cute_js_engine_convert_meta_type',
        'ritual_cute_js_engine_convert_string'])

  def test_a_value_of_a_class_read_back(self) -> None:
    """A QPoint made a JavaScript value comes back as a QPoint, by Qt's
    private 'convertV2' and 'convertManaged'; a text is no QPoint."""
    from cutienator.QtCore import QPoint
    engine = self.engine
    point = engine.toScriptValue(QPoint(3, 4))
    read = self._orSkip(lambda: engine.fromScriptValue(point, QPoint))
    self.assertEqual((read.x(), read.y()), (3, 4))
    managed = engine.toManagedValue(QPoint(5, 6))
    self.assertEqual(engine.fromManagedValue(managed, QPoint).y(), 6)
    with self.assertRaises(TypeError):
      engine.fromScriptValue(engine.toScriptValue('text'), QPoint)

  def test_a_javascript_array_as_a_list_of_numbers(self) -> None:
    """What only QML's own conversion makes: a JavaScript array read as
    a 'QList[int]', and a list of Python made one by 'fromVariant' and
    by 'coerceValue'."""
    from cutienator.QtCore import QList, QVariant
    engine = self.engine
    array = engine.evaluate('[1, 2, 3]')
    numbers = self._orSkip(
        lambda: engine.fromScriptValue(array, QList[int]))
    self.assertIsInstance(numbers, QList[int])
    self.assertEqual([*numbers], [1, 2, 3])
    held = QVariant.fromValue([4, 5, 6])
    self.assertEqual([*engine.fromVariant(held, QList[int])], [4, 5, 6])
    self.assertEqual(
        [*engine.coerceValue([7, 8], QList[int])], [7, 8])

  def test_a_javascript_object_as_a_dict(self) -> None:
    """A JavaScript object read as a dict, by Qt's private
    'convertV2'."""
    engine = self.engine
    thing = engine.evaluate('({a: 1, b: "two"})')
    read = self._orSkip(lambda: engine.fromScriptValue(thing, dict))
    self.assertEqual(read, {'a': 1, 'b': 'two'})

  def test_a_text_read_by_from_variant(self) -> None:
    """A text in a QVariant read as a date: Qt's private
    'convertString' says no, and Qt's public 'QMetaType.convert' makes
    the date, as the template goes on."""
    from cutienator.QtCore import QDate, QVariant
    engine = self.engine
    text = QVariant.fromValue('2026-12-14')
    day = self._orSkip(lambda: engine.fromVariant(text, QDate))
    self.assertEqual(day, QDate(2026, 12, 14))
    self.assertEqual(
        engine.coerceValue('2026-12-14', QDate), QDate(2026, 12, 14))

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
