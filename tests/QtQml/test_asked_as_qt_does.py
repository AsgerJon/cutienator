"""
TestAskedAsQtDoes has a program write what QML asks of a class: that it was
begun and is complete, what it sets anew, where a file lies, what a plugin
brings. Each is called the way QML does it: Python asks C++, and C++ asks
the object. By hand: Charon has no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QCoreApplication, QMetaObject
from cutienator.QtCore import QObject, QUrl
from cutienator.QtNetwork import QNetworkAccessManager
from cutienator.QtQml import QJSValue, QQmlAbstractUrlInterceptor
from cutienator.QtQml import QQmlComponent, QQmlEngine
from cutienator.QtQml import QQmlEngineExtensionInterface
from cutienator.QtQml import QQmlExtensionInterface, QQmlExtensionPlugin
from cutienator.QtQml import QQmlImageProviderBase, QQmlModuleRegistration
from cutienator.QtQml import QQmlNetworkAccessManagerFactory
from cutienator.QtQml import QQmlParserStatus, QQmlProperty
from cutienator.QtQml import QQmlPropertyValueSource, qmlInfo
from cutienator.QtQml import qmlRegisterModule
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts, written

NAMED = b'''import QtQml
QtObject {
  property int count: 0
  property QtObject inner: QtObject { objectName: "inner" }
  function on_inner_objectNameChanged() { count += 1 }
}
'''


class TestAskedAsQtDoes(AskedThroughCpp):
  """What a program writes for QML."""

  @classmethod
  def setUpClass(cls) -> None:
    """An engine needs an application."""
    super().setUpClass()
    if 'QtQml' not in Rituals.getInstalledParts():
      raise SkipTest('QtQml is not installed here')
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_parsed(self) -> None:
    """An object is told that it was begun, and that it is complete."""
    self.asked(QQmlParserStatus, 'classBegin')
    self.asked(QQmlParserStatus, 'componentComplete')

  def test_value_source(self) -> None:
    """What gives a value is told where it goes."""
    one = QObject()
    one.setObjectName('hay')
    target = QQmlProperty(one, 'objectName')
    self.asked(QQmlPropertyValueSource, 'setTarget', target)
    kind = written(QQmlPropertyValueSource)
    source = kind()
    with asQts(source):
      QQmlPropertyValueSource.setTarget(source, target)
    (_, (given,)), = kind.heard
    self.assertTrue(given.write('needle'))
    self.assertEqual(one.objectName(), 'needle')

  def test_plugins(self) -> None:
    """What a plugin is asked as an engine takes it in."""
    engine = QQmlEngine()
    for base in (QQmlEngineExtensionInterface, QQmlExtensionInterface,
                 QQmlExtensionPlugin):
      self.asked(base, 'initializeEngine', engine, 'Hay.Stack')
    self.asked(QQmlExtensionPlugin, 'unregisterTypes')
    plain = written(QQmlExtensionPlugin)()
    with asQts(plain):
      #  Qt's own do nothing.
      self.assertIsNone(plain.unregisterTypes())
      self.assertIsNone(plain.initializeEngine(engine, 'Hay.Stack'))

  def test_places_and_networks(self) -> None:
    """Where a file lies, and what reads it from elsewhere."""
    base, manager = QQmlAbstractUrlInterceptor, QNetworkAccessManager()
    self.asked(base, 'intercept', QUrl('file:///hay.qml'),
               base.DataType.QmldirFile, answer=QUrl('file:///needle.qml'))
    self.asked(QQmlNetworkAccessManagerFactory, 'create', QObject(),
               answer=manager)

  def test_pictures(self) -> None:
    """What sort of pictures a provider gives, and how."""
    if 'QtQuick' not in Rituals.getInstalledParts():
      self.skipTest('QtQuick is not installed here')
    from cutienator.QtQuick import QQuickImageProvider
    base = QQmlImageProviderBase
    flag = base.Flag.ForceAsynchronousImageLoading
    for kind, flags in ((base.ImageType.Pixmap, base.Flags()),
                        (base.ImageType.Texture, flag)):
      with self.subTest(kind=kind):
        with asQts(QQuickImageProvider(kind, flags)) as one:
          self.assertEqual(base.imageType(one), kind)
          self.assertEqual(base.flags(one), flags)

  def test_named_after_a_signal(self) -> None:
    """A function of QML hears the signal it is named after."""
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(QByteArray(NAMED), QUrl('file:///a.qml'))
    one = component.create()
    self.assertEqual(component.errorString(), '')
    inner = one.property('inner').value()
    self.assertIs(inner.parent(), one)
    inner.setObjectName('other')
    inner.setObjectName('inner')
    self.assertEqual(one.property('count').value(), 0)
    QMetaObject.connectSlotsByName(one)
    inner.setObjectName('needle')
    self.assertEqual(one.property('count').value(), 1)

  def test_said_by_an_address(self) -> None:
    """What stands for an address is written as one."""
    engine, heard = QQmlEngine(), []  # type: Any
    engine.setOutputWarningsToStandardError(False)
    engine.warnings.connect(heard.extend)
    component = QQmlComponent(engine)
    component.setData(
        QByteArray(b'import QtQml\nQtObject {}'), QUrl('file:///a.qml'))
    one = component.create()
    room = ctypes.create_string_buffer(8)
    info = qmlInfo(one)
    info << room
    del info
    info = qmlInfo(one)
    info << 'begin' << None << 'end'
    del info
    texts = [each.description() for each in heard]
    self.assertEqual(texts[0].split()[-1], hex(ctypes.addressof(room)))
    #  No text at all writes nothing between the others.
    self.assertEqual(texts[1].split()[-1], 'beginend')

  def test_value_of_no_text(self) -> None:
    """A text of C that is not there is an empty one in JavaScript."""
    one = QJSValue(None)
    self.assertTrue(one.isString())
    self.assertEqual(one.toString(), '')

  def test_module_that_comes_late(self) -> None:
    """A function is called as its module is imported, and not before."""
    called = []  # type: List[int]

    def register() -> None:
      """Says that the module is there."""
      called.append(1)
      qmlRegisterModule('Hay.Late', 3, 0)

    kind = ctypes.CFUNCTYPE(None)
    held = kind(register)
    at = ctypes.cast(held, ctypes.c_void_p).value
    one = QQmlModuleRegistration('Hay.Late', 3, at)
    self.assertIsNotNone(one.uglySide.getAddress())
    self.assertEqual(called, [])
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(
        QByteArray(b'import QtQml\nimport Hay.Late 3.0\nQtObject {}'),
        QUrl('file:///a.qml'))
    self.assertEqual(component.errorString(), '')
    self.assertEqual(called, [1])
    self.held = [held, one, engine, component]
