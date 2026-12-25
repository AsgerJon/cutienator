"""
TestNamedCall tests the calls of functions of C++ that Qt finds by their
names where the types ask for more than an everyday call does: types Qt has
no number of, enumerating classes Python has none of, pointers, lists, and
what a function gives. The everyday calls are in
'test_ledger_p120_named_calls'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING, List
from unittest import SkipTest

from worktoy.dispatch import overload
from worktoy.work_test import BaseTest

from cutienator.QtCore import QObject, QPoint
from cutienator.cute import NamedCall, Slot
from cutienator.occult import Rituals

from .own_program import runProgram

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

ITEM = b"""
import QtQuick
Text {
  property list<date> dates: [new Date(2020, 1, 2)]
  signal told(var what)
  function tell(x) { told(x) }
  function two() { return 2 }
  function point() { return Qt.point(1, 2) }
  function pair() { return [1, 2] }
}
"""
FIRST = """
from typing import List
from cutienator.QtCore import QMetaObject, QObject, qReturnArg
from cutienator.cute import Slot

asked = qReturnArg(List[int])
print(QMetaObject.invokeMethod(QObject(), lambda: [1, 2], asked))


class Own(QObject):
  @Slot()
  def text(self) -> str:
    return 'a'


own = Own()
print(QMetaObject.invokeMethod(own, 'text', qReturnArg(List[int])))
print(QMetaObject.invokeMethod(own, 'text', qReturnArg(str)))
"""

DATES = b"""
import QtQml
QtObject {
  property int called: 0
  function dates(): list<date> { called += 1; return [] }
  function take(given: list<date>) { called += 1 }
}
"""


class TestNamedCall(BaseTest):
  """Tests of 'NamedCall'."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  @staticmethod
  def _needs(partName: str) -> None:
    """Skips the test where a part of Qt is not installed."""
    if partName not in Rituals.getInstalledParts():
      raise SkipTest('%s is not installed here' % partName)

  def _item(self) -> Any:
    """Gives a Text QML made, whose class of C++ Python has none of."""
    self._needs('QtQuick')
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    self.engine = QQmlEngine()
    self.component = QQmlComponent(self.engine)
    self.component.setData(ITEM, '')
    item = self.component.create()
    self.assertIsNotNone(item, self.component.errorString())
    return item

  def _refused(self, target: Any, name: str, *args: Any) -> None:
    """Qt says that there is no such function, and names those there are."""
    from cutienator.QtCore import QMetaObject, qInstallMessageHandler
    texts = []
    before = qInstallMessageHandler(
        lambda kind, context, text: texts.append(text))
    try:
      done = QMetaObject.invokeMethod(target, name, *args)
    finally:
      qInstallMessageHandler(before)
    self.assertIs(done, False)
    self.assertIn('No such method', ' '.join(texts))

  #@ WHICH FUNCTION

  def test_many_forms(self) -> None:
    """Of ten forms of one name, more than there is room for at first, each
    is found, and of two that take a number the nearer is called."""
    from cutienator.QtCore import QMetaObject, QRect, QSize

    class Many(QObject):
      """An object with ten forms of one slot."""
      heard = None

      @Slot
      @overload(int)
      def take(self, given: Any) -> None:
        """Takes an int."""
        self.heard = 'int', given

      @Slot
      @overload(float)
      def take(self, given: Any) -> None:
        """Takes a float."""
        self.heard = 'float', given

      @Slot
      @overload(str)
      def take(self, given: Any) -> None:
        """Takes a text."""
        self.heard = 'str', given

      @Slot
      @overload(bool)
      def take(self, given: Any) -> None:
        """Takes a bool."""
        self.heard = 'bool', given

      @Slot
      @overload(bytes)
      def take(self, given: Any) -> None:
        """Takes bytes."""
        self.heard = 'bytes', given

      @Slot
      @overload(list)
      def take(self, given: Any) -> None:
        """Takes a list."""
        self.heard = 'list', given

      @Slot
      @overload(dict)
      def take(self, given: Any) -> None:
        """Takes a dict."""
        self.heard = 'dict', given

      @Slot
      @overload(QPoint)
      def take(self, given: Any) -> None:
        """Takes a point."""
        self.heard = 'QPoint', given

      @Slot
      @overload(QSize)
      def take(self, given: Any) -> None:
        """Takes a size."""
        self.heard = 'QSize', given

      @Slot
      @overload(QRect)
      def take(self, given: Any) -> None:
        """Takes a rectangle."""
        self.heard = 'QRect', given

    many = Many()
    found = NamedCall.findMethods(many.metaObject(), 'take', 1)
    self.assertEqual(
        [bytes(each.methodSignature().data()).decode() for each in found],
        ['take(%s)' % name for name in (
            'qlonglong', 'double', 'QString', 'bool', 'QByteArray',
            'QVariantList', 'QVariantMap', 'QPoint', 'QSize', 'QRect')])
    for name, value in (
        ('int', 5), ('float', 2.5), ('str', 'a'), ('bool', True),
        ('bytes', b'x'), ('list', [1, 'a']), ('dict', {'a': 1}),
        ('QPoint', QPoint(1, 2)), ('QSize', QSize(3, 4)),
        ('QRect', QRect(1, 2, 3, 4))):
      with self.subTest(name=name):
        self.assertIs(QMetaObject.invokeMethod(many, 'take', value), True)
        self.assertEqual(many.heard, (name, value))
        self.assertIs(type(many.heard[1]), type(value))

  def test_arguments_made_what_is_asked(self) -> None:
    """What C++ makes the type asked for by itself is made it here too, and
    nothing else is."""
    from cutienator.QtCore import QMetaObject, Qt, QVariant
    from cutienator.QtWidgets import QLabel, QListWidget, QSlider, QTextEdit
    invoke = QMetaObject.invokeMethod
    edit, label, slider = QTextEdit(), QLabel('was'), QSlider()
    #  A QColor of a member of 'Qt.GlobalColor'.
    self.assertIs(
        invoke(edit, 'setTextColor', Qt.GlobalColor.blue), True)
    self.assertEqual(edit.textColor().name(), '#0000ff')
    #  A whole number that is 0 or 1 for a bool, and no other.
    self.assertIs(invoke(label, 'setEnabled', 0), True)
    self.assertIs(label.isEnabled(), False)
    self.assertIs(invoke(label, 'setEnabled', 1), True)
    self.assertIs(label.isEnabled(), True)
    #  A bool is no member, and a QVariant no text, as in C++.
    self._refused(slider, 'setOrientation', True)
    self._refused(label, 'setText', QVariant('new'))
    self.assertEqual(label.text(), 'was')
    #  A number for the address of an item.
    listed = QListWidget()
    listed.addItem('a')
    self._refused(listed, 'scrollToItem', 5)
    self._refused(listed, 'scrollToItem', 'a')

  def test_number_too_large_for_a_float(self) -> None:
    """A 'float' of C++ holds no 1e300: the call is refused, where C++ would
    hand over infinity; infinity itself is handed over."""
    self._needs('QtMultimedia')
    from cutienator.QtCore import QMetaObject
    from cutienator.QtMultimedia import QAudioOutput
    output = QAudioOutput()
    self.assertIs(
        QMetaObject.invokeMethod(output, 'setVolume', 0.5), True)
    self.assertEqual(output.volume(), 0.5)
    self._refused(output, 'setVolume', 1e300)
    self.assertEqual(output.volume(), 0.5)

  #@ TYPES QT HAS NO NUMBER OF

  def test_record_by_reference(self) -> None:
    """A 'QSqlRecord&' takes a QSqlRecord, and nothing else."""
    self._needs('QtSql')
    from cutienator.QtCore import QMetaObject
    from cutienator.QtSql import QSqlDatabase, QSqlField, QSqlRecord
    from cutienator.QtSql import QSqlTableModel
    if 'QSQLITE' not in QSqlDatabase.drivers():
      raise SkipTest('Qt has no SQLite here')
    base = QSqlDatabase.addDatabase('QSQLITE', 'named_call')
    try:
      model, heard = QSqlTableModel(None, base), []
      model.beforeInsert.connect(
          lambda record: heard.append(record.fieldName(0)))
      record = QSqlRecord()
      record.append(QSqlField('who'))
      invoke = QMetaObject.invokeMethod
      self.assertIs(invoke(model, 'beforeInsert', record), True)
      self.assertEqual(heard, ['who'])
      self._refused(model, 'beforeInsert', None)
      with self.assertRaises(TypeError):
        invoke(model, 'beforeInsert', object())
      self._refused(model, 'beforeInsert', 5)
      self.assertEqual(heard, ['who'])
    finally:
      model = base = None
      QSqlDatabase.removeDatabase('named_call')

  def test_authenticator_by_address(self) -> None:
    """A 'QAuthenticator*' takes the address of one, or none."""
    self._needs('QtNetwork')
    from cutienator.QtCore import QMetaObject
    from cutienator.QtNetwork import QAuthenticator, QNetworkProxy
    from cutienator.QtNetwork import QTcpSocket
    socket, given, heard = QTcpSocket(), QAuthenticator(), []

    def answer(proxy: Any, authenticator: Any) -> None:
      """Puts a name into it."""
      heard.append((proxy.hostName(), authenticator is None))
      if authenticator is not None:
        authenticator.setUser('me')

    socket.proxyAuthenticationRequired.connect(answer)
    proxy = QNetworkProxy(
        QNetworkProxy.ProxyType.HttpProxy, 'example.invalid', 80)
    name, invoke = 'proxyAuthenticationRequired', QMetaObject.invokeMethod
    self.assertIs(invoke(socket, name, proxy, given), True)
    self.assertEqual(given.user(), 'me')
    self._refused(socket, name, proxy, 5)
    self.assertIs(invoke(socket, name, proxy, None), True)
    self.assertEqual(
        heard, [('example.invalid', False), ('example.invalid', True)])

  def test_value_the_header_only_names(self) -> None:
    """A slot taking a value of a class Qt has no number of, as the
    'QWebSocketHandshakeOptions' of 'QWebSocket.open'."""
    self._needs('QtWebSockets')
    from cutienator.QtCore import QMetaObject, QUrl
    from cutienator.QtWebSockets import QWebSocket
    from cutienator.QtWebSockets import QWebSocketHandshakeOptions
    socket, options = QWebSocket(), QWebSocketHandshakeOptions()
    options.setSubprotocols(['one', 'two'])
    #  An address no WebSocket opens: nothing is sent anywhere.
    where, invoke = QUrl('nowhere:'), QMetaObject.invokeMethod
    self._refused(socket, 'open', where, 5)
    self.assertIs(invoke(socket, 'open', where, options), True)
    self.assertEqual(
        socket.handshakeOptions().subprotocols(), ['one', 'two'])
    self._refused(socket, 'open', where, 5)

  #@ AN OBJECT OF A CLASS PYTHON HAS NONE OF

  def test_property_of_an_unknown_enumerating_class(self) -> None:
    """The alignment of a Text, a 'QQuickText::HAlignment', takes the number
    of a member, and nothing else; its signal hands over that number."""
    item, heard = self._item(), []
    item.horizontalAlignmentChanged.connect(heard.append)
    item.horizontalAlignment = 4
    self.assertEqual(item.horizontalAlignment, 4)
    self.assertEqual(heard, [4])
    for wrong in ('AlignRight', 2.0, True):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError) as caught:
          item.horizontalAlignment = wrong
        self.assertIn('QQuickText::HAlignment', str(caught.exception))
    self.assertEqual(item.horizontalAlignment, 4)

  def test_value_of_any_type(self) -> None:
    """A 'var' of a signal of QML is what QML handed over."""
    item, heard = self._item(), []
    item.told.connect(heard.append)
    for value in (5, 'a', None, [1, 'b'], {'c': 2}, QPoint(3, 4)):
      item.tell(value)
      self.assertEqual(heard.pop(), value)
      self.assertEqual(heard, [])

  def test_property_python_cannot_take(self) -> None:
    """A list of a type 'QList' is not made for says so."""
    item = self._item()
    with self.assertRaises(TypeError) as caught:
      _ = item.dates
    self.assertEqual(
        str(caught.exception), "Python cannot take the property 'dates' "
        "yet, a 'QList<QDateTime>'.")

  def test_function_only_qml_calls(self) -> None:
    """'append' of a ListModel takes what QML alone makes, by its address:
    it is never called with another, nor with none, which Qt would read."""
    self._needs('QtQml')
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(b'import QtQml.Models\nListModel {}', '')
    model = component.create()
    for given in (None, 5, {'a': 1}):
      with self.subTest(given=given):
        with self.assertRaises(TypeError) as caught:
          model.append(given)
        self.assertIn('QQmlV4FunctionPtr', str(caught.exception))
    self.assertEqual(model.rowCount(), 0)

  def test_function_that_is_not_public(self) -> None:
    """A private slot of C++ is no attribute, and one of a class before its
    C++ object is made has no function at all."""
    self._needs('QtQuick')
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(b'import QtQuick\nImage {}', '')
    image = component.create()
    meta = image.metaObject()
    self.assertGreaterEqual(meta.indexOfMethod('requestFinished()'), 0)
    for _ in range(2):
      #  Asked twice: the second time it is known.
      with self.assertRaises(AttributeError):
        _ = image.requestFinished
    with self.assertRaises(TypeError) as caught:
      NamedCall.callOn(image, 'requestFinished', (), True)
    self.assertIn('requestFinished()', str(caught.exception))

    class Early(QObject):
      """Reads what it has not, before Qt has made it."""

      def __init__(self) -> None:
        """Reads first."""
        try:
          _ = self.nothing
        except AttributeError as attributeError:
          said.append(str(attributeError))
        QObject.__init__(self)

    said = []
    Early()
    self.assertEqual(len(said), 1)
    self.assertIn('nothing', said[0])

  #@ WHAT A FUNCTION GIVES

  def test_what_may_be_asked_for(self) -> None:
    """The types of Python a value may be asked for as."""
    from cutienator.QtCore import QByteArray, QMetaObject
    from cutienator.QtCore import qReturnArg
    from cutienator.QtWidgets import QLabel
    label = QLabel()

    class Giving(QObject):
      """An object whose slots give one of each type."""

      @Slot()
      def number(self) -> int:
        """Gives 5."""
        return 5

      @Slot()
      def yes(self) -> bool:
        """Gives True."""
        return True

      @Slot()
      def text(self) -> str:
        """Gives a text."""
        return 'a'

      @Slot()
      def raw(self) -> bytes:
        """Gives bytes."""
        return b'xy'

      @Slot()
      def mixed(self) -> list:
        """Gives a list."""
        return [1, 'a']

      @Slot()
      def words(self) -> List[str]:
        """Gives a list of texts."""
        return ['a', 'b']

      @Slot()
      def numbers(self) -> List[int]:
        """Gives a list of numbers."""
        return [1, 2]

      @Slot()
      def named(self) -> dict:
        """Gives a dict."""
        return {'a': 1}

      @Slot()
      def point(self) -> QPoint:
        """Gives a point."""
        return QPoint(1, 2)

      @Slot()
      def widget(self) -> QObject:
        """Gives a label."""
        return label

    giving, invoke = Giving(), QMetaObject.invokeMethod
    for name, asked, wanted in (
        ('number', int, 5), ('number', float, 5.0),
        ('yes', bool, True), ('text', str, 'a'), ('raw', bytes, b'xy'),
        ('raw', QByteArray, QByteArray(b'xy')),
        ('mixed', list, [1, 'a']), ('mixed', tuple, (1, 'a')),
        ('words', list, ['a', 'b']), ('words', List[str], ['a', 'b']),
        ('words', tuple, ('a', 'b')), ('numbers', list, [1, 2]),
        ('numbers', List[int], [1, 2]), ('named', dict, {'a': 1}),
        ('point', QPoint, QPoint(1, 2)),
        ('widget', QLabel, label), ('widget', QObject, label)):
      with self.subTest(name=name, asked=asked):
        done, given = invoke(giving, name, qReturnArg(asked))
        self.assertIs(done, True)
        self.assertEqual(given, wanted)
        self.assertIsInstance(given, type(wanted))
    for name, asked in (
        ('number', str), ('number', bytes), ('number', list),
        ('number', dict), ('number', QPoint), ('text', List[float]),
        ('text', int),
        ('text', float), ('text', bool), ('text', dict), ('yes', int),
        ('point', QObject), ('widget', QPoint), ('mixed', dict),
        ('named', list), ('raw', list)):
      with self.subTest(name=name, asked=asked):
        self._refused_giving(giving, name, asked)

  def _refused_giving(self, target: Any, name: str, asked: Any) -> None:
    """Qt makes no call where the function gives another type."""
    from cutienator.QtCore import QMetaObject, qInstallMessageHandler
    from cutienator.QtCore import qReturnArg
    before = qInstallMessageHandler(lambda kind, context, text: None)
    try:
      self.assertEqual(QMetaObject.invokeMethod(
          target, name, qReturnArg(asked)), (False, None))
    finally:
      qInstallMessageHandler(before)

  def test_member_as_its_number(self) -> None:
    """What 'QAbstractItemModel.flags' gives, asked for as an int and as
    its class."""
    from cutienator.QtCore import QMetaObject, qReturnArg, Qt
    from cutienator.QtWidgets import QListWidget
    listed = QListWidget()
    listed.addItem('a')
    model = listed.model()
    index = model.index(0, 0)
    flags = model.flags(index)
    for asked in (int, float):
      done, given = QMetaObject.invokeMethod(
          model, 'flags', qReturnArg(asked), index)
      self.assertEqual(
          (done, given, type(given)), (True, flags.value, asked))
    done, given = QMetaObject.invokeMethod(
        model, 'flags', qReturnArg(Qt.ItemFlag), index)
    self.assertEqual((done, given), (True, flags))

  def test_what_qml_gives(self) -> None:
    """A function of QML says no type: what it gave is made the one asked
    for, or TypeError says what it was."""
    from cutienator.QtCore import QMetaObject, QPointF, qReturnArg, Qt
    item, invoke = self._item(), QMetaObject.invokeMethod
    for name, asked, wanted in (
        ('two', Qt.Orientation, Qt.Orientation.Vertical), ('two', int, 2),
        ('two', float, 2.0), ('point', QPoint, QPoint(1, 2)),
        ('point', QPointF, QPointF(1, 2)), ('pair', list, [1, 2]),
        ('pair', tuple, (1, 2))):
      with self.subTest(name=name, asked=asked):
        done, given = invoke(item, name, qReturnArg(asked))
        self.assertEqual((done, given), (True, wanted))
        self.assertIs(type(given), type(wanted))
    for name, asked in (
        ('two', str), ('two', QPoint), ('two', QObject), ('point', int),
        ('pair', dict), ('pair', QPoint), ('point', Qt.Orientation)):
      with self.subTest(name=name, asked=asked):
        with self.assertRaises(TypeError) as caught:
          invoke(item, name, qReturnArg(asked))
        self.assertIn('was called and gave', str(caught.exception))

  def test_place_that_is_none(self) -> None:
    """An empty 'QMetaMethodReturnArgument' asks for nothing, as in C++."""
    from cutienator.QtCore import QMetaMethodReturnArgument, QMetaObject
    from cutienator.QtCore import QTimer
    timer = QTimer()
    self.assertIs(QMetaObject.invokeMethod(
        timer, 'start', QMetaMethodReturnArgument(), 70), True)
    self.assertEqual(timer.interval(), 70)

  #@ VALUES OF A PROGRAM'S SLOTS

  def test_slots_of_rarer_types(self) -> None:
    """A class inside another, a map of Qt, a list of texts for a list, and
    a value of a class built on the one asked for."""
    from cutienator.QtCore import QHash, QMetaObject, QVariant
    from cutienator.QtGui import QTextLayout

    class Taking(QObject):
      """An object whose slots take the rarer types."""
      heard = None

      @Slot(QTextLayout.FormatRange)
      def ranged(self, given: Any) -> None:
        """Takes a FormatRange."""
        self.heard = given.start

      @Slot(QHash[str, QVariant])
      def hashed(self, given: Any) -> None:
        """Takes a map."""
        self.heard = {key: given[key].value() for key in given.keys()}

      @Slot(list)
      def listed(self, given: Any) -> None:
        """Takes a list."""
        self.heard = given

      @Slot(dict)
      def named(self, given: Any) -> None:
        """Takes a dict."""
        self.heard = given

    taking, invoke = Taking(), QMetaObject.invokeMethod
    ranged = QTextLayout.FormatRange()
    ranged.start = 7
    for name, given, wanted in (
        ('ranged', ranged, 7), ('hashed', {'a': 1}, {'a': 1}),
        ('listed', ['a', 'b'], ['a', 'b']), ('listed', (1, 2), [1, 2]),
        ('named', {'a': 'b'}, {'a': 'b'})):
      with self.subTest(name=name, given=given):
        self.assertIs(invoke(taking, name, given), True)
        self.assertEqual(taking.heard, wanted)
    taking.heard = None
    for name, given in (
        ('ranged', 5), ('ranged', {'a': 1}), ('hashed', [1]),
        ('listed', 'ab'), ('named', [1])):
      with self.subTest(name=name, given=given):
        self._refused(taking, name, given)
    #  Qt has no QVariant of what is in these, and a map no key but text.
    for name, given in (
        ('listed', [object()]), ('named', {'a': object()}),
        ('named', {1: 2})):
      with self.subTest(name=name, given=given):
        with self.assertRaises(TypeError):
          invoke(taking, name, given)
    self.assertIsNone(taking.heard)

  def test_value_of_a_class_built_on_it(self) -> None:
    """A QGeoCircle is a QGeoShape in Python, and Qt takes none by its name
    where a slot asks for the other, as in C++."""
    self._needs('QtPositioning')
    from cutienator.QtCore import QMetaObject
    from cutienator.QtPositioning import QGeoCircle, QGeoShape

    class Taking(QObject):
      """An object with a slot taking a QGeoShape."""
      heard = 0

      @Slot(QGeoShape)
      def shaped(self, given: Any) -> None:
        """Counts."""
        self.heard += 1

    taking = Taking()
    self.assertIs(
        QMetaObject.invokeMethod(taking, 'shaped', QGeoShape()), True)
    self.assertEqual(taking.heard, 1)
    self._refused(taking, 'shaped', QGeoCircle())
    self.assertEqual(taking.heard, 1)

  def test_address_of_anything(self) -> None:
    """A 'void*' takes an address, as an int, or none; a bool or a text is
    no address."""
    self._needs('QtWaylandCompositor')
    from cutienator.QtCore import QMetaObject
    from cutienator.QtWaylandCompositor import QWaylandDestroyListener
    listener, heard = QWaylandDestroyListener(), []
    listener.fired.connect(heard.append)
    invoke = QMetaObject.invokeMethod
    self.assertIs(invoke(listener, 'fired', 4096), True)
    self.assertIs(invoke(listener, 'fired', None), True)
    self.assertEqual(heard, [4096, 0])
    self._refused(listener, 'fired', True)
    self._refused(listener, 'fired', 'a')
    self.assertEqual(heard, [4096, 0])

  #@ TYPES PYTHON CANNOT TAKE

  def test_list_python_cannot_take(self) -> None:
    """A function of QML that says it gives or takes a 'list<date>', which
    'QList' is not made for: it is not called, and TypeError says why."""
    self._needs('QtQml')
    from cutienator.QtCore import QMetaObject, qReturnArg
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(DATES, '')
    item = component.create()
    for call in (
        item.dates,
        lambda: QMetaObject.invokeMethod(item, 'dates', qReturnArg(list))):
      with self.assertRaises(TypeError) as caught:
        call()
      self.assertEqual(
          str(caught.exception), "Python cannot take the "
          "'QList<QDateTime>' that 'dates()' gives yet.")
    with self.assertRaises(TypeError) as caught:
      item.take(5)
    self.assertEqual(
        str(caught.exception), "No form of 'take' takes int. Its forms: "
        "take(QList<QDateTime>).")
    self.assertEqual(item.called, 0)

  def test_list_a_function_gives(self) -> None:
    """A function of a program gives a list where a list of Qt is asked for,
    as a slot does (2026-12-25); what is no such list is refused."""
    from cutienator.QtCore import QList, QMetaObject, qReturnArg
    own, points = QObject(), [QPoint(1, 2), QPoint(3, 4)]
    for asked, given, wanted in (
        (List[int], [1, 2], [1, 2]),
        (List[int], (1, 2), [1, 2]),
        (List[int], [], []),
        (List[float], [1, 2.5], [1.0, 2.5]),
        (QList[int], [5], QList[int]([5])),
        (QList[QPoint], points, QList[QPoint](points))):
      with self.subTest(asked=asked, given=given):
        self.assertEqual(QMetaObject.invokeMethod(
            own, lambda: given, qReturnArg(asked)), (True, wanted))
    for asked, given in (
        (List[int], ['a']), (List[int], 5), (QList[int], {'a': 1}),
        (QPoint, [1, 2])):
      with self.subTest(asked=asked, given=given):
        with self.assertRaises(TypeError):
          QMetaObject.invokeMethod(own, lambda: given, qReturnArg(asked))

  def test_type_asked_for_first(self) -> None:
    """A 'List[int]' is asked for before Qt has met a 'QList<qlonglong>':
    the place is of that type all the same. Qt makes no call of a function
    that gives another."""
    self.assertEqual(
        runProgram(FIRST).split('\n'),
        ['(True, [1, 2])', '(False, None)', "(True, 'a')", ''])

  #@ LISTS OF QT

  def test_class_of_a_list(self) -> None:
    """The cute class of a list by the number of its type, and None where
    Python has none, as of a list of a type 'QList' is not made for."""
    from cutienator.QtCore import QList, QMetaType
    for made, wanted in (
        (QList[QPoint], QList[QPoint]), (QList[int], QList[int]),
        (QList[float], QList[float])):
      typeId = QMetaType.fromType(made).id()
      self.assertIs(NamedCall._findListClass(typeId), wanted)
    self.assertIsNone(NamedCall._findListClass(QMetaType.type('QPoint')))
    self._item()
    for name in ('QList<QDateTime>', 'QList<QMap<QString,QVariant>>'):
      with self.subTest(name=name):
        typeId = QMetaType.type(name)
        self.assertGreater(typeId, 0)
        self.assertIsNone(NamedCall._findListClass(typeId))
