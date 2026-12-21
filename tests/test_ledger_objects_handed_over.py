"""
TestLedgerObjectsHandedOver tests what was written by hand on 2026-12-16 so
that a QObject the program holds no more is removed though it was handed to
Qt before, as the window of 'QPushButton('x', window)' and the model of
'view.setModel(model)': until then each stayed in memory for good. Each
object tells as it is removed. It has to be there for as long as Qt uses it,
and gone after.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import subprocess
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest, mock

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEvent, QObject
from cutienator.QtCore import QPropertyAnimation, QSortFilterProxyModel
from cutienator.QtCore import QStringListModel, QTimer
from cutienator.QtGui import QAction, QMovie, QStandardItem
from cutienator.QtGui import QStandardItemModel, QTextDocument
from cutienator.occult import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  A program that ends with all it made still in use.
_ENDING = '''
from cutienator.QtCore import QObject
from cutienator.QtGui import QStandardItemModel
from cutienator.QtWidgets import QApplication, QTableView

class Own(QObject):
  def eventFilter(self, watched, event):
    return super().eventFilter(watched, event)

app = QApplication([])
app.installEventFilter(Own())
view = QTableView()
view.setModel(QStandardItemModel())
view.viewport().installEventFilter(view)
view.show()
app.processEvents()
print('ends', flush=True)
'''


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerObjectsHandedOver(BaseTest):
  """Tests of what a QObject handed to Qt is kept alive for."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one QApplication of the tests."""
    cls.app = _app()

  def setUp(self) -> None:
    """Nothing is gone yet."""
    self.gone = []

  def _told(self, one: Any, name: str = 'it') -> Any:
    """Gives an object that notes its name as Qt removes it."""
    gone = self.gone
    one.destroyed.connect(lambda *_: gone.append(name))
    return one

  @staticmethod
  def _settle() -> None:
    """Lets go of what nothing holds, and has Qt run its removals."""
    gc.collect()
    for _ in range(4):
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
      QCoreApplication.processEvents()

  def _window(self) -> Any:
    """Gives a window of no parent."""
    from cutienator.QtWidgets import QWidget
    return self._told(QWidget(), 'window')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A PARENT, AND WHAT QT READS FOR THE CALL ALONE # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_window_goes_though_it_was_handed_over(self) -> None:
    """Each ordinary use of a window hands it to Qt; none keeps it."""
    from cutienator.QtWidgets import QDialog, QHBoxLayout, QLabel, QMenu
    from cutienator.QtWidgets import QPushButton, QStyle, QStyleOption
    from cutienator.QtWidgets import QVBoxLayout, QWidget

    def layout(window: Any) -> None:
      """A layout made on the window."""
      QVBoxLayout(window).addWidget(QLabel('a'))

    def layoutSet(window: Any) -> None:
      """A layout filled before the window has it."""
      made = QHBoxLayout()
      made.addWidget(QLabel('a'))
      window.setLayout(made)

    def child(window: Any) -> None:
      """A child given its parent later."""
      made = QLabel('a')
      made.setParent(window)

    uses = {
        'child': lambda w: QPushButton('x', w),
        'later child': child,
        'layout': layout,
        'layout set': layoutSet,
        'dialog': QDialog,
        'timer': QTimer,
        'action': lambda w: w.addAction(QAction('a', w)),
        'menu': lambda w: QMenu('m', w).addAction('b'),
        'style': lambda w: w.style().pixelMetric(
            QStyle.PixelMetric.PM_ButtonMargin, QStyleOption(), w),
        'event': lambda w: QCoreApplication.sendEvent(
            w, QEvent(QEvent.Type.User)),
        'posted': lambda w: QCoreApplication.postEvent(
            w, QEvent(QEvent.Type.User)),
        'ancestor': lambda w: QWidget().isAncestorOf(w),
        'filters itself': lambda w: w.installEventFilter(w),
        'filters a child': lambda w: QLabel('a', w).installEventFilter(w),
        'animated': lambda w: setattr(
            w, 'moving', QPropertyAnimation(w, b'windowOpacity')),
        'animated by its child': lambda w: QPropertyAnimation(
            w, b'windowOpacity', w),
        'shown': lambda w: w.show(),
    }
    for name, use in uses.items():
      with self.subTest(use=name):
        self.gone.clear()
        window = self._window()
        use(window)
        self._settle()
        self.assertEqual(self.gone, [])
        del window
        self._settle()
        self.assertEqual(self.gone, ['window'])

  def test_a_window_filters_what_becomes_its_child(self) -> None:
    """The window filters a field that gets its parent only after, by
    the layout: from there on it goes with the window."""
    from cutienator.QtWidgets import QLineEdit, QVBoxLayout, QWidget
    window = self._window()
    field = QLineEdit()
    field.installEventFilter(window)
    self.assertIs(window.uglySide.isKept(), True)
    QVBoxLayout(window).addWidget(field)
    other = QWidget()
    QLineEdit(other)
    self.assertIs(window.uglySide.isKept(), False)
    del window, field
    self._settle()
    self.assertEqual(self.gone, ['window'])

  def test_a_child_held_after_its_window_says_so(self) -> None:
    """A child the program holds goes with its window, and raises."""
    from cutienator.QtWidgets import QPushButton
    window = self._window()
    button = QPushButton('x', window)
    del window
    self._settle()
    self.assertEqual(self.gone, ['window'])
    with self.assertRaises(RuntimeError):
      button.text()

  def test_a_parent_keeps_its_child(self) -> None:
    """A child nobody holds answers for as long as its parent lives."""
    from cutienator.QtWidgets import QWidget

    class Own(QWidget):
      """A child of a class of the program."""

      def sizeHint(self) -> Any:
        """Not asked here; the class is what counts."""
        return super().sizeHint()

    window = self._window()
    self._told(Own(window), 'child')
    self._settle()
    self.assertIsInstance(window.children()[0], Own)
    del window
    self._settle()
    self.assertEqual(sorted(self.gone), ['child', 'window'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT GOES ON USING IT  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_uses_it_holds_it(self) -> None:
    """Handed over and held by nothing else, it stays for as long as
    what uses it, and goes after."""
    from cutienator.QtWidgets import QCompleter, QGraphicsScene
    from cutienator.QtWidgets import QGraphicsView, QLabel, QLineEdit
    from cutienator.QtWidgets import QPushButton, QMenu
    from cutienator.QtWidgets import QStyledItemDelegate, QTableView
    from cutienator.QtWidgets import QTextEdit, QWidget
    rows = (
        (QLabel, 'setMovie', QMovie, 'movie'),
        (QTableView, 'setModel', QStandardItemModel, 'model'),
        (QTableView, 'setItemDelegate', QStyledItemDelegate, 'itemDelegate'),
        (QGraphicsView, 'setScene', QGraphicsScene, 'scene'),
        (QTextEdit, 'setDocument', QTextDocument, 'document'),
        (QCompleter, 'setModel', QStandardItemModel, None),
        (QSortFilterProxyModel, 'setSourceModel', QStandardItemModel,
         'sourceModel'),
        (QLineEdit, 'setCompleter', QCompleter, 'completer'),
        (QPushButton, 'setMenu', QMenu, 'menu'),
        (QWidget, 'installEventFilter', QObject, None),
    )
    for owner, setter, handed, getter in rows:
      with self.subTest(setter='%s.%s' % (owner.__name__, setter)):
        self.gone.clear()
        user = owner()
        getattr(user, setter)(self._told(handed()))
        self._settle()
        self.assertEqual(self.gone, [])
        if getter is not None:
          self.assertIsInstance(getattr(user, getter)(), handed)
        del user
        self._settle()
        self.assertEqual(self.gone, ['it'])

  def test_the_next_one_takes_its_place(self) -> None:
    """'setModel' lets go of the model before, with None as well, and
    with the same one again keeps it."""
    from cutienator.QtWidgets import QTableView
    view = QTableView()
    view.setModel(self._told(QStandardItemModel(), 'first'))
    view.setModel(self._told(QStandardItemModel(), 'second'))
    self._settle()
    self.assertEqual(self.gone, ['first'])
    view.setModel(view.model())
    self._settle()
    self.assertEqual(self.gone, ['first'])
    view.setModel(None)
    self._settle()
    self.assertEqual(self.gone, ['first', 'second'])

  def test_two_views_of_one_model(self) -> None:
    """It stays until both views are gone, and what the program holds
    stays longer."""
    from cutienator.QtWidgets import QTableView
    first, second = QTableView(), QTableView()
    model = self._told(QStandardItemModel(1, 1), 'model')
    first.setModel(model)
    second.setModel(model)
    del first
    self._settle()
    self.assertEqual(self.gone, [])
    self.assertIs(second.model(), model)
    del second
    self._settle()
    self.assertEqual(self.gone, [])
    self.assertEqual(model.rowCount(), 1)
    del model
    self._settle()
    self.assertEqual(self.gone, ['model'])

  def test_a_class_of_the_program_answers_its_view(self) -> None:
    """The view asks the functions of a model only it holds."""
    from cutienator.QtWidgets import QListView
    asked = []

    class Own(QStringListModel):
      """Notes that it was asked."""

      def rowCount(self, *args: Any) -> int:
        """How many rows there are."""
        asked.append(1)
        return 3

    view = QListView()
    view.setModel(self._told(Own(), 'model'))
    self._settle()
    asked.clear()
    self.assertEqual(view.model().rowCount(), 3)
    view.resize(60, 60)
    view.grab()
    self.assertGreater(len(asked), 1)
    del view
    self._settle()
    self.assertEqual(self.gone, ['model'])

  def test_several_stay_side_by_side(self) -> None:
    """'installEventFilter' adds one to those before; each works until
    'removeEventFilter' is handed it."""
    seen = []

    class Own(QObject):
      """Notes each event of the test."""

      def eventFilter(self, watched: Any, event: Any) -> bool:
        """Notes it and lets it through."""
        if event.type() == QEvent.Type.User:
          seen.append(self.objectName())
        return super().eventFilter(watched, event)

    watched = QObject()
    for name in ('first', 'second'):
      own = self._told(Own(), name)
      own.setObjectName(name)
      watched.installEventFilter(own)
    del own
    self._settle()
    QCoreApplication.sendEvent(watched, QEvent(QEvent.Type.User))
    self.assertEqual(sorted(seen), ['first', 'second'])
    self.assertEqual(self.gone, [])
    second = next(ugly.getCuteSide() for ugly in
                  Ugly.__used_by__[watched.uglySide.getAddress()].values()
                  if ugly.getCuteSide().objectName() == 'second')
    watched.removeEventFilter(second)
    del second
    self._settle()
    self.assertEqual(self.gone, ['second'])
    del watched
    self._settle()
    self.assertEqual(self.gone, ['second', 'first'])

  def test_one_qt_gives_a_parent_later(self) -> None:
    """What a layout was handed is a child of the window once that has
    the layout, and lives on as the layout goes."""
    from cutienator.QtWidgets import QHBoxLayout, QLabel
    window = self._window()
    layout = QHBoxLayout()
    layout.addWidget(self._told(QLabel('a'), 'label'))
    window.setLayout(layout)
    layout.deleteLater()
    del layout
    self._settle()
    self.assertEqual(self.gone, [])
    self.assertEqual([one.text() for one in window.children()], ['a'])
    del window
    self._settle()
    self.assertEqual(sorted(self.gone), ['label', 'window'])

  def test_what_raises_inside_the_call_takes_nothing(self) -> None:
    """A function of the program raising inside 'setModel' leaves the
    model with the view, which Qt has handed it by then."""
    from cutienator.QtWidgets import QTableView

    class Own(QTableView):
      """A view that refuses its first model."""

      def reset(self) -> None:
        """Qt calls this as the model is set."""
        raise ValueError('refused')

    view = Own()
    model = self._told(QStandardItemModel(), 'model')
    with self.assertRaises(ValueError):
      view.setModel(model)
    del model
    self._settle()
    self.assertEqual(self.gone, [])
    self.assertIsInstance(view.model(), QStandardItemModel)

  def test_what_is_removed_first(self) -> None:
    """A model removed under its view leaves the view whole."""
    from cutienator.QtWidgets import QTableView
    view = QTableView()
    model = self._told(QStandardItemModel(2, 2), 'model')
    view.setModel(model)
    model.deleteLater()
    self._settle()
    self.assertEqual(self.gone, ['model'])
    view.grab()
    del model, view
    self._settle()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT STAYS WITH QT # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_nobody_can_tell_the_end_of(self) -> None:
    """A list of QML goes on holding what was appended to it, though
    C++ calls 'append' const: it stays, as before."""
    from cutienator.QtCore import QTranslator
    translator = self._told(QTranslator())
    QCoreApplication.installTranslator(translator)
    self.assertIs(translator.uglySide.isKept(), True)
    QCoreApplication.removeTranslator(translator)

  def test_a_note_of_another_call_is_not_taken(self) -> None:
    """One handed for good to a function that has no object stays so,
    though it is lent to one that has after."""
    from cutienator.QtWidgets import QWidget
    from cutienator.cute import CuteMixin
    window = self._window()
    CuteMixin._addressOf(window)
    QWidget().uglySide.call(
        'ritual_ZNK7QWidget12isAncestorOfEPKS_',
        CuteMixin._lentAddressOf(window))
    self.assertIs(window.uglySide.isKept(), True)
    QWidget().isAncestorOf(window)
    self.assertIs(window.uglySide.isKept(), True)
    window.deleteLater()

  def test_what_the_name_of_a_function_tells(self) -> None:
    """What a ritual does with what it is handed, by its name."""
    rows = (
        ('ritual_ZNK6QStyle11pixelMetricENS_11PixelMetricE', 3, 'read'),
        ('ritual_own_ZNK6QStyle5xE', 1, 'read'),
        ('ritual_ZN10QTableView8setModelEP18QAbstractItemModel', 1, 'set'),
        ('ritual_own_ZN17QAbstractItemView8setModelEP1A', 1, 'set'),
        ('ritual_ZN17QAbstractItemView22setItemDelegateForRowEiP1A', 2,
         'add'),
        ('ritual_ZN7QObject18installEventFilterEPS_', 1, 'add'),
        ('ritual_ZN7QObject17removeEventFilterEPS_', 1, 'end'),
        ('ritual_ZN7QObject11eventFilterEPS_P6QEvent', 2, 'read'),
        ('ritual_ZN6QStyle6polishEP7QWidget', 1, 'read'),
        ('ritual_ZN13QQmlComponent6createEP11QQmlContext', 1, None),
        ('ritual_ZN7QWidget5setupEPS_', 1, None),
        ('ritual_ZN5QTest10addressingEPS_', 1, None),
        ('ritual_cute_action_set_menu', 1, None),
    )
    for name, count, want in rows:
      with self.subTest(ritual=name):
        self.assertEqual(Ugly._handlingOf(name, count), want)
        self.assertEqual(Ugly._handlingOf(name, count), want)

  def test_a_const_function_that_keeps_what_it_is_handed(self) -> None:
    """C++ calls 'callWithCallback' const, and it answers the receiver
    later all the same: that stays."""
    try:
      from cutienator.QtDBus import QDBusConnection, QDBusMessage
      bus = QDBusConnection('none of this name')
      message = QDBusMessage.createMethodCall('a.b', '/', 'a.b', 'c')
    except NotImplementedError as error:
      raise SkipTest(str(error)[:120])
    receiver = self._told(QObject())
    bus.callWithCallback(message, receiver, '1deleteLater()')
    self.assertIs(receiver.uglySide.isKept(), True)
    receiver.deleteLater()

  def test_a_scxml_compiler_is_not_copied(self) -> None:
    """Each of the three ways to copy one raises, and it still answers:
    the copy and the original removed one object twice."""
    from cutienator.QtScxml import QScxmlCompiler
    try:
      compiler = QScxmlCompiler(None)
    except NotImplementedError as error:
      raise SkipTest(str(error)[:120])
    for copying in (copy.copy, copy.deepcopy, QScxmlCompiler):
      with self.assertRaises(TypeError) as caught:
        copying(compiler)
      self.assertIn('cannot be copied', str(caught.exception))
    compiler.setFileName('a.scxml')
    self.assertEqual(compiler.fileName(), 'a.scxml')

  def _multimedia(self, *names: str) -> Any:
    """Gives one new object of each class of QtMultimedia named; skips
    where that is not installed."""
    from cutienator import QtMultimedia
    try:
      made = [getattr(QtMultimedia, name)() for name in names]
      for one in made:
        one.uglySide.getAddress()
    except NotImplementedError as error:
      raise SkipTest(str(error)[:120])
    return made

  def test_an_audio_output_after_another(self) -> None:
    """Handed the second straight away, Qt forgets it half way, and it
    calls the player as it goes: the one before is taken away first."""
    names = ('QMediaPlayer', 'QAudioOutput', 'QAudioOutput')
    player, first, second = self._multimedia(*names)
    player.setAudioOutput(self._told(first, 'first'))
    player.setAudioOutput(self._told(second, 'second'))
    self.assertIs(player.audioOutput(), second)
    del first, second
    self._settle()
    self.assertEqual(self.gone, ['first'])
    del player
    self._settle()
    self.assertEqual(self.gone, ['first', 'second'])

  def test_a_user_that_does_not_tell_its_end(self) -> None:
    """A QVideoSink cuts its connections as it goes, so nothing tells:
    what it used goes as Qt is handed the next object."""
    from cutienator.QtWidgets import QPushButton
    sink, = self._multimedia('QVideoSink')
    sink.installEventFilter(self._told(QObject()))
    del sink
    self._settle()
    window = self._window()
    QPushButton('x', window)
    self._settle()
    self.assertEqual(self.gone, ['it'])

  def test_what_the_call_itself_removes(self) -> None:
    """A function of the program, called inside 'removeEventFilter', has
    Qt remove the very object handed over: nothing raises."""
    user, handed = QObject(), self._told(QObject())
    user.installEventFilter(handed)
    ugly = handed.uglySide
    run = Rituals.callFrom

    def removing(part: str, name: str, *args: Any) -> Any:
      """Runs the ritual, and the removal right after."""
      out = run(part, name, *args)
      if name == 'ritual_ZN7QObject17removeEventFilterEPS_':
        handed.deleteLater()
        self._settle()
      return out

    with mock.patch.object(Rituals, 'callFrom', removing):
      user.removeEventFilter(handed)
    self.assertEqual(self.gone, ['it'])
    self.assertIs(ugly.isGone(), True)

  def test_an_event_that_was_sent(self) -> None:
    """'sendEvent' and 'postEvent' leave the event with the program: Qt is
    handed a copy of one posted (the ledger's P190)."""
    receiver = QObject()
    event = QEvent(QEvent.Type.User)
    QCoreApplication.sendEvent(receiver, event)
    self.assertIs(event.uglySide.isOwned(), True)
    QCoreApplication.postEvent(receiver, event)
    self.assertIs(event.uglySide.isOwned(), True)
    self._settle()

  def test_the_end_of_a_program(self) -> None:
    """A program whose class filters the events of the application, and
    whose view uses a model nothing else holds, ends with 0."""
    env = dict(os.environ, QT_QPA_PLATFORM='offscreen')
    done = subprocess.run(
        [sys.executable, '-B', '-c', _ENDING], env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    self.assertEqual(done.returncode, 0, done.stderr.decode()[-600:])
    self.assertEqual(done.stdout.decode().split(), ['ends'])

  def test_a_window_of_the_program_again_and_again(self) -> None:
    """A window with children, a model and a filter, made and let go of
    twenty times, leaves nothing behind."""
    from cutienator.QtWidgets import QLineEdit, QMainWindow, QTableView
    from cutienator.QtWidgets import QVBoxLayout, QWidget

    class Window(QMainWindow):
      """An ordinary window of a program."""

      def __init__(self) -> None:
        """Builds it."""
        super().__init__()
        self.model = QStandardItemModel(self)
        self.model.appendRow(QStandardItem('a'))
        self.shown = QSortFilterProxyModel()
        self.shown.setSourceModel(self.model)
        self.table = QTableView()
        self.table.setModel(self.shown)
        self.field = QLineEdit()
        self.field.installEventFilter(self)
        self.field.textChanged.connect(self.onText)
        self.middle = QWidget()
        column = QVBoxLayout(self.middle)
        column.addWidget(self.field)
        column.addWidget(self.table)
        self.setCentralWidget(self.middle)
        self.statusBar().showMessage('here')
        self.menuBar().addMenu('File').addAction('Open')

      def onText(self, text: str) -> None:
        """Called as the field changes."""
        self.shown.setFilterFixedString(text)

      def eventFilter(self, watched: Any, event: Any) -> bool:
        """Lets everything through."""
        return super().eventFilter(watched, event)

    for _ in range(20):
      window = self._told(Window(), 'window')
      self._told(window.shown, 'shown')
      window.show()
      window.field.setText('a')
      window.grab()
      window.close()
      del window
    self._settle()
    self.assertEqual(self.gone.count('window'), 20)
    self.assertEqual(self.gone.count('shown'), 20)
