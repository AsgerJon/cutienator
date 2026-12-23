"""
TestLedgerP160LeftOut tests the arguments Qt's headers fill in by a function
or a name, as 'defaultConnectionName()' or 'QModelIndex()', which had to be
written out until 2026-12-17 (the ledger's P160): 'QSqlDatabase.addDatabase(
"QSQLITE")', 'model.rowCount()', 'QDir().mkdir("a")' and 68 more. Of most of
them the table says what reaches Qt for the shortest call, on an object that
notes it in the place of C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import importlib
import os
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import TYPE_CHECKING
from unittest import SkipTest, mock

from worktoy.dispatch import overload
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import CuteNum
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  An object of C++ handed over by its address.
IT = '*'
#  The package, the class, the function, the names of its arguments, how many
#  of them a program has to give, and what the ritual is handed then.
FORMS = (
    ('QtCoap', 'QCoapClient', 'discover', ('group', 'port', 'discoveryPath'),
     0, (0, 5683, '/.well-known/core')),
    ('QtCoap', 'QCoapClient', 'discover', ('baseUrl', 'discoveryPath'), 1,
     (IT, '/.well-known/core')),
    ('QtCore', 'QAbstractItemModel', 'columnCount', ('parent',), 0, (IT,)),
    ('QtCore', 'QAbstractItemModel', 'data', ('index', 'role'), 1, (IT, 0)),
    ('QtCore', 'QAbstractItemModel', 'index', ('row', 'column', 'parent'), 2,
     (1, 1, IT)),
    ('QtCore', 'QAbstractItemModel', 'rowCount', ('parent',), 0, (IT,)),
    ('QtCore', 'QDir', 'mkdir', ('dirName', 'p'), 1, ('a', None)),
    ('QtCore', 'QDir', 'mkpath', ('dirPath', 'p'), 1, ('a', None)),
    ('QtCore', 'QFile', 'copy', ('newName', 'perm'), 1, ('a', None)),
    ('QtCore', 'QLockFile', 'tryLock', ('timeout',), 0, (0,)),
    ('QtCore', 'QString', 'leftJustified', ('width', 'fill', 'trunc'), 1, (1,
     IT, False)),
    ('QtCore', 'QString', 'rightJustified', ('width', 'fill', 'trunc'), 1,
     (1, IT, False)),
    ('QtCore', 'QThreadPool', 'waitForDone', ('deadline',), 0, (IT,)),
    ('QtCore', 'QWaitCondition', 'wait', ('lockedMutex', 'deadline'), 1,
     (None, IT)),
    ('QtCore', 'QWaitCondition', 'wait', ('lockedReadWriteLock', 'deadline'),
     1, (IT, IT)),
    ('QtCore5Compat', 'QTextCodec', 'makeDecoder', ('flags',), 0, (4,)),
    ('QtCore5Compat', 'QTextCodec', 'makeEncoder', ('flags',), 0, (4,)),
    ('QtDesigner', 'QDesignerFormWindowCursorInterface', 'movePosition',
     ('op', 'mode'), 1, (0, 0)),
    ('QtDesigner', 'QDesignerFormWindowCursorInterface', 'setPosition',
     ('pos', 'mode'), 1, (1, 0)),
    ('QtDesigner', 'QDesignerFormWindowInterface', 'clearSelection',
     ('changePropertyDisplay',), 0, (True,)),
    ('QtDesigner', 'QDesignerFormWindowInterface', 'selectWidget', ('w',
     'select'), 1, (None, True)),
    ('QtDesigner', 'QDesignerFormWindowInterface', 'setContents', ('dev',
     'errorMessage'), 1, (None, None)),
    ('QtDesigner', 'QDesignerFormWindowManagerInterface', 'createFormWindow',
     ('parentWidget', 'flags'), 0, (None, 0)),
    ('QtDesigner', 'QDesignerIntegrationInterface', 'createResourceBrowser',
     ('parent',), 0, (None,)),
    ('QtDesigner', 'QDesignerLanguageExtension', 'createPromotionDialog',
     ('formEditor', 'parentWidget'), 1, (None, None)),
    ('QtDesigner', 'QDesignerLanguageExtension', 'createPromotionDialog',
     ('formEditor', 'promotableWidgetClassName', 'promoteToClassName',
     'parentWidget'), 3, (None, 'a', None, None)),
    ('QtDesigner', 'QDesignerNewFormWidgetInterface', 'currentTemplate',
     ('errorMessage',), 0, (None,)),
    ('QtDesigner', 'QDesignerPropertyEditorInterface', 'setPropertyValue',
     ('name', 'value', 'changed'), 2, ('a', IT, True)),
    ('QtDesigner', 'QDesignerSettingsInterface', 'value', ('key',
     'defaultValue'), 1, ('a', IT)),
    ('QtDesigner', 'QDesignerWidgetFactoryInterface', 'createWidget',
     ('name', 'parentWidget'), 1, ('a', None)),
    ('QtGui', 'QIconEnginePlugin', 'create', ('filename',), 0, ('',)),
    ('QtGui', 'QImageIOPlugin', 'create', ('device', 'format'), 1, (None,
     IT)),
    ('QtMqtt', 'QMqttClient', 'messageReceived', ('message', 'topic'), 1,
     ()),
    ('QtNetwork', 'QNetworkProxyFactory', 'queryProxy', ('query',), 0,
     (IT,)),
    ('QtNetwork', 'QTcpServer', 'listen', ('address', 'port'), 0, (IT, 0)),
    ('QtNetworkAuth', 'QAbstractOAuth', 'deleteResource', ('url',
     'parameters'), 1, (IT, IT)),
    ('QtNetworkAuth', 'QAbstractOAuth', 'get', ('url', 'parameters'), 1, (IT,
     IT)),
    ('QtNetworkAuth', 'QAbstractOAuth', 'head', ('url', 'parameters'), 1,
     (IT, IT)),
    ('QtNetworkAuth', 'QAbstractOAuth', 'post', ('url', 'parameters'), 1,
     (IT, IT)),
    ('QtNetworkAuth', 'QAbstractOAuth', 'prepareRequest', ('request', 'verb',
     'body'), 2, (IT, IT, IT)),
    ('QtNetworkAuth', 'QAbstractOAuth', 'put', ('url', 'parameters'), 1, (IT,
     IT)),
    ('QtNetworkAuth', 'QOAuthHttpServerReplyHandler', 'listen', ('address',
     'port'), 0, (IT, 0)),
    ('QtNetworkAuth', 'QOAuthHttpServerReplyHandler', 'listen',
     ('configuration', 'address', 'port'), 1, (IT, IT, 0)),
    ('QtOpcUa', 'QOpcUaNode', 'readAttributes', ('attributes',), 0, ()),
    ('QtPositioning', 'QGeoPositionInfoSource', 'lastKnownPosition',
     ('fromSatellitePositioningMethodsOnly',), 0, (False,)),
    ('QtPositioning', 'QGeoPositionInfoSource', 'requestUpdate',
     ('timeout',), 0, (0,)),
    ('QtPositioning', 'QGeoSatelliteInfoSource', 'requestUpdate',
     ('timeout',), 0, (0,)),
    ('QtQml', 'QJSEngine', 'installExtensions', ('extensions', 'object'), 1,
     (0, IT)),
    ('QtSql', 'QSqlDriver', 'open', ('db', 'user', 'password', 'host',
     'port', 'connOpts'), 1, ('a', '', '', '', -1, '')),
    ('QtWebSockets', 'QWebSocketServer', 'listen', ('address', 'port'), 0,
     (IT, 0)),
    ('QtWidgets', 'QAbstractItemView', 'scrollTo', ('index', 'hint'), 1, (IT,
     0)),
    ('QtWidgets', 'QGraphicsItem', 'paint', ('painter', 'option', 'widget'),
     2, ()),
    ('QtWidgets', 'QStyle', 'drawComplexControl', ('cc', 'opt', 'p',
     'widget'), 3, (0, IT, IT, None)),
    ('QtWidgets', 'QStyle', 'drawControl', ('element', 'opt', 'p', 'w'), 3,
     (0, IT, IT, None)),
    ('QtWidgets', 'QStyle', 'drawPrimitive', ('pe', 'opt', 'p', 'w'), 3, (0,
     IT, IT, None)),
    ('QtWidgets', 'QStyle', 'hitTestComplexControl', ('cc', 'opt', 'pt',
     'widget'), 3, (0, IT, IT, None)),
    ('QtWidgets', 'QStyle', 'layoutSpacing', ('control1', 'control2',
     'orientation', 'option', 'widget'), 3, (0, 0, 0, None, None)),
    ('QtWidgets', 'QStyle', 'pixelMetric', ('metric', 'option', 'widget'), 1,
     (0, None, None)),
    ('QtWidgets', 'QStyle', 'sizeFromContents', ('ct', 'opt', 'contentsSize',
     'w'), 3, (0, None, IT, None)),
    ('QtWidgets', 'QStyle', 'standardIcon', ('standardIcon', 'option',
     'widget'), 1, (0, None, None)),
    ('QtWidgets', 'QStyle', 'standardPixmap', ('standardPixmap', 'opt',
     'widget'), 1, (0, None, None)),
    ('QtWidgets', 'QStyle', 'styleHint', ('stylehint', 'opt', 'widget',
     'returnData'), 1, (0, None, None, None)),
    ('QtWidgets', 'QStyle', 'subControlRect', ('cc', 'opt', 'sc', 'widget'),
     3, (0, IT, 0, None)),
    ('QtWidgets', 'QStyle', 'subElementRect', ('subElement', 'option',
     'widget'), 2, (0, IT, None)),
)


class _Asked(Exception):
  """What an object of these tests hands C++: the ritual and its words."""


class _Noting:
  """Stands in the place of the C++ side of an object Qt made, and raises
  what is asked of it."""

  def isOurs(self) -> bool:
    """Of a class of Qt's own."""
    return False

  def isGone(self) -> bool:
    """It is there."""
    return False

  def call(self, name: str, *args) -> None:
    """Raises what was asked."""
    raise _Asked(name, *args)


