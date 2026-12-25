"""
TestComponents makes objects of QML that lies in this file or in a folder of
its own. By hand: Charon leaves what may read from the network to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from pathlib import Path

from cutienator.QtCore import QCoreApplication, QMap, QObject, QUrl
from cutienator.QtCore import QVariant
from cutienator.QtQml import QQmlApplicationEngine, QQmlComponent
from cutienator.QtQml import QQmlContext, QQmlEngine, QQmlFile

from tests.in_folder import InFolder

STATUS = QQmlComponent.Status
WORDS = b"""
import QtQml
QtObject {
  property int number: 5
  property string word: 'hay'
  required property int asked
}
"""
PLAIN = b'import QtQml\nQtObject { property int number: 7 }\n'


class TestComponents(InFolder):
  """QQmlComponent, QQmlApplicationEngine and QQmlFile."""

  @classmethod
  def setUpClass(cls) -> None:
    """An engine needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_made_of_bytes(self) -> None:
    """With what it asks for, and without."""
    engine = QQmlEngine()
    one = QQmlComponent(engine)
    self.assertTrue(one.isNull())
    self.assertEqual(one.status(), STATUS.Null)
    told = []
    one.statusChanged.connect(told.append)
    one.setData(WORDS, QUrl('words.qml'))
    self.assertTrue(one.isReady(), one.errorString())
    self.assertFalse(one.isError())
    self.assertFalse(one.isLoading())
    self.assertEqual(told, [STATUS.Ready])
    self.assertEqual(one.progress(), 1.0)
    self.assertEqual(one.url(), QUrl('words.qml'))
    self.assertIs(one.engine(), engine)
    self.assertEqual(len(one.errors()), 0)
    made = one.createWithInitialProperties(
        QMap[str, QVariant]({'asked': QVariant(3)}))
    self.assertEqual(made.property('number').toInt()[0], 5)
    self.assertEqual(made.property('word').toString(), 'hay')
    self.assertEqual(made.property('asked').toInt()[0], 3)
    self.assertIsNone(one.create())
    self.assertIn('asked', one.errorString())

  def test_in_two_steps(self) -> None:
    """Something is set before it is whole."""
    engine = QQmlEngine()
    one = QQmlComponent(engine)
    one.setData(PLAIN, QUrl())
    context = QQmlContext(engine.rootContext())
    made = one.beginCreate(context)
    self.assertIsInstance(made, QObject)
    self.assertTrue(made.setProperty('number', QVariant(9)))
    one.completeCreate()
    self.assertEqual(made.property('number').toInt()[0], 9)
    self.assertFalse(one.isBound())
    self.assertIsNone(one.creationContext())

  def test_wrong(self) -> None:
    """Each error says where it is."""
    one = QQmlComponent(QQmlEngine())
    one.setData(b'import QtQml\nQtObject { none: 5 }\n', QUrl('bad.qml'))
    self.assertTrue(one.isError())
    self.assertEqual(one.status(), STATUS.Error)
    errors = one.errors()
    self.assertEqual(len(errors), 1)
    self.assertEqual((errors[0].line(), errors[0].url().toString()),
                     (2, 'bad.qml'))
    self.assertIn('none', one.errorString())
    self.assertIsNone(one.create())

  def test_of_a_file(self) -> None:
    """By a name, by an address, and one that is not there."""
    self.write('Plain.qml', PLAIN)
    path = '%s/Plain.qml' % self.folder
    engine = QQmlEngine()
    for one in (QQmlComponent(engine, path),
                QQmlComponent(engine, QUrl.fromLocalFile(path))):
      self.assertTrue(one.isReady(), one.errorString())
      self.assertEqual(one.create().property('number').toInt()[0], 7)
    other = QQmlComponent(engine)
    other.loadUrl(QUrl.fromLocalFile('%s/None.qml' % self.folder))
    self.assertTrue(other.isError())
    other = QQmlComponent(engine, 'QtQml', 'QtObject')
    self.assertTrue(other.isReady(), other.errorString())
    other.loadFromModule('QtQml', 'NoSuchType')
    self.assertTrue(other.isError())

  def test_application(self) -> None:
    """The engine that loads the first file itself."""
    self.write('Plain.qml', PLAIN)
    self.write('words.qml', WORDS)
    made, failed = [], []
    one = QQmlApplicationEngine()
    one.objectCreated.connect(lambda each, url: made.append(each))
    one.objectCreationFailed.connect(failed.append)
    self.assertEqual(len(one.rootObjects()), 0)
    one.load(Path('Plain.qml'))
    self.assertEqual(len(one.rootObjects()), 1)
    self.assertEqual(one.rootObjects()[0].property('number').toInt()[0], 7)
    self.assertIs(made[0], one.rootObjects()[0])
    one.setInitialProperties(
        QMap[str, QVariant]({'asked': QVariant(3)}))
    one.load(QUrl.fromLocalFile('%s/words.qml' % self.folder))
    self.assertEqual(one.rootObjects()[1].property('asked').toInt()[0], 3)
    one.setInitialProperties(QMap[str, QVariant]({}))
    one.loadData(PLAIN)
    one.loadFromModule('QtQml', 'QtObject')
    self.assertEqual(len(one.rootObjects()), 4)
    self.assertEqual(failed, [])
    one.load('None.qml')
    self.assertEqual(len(failed), 1)
    self.assertTrue(failed[0].toString().endswith('None.qml'))
    whole = QQmlApplicationEngine('%s/Plain.qml' % self.folder)
    self.assertEqual(len(whole.rootObjects()), 1)

  def test_file(self) -> None:
    """The bytes behind an address."""
    self.write('a.txt', b'abc')
    path = '%s/a.txt' % self.folder
    url, engine = QUrl.fromLocalFile(path), QQmlEngine()
    for each in (url, url.toString()):
      self.assertTrue(QQmlFile.isLocalFile(each))
      self.assertTrue(QQmlFile.isSynchronous(each))
      self.assertEqual(QQmlFile.urlToLocalFileOrQrc(each), path)
    self.assertFalse(QQmlFile.isLocalFile('http://example.org/a'))
    self.assertEqual(QQmlFile.urlToLocalFileOrQrc('qrc:/a'), ':/a')
    empty = QQmlFile()
    self.assertTrue(empty.isNull())
    self.assertEqual(empty.status(), QQmlFile.Status.Null)
    empty.load(engine, url)
    for one in (QQmlFile(engine, url), QQmlFile(engine, url.toString()),
                empty):
      self.assertTrue(one.isReady())
      self.assertFalse(one.isLoading())
      self.assertEqual(one.url(), url)
      self.assertEqual(one.size(), 3)
      self.assertEqual(one.data(), b'abc')
      self.assertEqual(bytes(one.dataByteArray()), b'abc')
      one.clear()
      self.assertTrue(one.isNull())
    other = QQmlFile(engine, QUrl.fromLocalFile('%s/none' % self.folder))
    self.assertTrue(other.isError())
    self.assertNotEqual(other.error(), '')
