"""
TestFunctionTemplatesInternals tests the templates of Qt's inner
functions that take a type from their arguments, written by hand on
2026-12-06: the type is that of the value given, as C++ takes it, and a
type C++ writes in angle brackets is an argument after the others, as
'QMetaType::registerMutableView<QTimer, QString>(view)' is
'QMetaType.registerMutableView(QTimer, str, view)'. They run against the
real target files. What Python refuses before C++ is checked everywhere.
Where a check stands on a ritual written by hand on 2026-12-06 that the
target files here do not have yet, it is skipped, saying so: the four
horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple


def _app() -> Any:
  """Gives the application of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtGui import QGuiApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestFunctionTemplatesInternals(BaseTest):
  """The type taken from the argument, in Qt's inner functions."""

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

  @staticmethod
  def _texts(jsonObject: Any) -> List[Tuple[str, Any]]:
    """Gives the keys of a QJsonObject with their values, in Qt's order."""
    return [(key, jsonObject.value(key).toVariant().value())
            for key in jsonObject.keys()]

  def test_a_mutable_view_of_python(self) -> None:
    """Qt views by a function of Python, which changes the value where
    it is; the function is held until the pair is unregistered."""
    from cutienator.QtCore import QMetaType, QTimer, QVariant
    timerType = QMetaType.fromType(QTimer)
    textType = QMetaType.fromType(str)
    timer = QTimer()
    timer.setInterval(250)

    def named(viewed: Any) -> str:
      """Changes the timer Qt hands over and gives text of it."""
      viewed.setObjectName('seen')
      return 'view of %d' % viewed.interval()

    done = self._orSkip(
        lambda: QMetaType.registerMutableView(QTimer, str, named))
    try:
      self.assertTrue(done)
      self.assertTrue(
          QMetaType.hasRegisteredMutableViewFunction(timerType, textType))
      self.assertTrue(QMetaType.canView(timerType, textType))
      box = QVariant('before')
      address = timer._addressAs('QObject')
      self.assertTrue(
          QMetaType.view(timerType, address, textType, box.data()))
      self.assertEqual(box.value(), 'view of 250')
      self.assertEqual(timer.objectName(), 'seen')
      again = QMetaType.registerMutableView(QTimer, str, lambda t: 'other')
      self.assertFalse(again)
      QMetaType.view(timerType, address, textType, box.data())
      self.assertEqual(box.value(), 'view of 250')
    finally:
      QMetaType.unregisterMutableViewFunction(timerType, textType)
    self.assertFalse(
        QMetaType.hasRegisteredMutableViewFunction(timerType, textType))
    self.assertEqual(len(QMetaType.__mutable_views__), 0)

  def test_a_mutable_view_raising(self) -> None:
    """What the function raises is raised where Python was, and None is
    no value to give Qt."""
    from cutienator.QtCore import QMetaType, QTimer, QVariant
    timerType = QMetaType.fromType(QTimer)
    textType = QMetaType.fromType(str)
    timer = QTimer()
    address = timer._addressAs('QObject')

    def failing(viewed: Any) -> str:
      """Raises, as a function of a program may."""
      raise KeyError('from the view')

    self._orSkip(lambda: QMetaType.registerMutableView(QTimer, str, failing))
    try:
      with self.assertRaises(KeyError):
        QMetaType.view(timerType, address, textType, QVariant('x').data())
    finally:
      QMetaType.unregisterMutableViewFunction(timerType, textType)
    QMetaType.registerMutableView(QTimer, str, lambda viewed: None)
    try:
      with self.assertRaises(TypeError):
        QMetaType.view(timerType, address, textType, QVariant('x').data())
    finally:
      QMetaType.unregisterMutableViewFunction(timerType, textType)

  def test_a_mutable_view_of_sized_numbers(self) -> None:
    """A sized number says the width and the sign of the number of C++,
    for what the function gives and for the value in place; a whole
    number the size cannot hold is refused, for C++'s 'int' too."""
    from cutienator.cute import quint32
    from cutienator.QtCore import QMetaType, QTimer, QVariant, Qt
    timerType = QMetaType.fromType(QTimer)
    timer = QTimer()
    address = timer._addressAs('QObject')
    box = QVariant.fromValue(quint32(0))
    sizedType = box.metaType()
    given = [4000000000]
    done = self._orSkip(lambda: QMetaType.registerMutableView(
        QTimer, quint32, lambda viewed: given[0]))
    try:
      self.assertTrue(done)
      self.assertTrue(
          QMetaType.view(timerType, address, sizedType, box.data()))
      self.assertEqual(box.typeName(), 'uint')
      self.assertEqual(box.value(), 4000000000)
      for tooMuch in (-1, 2 ** 32):
        given[0] = tooMuch
        with self.assertRaises(OverflowError):
          QMetaType.view(timerType, address, sizedType, box.data())
      self.assertEqual(box.value(), 4000000000)
    finally:
      QMetaType.unregisterMutableViewFunction(timerType, sizedType)
    plainType = QMetaType.fromType(int)
    plain = QVariant(7)
    QMetaType.registerMutableView(QTimer, int, lambda viewed: given[0])
    try:
      for tooMuch in (2 ** 31, 2 ** 40, -2 ** 31 - 1):
        given[0] = tooMuch
        with self.assertRaises(OverflowError):
          QMetaType.view(timerType, address, plainType, plain.data())
      self.assertEqual(plain.value(), 7)
      given[0] = -2 ** 31
      self.assertTrue(
          QMetaType.view(timerType, address, plainType, plain.data()))
      self.assertEqual(plain.value(), -2 ** 31)
    finally:
      QMetaType.unregisterMutableViewFunction(timerType, plainType)
    turned = self._orSkip(lambda: QMetaType.fromType(Qt.Orientation))

    def doubled(place: Any) -> Any:
      """Changes the number where it is and gives a member of the enum."""
      place.value *= 2
      return Qt.Orientation.Vertical

    QMetaType.registerMutableView(quint32, Qt.Orientation, doubled)
    try:
      number = QVariant.fromValue(quint32(2000000000))
      seen = QVariant(turned)
      self.assertTrue(number.view(turned.id(), seen.data()))
      self.assertEqual(number.typeName(), 'uint')
      self.assertEqual(number.value(), 4000000000)
      self.assertEqual(seen.value(int), Qt.Orientation.Vertical.value)
    finally:
      QMetaType.unregisterMutableViewFunction(sizedType, turned)
    self.assertEqual(len(QMetaType.__mutable_views__), 0)

  def test_a_converter_registered_twice(self) -> None:
    """'registerConverter', which the mutable view is modelled on: the
    pair registered a second time leaves the first converter held and
    working, as Qt still calls it."""
    from cutienator.QtCore import QFileInfo, QMetaType, QVariant
    infoType = self._orSkip(lambda: QMetaType.fromType(QFileInfo))
    textType = QMetaType.fromType(str)
    key = (infoType.id(), textType.id())
    done = self._orSkip(lambda: QMetaType.registerConverter(
        QFileInfo, str, lambda info: 'first'))
    try:
      self.assertTrue(done)
      again = QMetaType.registerConverter(
          QFileInfo, str, lambda info: 'second')
      self.assertFalse(again)
      self.assertIn(key, QMetaType.__converters__)
      box = QVariant.fromValue(QFileInfo('/tmp/a'))
      self.assertEqual(box.value(str), 'first')
    finally:
      QMetaType.unregisterConverterFunction(infoType, textType)
    self.assertNotIn(key, QMetaType.__converters__)

  def test_a_mutable_view_refused(self) -> None:
    """What the C++ compiler refuses, and what Python has no object in
    place for, is refused before C++."""
    from cutienator.cute import qint64, quint32
    from cutienator.QtCore import QMetaType, QTimer, QUrl
    with self.assertRaises(TypeError):
      QMetaType.registerMutableView(int, str, str)
    with self.assertRaises(TypeError):
      QMetaType.registerMutableView(quint32, qint64, str)
    with self.assertRaises(TypeError):
      QMetaType.registerMutableView(quint32, str, str)
    with self.assertRaises(TypeError):
      QMetaType.registerMutableView(QUrl, float, len)
    with self.assertRaises(TypeError):
      QMetaType.registerMutableView(str, QTimer, len)
    with self.assertRaises(TypeError):
      QMetaType.registerMutableView(QUrl, QTimer, len)
    with self.assertRaises(TypeError):
      QMetaType.registerMutableView(object, str, str)
    with self.assertRaises(TypeException):
      QMetaType.registerMutableView(QTimer, str, 5)
    with self.assertRaises(DispatchException):
      QMetaType.registerMutableView(QTimer, str)
    self.assertEqual(len(QMetaType.__mutable_views__), 0)

  def test_what_stays_a_stub(self) -> None:
    """Where cutienator has no form of the type Qt takes, the function
    still says so: QJSList of QtQml. (QFutureInterfaceBase.get was here
    until QFuture was written by hand on 2026-12-07.)"""
    from cutienator.QtQml import QJSListForInIterator, QJSListForOfIterator
    with self.assertRaises(NotImplementedError):
      QJSListForInIterator.init(None)
    with self.assertRaises(NotImplementedError):
      QJSListForOfIterator.hasNext(None)
    with self.assertRaises(NotImplementedError):
      QJSListForOfIterator.next(None)
