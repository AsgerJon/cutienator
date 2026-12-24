"""
TestBasesForQml tests that QML makes objects of classes of a program that are
built on the classes of Qt a program builds on: a model, a player, a socket.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import importlib
import os
import sys
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.cute import Property, Signal, Slot  # NOQA
from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QByteArray, QCoreApplication, QEvent  # NOQA
from cutienator.QtCore import QUrl  # NOQA
from cutienator.QtGui import QStandardItem, QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QLineEdit  # NOQA

BASES = {
    'QtCore': '''QObject QTimer QStringListModel
        QConcatenateTablesProxyModel
        QTransposeProxyModel QItemSelectionModel QThread QProcess
        QFileSystemWatcher QSettings QFile QBuffer QTranslator
        QAbstractAnimation QVariantAnimation QPropertyAnimation
        QSequentialAnimationGroup QParallelAnimationGroup''',
    'QtGui': '''QStandardItemModel QFileSystemModel QAction QActionGroup
        QUndoStack QUndoGroup QValidator QIntValidator QDoubleValidator
        QRegularExpressionValidator QTextDocument QSyntaxHighlighter QWindow
        QRasterWindow''',
    'QtNetwork': '''QNetworkAccessManager QTcpSocket QUdpSocket QTcpServer
        QLocalSocket QLocalServer QSslSocket''',
    'QtSql': 'QSqlQueryModel QSqlTableModel QSqlRelationalTableModel',
    'QtMultimedia': '''QMediaPlayer QAudioOutput QAudioInput QCamera
        QMediaRecorder QImageCapture QVideoSink QMediaCaptureSession
        QMediaDevices QSoundEffect''',
    'QtSerialPort': 'QSerialPort',
    'QtTextToSpeech': 'QTextToSpeech',
    'QtQuick': 'QQuickView',
    'QtWidgets': 'QWidget QLineEdit QLabel QPushButton',
    'Qt3DCore': 'QNode QComponent QEntity QGeometry QGeometryView',
    'Qt3DRender': 'QGeometryRenderer QMaterial',
    'Qt3DLogic': 'QFrameAction'}


class TestBasesForQml(BaseTest):
  """The ledger's P288."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtQuick is not here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _makes(self, engine: Any, source: str) -> Any:
    """What a text of QML makes."""
    from cutienator.QtQml import QQmlComponent
    component = QQmlComponent(engine)
    component.setData(QByteArray(source.encode()), QUrl())
    made = component.create()
    self.assertIsNotNone(made, component.errorString())
    return made

  @staticmethod
  def _goes(made: Any) -> None:
    """Qt removes it."""
    made.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _classOn(base: type) -> type:
    """A class of a program built on one of Qt, with what each may have,
    and the functions Qt leaves to the program."""

    class Thing(base):
      """Has a property, a signal and a slot."""

      countChanged = Signal()

      def __init__(self, parent: Any = None) -> None:
        """Nothing is counted yet. Two of Qt ask for a parent, or none."""
        if base.__name__ in ('QActionGroup', 'QSyntaxHighlighter'):
          super().__init__(parent)
        else:
          super().__init__()
        self._count = 0

      @Property(int, notify=countChanged)
      def count(self) -> int:
        """How many."""
        return self._count

      @count.setter
      def count(self, count: int) -> None:
        """Tells of it."""
        if count != self._count:
          self._count = count
          self.countChanged.emit()

      @Slot(int)
      def plus(self, more: int) -> int:
        """Called by QML."""
        return self._count + more

      def duration(self) -> int:
        """Of an animation."""
        return 5

      def updateCurrentTime(self, time: int) -> None:
        """Of an animation."""

      def updateState(self, new: Any, old: Any) -> None:
        """Of an animation."""

      def highlightBlock(self, text: str) -> None:
        """Of a highlighter."""

      def validate(self, text: str, at: int) -> Any:
        """Of a validator."""
        return super().validate(text, at)

    return Thing

  def test_each_base(self) -> None:
    """QML writes its property, adds one of its own, hears its signal and
    calls it; and it goes with its memory."""
    from cutienator.QtQml import QQmlEngine, qmlRegisterType
    engine, count = QQmlEngine(), 0
    for part, names in BASES.items():
      if part not in Rituals.getInstalledParts():
        continue
      package = importlib.import_module('cutienator.%s' % part)
      for name in names.split():
        with self.subTest(part=part, name=name):
          base = getattr(package, name)
          kind = self._classOn(base)
          count += 1
          qmlRegisterType(kind, 'Bases', 1, count % 200, 'Thing%d' % count)
          made = self._makes(engine, '''import QtQml
              import Bases 1.%d
              Thing%d {
                property int extra: count * 2
                property int heard: 0
                property int summed: 0
                onCountChanged: heard += 1
                count: 3
                Component.onCompleted: { count = 4; summed = plus(5) }
              }''' % (count % 200, count))
          self.assertIs(type(made), kind)
          self.assertIsInstance(made, base)
          self.assertEqual(made.count, 4)
          self.assertEqual(
              [made.property(one).value() for one in (
                  'extra', 'heard', 'summed')], [8, 1, 9])
          made.count = 7
          self.assertEqual(made.property('extra').value(), 14)
          gone = made.uglySide
          self._goes(made)
          self.assertTrue(gone.isGone())
          del made
    gc.collect()

  def test_a_model(self) -> None:
    """Built on QStandardItemModel, and shown by a view of QML."""
    from cutienator.QtQml import QQmlEngine, qmlRegisterType

    class Fruits(QStandardItemModel):
      """Three fruits."""

      def __init__(self, parent: Any = None) -> None:
        """Adds them."""
        super().__init__(parent)
        for name in ('apple', 'pear', 'plum'):
          self.appendRow(QStandardItem(name))

    qmlRegisterType(Fruits, 'BasesModel', 1, 0, 'Fruits')
    engine = QQmlEngine()
    made = self._makes(engine, '''import QtQuick
        import BasesModel
        Item {
          property string all: ""
          Repeater {
            model: Fruits {}
            Item { Component.onCompleted: all += model.display + " " }
          }
        }''')
    self.assertEqual(made.property('all').value(), 'apple pear plum ')
    self._goes(made)

  def test_a_widget(self) -> None:
    """As PySide6's example 'extended' has it: the margin of a QLineEdit."""
    from cutienator.QtQml import QQmlEngine, qmlRegisterType

    class Edit(QLineEdit):
      """Has its left margin as a property."""

      @Property(int)
      def leftMargin(self) -> int:
        """Of the text."""
        return self.textMargins().left()

      @leftMargin.setter
      def leftMargin(self, size: int) -> None:
        """Sets it."""
        margins = self.textMargins()
        margins.setLeft(size)
        self.setTextMargins(margins)

    qmlRegisterType(Edit, 'BasesEdit', 1, 0, 'Edit')
    engine = QQmlEngine()
    made = self._makes(engine, 'import BasesEdit; Edit { leftMargin: 20; '
                               'text: "one" }')
    self.assertEqual(made.textMargins().left(), 20)
    self.assertEqual(made.text(), 'one')
    made.show()
    self.app.processEvents()
    self._goes(made)

  def test_properties_without_qml(self) -> None:
    """They answer as before, by their names and by a binding of Qt."""
    kind = self._classOn(QLineEdit)
    made, seen = kind(), []
    made.countChanged.connect(lambda: seen.append(made.count))
    self.assertTrue(made.setProperty('count', 5))
    self.assertEqual(made.property('count').value(), 5)
    self.assertEqual(seen, [5])
    meta = made.metaObject()
    self.assertGreaterEqual(meta.indexOfProperty('count'), 0)
    #  Qt gives False for one it makes by this.
    self.assertFalse(made.setProperty('own', 'any'))
    self.assertEqual(made.property('own').value(), 'any')

  def test_one_without(self) -> None:
    """Any other class of Qt is refused as before, and says so."""
    from cutienator.QtQml import qmlRegisterType
    from cutienator.QtWidgets import QTreeWidget

    class Tree(QTreeWidget):
      """Built on one QML makes no objects of."""

    with self.assertRaises(NotImplementedError) as caught:
      qmlRegisterType(Tree, 'BasesTree', 1, 0, 'Tree')
    self.assertIn('QTreeWidget', str(caught.exception))


if __name__ == '__main__':
  unittest.main()
