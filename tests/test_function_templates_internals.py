"""
TestFunctionTemplatesInternals tests the templates of Qt's inner
functions that take a type from their arguments, written by hand on
2026-12-06: the type is that of the value given, as C++ takes it, and a
type C++ writes in angle brackets is an argument after the others, as
'QVariant::canGetTypeFromVariant<QColor>(&box)' is
'QVariant.canGetTypeFromVariant(box, QColor)'. They run against the real
target files. What Python refuses before C++ is checked everywhere. Where
a check stands on a ritual written by hand on 2026-12-06 that the target
files here do not have yet, it is skipped, saying so: the four horsemen
build them.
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

  def test_can_get_type_from_variant(self) -> None:
    """The exact type a box holds, the class after the box."""
    from cutienator.cute import qint64, quint32
    from cutienator.QtCore import QObject, QTimer, QUrl, QVariant
    canGet = QVariant.canGetTypeFromVariant
    self.assertTrue(canGet(QVariant(5), int))
    self.assertFalse(canGet(QVariant(5), float))
    self.assertFalse(canGet(QVariant(5), quint32))
    self.assertTrue(canGet(QVariant(2.5), float))
    self.assertTrue(canGet(QVariant('a'), str))
    self.assertTrue(canGet(QVariant(True), bool))
    self.assertFalse(canGet(QVariant(True), int))
    large = QVariant.fromValue(2 ** 40)
    self.assertFalse(canGet(large, int))
    self.assertTrue(canGet(large, qint64))
    url = QVariant.fromValue(QUrl('http://example.org'))
    self.assertTrue(canGet(url, QUrl))
    self.assertFalse(canGet(url, str))
    self.assertFalse(canGet(None, int))
    self.assertFalse(canGet(QVariant(), int))
    timer = QTimer()
    box = QVariant.fromValue(timer)
    self.assertTrue(canGet(box, QObject))
    self.assertFalse(canGet(box, QTimer))
    self.assertFalse(canGet(QVariant(5), QObject))
    with self.assertRaises(TypeError):
      canGet(QVariant(5), object)
    with self.assertRaises(TypeError):
      canGet(None, object)
    with self.assertRaises(TypeException):
      canGet(QVariant(5), 5)
    with self.assertRaises(TypeException):
      canGet(5, int)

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

  def test_internal_data(self) -> None:
    """The cute object stands for the weak pointer to it."""
    from cutienator.QtCore import QObject, QTimer, QtPrivate
    internalData = QtPrivate.EnableInternalData.internalData

    class Mine(QObject):
      """A class of a program."""

    timer = QTimer()
    mine = Mine()
    self.assertIs(self._orSkip(lambda: internalData(timer)), timer)
    self.assertIs(internalData(mine), mine)
    self.assertIsNone(internalData(None))

  def test_internal_data_of_what_is_gone(self) -> None:
    """After Qt removed the object the pointer gives None; a value that
    no shared pointer holds is no weak pointer."""
    from cutienator.QtCore import QCoreApplication, QEvent, QObject, QUrl
    from cutienator.QtCore import QtPrivate
    internalData = QtPrivate.EnableInternalData.internalData
    parent = QObject()
    child = QObject(parent)
    parent.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    QCoreApplication.processEvents()
    self.assertTrue(child.uglySide.isGone())
    self.assertIsNone(internalData(child))
    self.assertIsNone(internalData(parent))
    with self.assertRaises(TypeException):
      internalData(QUrl('http://example.org'))
    with self.assertRaises(DispatchException):
      internalData(5)

  def test_layout_description(self) -> None:
    """The numbers Qt writes for bindings come back, four for each."""
    from cutienator.QtGui import QRhiShaderResourceBinding as Binding
    serialize = Binding.serializeLayoutDescription
    vertex = Binding.StageFlag.VertexStage
    fragment = Binding.StageFlag.FragmentStage
    first = Binding.uniformBuffer(3, vertex, None)
    second = Binding.sampledTexture(7, fragment, None, None)
    third = Binding.bufferLoad(1, vertex | fragment, None)
    written = self._orSkip(lambda: serialize([first, second, third]))
    uniform = Binding.Type.UniformBuffer.value
    sampled = Binding.Type.SampledTexture.value
    loaded = Binding.Type.BufferLoad.value
    self.assertEqual([*written], [
        3, vertex.value, uniform, 1,
        7, fragment.value, sampled, 1,
        1, vertex.value | fragment.value, loaded, 1])
    self.assertEqual(type(written).__name__, "QList['quint32']")
    self.assertEqual([*serialize(b for b in (third, first))][0::4], [1, 3])
    self.assertEqual([*serialize((second,))][0], 7)
    self.assertEqual([*serialize([])], [])
    many = [Binding.uniformBuffer(n, vertex, None) for n in range(40)]
    self.assertEqual([*serialize(many)][0::4], [*range(40)])

  def test_layout_description_refused(self) -> None:
    """What is no iterable, or holds anything but a binding, is refused
    with TypeException before C++."""
    from cutienator.QtGui import QRhiShaderResourceBinding as Binding
    serialize = Binding.serializeLayoutDescription
    right = Binding.uniformBuffer(0, Binding.StageFlag.VertexStage, None)
    for wrong in (5, None, 2.5, right, [right, 7], [None], 'ab', [[right]]):
      with self.assertRaises(TypeException):
        serialize(wrong)
    with self.assertRaises(TypeError):
      serialize()

    def failing() -> Any:
      """An iterable of a program that raises by itself."""
      yield right
      raise TypeError('from inside the iterable')

    with self.assertRaises(TypeError) as caught:
      serialize(failing())
    self.assertNotIsInstance(caught.exception, TypeException)
    self.assertEqual(str(caught.exception), 'from inside the iterable')

  def test_native_touch_points(self) -> None:
    """Each point of the list through Qt's own function, in order."""
    from cutienator.QtCore import QList, QPointF
    from cutienator.QtGui import QEventPoint, QGuiApplication, QWindow
    from cutienator.QtGui import QWindowSystemInterface
    from cutienator.QtGui import QWindowSystemInterfacePrivate as Private
    pressed = QEventPoint(
        3, QEventPoint.State.Pressed, QPointF(1, 2), QPointF(10, 20))
    updated = QEventPoint(
        4, QEventPoint.State.Updated, QPointF(5, 6), QPointF(50, 60))
    points = QList[QEventPoint]([pressed, updated])
    native = Private.toNativeTouchPoints(points, None)
    self.assertIsInstance(native, QList[QWindowSystemInterface.TouchPoint])
    self.assertEqual(
        [(point.id, point.area.x(), point.area.y()) for point in native],
        [(3, 10.0, 20.0), (4, 50.0, 60.0)])
    self.assertEqual(native[0].state, QEventPoint.State.Pressed)
    single = Private.toNativeTouchPoint(updated, None)
    self.assertEqual(native[1].id, single.id)
    self.assertEqual(native[1].area.x(), single.area.x())
    turned = Private.toNativeTouchPoints([updated, pressed], None)
    self.assertEqual([point.id for point in turned], [4, 3])
    self.assertEqual(len(Private.toNativeTouchPoints((pressed,), None)), 1)
    self.assertEqual(len(Private.toNativeTouchPoints([], None)), 0)
    if isinstance(self.app, QGuiApplication):
      window = QWindow()
      inWindow = Private.toNativeTouchPoints(points, window)
      self.assertEqual([point.id for point in inWindow], [3, 4])
    with self.assertRaises(DispatchException):
      Private.toNativeTouchPoints([pressed, 5], None)
    with self.assertRaises(DispatchException):
      Private.toNativeTouchPoints(5, None)
    with self.assertRaises(DispatchException):
      Private.toNativeTouchPoints(points, 5)
    with self.assertRaises(DispatchException):
      Private.toNativeTouchPoints(points)

  def test_insert_at(self) -> None:
    """A key and its value at a place, as Qt's own 'insert' ends."""
    from cutienator.QtCore import QJsonObject, QJsonValue, QLatin1String
    made = QJsonObject()
    first = self._orSkip(
        lambda: made.insertAt(0, 'b', QJsonValue(2), False))
    self.assertEqual(first.key(), 'b')
    made.insertAt(0, 'a', QJsonValue('x'), False)
    last = made.insertAt(4, 'c', QJsonValue(True), False)
    self.assertEqual(last.key(), 'c')
    self.assertEqual(self._texts(made), [('a', 'x'), ('b', 2), ('c', True)])
    replaced = made.insertAt(2, 'not looked at', QJsonValue('new'), True)
    self.assertEqual(replaced.key(), 'b')
    self.assertEqual(made.value('b').toString(), 'new')
    self.assertEqual(made.size(), 3)
    byQt = QJsonObject()
    for key, value in (('a', 'x'), ('b', 'new'), ('c', True)):
      byQt.insert(key, QJsonValue(value))
    self.assertTrue(made == byQt)
    latin = QJsonObject()
    latin.insertAt(0, QLatin1String(b'key'), QJsonValue(5), False)
    latin.insertAt(0, QLatin1String(b'key'), QJsonValue(6), True)
    self.assertEqual(self._texts(latin), [('key', 6)])

  def test_insert_at_shared_and_nested(self) -> None:
    """A copy keeps its own; objects, the object itself and long texts
    go in whole."""
    from cutienator.QtCore import QJsonObject, QJsonValue
    made = QJsonObject()
    made.insert('a', QJsonValue(1))
    copy = QJsonObject(made)
    copy.size()  # the C++ copy is made at the first use
    self._orSkip(lambda: made.insertAt(2, 'b', QJsonValue(2), False))
    made.insertAt(0, 'a', QJsonValue(9), True)
    self.assertEqual(self._texts(copy), [('a', 1)])
    self.assertEqual(self._texts(made), [('a', 9), ('b', 2)])
    inner = QJsonObject()
    inner.insert('k', QJsonValue('v'))
    outer = QJsonObject()
    outer.insertAt(0, 'obj', QJsonValue(inner), False)
    outer.insertAt(2, 'whole', QJsonValue(outer), False)
    self.assertEqual([*outer.keys()], ['obj', 'whole'])
    whole = outer.value('whole').toObject()
    self.assertEqual([*whole.keys()], ['obj'])
    innerAgain = whole.value('obj').toObject()
    self.assertEqual(innerAgain.value('k').toString(), 'v')
    texts = QJsonObject()
    texts.insert('k1', QJsonValue('a' * 500))
    texts.insert('k2', QJsonValue('b' * 500))
    for count in range(60):
      texts.insertAt(0, 'k1', QJsonValue('c' * (300 + count)), True)
      texts.insertAt(2, 'k2', QJsonValue('d' * (count + 1)), True)
    self.assertEqual(texts.value('k1').toString(), 'c' * 359)
    self.assertEqual(texts.value('k2').toString(), 'd' * 60)
    self.assertEqual(texts.size(), 2)
    kept = QJsonObject()
    kept.insertAt(0, 'u', QJsonValue(QJsonValue.Type.Undefined), False)
    self.assertEqual(kept.size(), 1)
    self.assertTrue(kept.value('u').isUndefined())

  def test_insert_at_refused(self) -> None:
    """A place outside the object is refused before C++, and so is a
    key of another type."""
    from cutienator.QtCore import QJsonObject, QJsonValue
    made = QJsonObject()
    made.insert('a', QJsonValue(1))
    for place, exists in ((-2, False), (1, False), (4, False), (2, True),
                          (-1, True), (1, True)):
      with self.assertRaises(IndexError):
        made.insertAt(place, 'k', QJsonValue(0), exists)
    with self.assertRaises(IndexError):
      QJsonObject().insertAt(0, 'k', QJsonValue(0), True)
    with self.assertRaises(DispatchException):
      made.insertAt(0, 5, QJsonValue(0), False)
    with self.assertRaises(DispatchException):
      made.insertAt(0, 'k', QJsonValue(0))
    self.assertEqual(self._texts(made), [('a', 1)])

  def test_what_stays_a_stub(self) -> None:
    """Where cutienator has no form of the type Qt takes, the function
    still says so: QFuture, and QJSList of QtQml."""
    from cutienator.QtCore import QFutureInterfaceBase
    from cutienator.QtQml import QJSListForInIterator, QJSListForOfIterator
    with self.assertRaises(NotImplementedError):
      QFutureInterfaceBase.get(None)
    with self.assertRaises(NotImplementedError):
      QJSListForInIterator.init(None)
    with self.assertRaises(NotImplementedError):
      QJSListForOfIterator.hasNext(None)
    with self.assertRaises(NotImplementedError):
      QJSListForOfIterator.next(None)
