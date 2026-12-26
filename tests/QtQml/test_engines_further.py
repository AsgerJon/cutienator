"""
TestEnginesFurther asks an engine of QML what is asked for seldom: whose an
address is, what it says when a line is wrong, where it keeps things, and
what a program adds to it. By hand: Charon makes no class of a program, and
leaves what works on files and addresses to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import hashlib
from typing import Any, List, Tuple

from cutienator.QtCore import QByteArray, QChar, QCoreApplication
from cutienator.QtCore import QLatin1String, QList, QMap, QObject
from cutienator.QtCore import QSequentialAnimationGroup, QStringList
from cutienator.QtCore import qSetRealNumberPrecision, QTimer, QtMsgType
from cutienator.QtCore import QUrl, QVariant
from cutienator.QtNetwork import QNetworkAccessManager
from cutienator.QtQml import QJSEngine, QJSManagedValue
from cutienator.QtQml import QJSNumberCoercion, QJSPrimitiveValue
from cutienator.QtQml import QJSValue, QQmlAbstractUrlInterceptor
from cutienator.QtQml import QQmlApplicationEngine, QQmlComponent
from cutienator.QtQml import QQmlContext, QQmlEngine, QQmlError
from cutienator.QtQml import QQmlExtensionPlugin, QQmlFile
from cutienator.QtQml import QQmlInfo, QQmlNetworkAccessManagerFactory
from cutienator.QtQml import QQmlProperty, qmlRegisterSingletonInstance
from cutienator.QtQml import qmlInfo, qmlTypeId

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

PLAIN = b"""import QtQml
QtObject {
  property int number: %d
  property Component more: Component { QtObject {
    property int number: 7; required property int asked } }
}
"""
MAP = QMap[str, QVariant]


class Elsewhere(QQmlAbstractUrlInterceptor):
  """Sends each address elsewhere, and notes it."""

  def __init__(self, name: str) -> None:
    """Nobody has asked yet."""
    super().__init__()
    self.name, self.asked = name, []  # type: Any

  def intercept(self, url: QUrl, kind: Any) -> QUrl:
    """Adds its name."""
    self.asked.append((url.toString(), kind))
    return QUrl(url.toString() + self.name)


class TestEnginesFurther(KeptTest, InFolder):
  """QQmlEngine, QQmlComponent, QQmlFile and the small ones about them."""

  @classmethod
  def setUpClass(cls) -> None:
    """An engine needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def made(self, number: int = 5) -> Any:
    """Gives an object of QML; what it needs is kept in the test."""
    self.engine = QQmlEngine()
    self.component = QQmlComponent(self.engine)
    self.component.setData(
        QByteArray(PLAIN % number), QUrl('file:///Plain.qml'))
    self.assertEqual(self.component.errorString(), '')
    return self.component.create()

  def test_elsewhere(self) -> None:
    """An address goes through all that were added, in their order."""
    engine, one, two = QQmlEngine(), Elsewhere('1'), Elsewhere('2')
    kind = QQmlAbstractUrlInterceptor.DataType.QmlFile
    engine.setUrlInterceptor(one)
    self.assertIs(engine.urlInterceptor(), one)
    engine.setUrlInterceptor(two)
    self.assertIs(engine.urlInterceptor(), two)
    self.assertEqual(
        engine.interceptUrl(QUrl('hay:a'), kind), QUrl('hay:a12'))
    self.assertEqual((one.asked, two.asked),
                     ([('hay:a', kind)], [('hay:a1', kind)]))
    engine.removeUrlInterceptor(two)
    self.assertIs(engine.urlInterceptor(), one)

  def test_own_network(self) -> None:
    """What fetches for an engine may be made by the program."""
    asked, engine = [], QQmlEngine()

    class Own(QQmlNetworkAccessManagerFactory):
      """Makes one, and notes for whom."""

      def create(self, parent: Any) -> QNetworkAccessManager:
        """Makes it."""
        asked.append(parent)
        self.made = QNetworkAccessManager(parent)
        return self.made

    one = Own()
    engine.setNetworkAccessManagerFactory(one)
    self.assertEqual(asked, [])
    self.assertIs(engine.networkAccessManager(), one.made)
    self.assertIs(engine.networkAccessManager(), one.made)
    #  Qt says of nobody that it is his (qv4engine.cpp).
    self.assertEqual(asked, [None])

  def test_places(self) -> None:
    """Where an engine keeps what a script writes down."""
    engine = QQmlEngine()
    engine.setOfflineStoragePath(self.folder)
    place = engine.offlineStorageDatabaseFilePath('needle')
    self.assertEqual(place.replace('\\', '/'), '%s/Databases/%s' % (
        self.folder, hashlib.md5(b'needle').hexdigest()))

  def test_whose(self) -> None:
    """An object that was not made by QML gets a context once."""
    engine, one = QQmlEngine(), QObject()
    first, second = QQmlContext(engine), QQmlContext(engine)
    self.assertIsNone(QQmlEngine.contextForObject(one))
    QQmlEngine.setContextForObject(one, first)
    self.assertIs(QQmlEngine.contextForObject(one), first)
    QQmlEngine.setContextForObject(one, second)
    self.assertIs(QQmlEngine.contextForObject(one), first)

  def test_wrong_lines(self) -> None:
    """An engine tells what went wrong, and where."""
    engine, heard = QQmlEngine(), []
    engine.setOutputWarningsToStandardError(False)
    engine.warnings.connect(heard.append)
    component = QQmlComponent(engine)
    component.setData(
        b'import QtQml\nQtObject {\n  property int a: nowhere.b\n}\n',
        QUrl('file:///Wrong.qml'))
    one = component.create()
    self.assertIsNotNone(one)
    self.assertEqual(len(heard), 1)
    self.assertEqual((heard[0][0].line(), heard[0][0].url()),
                     (3, QUrl('file:///Wrong.qml')))
    self.assertIn('nowhere', heard[0][0].description())
    said = QQmlError()
    said.setDescription('needle')
    said.setMessageType(QtMsgType.QtInfoMsg)
    self.assertEqual(said.messageType(), QtMsgType.QtInfoMsg)
    said.setMessageType(QtMsgType.QtCriticalMsg)
    self.assertEqual(said.messageType(), QtMsgType.QtCriticalMsg)
    engine.warnings.emit(QList[QQmlError]([said]))
    self.assertEqual(heard[1][0].description(), 'needle')

  def test_said(self) -> None:
    """A program says something of an object, as QML does."""
    one, heard = self.made(), []
    self.engine.setOutputWarningsToStandardError(False)
    self.engine.warnings.connect(
        lambda all_: heard.append(all_[0].description()))
    for value, wanted in (
        (QChar('a'), 'a'), (True, 'true'), (2 ** 64 - 1, str(2 ** 64 - 1)),
        (-5, '-5'), (.25, '0.25'), ('hay', 'hay'),
        (QLatin1String('stack'), 'stack'),
        (QByteArray(b'straw'), '"straw"'),
        (QUrl('hay:needle'), 'QUrl("hay:needle")')):
      with self.subTest(wanted=wanted):
        del heard[:]
        qmlInfo(one) << value
        self.assertEqual(len(heard), 1)
        self.assertTrue(heard[0].startswith('QML Plain: '), heard[0])
        self.assertIn(wanted, heard[0])
    del heard[:]
    qmlInfo(one) << 'one' << 2 << True
    self.assertEqual(len(heard), 1)
    #  Nothing stands between the parts, as Qt has it (qqmlinfo.cpp).
    self.assertEqual(heard, ['QML Plain: one2true'])
    del heard[:]
    qmlInfo(one) << qSetRealNumberPrecision(3) << .123456
    self.assertEqual(heard, ['QML Plain: 0.123'])
    #  Two that are one message, which goes out with the last of them.
    del heard[:]
    first = qmlInfo(one)
    first << 'hay'
    second = QQmlInfo(first)
    second << 'stack'
    del first
    self.assertEqual(heard, [])
    del second
    self.assertEqual(heard, ['QML Plain: haystack'])

  def singletons(self) -> Tuple[QQmlEngine, QStringList]:
    """Gives an engine that finds a module of the test, with one that is
    there but once."""
    self.write('Own/qmldir', b'module Own\nsingleton Single 1.0 One.qml\n')
    self.write('Own/One.qml', (
        b'pragma Singleton\nimport QtQml\n'
        b'QtObject { property int number: 9 }\n'))
    engine = QQmlEngine()
    engine.addImportPath(self.folder)
    return engine

  def test_there_once(self) -> None:
    """What there is but one of is found by its name, or by its number."""
    engine = self.singletons()
    one = engine.singletonInstance('Own', 'Single', QObject)
    self.assertIsInstance(one, QObject)
    self.assertEqual(one.property('number').toInt()[0], 9)
    self.assertIs(engine.singletonInstance('Own', 'Single', QObject), one)
    same = engine.singletonInstance('Own', 'Single', QJSValue)
    self.assertIsInstance(same, QJSValue)
    self.assertEqual(same.property('number').toInt(), 9)
    self.assertIs(same.toQObject(), one)
    self.assertIsNone(engine.singletonInstance('Own', 'None', QObject))

  def test_there_once_by_number(self) -> None:
    """One of the program is found by the number it was given."""

    class Needle(QTimer):
      """Qt takes no class of its own here."""

    engine, one = QQmlEngine(), Needle()
    QQmlEngine.setObjectOwnership(
        one, QQmlEngine.ObjectOwnership.CppOwnership)
    number = qmlRegisterSingletonInstance(
        Needle, 'Hay', 1, 0, 'Needle', one)
    self.assertGreaterEqual(number, 0)
    self.assertEqual(qmlTypeId('Hay', 1, 0, 'Needle'), number)
    self.assertIs(engine.singletonInstance(number, QObject), one)
    same = engine.singletonInstance(number, QJSValue)
    self.assertIs(same.toQObject(), one)
    self.assertIs(engine.singletonInstance('Hay', 'Needle', QObject), one)

  def test_component_of_qml(self) -> None:
    """A component QML made is used as one of the program."""
    one = self.made().property('more').value()
    self.assertIsInstance(one, QQmlComponent)
    context = QQmlContext(self.engine)
    made = one.beginCreate(context)
    self.assertEqual(made.property('number').toInt(), (7, True))
    one.setInitialProperties(made, MAP({
        'asked': QVariant(3), 'number': QVariant(8)}))
    self.assertEqual(made.property('number').toInt(), (8, True))
    one.completeCreate()
    self.assertEqual(made.property('asked').toInt(), (3, True))
    self.assertIsNone(one.create(context))
    self.assertIn('asked', one.errorString())
    above = QObject()
    other = one.createObject(above, MAP({'asked': QVariant(4)}))
    self.assertIs(other.parent(), above)
    self.assertEqual(other.property('asked').toInt(), (4, True))
    self.assertEqual(other.property('number').toInt(), (7, True))

  def test_component_of_qml_made(self) -> None:
    """What it needs it finds in the context it is handed."""
    engine = QQmlEngine()
    context, whole = QQmlContext(engine), QQmlComponent(engine)
    whole.setData(b'import QtQml\nQtObject { property Component more: '
                  b'Component { QtObject { property int number: hay } } }\n',
                  QUrl())
    self.assertEqual(whole.errorString(), '')
    held = whole.create()
    context.setContextProperty('hay', QVariant(7))
    one = held.property('more').value().create(context)
    self.assertIsInstance(one, QObject)
    self.assertEqual(one.property('number').toInt(), (7, True))

  def test_loaded_later(self) -> None:
    """A file is read at once, or beside the program."""
    self.write('Plain.qml', PLAIN % 5)
    place = QUrl.fromLocalFile(self.folder + '/Plain.qml')
    modes = QQmlComponent.CompilationMode
    for mode in (modes.PreferSynchronous, modes.Asynchronous):
      one = QQmlComponent(QQmlEngine())
      one.loadUrl(place, mode)
      self.assertEqual(one.url(), place)
      if mode == modes.PreferSynchronous:
        self.assertTrue(one.isReady(), one.errorString())
      self.until(one.isReady)
      self.assertEqual(one.create().property('number').toInt(), (5, True))

  def test_files(self) -> None:
    """What lies on this machine is read at once."""
    self.write('a.txt', b'needle')
    place = QUrl.fromLocalFile(self.folder + '/a.txt')
    one, clock = QQmlFile(), QTimer()
    one.load(QQmlEngine(), place.toString())
    self.assertTrue(one.isReady())
    self.assertEqual(bytes(one.dataByteArray()), b'needle')
    #  There is nothing to wait for.
    self.assertFalse(one.connectFinished(clock, '1start()'))
    self.assertFalse(one.connectDownloadProgress(clock, '1start()'))
    one.clear(clock)
    self.assertTrue(one.isNull())

  def test_files_elsewhere(self) -> None:
    """What does not come tells so, by a name or by a number."""
    engine, one = QQmlEngine(), QQmlFile()
    clocks = [QTimer(), QTimer(), QTimer(), QTimer()]
    for clock in clocks:
      clock.setInterval(100000)
    number = clocks[0].metaObject().indexOfSlot('start()')
    self.assertGreaterEqual(number, 0)
    one.load(engine, 'http://127.0.0.1:9/a.txt')
    self.assertTrue(one.isLoading())
    self.assertTrue(one.connectFinished(clocks[0], '1start()'))
    self.assertTrue(one.connectFinished(clocks[1], number))
    self.assertTrue(one.connectDownloadProgress(clocks[2], '1start()'))
    self.assertTrue(one.connectDownloadProgress(clocks[3], number))
    self.assertFalse(clocks[0].isActive() or clocks[1].isActive())
    self.until(lambda: not one.isLoading())
    self.assertTrue(one.isError())
    self.assertTrue(clocks[0].isActive() and clocks[1].isActive())

  def test_extra_files(self) -> None:
    """A file for one kind of machine is taken in place of the plain one."""
    self.write('Plain.qml', PLAIN % 5)
    self.write('+hay/Plain.qml', PLAIN % 6)
    for names, wanted in (([], 5), (['hay'], 6), (['stack'], 5)):
      engine = QQmlApplicationEngine()
      engine.setExtraFileSelectors(QStringList(names))
      engine.load(QUrl.fromLocalFile(self.folder + '/Plain.qml'))
      self.assertEqual(
          engine.rootObjects()[0].property('number').toInt(),
          (wanted, True))

  def test_properties(self) -> None:
    """Values are written by name, as the context or the engine has it."""
    one = self.made()
    context = QQmlContext(self.engine)
    for number, more in enumerate((context, self.engine), 11):
      self.assertTrue(QQmlProperty.write(
          one, 'number', QVariant(number), more))
      self.assertEqual(one.property('number').toInt(), (number, True))
      self.assertFalse(QQmlProperty.write(
          one, 'none', QVariant(number), more))

  def test_names_of_a_context(self) -> None:
    """Several names are given at once."""
    engine, pairs = QQmlEngine(), []
    context, kind = QQmlContext(engine), QQmlContext.PropertyPair
    for name, value in (('hay', 5), ('stack', 'needle')):
      pair = kind()
      pair.name, pair.value = name, QVariant(value)
      copy = kind(pair)
      self.assertEqual((copy.name, copy.value.value()), (name, value))
      pairs.append(copy)
    context.setContextProperties(QList[kind](pairs))
    self.assertEqual(context.contextProperty('hay').toInt(), (5, True))
    self.assertEqual(context.contextProperty('stack').toString(), 'needle')
    component = QQmlComponent(engine)
    component.setData(b'import QtQml\nQtObject { property string a: stack '
                      b'+ hay }\n', QUrl())
    self.assertEqual(
        component.create(context).property('a').toString(), 'needle5')

  def test_plugin(self) -> None:
    """A plugin of a program is handed what Qt hands to one."""
    seen = []  # type: List[Any]

    class Own(QQmlExtensionPlugin):
      """Notes what it is told, and hands it on."""

      def registerTypes(self, name: Any) -> None:
        """Notes the name."""
        seen.append(('registerTypes', name))

      def unregisterTypes(self) -> None:
        """Hands it on."""
        seen.append(('unregisterTypes', super().unregisterTypes()))

      def initializeEngine(self, engine: Any, name: Any) -> None:
        """Hands it on."""
        seen.append(('initializeEngine', engine, name,
                     super().initializeEngine(engine, name)))

    one, engine = Own(), QQmlEngine()
    #  Only one that was loaded from a file has a place.
    self.assertTrue(one.baseUrl().isEmpty())
    one.registerTypes('Own')
    one.initializeEngine(engine, 'Own')
    one.unregisterTypes()
    self.assertEqual(seen, [
        ('registerTypes', 'Own'), ('initializeEngine', engine, 'Own', None),
        ('unregisterTypes', None)])

  def test_values_of_scripts(self) -> None:
    """Names are taken from an object, and a class is an object too."""
    engine = QJSEngine()
    one = engine.evaluate('({hay: 1, stack: 2})')
    self.assertTrue(one.deleteProperty('hay'))
    self.assertFalse(one.hasProperty('hay'))
    self.assertTrue(one.hasProperty('stack'))
    same = QJSManagedValue(one, engine)
    self.assertTrue(same.deleteProperty('stack'))
    self.assertFalse(one.hasProperty('stack'))
    kept = engine.evaluate('Object.freeze({hay: 1})')
    self.assertFalse(kept.deleteProperty('hay'))
    self.assertTrue(kept.hasProperty('hay'))
    group = QSequentialAnimationGroup()
    kind = engine.newQMetaObject(group.metaObject())
    self.assertTrue(kind.isQMetaObject())
    engine.globalObject().setProperty('Kind', kind)
    self.assertEqual(
        engine.evaluate('[Kind.Stopped, Kind.Paused, Kind.Running]')
        .toString(), '0,1,2')
    self.assertTrue(QJSValue('hay').isString())
    self.assertEqual(QJSValue('hay').toString(), 'hay')
    for value, kind in ((5, ctypes.c_int), (2.5, ctypes.c_double)):
      number = QJSPrimitiveValue(value)
      self.assertEqual(
          kind.from_address(number.constData()).value, value)
    self.assertEqual(QJSNumberCoercion.toInteger(5.9), 5)
