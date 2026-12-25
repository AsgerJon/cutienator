"""
TestCheckedProperties tests the properties a cute class looks at before Qt
does, for objects Qt made itself and for a cute class that names what it has
not. The ways a program takes are in
'test_ledger_p250_properties_by_name'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from types import SimpleNamespace
from typing import TYPE_CHECKING
from unittest import SkipTest
from unittest.mock import patch

from worktoy.work_test import BaseTest

from cutienator.QtCore import QLineF, QObject, QTimer, QVariant
from cutienator.cute import CheckedProperties
from cutienator.cute._checked_properties import READ, RESET, WRITE
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

PICTURE = (b'<svg xmlns="http://www.w3.org/2000/svg" width="8" height="8">'
           b'<rect width="8" height="8"><animateTransform type="rotate" '
           b'attributeName="transform" from="0" to="90" dur="2s" '
           b'repeatCount="indefinite"/></rect></svg>')

#  The picture moves: from its frame 30, one second in, to its end.
HALF = range(30, 60)


class TestCheckedProperties(BaseTest):
  """Tests of 'CheckedProperties'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtSvgWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtSvgWidgets is not installed here')
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  #@ WHAT A CLASS NAMES

  def test_function_of_a_property(self) -> None:
    """The function for a property is found whatever letters are large, and
    the type it takes is that of its form with one argument."""
    find = CheckedProperties._nameOf
    self.assertEqual(find(QTimer, 'INTERVAL', 'set'), 'setInterval')
    self.assertEqual(find(QTimer, 'active', '', 'is'), 'isActive')
    with self.assertRaises(AttributeError) as caught:
      find(QTimer, 'nosuch', 'set')
    self.assertIn("'QTimer' names 'nosuch'", str(caught.exception))
    taken = CheckedProperties._typeTaken
    self.assertIs(taken(QTimer, 'setInterval'), int)
    self.assertIs(taken(QTimer, 'interval'), object)

  def test_class_that_names_none(self) -> None:
    """A class naming what is no property of it is refused; one that names
    a property the class it is built on names too has it once, by its own
    function."""
    timer = QTimer()
    with _reads(QTimer, ('nosuch',)):
      with self.assertRaises(AttributeError) as caught:
        CheckedProperties._planOf(timer)
      self.assertIn('no property of it', str(caught.exception))
    with _reads(QTimer, ('objectName',)), _reads(QObject, ('objectName',)):
      plan = CheckedProperties._planOf(timer)
    self.assertEqual(len(plan), 1)
    entry, = plan.values()
    self.assertIs(entry[0], QTimer.objectName)
    self.assertIsNone(entry[1])
    self.assertEqual(CheckedProperties._planOf(timer), {})

  #@ AN OBJECT QT MADE

  def test_object_qt_made(self) -> None:
    """The renderer of a QSvgWidget is Qt's own: its properties are read and
    written through the cute class all the same."""
    from cutienator.QtSvgWidgets import QSvgWidget
    widget = QSvgWidget()
    widget.load(PICTURE)
    renderer = widget.renderer()
    self.assertIs(renderer.__asks_itself__, False)
    current = renderer.property('currentFrame')
    self.assertIsInstance(current, QVariant)
    self.assertIn(current.value(), range(30))
    self.assertEqual(current.typeName(), 'int')
    self.assertIs(renderer.setProperty('currentFrame', 30), True)
    self.assertIn(renderer.currentFrame(), HALF)
    self.assertIn(renderer.property('currentFrame').value(), HALF)
    self.assertIs(renderer.setProperty('currentFrame', 'no number'), False)
    self.assertIn(renderer.currentFrame(), HALF)
    #  One the class does not look at goes to Qt.
    self.assertIs(renderer.setProperty('objectName', 'mine'), True)
    self.assertEqual(renderer.property('objectName').value(), 'mine')

  def test_type_a_writer_takes(self) -> None:
    """The first type a form with one argument has; any where there is no
    such form."""
    self.assertIs(CheckedProperties._typeTaken(QTimer, 'setInterval'), int)
    self.assertIs(CheckedProperties._typeTaken(QLineF, 'setLine'), object)

  def test_class_noted_as_plain(self) -> None:
    """The address of an object goes for that of its QObject where the two
    are the same, and nowhere else."""
    from cutienator.QtSvg import QSvgRenderer
    renderer = QSvgRenderer()
    for address, wanted in (
        (renderer._addressAs('QObject'), {QSvgRenderer}), (1, set())):
      with self.subTest(wanted=wanted):
        with patch.object(CheckedProperties, '__plain_classes__', set()):
          CheckedProperties.settleObject(
              renderer, SimpleNamespace(getAddress=lambda: address))
          self.assertEqual(CheckedProperties.__plain_classes__, wanted)

  def test_reading_that_gives_nothing(self) -> None:
    """A property the cute class reads as None is an empty value of its type
    to Qt."""
    from cutienator.QtSvgWidgets import QSvgWidget
    widget = QSvgWidget()
    widget.load(PICTURE)
    renderer = widget.renderer()
    entry = CheckedProperties._entryOf(renderer, 'currentFrame')
    with patch.dict(CheckedProperties.__checked_entries__[
        CheckedProperties._findList(renderer)], {
            renderer.metaObject().indexOfProperty('currentFrame'):
                [lambda one: None, *entry[1:]]}):
      given = renderer.property('currentFrame')
    self.assertEqual((given.typeName(), given.value()), ('int', 0))

  #@ WHAT C++ ASKS

  def test_what_is_asked(self) -> None:
    """C++ asks for a value to be read or written; what resets one is Qt's,
    and so is one of no object. A value of another type is refused."""
    from cutienator.QtSvg import QSvgRenderer
    renderer = QSvgRenderer(PICTURE)
    self.assertIs(renderer.__asks_itself__, True)
    held = CheckedProperties._findList(renderer)
    index = renderer.metaObject().indexOfProperty('currentFrame')
    where = renderer._addressAs('QObject')
    call = CheckedProperties._call
    self.assertEqual(call(where, held, index, RESET, 0), 0)
    self.assertEqual(call(0, held, index, WRITE, 0), 0)
    self.assertNotEqual(READ, WRITE)
    entry = CheckedProperties.__checked_entries__[held][index]
    with patch.dict(CheckedProperties.__checked_entries__[held], {
        index: [lambda one: 'no number', *entry[1:]]}):
      with self.assertRaises(TypeError) as caught:
        renderer.property('currentFrame')
    self.assertIn("'no number' is no value of the type", str(
        caught.exception))
    with patch.dict(CheckedProperties.__checked_entries__[held], {
        index: [lambda one: None, *entry[1:]]}):
      self.assertEqual(renderer.property('currentFrame').value(), 0)

  def test_object_whose_qobject_stands_behind(self) -> None:
    """An item that is a renderer too looks at the property of that."""
    from cutienator.QtSvg import QSvgRenderer
    from cutienator.QtWidgets import QGraphicsRectItem

    class Both(QGraphicsRectItem, QSvgRenderer):
      """An item first, and a renderer."""

    both = Both()
    self.assertIs(both.load(PICTURE), True)
    self.assertIs(both.setProperty('currentFrame', 30), True)
    self.assertIn(both.currentFrame(), HALF)
    self.assertIn(both.property('currentFrame').value(), HALF)


class _reads:
  """Has a cute class name properties to be looked at for a while."""

  def __init__(self, cls: type, names: tuple) -> None:
    """Takes the class and the names."""
    self.cls, self.names = cls, names

  def __enter__(self) -> None:
    """Names them."""
    self.before = vars(self.cls).get('__checked_reads__', None)
    type.__setattr__(self.cls, '__checked_reads__', self.names)

  def __exit__(self, *_: Any) -> None:
    """Names what was named."""
    if self.before is None:
      type.__delattr__(self.cls, '__checked_reads__')
    else:
      type.__setattr__(self.cls, '__checked_reads__', self.before)