class TestLedgerP160LeftOut(BaseTest):
  """Tests of the calls with an argument left out."""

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
  def _bringIn(kind: type, package: str) -> None:
    """Brings in the class a signature still waits for."""
    late = getattr(kind, '__late_name__', None)
    if late is None:
      return
    for part in (package, 'QtCore', 'QtGui', 'QtNetwork', 'QtWidgets'):
      found = importlib.import_module('cutienator.%s' % part)
      try:
        for step in late.split('.'):
          found = getattr(found, step)
      except AttributeError:
        continue
      return

  @staticmethod
  def _valueOf(kind: type) -> Any:
    """Something of a type to hand over."""
    if kind is type(None):
      return None
    for plain, value in ((str, 'a'), (bool, True), (int, 1), (float, 1.),
                         (os.PathLike, Path('a'))):
      if kind is plain:
        return value
    if issubclass(kind, CuteNum):
      return [*kind][0]
    if kind.__name__ == 'QPainter':
      #  One at work on something: another is refused (the ledger's P247).
      from cutienator.QtGui import QImage
      return kind(QImage(4, 4, QImage.Format.Format_ARGB32))
    return kind()

  @staticmethod
  def _namesOf(func: Any) -> tuple:
    """The names of the arguments of a function, 'self' left out."""
    func = getattr(func, '__wrapped__', func)
    code = func.__code__
    names = code.co_varnames[:code.co_argcount]
    return (*(name for name in names if name != 'self'),)

  def _formsOf(self, package: str, owner: str, name: str,
               names: tuple) -> list:
    """The signatures of one function of a class, by how many arguments they
    take, the classes they wait for brought in."""
    cls = getattr(importlib.import_module(
        'cutienator.%s' % package), owner)
    held = cls.__dict__[name]
    held = getattr(held, '__emit_function__', None) or held
    for sig in held._getDeclaredSigs():
      for kind in sig:
        self._bringIn(kind, package)
    return [sig for sig, func in held._getSigFuncList()
            if self._namesOf(func) == names]

  #@ EVERY FUNCTION

  def test_every_count(self) -> None:
    """Each function of the table takes every number of arguments from the
    least Qt asks for to all of them."""
    for package, owner, name, names, least, _ in FORMS:
      with self.subTest('%s.%s' % (owner, name)):
        counts = {len(sig) for sig in self._formsOf(
            package, owner, name, names)}
        self.assertEqual(counts, {*range(least, len(names) + 1)})

  def test_what_reaches_qt(self) -> None:
    """The shortest call hands Qt what Qt's header would fill in, and the
    call with everything written out goes the same way."""
    for package, owner, name, names, least, words in FORMS:
      if package not in Rituals.getInstalledParts():
        continue
      if not words:
        #  Of these three the forms alone are looked at.
        continue
      with self.subTest('%s.%s' % (owner, name)):
        forms = self._formsOf(package, owner, name, names)
        #  Of the forms, the one taking None where one can.
        short, long = (max(
            (sig for sig in forms if len(sig) == count),
            key=lambda sig: sum(kind is type(None) for kind in sig))
            for count in (least, len(names)))
        cls = getattr(importlib.import_module(
            'cutienator.%s' % package), owner)
        made = cls.__new__(cls)
        object.__setattr__(made, '__ugly_side__', _Noting())
        with self.assertRaises(_Asked) as asked:
          getattr(made, name)(*(self._valueOf(kind) for kind in short))
        ritual, *given = asked.exception.args
        self.assertEqual(len(given), len(words))
        for word, wanted in zip(given, words):
          if wanted is IT:
            self.assertIsInstance(word, int)
            self.assertGreater(word, 2 ** 16)
          else:
            self.assertEqual(word, wanted)
        with self.assertRaises(_Asked) as asked:
          getattr(made, name)(*(self._valueOf(kind) for kind in long))
        self.assertEqual(asked.exception.args[0], ritual)

  def test_by_name(self) -> None:
    """The argument that may be left out may be given by its name."""
    from cutienator.QtCore import QModelIndex
    from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem
    tree = QTreeWidget()
    top = QTreeWidgetItem(['a'])
    top.addChild(QTreeWidgetItem(['b']))
    tree.addTopLevelItem(top)
    model = tree.model()
    first = model.index(0, 0)
    self.assertEqual(model.rowCount(parent=first), 1)
    self.assertEqual(model.rowCount(parent=QModelIndex()), 1)
    inner = model.index(0, 0, parent=first)
    self.assertEqual(model.data(inner, role=0).toString(), 'b')

  #@ MODELS

  def test_a_model_of_qt(self) -> None:
    """The model of a QTreeWidget, of a class of Qt's own, and of a list."""
    from cutienator.QtCore import QStringListModel
    from cutienator.QtWidgets import QListWidget, QTreeWidget
    from cutienator.QtWidgets import QTreeWidgetItem
    tree = QTreeWidget()
    tree.setColumnCount(3)
    tree.addTopLevelItem(QTreeWidgetItem(['a', 'b', 'c']))
    tree.addTopLevelItem(QTreeWidgetItem(['d']))
    model = tree.model()
    self.assertEqual((model.rowCount(), model.columnCount()), (2, 3))
    self.assertEqual(model.data(model.index(0, 1)).toString(), 'b')
    self.assertEqual(QStringListModel(['a']).columnCount(), 1)
    words = QListWidget()
    words.addItems(['x', 'y'])
    self.assertEqual(words.model().rowCount(), 2)
    for wrong in (None, 3):
      with self.assertRaises(DispatchException):
        words.model().rowCount(wrong)

  def test_a_model_of_a_program(self) -> None:
    """What a class of a program wrote answers the shorter call too, where it
    wrote it as a form; where it wrote a plain function, Python's own rules
    hold for it, and 'super()' finds nothing of Qt's to run."""
    from cutienator.QtCore import QAbstractItemModel, QAbstractListModel
    from cutienator.QtCore import QAbstractTableModel, QModelIndex, QVariant

    class Forms(QAbstractTableModel):
      """A model written with 'overload'."""

      @overload(QModelIndex)
      def rowCount(self, parent: QModelIndex) -> int:
        """Five rows at the top."""
        return 0 if parent.isValid() else 5

      @overload(QModelIndex)
      def columnCount(self, parent: QModelIndex) -> int:
        """Six columns."""
        return 6

      @overload(QModelIndex, int)
      def data(self, index: QModelIndex, role: int) -> QVariant:
        """The place and the role."""
        return QVariant('%d %d' % (index.column(), role))

    model = Forms()
    self.assertEqual((model.rowCount(), model.columnCount()), (5, 6))
    self.assertEqual(model.data(model.index(0, 4)).toString(), '4 0')
    self.assertEqual(model.data(model.index(0, 4), 3).toString(), '4 3')

    class Plain(QAbstractListModel):
      """A model written with plain functions."""

      def rowCount(self, parent: QModelIndex) -> int:
        """Asks for what Qt has not."""
        return super().rowCount() if parent.isValid() else 2

      def data(self, index: QModelIndex, role: int = 0) -> QVariant:
        """Asks for what Qt has not."""
        return super().data(index)

    model = Plain()
    with self.assertRaises(TypeError):
      model.rowCount()
    self.assertEqual(model.rowCount(QModelIndex()), 2)
    self.assertEqual(model.columnCount(), 1)
    for call in (lambda: model.rowCount(model.index(0, 0)),
                 lambda: model.data(model.index(0, 0)),
                 lambda: QAbstractItemModel.rowCount(model)):
      with self.assertRaises(NotImplementedError):
        call()

  #@ THE FILES, THE DATABASE, THE THREADS

  def test_files(self) -> None:
    """A folder is made, a file copied with its permissions, and a lock not
    waited for."""
    from cutienator.QtCore import QDir, QFile, QLockFile
    with tempfile.TemporaryDirectory() as folder:
      one, two, three = (os.path.join(folder, name) for name in 'abc')
      self.assertTrue(QDir(folder).mkdir('d'))
      self.assertTrue(QDir(folder).mkpath('e/f'))
      self.assertTrue(os.path.isdir(os.path.join(folder, 'e', 'f')))
      with open(one, 'w') as out:
        out.write('words')
      self.assertTrue(QFile.copy(one, two))
      self.assertTrue(QFile(one).copy(three))
      self.assertFalse(QFile(one).copy(three))
      self.assertTrue(QFile(one).copy(one, os.path.join(folder, 'g')))
      for path in (two, three):
        with open(path) as file:
          self.assertEqual(file.read(), 'words')
        self.assertEqual(QFile.permissions(path), QFile.permissions(one))
      lock = QLockFile(os.path.join(folder, 'lock'))
      self.assertTrue(lock.tryLock())
      self.assertFalse(QLockFile(os.path.join(folder, 'lock')).tryLock())
      lock.unlock()

  def test_texts_and_keys(self) -> None:
    """A text is filled up with blanks, and a key of older programs is made
    for the system this runs on."""
    from cutienator.QtCore import QNativeIpcKey, QSharedMemory, QString
    from cutienator.QtCore import QSystemSemaphore
    text = QString('ab')
    self.assertEqual(text.leftJustified(4), 'ab  ')
    self.assertEqual(text.rightJustified(4), '  ab')
    self.assertEqual(text.rightJustified(4, '*'), '**ab')
    kind = QNativeIpcKey.legacyDefaultTypeForOs()
    for cls in (QSharedMemory, QSystemSemaphore):
      self.assertEqual(cls.legacyNativeKey('a').toString(),
                       cls.legacyNativeKey('a', kind).toString())

  def test_database(self) -> None:
    """The first lines of most programs with a database; None for a driver,
    which Qt reads without looking, is refused."""
    if 'QtSql' not in Rituals.getInstalledParts():
      raise SkipTest('QtSql is not installed here')
    from cutienator.QtSql import QSqlDatabase, QSqlQuery
    if 'QSQLITE' not in [str(one) for one in QSqlDatabase.drivers()]:
      raise SkipTest('this Qt has no driver of SQLite')
    self.assertFalse(QSqlDatabase.contains())
    base = QSqlDatabase.addDatabase('QSQLITE')
    base.setDatabaseName(':memory:')
    self.assertTrue(base.open())
    self.assertEqual(base.connectionName(),
                     QSqlDatabase.defaultConnectionName())
    self.assertTrue(QSqlDatabase.contains())
    query = QSqlQuery()
    for line in ('create table t (a int)', 'insert into t values (7)',
                 'select a from t'):
      self.assertTrue(query.exec(line))
    self.assertTrue(query.next())
    self.assertEqual(query.value(0).value(), 7)
    self.assertTrue(QSqlDatabase.database().isOpen())
    for wrong in ((None,), (None, 'x')):
      with self.assertRaises(DispatchException):
        QSqlDatabase.addDatabase(*wrong)
    del query, base
    gc.collect()
    QSqlDatabase.removeDatabase(QSqlDatabase.defaultConnectionName())
    self.assertFalse(QSqlDatabase.contains())

  def test_waiting(self) -> None:
    """A condition is waited for as long as it takes, with a QMutex and with
    a QReadWriteLock, and so is a pool."""
    from cutienator.QtCore import QMutex, QReadWriteLock, QRunnable
    from cutienator.QtCore import QThreadPool, QWaitCondition
    condition, seen = QWaitCondition(), []  # type: Any, List[str]

    def wake() -> None:
      """Wakes who waits, a little later."""
      time.sleep(0.05)
      seen.append('woken')
      condition.wakeAll()

    mutex, lock = QMutex(), QReadWriteLock()
    mutex.lock()
    lock.lockForWrite()
    for held in (mutex, lock):
      other = threading.Thread(target=wake)
      other.start()
      self.assertTrue(condition.wait(held))
      other.join()
      held.unlock()
    self.assertEqual(seen, ['woken', 'woken'])
    self.assertFalse(condition.wait(None))
    pool = QThreadPool()
    pool.start(QRunnable.create(wake))
    self.assertTrue(pool.waitForDone())
    self.assertEqual(len(seen), 3)

  #@ SERVERS, SCRIPTS, TEXTS

  def test_servers(self) -> None:
    """A server is asked to listen on every address of the computer, at a
    port of the system's choice. Nothing is opened here."""
    for package, owner, args in (
        ('QtNetwork', 'QTcpServer', ()),
        ('QtWebSockets', 'QWebSocketServer', None)):
      if package not in Rituals.getInstalledParts():
        continue
      from cutienator.QtNetwork import QHostAddress
      cls = getattr(importlib.import_module(
          'cutienator.%s' % package), owner)
      made = cls.__new__(cls)
      object.__setattr__(made, '__ugly_side__', _Noting())
      given = []  # type: List[Any]
      with mock.patch.object(
          cls, '_valueOf', staticmethod(lambda x: given.append(x) or 1)):
        with self.assertRaises(_Asked) as asked:
          made.listen()
        self.assertEqual(asked.exception.args[1:], (1, 0))
        with self.assertRaises(_Asked) as asked:
          made.listen(port=8080)
        self.assertEqual(asked.exception.args[1:], (1, 8080))
      anywhere = QHostAddress(QHostAddress.SpecialAddress.Any)
      self.assertEqual([one == anywhere for one in given], [True, True])

  def test_scripts(self) -> None:
    """The extensions of a QJSEngine go to its global object."""
    if 'QtQml' not in Rituals.getInstalledParts():
      raise SkipTest('QtQml is not installed here')
    from cutienator.QtQml import QJSEngine
    engine = QJSEngine()
    self.assertEqual(engine.evaluate('typeof console').toString(),
                     'undefined')
    engine.installExtensions(QJSEngine.Extension.ConsoleExtension)
    self.assertEqual(engine.evaluate('typeof console').toString(), 'object')

  def test_codecs(self) -> None:
    """An encoder with nothing said writes the mark of the order of bytes, as
    Qt's 'DefaultConversion' has it."""
    if 'QtCore5Compat' not in Rituals.getInstalledParts():
      raise SkipTest('QtCore5Compat is not installed here')
    from cutienator.QtCore import QStringConverterBase
    from cutienator.QtCore5Compat import QTextCodec
    codec = QTextCodec.codecForName(b'UTF-16')
    plain = codec.makeEncoder().fromUnicode('ab').data()
    flag = QStringConverterBase.Flag
    self.assertEqual(plain, codec.makeEncoder(
        flag.WriteBom).fromUnicode('ab').data())
    self.assertNotEqual(plain, codec.makeEncoder(
        flag.Default).fromUnicode('ab').data())
    self.assertEqual(codec.makeDecoder().toUnicode(plain), 'ab')
