"""
TestLedgerEldritchAttached tests the attached objects of QML:
QQmlComponentAttached of QtQml, QQmlWebChannelAttached of QtWebChannelQuick,
the function 'qmlAttachedPropertiesObject' that hands them out, and
'QQmlWebChannel.registeredObjects', which asks them: written by hand on
2026-12-16 (the ledger's P95). With them P126, 'setParent' on an object Qt
goes on using, and P127, what a QQmlListProperty was handed and Qt removed.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import json
import os
import re
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple

FULL = (b'import QtQml\nQtObject { property int done: 0; '
        b'Component.onCompleted: { done = done + 1 } }')
PLAIN = b'import QtQml\nQtObject { property int done: 0 }'


class TestLedgerEldritchAttached(BaseTest):
  """Tests of the attached objects of QML."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application and the one engine of the tests."""
    if 'QtQml' not in Rituals.getInstalledParts():
      raise SkipTest('QtQml is not installed here')
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtQml import QQmlEngine
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])
    cls.engine = QQmlEngine()

  @classmethod
  def tearDownClass(cls) -> None:
    """The engine goes before the application."""
    cls.engine.deleteLater()
    cls._settle()

  @staticmethod
  def _settle() -> None:
    """Has Qt remove what it was asked to."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def _component(self, text: bytes) -> Any:
    """Gives the component of a text of QML."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent
    out = QQmlComponent(self.engine)
    out.setData(text, QUrl())
    self.assertFalse(out.isError(), out.errorString())
    return out

  def _web(self) -> Any:
    """Gives a new channel, where QtWebChannelQuick is installed."""
    for partName in ('QtWebChannelQuick', 'QtWebChannel'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    return QQmlWebChannel()

  @staticmethod
  def _named(name: str) -> Any:
    """Gives an object whose 'WebChannel.id' is the name."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import qmlAttachedPropertiesObject
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    out = QObject()
    qmlAttachedPropertiesObject(QQmlWebChannel, out).setId(name)
    return out

  @staticmethod
  def _wire() -> Tuple[Any, List[Any]]:
    """Gives a transport standing for a web page, and the list it writes
    each message it is sent into."""
    from cutienator.QtCore import QJsonDocument, QJsonObject
    from cutienator.QtWebChannel import QWebChannelAbstractTransport
    heard = []  # type: List[Any]

    class Wire(QWebChannelAbstractTransport):
      """A web page that writes down what it is sent."""

      def sendMessage(self, message: QJsonObject) -> None:
        """Writes down one message."""
        heard.append(json.loads(bytes(QJsonDocument(message).toJson(
            QJsonDocument.JsonFormat.Compact)).decode()))

    return Wire(), heard

  @staticmethod
  def _ask(wire: Any, heard: List[Any]) -> List[str]:
    """Gives the names a web page is told of as it begins."""
    from cutienator.QtCore import QJsonDocument
    del heard[:]
    begin = QJsonDocument.fromJson(b'{"type": 3, "id": 1}').object()
    wire.messageReceived.emit(begin, wire)
    answer, = heard
    return sorted(answer['data'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FILES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_classes_are_eldritch(self) -> None:
    """A program cannot make one by its name."""
    from cutienator import QtQml, QtWebChannelQuick
    from cutienator.QtCore import QObject
    for package, name in (
        (QtQml, 'QQmlComponentAttached'),
        (QtWebChannelQuick, 'QQmlWebChannelAttached')):
      with self.subTest(name=name):
        cls = getattr(package, name)
        self.assertIn(name, package.__all__)
        self.assertEqual(cls.__bases__[0], QObject)
        for args in ((), (None,)):
          with self.assertRaises(EldritchError):
            cls(*args)

  def test_each_ritual_is_used(self) -> None:
    """The ritual file, its sigil file and the class file name the same
    rituals."""
    import cutienator
    here = os.path.dirname(cutienator.__file__)
    for partName, stem, count in (
        ('QtQml', 'q_qml_component_attached', 4),
        ('QtWebChannelQuick', 'q_qml_web_channel_attached', 5)):
      with self.subTest(stem=stem):
        place = os.path.join(
            here, 'occult', 'rituals', '%sRituals' % partName, stem)
        with open('%s.json' % place) as file:
          sigils = {*json.load(file)['sigils']}
        with open('%s.cpp' % place) as file:
          written = {*re.findall(r'\b(ritual_\w+)\(', file.read())}
        with open(os.path.join(here, partName, '_%s.py' % stem)) as file:
          named = {*re.findall(r"'(ritual_\w+)'", file.read())}
        self.assertEqual(len(sigils), count)
        self.assertEqual(sigils, written)
        self.assertEqual(sigils, named)

  def test_a_function_of_no_class(self) -> None:
    """It is brought in from its package, as a class is."""
    from cutienator import QtQml
    function = QtQml.qmlAttachedPropertiesObject
    self.assertIn('qmlAttachedPropertiesObject', QtQml.__all__)
    self.assertEqual(function.__name__, 'qmlAttachedPropertiesObject')
    self.assertFalse(isinstance(function, type))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  COMPONENT  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_one_qml_uses(self) -> None:
    """QML's own one is a child of the object, found by its class, and the
    same each time."""
    from cutienator.QtQml import QQmlComponent, QQmlComponentAttached
    from cutienator.QtQml import qmlAttachedPropertiesObject
    made = self._component(FULL).create()
    found, = made.findChildren(QQmlComponentAttached)
    given = qmlAttachedPropertiesObject(QQmlComponent, made, False)
    self.assertIs(given, found)
    self.assertIs(qmlAttachedPropertiesObject(QQmlComponent, made), found)
    self.assertIs(given.parent(), made)
    made.deleteLater()

  def test_completed(self) -> None:
    """It comes inside 'completeCreate', where the QML text uses
    'Component', and is heard where nothing holds the attached object."""
    from cutienator.QtQml import QQmlComponent
    from cutienator.QtQml import qmlAttachedPropertiesObject
    for text, times in ((FULL, 1), (PLAIN, 0)):
      with self.subTest(text=text):
        heard = []  # type: List[str]
        component = self._component(text)
        made = component.beginCreate(self.engine.rootContext())
        qmlAttachedPropertiesObject(QQmlComponent, made).completed.connect(
            lambda: heard.append('completed'))
        gc.collect()
        self.assertEqual(heard, [])
        component.completeCreate()
        self.assertEqual(heard, ['completed'] * times)
        made.deleteLater()

  def test_destruction(self) -> None:
    """It comes as the object goes, whatever the QML text says, and the
    attached object goes with it."""
    from cutienator.QtQml import QQmlComponent
    from cutienator.QtQml import qmlAttachedPropertiesObject
    for text in (FULL, PLAIN):
      with self.subTest(text=text):
        heard = []  # type: List[str]
        made = self._component(text).create()
        attached = qmlAttachedPropertiesObject(QQmlComponent, made)
        attached.destruction.connect(lambda: heard.append('destruction'))
        made.deleteLater()
        self._settle()
        self.assertEqual(heard, ['destruction'])
        for act in (attached.parent, attached.completed.emit):
          with self.assertRaises(RuntimeError):
            act()
        with self.assertRaises(RuntimeError):
          qmlAttachedPropertiesObject(QQmlComponent, made)

  def test_destruction_with_the_engine(self) -> None:
    """It comes as the engine goes, too."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    from cutienator.QtQml import qmlAttachedPropertiesObject
    heard = []  # type: List[str]
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(PLAIN, QUrl())
    made = component.create()
    attached = qmlAttachedPropertiesObject(QQmlComponent, made)
    attached.destruction.connect(lambda: heard.append('destruction'))
    engine.deleteLater()
    self._settle()
    self.assertEqual(heard, ['destruction'])

  def test_an_exception_in_completed(self) -> None:
    """What a function of the program raises comes out of
    'completeCreate'."""
    from cutienator.QtQml import QQmlComponent
    from cutienator.QtQml import qmlAttachedPropertiesObject

    def fail() -> None:
      """Raises inside of Qt."""
      raise ValueError('from completed')

    component = self._component(FULL)
    made = component.beginCreate(self.engine.rootContext())
    qmlAttachedPropertiesObject(
        QQmlComponent, made).completed.connect(fail)
    with self.assertRaises(ValueError):
      component.completeCreate()
    made.deleteLater()

  def test_an_object_of_the_program(self) -> None:
    """It has none until one is asked for, and the signals are sent by
    'emit' alone."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import QQmlComponent, QQmlComponentAttached
    from cutienator.QtQml import qmlAttachedPropertiesObject
    heard = []  # type: List[str]
    lone = QObject()
    self.assertIsNone(
        qmlAttachedPropertiesObject(QQmlComponent, lone, False))
    attached = qmlAttachedPropertiesObject(
        QQmlComponent, lone, create=True)
    self.assertIsInstance(attached, QQmlComponentAttached)
    self.assertIs(
        qmlAttachedPropertiesObject(QQmlComponent, lone, False), attached)
    attached.completed.connect(lambda: heard.append('completed'))
    attached.destruction.connect(lambda: heard.append('destruction'))
    attached.completed.emit()
    attached.destruction.emit()
    self.assertEqual(heard, ['completed', 'destruction'])
    del lone
    self._settle()
    self.assertEqual(heard, ['completed', 'destruction'])
    with self.assertRaises(RuntimeError):
      attached.parent()

  def test_the_static_function_makes_another(self) -> None:
    """'QQmlComponent.qmlAttachedProperties' makes one at each call that is
    not QML's, and refuses None, which ends a program in C++."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import QQmlComponent, QQmlComponentAttached
    from cutienator.QtQml import qmlAttachedPropertiesObject
    lone = QObject()
    own = qmlAttachedPropertiesObject(QQmlComponent, lone)
    one = QQmlComponent.qmlAttachedProperties(lone)
    two = QQmlComponent.qmlAttachedProperties(lone)
    self.assertIsInstance(one, QQmlComponentAttached)
    self.assertEqual(len({id(each) for each in (own, one, two)}), 3)
    self.assertIs(one.parent(), lone)
    self.assertEqual(len(lone.children()), 3)
    for wrong in (None, 3):
      with self.assertRaises(DispatchException):
        QQmlComponent.qmlAttachedProperties(wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FUNCTION # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_the_function_refuses(self) -> None:
    """A wrong argument never reaches C++; no object has no attached
    one."""
    from cutienator.QtCore import QObject, QTimer
    from cutienator.QtQml import QQmlComponent, QQmlComponentAttached
    from cutienator.QtQml import qmlAttachedPropertiesObject
    lone = QObject()
    self.assertIsNone(qmlAttachedPropertiesObject(QQmlComponent, None))
    for args in (('QQmlComponent', lone), (QQmlComponent, 7),
                 (QQmlComponent, lone, None), (QQmlComponent, lone, 1)):
      with self.subTest(args=args):
        with self.assertRaises(TypeException):
          qmlAttachedPropertiesObject(*args)
    for kind in (QTimer, int, QQmlComponentAttached):
      with self.subTest(kind=kind):
        with self.assertRaises(TypeError) as caught:
          qmlAttachedPropertiesObject(kind, lone)
        self.assertIn(kind.__name__, str(caught.exception))

  def test_a_class_of_the_program(self) -> None:
    """A class built on QQmlComponent has the attached object of it."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import QQmlComponent
    from cutienator.QtQml import qmlAttachedPropertiesObject

    class Own(QQmlComponent):
      """A class of the program."""

    lone = QObject()
    self.assertIs(
        qmlAttachedPropertiesObject(Own, lone),
        qmlAttachedPropertiesObject(QQmlComponent, lone))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WEB CHANNEL  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_id(self) -> None:
    """'id' is empty at first, and 'idChanged' is sent where it is new."""
    self._web()
    from cutienator.QtCore import QObject
    from cutienator.QtQml import QQmlComponent
    from cutienator.QtQml import qmlAttachedPropertiesObject
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    from cutienator.QtWebChannelQuick import QQmlWebChannelAttached
    heard = []  # type: List[str]
    page = QObject()
    attached = qmlAttachedPropertiesObject(QQmlWebChannel, page)
    self.assertIsInstance(attached, QQmlWebChannelAttached)
    self.assertEqual(attached.id(), '')
    self.assertIs(attached.parent(), page)
    attached.idChanged.connect(heard.append)
    word = 'æ\U0001f600'
    for name in ('page', 'page', word):
      attached.setId(name)
      self.assertEqual(attached.id(), name)
    self.assertEqual(heard, ['page', word])
    attached.idChanged.emit('said')
    self.assertEqual(heard, ['page', word, 'said'])
    self.assertEqual(attached.id(), word)
    for act in (attached.setId, attached.idChanged.emit):
      for wrong in (None, 3):
        with self.assertRaises(DispatchException):
          act(wrong)
    self.assertIsNot(
        qmlAttachedPropertiesObject(QQmlComponent, page), attached)

  def test_the_static_function_of_the_channel(self) -> None:
    """'QQmlWebChannel.qmlAttachedProperties' makes another one, with no
    'id'."""
    self._web()
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    page = self._named('page')
    one = QQmlWebChannel.qmlAttachedProperties(page)
    self.assertEqual(one.id(), '')
    self.assertIs(one.parent(), page)
    self.assertEqual(len(page.children()), 2)
    with self.assertRaises(DispatchException):
      QQmlWebChannel.qmlAttachedProperties(None)

  def test_a_web_page_is_told_of_the_objects(self) -> None:
    """A page learns the objects by their names, a new name as it is set,
    and that one goes."""
    channel = self._web()
    from cutienator.QtQml import qmlAttachedPropertiesObject
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    wire, heard = self._wire()
    page = self._named('page')
    other = self._named('other')
    listed = channel.registeredObjects()
    listed.append(page)
    listed.append(other)
    self.assertEqual([*listed], [page, other])
    channel.connectTo(wire)
    self.assertEqual(self._ask(wire, heard), ['other', 'page'])
    qmlAttachedPropertiesObject(QQmlWebChannel, other).setId('anew')
    self.assertEqual(self._ask(wire, heard), ['anew', 'page'])
    del heard[:]
    page.deleteLater()
    self._settle()
    self.assertEqual([one['object'] for one in heard], ['page'])
    self.assertEqual(self._ask(wire, heard), ['anew'])

  def test_the_list_changes(self) -> None:
    """'clear', 'removeLast' and a new object at a place, and what Qt does
    not take: one with no attached object, and none at all."""
    channel = self._web()
    from cutienator.QtCore import QObject
    wire, heard = self._wire()
    channel.connectTo(wire)
    listed = channel.registeredObjects()
    one, two = self._named('one'), self._named('two')
    for wrong in (QObject(), None):
      listed.append(wrong)
    self.assertEqual(len(listed), 0)
    listed.append(one)
    listed.append(two)
    listed.removeLast()
    self.assertEqual([*listed], [one])
    self.assertEqual(self._ask(wire, heard), ['one'])
    listed[0] = two
    self.assertEqual([*listed], [two])
    self.assertEqual(self._ask(wire, heard), ['two'])
    listed.clear()
    self.assertEqual(len(listed), 0)
    self.assertEqual(self._ask(wire, heard), [])
    self.assertEqual(listed, channel.registeredObjects())
    self.assertNotEqual(listed, channel.transports())

  def test_an_object_that_has_gone(self) -> None:
    """None is given in its place, also where a new object is made at the
    same address, and what would have Qt read it is refused: each ended
    the program."""
    channel = self._web()
    listed = channel.registeredObjects()
    held = []  # type: List[Any]
    for number in range(60):
      page = self._named('page%d' % number)
      listed.append(page)
      self.assertIs(listed[number], page)
      if number % 2:
        held.append(page)
        continue
      page.deleteLater()
      del page
      self._settle()
    given = [*channel.registeredObjects()]
    self.assertEqual(given[::2], [None] * 30)
    self.assertEqual(given[1::2], held)
    for act in (listed.clear, listed.removeLast,
                lambda: listed.replace(1, None)):
      with self.assertRaises(RuntimeError) as caught:
        act()
      self.assertIn('registeredObjects', str(caught.exception))
    self.assertEqual(len(listed), 60)
    listed.append(self._named('last'))
    self.assertEqual(len(listed), 61)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT QT GOES ON USING  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_no_other_parent_and_no_removal(self) -> None:
    """'deleteLater' and 'setParent' are refused on an attached object: QML
    goes on using it (P126)."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import QQmlComponent
    from cutienator.QtQml import qmlAttachedPropertiesObject
    made = self._component(FULL).create()
    attached = qmlAttachedPropertiesObject(QQmlComponent, made)
    other = QObject()
    for act in (attached.deleteLater, lambda: attached.setParent(other),
                lambda: attached.setParent(None)):
      with self.assertRaises(RuntimeError) as caught:
        act()
      self.assertIn('QQmlComponentAttached', str(caught.exception))
    self.assertIs(attached.parent(), made)
    made.deleteLater()

  def test_an_older_class_is_given_no_other_parent(self) -> None:
    """One item of a QCustomSeries: given another parent that went first,
    it ended the program (P126)."""
    for partName in ('QtQuick', 'QtGraphs'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    from cutienator.QtCore import QObject, QVariant
    from cutienator.QtGraphs import QCustomSeries
    series = QCustomSeries()
    series.append({'x': QVariant(1.0)})
    item, = series.dataItems()
    with self.assertRaises(RuntimeError):
      item.setParent(QObject())
    self.assertIs(item.parent(), series)
    self._settle()
    self.assertEqual(len(series.dataItems()), 1)

  def test_who_may_have_another_parent(self) -> None:
    """The source of an effect and the gradient of a Rectangle may not:
    with another parent that went first they ended the program. A gradient
    of a shape and a gradient's stop may: what has them lets go of them
    (P126)."""
    from cutienator.QtCore import QObject
    from cutienator.QtWidgets import QGraphicsColorizeEffect, QLabel
    label, other = QLabel('text'), QObject()
    label.setGraphicsEffect(QGraphicsColorizeEffect())
    with self.assertRaises(RuntimeError):
      label.graphicsEffect().source().setParent(other)
    for partName in ('QtQuick', 'QtQuickShapes'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    from cutienator.QtQuick import QQuickGradient, QQuickGradientStop
    from cutienator.QtQuickShapes import QQuickShapeGradient
    flags = (QQuickGradient, False), (QQuickGradientStop, True), (
        QQuickShapeGradient, True)
    for cls, taken in flags:
      with self.subTest(cls=cls.__name__):
        self.assertIsNotNone(cls.__removed_with__)
        self.assertIs(cls.__takes_other_parent__, taken)
    made = self._component(
        b'import QtQuick\nimport QtQuick.Shapes\nItem { '
        b'Gradient { } LinearGradient { GradientStop { } } }').create()
    plain, = [one for one in made.findChildren(QQuickGradient)
              if type(one) is QQuickGradient]
    shape, = made.findChildren(QQuickShapeGradient)
    with self.assertRaises(RuntimeError):
      plain.setParent(other)
    for one in (shape.stops()[0], shape):
      one.setParent(other)
      self.assertIs(one.parent(), other)
      with self.assertRaises(RuntimeError):
        one.deleteLater()
    made.deleteLater()

  def test_what_a_list_took_goes(self) -> None:
    """An object a QQmlListProperty was handed, which Qt has removed since,
    is let go of as the list takes another (P127)."""
    import weakref
    channel = self._web()
    listed = channel.registeredObjects()
    noted = []  # type: List[Any]
    for number in range(20):
      page = self._named('page%d' % number)
      noted.append(weakref.ref(page))
      listed.append(page)
      listed.clear()
      page.deleteLater()
      del page
      self._settle()
    listed.append(self._named('last'))
    gc.collect()
    self.assertEqual(sum(one() is not None for one in noted), 0)
