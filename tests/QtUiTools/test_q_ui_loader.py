"""
TestQUiLoader asks each function of QUiLoader what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QDir, QObject, QStringList
from cutienator.QtGui import QAction, QActionGroup
from cutienator.QtUiTools import QUiLoader
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQUiLoader(CharonTest):
  """The functions of QUiLoader."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUiLoader()
    self.other = QUiLoader()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QUiLoader::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QUiLoader.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QUiLoader.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QUiLoader.tr('Hello World'), 'Hello World')
    self.assertAnswer(QUiLoader.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QUiLoader::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_available_widgets(self) -> None:
    """What 'availableWidgets' answers."""
    one, other = self.one, self.other
    #  QStringList QUiLoader::availableWidgets() const
    self.assertAnswer(
        one.availableWidgets(),
        QStringList(
            [
                'QAbstractScrollArea',
                'QAbstractSlider',
                'QAbstractSpinBox',
                'QCalendarWidget',
                'QCheckBox',
                'QColumnView',
                'QComboBox',
                'QCommandLinkButton',
                'QDateEdit',
                'QDateTimeEdit',
                'QDial',
                'QDialog',
                'QDialogButtonBox',
                'QDockWidget',
                'QDoubleSpinBox',
                'QFontComboBox',
                'QFrame',
                'QGraphicsView',
                'QGroupBox',
                'QKeySequenceEdit',
                'QLCDNumber',
                'QLabel',
                'QLineEdit',
                'QListView',
                'QListWidget',
                'QMainWindow',
                'QMdiArea',
                'QMenu',
                'QMenuBar',
                'QOpenGLWidget',
                'QPlainTextEdit',
                'QProgressBar',
                'QPushButton',
                'QQuickWidget',
                'QRadioButton',
                'QScrollArea',
                'QScrollBar',
                'QSlider',
                'QSpinBox',
                'QSplitter',
                'QStackedWidget',
                'QStatusBar',
                'QTabWidget',
                'QTableView',
                'QTableWidget',
                'QTextBrowser',
                'QTextEdit',
                'QTimeEdit',
                'QToolBar',
                'QToolBox',
                'QToolButton',
                'QTreeView',
                'QTreeWidget',
                'QUndoView',
                'QWebEngineView',
                'QWidget',
                'QWizard',
                'QWizardPage']))
    self.assertAnswer(
        other.availableWidgets(),
        QStringList(
            [
                'QAbstractScrollArea',
                'QAbstractSlider',
                'QAbstractSpinBox',
                'QCalendarWidget',
                'QCheckBox',
                'QColumnView',
                'QComboBox',
                'QCommandLinkButton',
                'QDateEdit',
                'QDateTimeEdit',
                'QDial',
                'QDialog',
                'QDialogButtonBox',
                'QDockWidget',
                'QDoubleSpinBox',
                'QFontComboBox',
                'QFrame',
                'QGraphicsView',
                'QGroupBox',
                'QKeySequenceEdit',
                'QLCDNumber',
                'QLabel',
                'QLineEdit',
                'QListView',
                'QListWidget',
                'QMainWindow',
                'QMdiArea',
                'QMenu',
                'QMenuBar',
                'QOpenGLWidget',
                'QPlainTextEdit',
                'QProgressBar',
                'QPushButton',
                'QQuickWidget',
                'QRadioButton',
                'QScrollArea',
                'QScrollBar',
                'QSlider',
                'QSpinBox',
                'QSplitter',
                'QStackedWidget',
                'QStatusBar',
                'QTabWidget',
                'QTableView',
                'QTableWidget',
                'QTextBrowser',
                'QTextEdit',
                'QTimeEdit',
                'QToolBar',
                'QToolBox',
                'QToolButton',
                'QTreeView',
                'QTreeWidget',
                'QUndoView',
                'QWebEngineView',
                'QWidget',
                'QWizard',
                'QWizardPage']))

  def test_available_layouts(self) -> None:
    """What 'availableLayouts' answers."""
    one, other = self.one, self.other
    #  QStringList QUiLoader::availableLayouts() const
    self.assertAnswer(
        one.availableLayouts(),
        QStringList(
            [
                'QGridLayout',
                'QHBoxLayout',
                'QStackedLayout',
                'QVBoxLayout',
                'QFormLayout']))
    self.assertAnswer(
        other.availableLayouts(),
        QStringList(
            [
                'QGridLayout',
                'QHBoxLayout',
                'QStackedLayout',
                'QVBoxLayout',
                'QFormLayout']))

  def test_working_directory(self) -> None:
    """What 'workingDirectory' answers."""
    one, other = self.one, self.other
    #  QDir QUiLoader::workingDirectory() const
    given = one.workingDirectory()
    self.assertIs(type(given), QDir)
    given = other.workingDirectory()
    self.assertIs(type(given), QDir)

  def test_is_language_change_enabled(self) -> None:
    """What 'isLanguageChangeEnabled' answers."""
    one, other = self.one, self.other
    #  bool QUiLoader::isLanguageChangeEnabled() const
    self.assertAnswer(one.isLanguageChangeEnabled(), False)
    self.assertAnswer(other.isLanguageChangeEnabled(), False)

  def test_is_translation_enabled(self) -> None:
    """What 'isTranslationEnabled' answers."""
    one, other = self.one, self.other
    #  bool QUiLoader::isTranslationEnabled() const
    self.assertAnswer(one.isTranslationEnabled(), True)
    self.assertAnswer(other.isTranslationEnabled(), True)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QUiLoader::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_set_working_directory(self) -> None:
    """What 'setWorkingDirectory' answers."""
    one, other = self.one, self.other
    #  void QUiLoader::setWorkingDirectory(const QDir &dir)
    one.setWorkingDirectory(QDir('a/b'))
    other.setWorkingDirectory(QDir('c'))

  def test_set_language_change_enabled(self) -> None:
    """What 'setLanguageChangeEnabled' answers."""
    one, other = self.one, self.other
    #  void QUiLoader::setLanguageChangeEnabled(bool enabled)
    one.setLanguageChangeEnabled(True)
    self.assertAnswer(one.isLanguageChangeEnabled(), True)
    other.setLanguageChangeEnabled(False)

  def test_set_translation_enabled(self) -> None:
    """What 'setTranslationEnabled' answers."""
    one, other = self.one, self.other
    #  void QUiLoader::setTranslationEnabled(bool enabled)
    one.setTranslationEnabled(True)
    other.setTranslationEnabled(False)
    self.assertAnswer(other.isTranslationEnabled(), False)

  def test_made(self) -> None:
    """What a new QUiLoader answers."""
    #  QUiLoader::QUiLoader(QObject *parent)
    parent = QObject()
    made = QUiLoader(parent)
    parent2 = QObject()
    made = QUiLoader(parent2)
    made = QUiLoader()

  def test_clear_plugin_paths(self) -> None:
    """What 'clearPluginPaths' answers."""
    one, other = self.one, self.other
    #  void QUiLoader::clearPluginPaths()
    one.clearPluginPaths()
    self.assertAnswer(
        one.availableWidgets(),
        QStringList(
            [
                'QAbstractScrollArea',
                'QAbstractSlider',
                'QAbstractSpinBox',
                'QCalendarWidget',
                'QCheckBox',
                'QColumnView',
                'QComboBox',
                'QCommandLinkButton',
                'QDateEdit',
                'QDateTimeEdit',
                'QDial',
                'QDialog',
                'QDialogButtonBox',
                'QDockWidget',
                'QDoubleSpinBox',
                'QFontComboBox',
                'QFrame',
                'QGraphicsView',
                'QGroupBox',
                'QKeySequenceEdit',
                'QLCDNumber',
                'QLabel',
                'QLineEdit',
                'QListView',
                'QListWidget',
                'QMainWindow',
                'QMdiArea',
                'QMenu',
                'QMenuBar',
                'QOpenGLWidget',
                'QPlainTextEdit',
                'QProgressBar',
                'QPushButton',
                'QRadioButton',
                'QScrollArea',
                'QScrollBar',
                'QSlider',
                'QSpinBox',
                'QSplitter',
                'QStackedWidget',
                'QStatusBar',
                'QTabWidget',
                'QTableView',
                'QTableWidget',
                'QTextBrowser',
                'QTextEdit',
                'QTimeEdit',
                'QToolBar',
                'QToolBox',
                'QToolButton',
                'QTreeView',
                'QTreeWidget',
                'QUndoView',
                'QWidget',
                'QWizard',
                'QWizardPage']))
    other.clearPluginPaths()
    self.assertAnswer(
        other.availableWidgets(),
        QStringList(
            [
                'QAbstractScrollArea',
                'QAbstractSlider',
                'QAbstractSpinBox',
                'QCalendarWidget',
                'QCheckBox',
                'QColumnView',
                'QComboBox',
                'QCommandLinkButton',
                'QDateEdit',
                'QDateTimeEdit',
                'QDial',
                'QDialog',
                'QDialogButtonBox',
                'QDockWidget',
                'QDoubleSpinBox',
                'QFontComboBox',
                'QFrame',
                'QGraphicsView',
                'QGroupBox',
                'QKeySequenceEdit',
                'QLCDNumber',
                'QLabel',
                'QLineEdit',
                'QListView',
                'QListWidget',
                'QMainWindow',
                'QMdiArea',
                'QMenu',
                'QMenuBar',
                'QOpenGLWidget',
                'QPlainTextEdit',
                'QProgressBar',
                'QPushButton',
                'QRadioButton',
                'QScrollArea',
                'QScrollBar',
                'QSlider',
                'QSpinBox',
                'QSplitter',
                'QStackedWidget',
                'QStatusBar',
                'QTabWidget',
                'QTableView',
                'QTableWidget',
                'QTextBrowser',
                'QTextEdit',
                'QTimeEdit',
                'QToolBar',
                'QToolBox',
                'QToolButton',
                'QTreeView',
                'QTreeWidget',
                'QUndoView',
                'QWidget',
                'QWizard',
                'QWizardPage']))

  def test_add_plugin_path(self) -> None:
    """What 'addPluginPath' answers."""
    one, other = self.one, self.other
    #  void QUiLoader::addPluginPath(const QString &path)
    one.addPluginPath('Hello World')
    other.addPluginPath('abcdefgh')

  def test_load(self) -> None:
    """What 'load' answers."""
    one, other = self.one, self.other
    #  QWidget *QUiLoader::load(QIODevice *device, QWidget *parentWidget)
    device = QBuffer()
    parentWidget = QWidget()
    self.assertIsNone(one.load(device, parentWidget))
    self.assertAnswer(
        one.errorString(),
        'An error has occurred while reading the UI file at line 1, column '
        '0: Premature end of document.')
    device2 = QBuffer()
    parentWidget2 = QWidget()
    self.assertIsNone(other.load(device2, parentWidget2))
    self.assertAnswer(
        other.errorString(),
        'An error has occurred while reading the UI file at line 1, column '
        '0: Premature end of document.')
    device3 = QBuffer()
    self.assertIsNone(one.load(device3))

  def test_create_widget(self) -> None:
    """What 'createWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QUiLoader::createWidget(const QString &className, QWidget
    #      *parent, const QString &name)
    parent = QWidget()
    self.assertIsNone(one.createWidget('Hello World', parent, 'abcdefgh'))
    parent2 = QWidget()
    self.assertIsNone(other.createWidget('abcdefgh', parent2, 'x=1; y=2'))
    self.assertIsNone(one.createWidget('Hello World'))
    parent3 = QWidget()
    self.assertIsNone(one.createWidget('Hello World', parent3))

  def test_create_layout(self) -> None:
    """What 'createLayout' answers."""
    one, other = self.one, self.other
    #  QLayout *QUiLoader::createLayout(const QString &className, QObject
    #      *parent, const QString &name)
    parent = QObject()
    self.assertIsNone(one.createLayout('Hello World', parent, 'abcdefgh'))
    parent2 = QObject()
    self.assertIsNone(other.createLayout('abcdefgh', parent2, 'x=1; y=2'))
    self.assertIsNone(one.createLayout('Hello World'))
    parent3 = QObject()
    self.assertIsNone(one.createLayout('Hello World', parent3))

  def test_create_action_group(self) -> None:
    """What 'createActionGroup' answers."""
    one, other = self.one, self.other
    #  QActionGroup *QUiLoader::createActionGroup(QObject *parent, const
    #      QString &name)
    parent = QObject()
    self.assertIs(
        type(one.createActionGroup(parent, 'Hello World')), QActionGroup)
    parent2 = QObject()
    self.assertIs(
        type(other.createActionGroup(parent2, 'abcdefgh')), QActionGroup)
    self.assertIs(type(one.createActionGroup()), QActionGroup)
    parent3 = QObject()
    self.assertIs(type(one.createActionGroup(parent3)), QActionGroup)

  def test_create_action(self) -> None:
    """What 'createAction' answers."""
    one, other = self.one, self.other
    #  QAction *QUiLoader::createAction(QObject *parent, const QString &name)
    parent = QObject()
    self.assertIs(type(one.createAction(parent, 'Hello World')), QAction)
    parent2 = QObject()
    self.assertIs(type(other.createAction(parent2, 'abcdefgh')), QAction)
    self.assertIs(type(one.createAction()), QAction)
    parent3 = QObject()
    self.assertIs(type(one.createAction(parent3)), QAction)

class TestQUiLoaderOfQt(TestQUiLoader):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
