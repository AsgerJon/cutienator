"""
TestIntegrate20261212Other1 tests the hand edits of 2026-12-12 of the
integration group "other1":

- QOrbitCameraController, QFirstPersonCameraController, QProtobufSerializer
  and QProtobufJsonSerializer fill in the abstract methods their bases
  declare, which Qt's own fill in privately, so worktoy makes their
  objects again.
- QTest.QTouchEventWidgetSequence hands 'stationary' to C++ held to its
  own class, and calls Qt's own by the hand ritual on a sequence Python
  made.
- QAccessibleObject refuses a class of a program writing 'relations'.
- QObject.setParent keeps the cute side of a child, and 'deleteLater'
  counts the removal it posts.
- QWidget.setParent keeps the cute side, 'render' lends its target.
- QPainter.begin lends its device until 'end'.
- QChronoTimer.callOnTimeout takes a join of types of connection.
- QLocale.toString, QDebug.maybeQuote and QNoDebug.maybeQuote have Qt's
  defaults; a str written to a QDebug, a QTextStream, a QQmlInfo or a
  QDataStream is text; QQmlFile.data gives bytes.
- QtHelp's ritual file lists the rituals of QFuture.takeResult.

What needs an application runs in a process of its own. Where a ritual
the check stands on is not built here yet, the test is skipped, naming
what Rituals said.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import subprocess
import sys
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List

#  What 'Rituals' says when a ritual is not built here yet.
NOT_BUILT = (
    'is not offered by',
    'which is not installed here',
    'was not built here',
    "between Qt's own '#if' lines",
)
#  The line the process of its own prints, before what Rituals said,
#  when a ritual it calls is not built here yet.
NOT_BUILT_MARK = 'NOT BUILT HERE YET: '

#  The head of every script: the application of the class named, and the
#  catch of a ritual not built here yet around the body, which is
#  indented under 'try:'.
_HEAD = """
import gc
import sys
from cutienator.%s import %s as Application
NOT_BUILT = %r
app = Application(sys.argv[:1])
try:
%s
except NotImplementedError as exception:
  if not any(words in str(exception) for words in NOT_BUILT):
    raise
  print(%r + str(exception), flush=True)
  sys.exit(0)
print('done', flush=True)
"""

#  QObject.setParent: the cute side of a child is kept while Qt holds it.
_SET_PARENT = """
  from cutienator.occult import Ugly
  from cutienator.QtCore import QObject
  class Child(QObject):
    pass
  parent = QObject()
  child = Child()
  child.setObjectName('kept')
  child.setParent(parent)
  address = child.uglySide.getAddress()
  del child
  gc.collect()
  found = Ugly.at(address).getCuteSide()
  assert type(found).__name__ == 'Child', type(found)
  assert found.objectName() == 'kept', found.objectName()
"""

#  As Python ends: the removal of 'a' runs a function connected to its
#  'destroyed', which asks for the removal of 'b' by 'deleteLater'. 'b'
#  is held by a name of the module, and connected to Python.
_LATER_IN_SLOT = """
  from cutienator.cute import Signal, CuteMixin
  from cutienator.QtCore import QObject
  class Pair(QObject):
    other = Signal(int)
  b = Pair()
  seen = []
  b.other.connect(seen.append)
  b.other.emit(1)
  def make():
    a = Pair()
    a.destroyed.connect(lambda *_: b.deleteLater())
  make()
  before = CuteMixin.__let_go_count__
  spare = QObject()
  spare.deleteLater()
  assert CuteMixin.__let_go_count__ == before + 1
  assert seen == [1], seen
"""

#  QWidget.setParent and QWidget.render.
_WIDGET = """
  from cutienator.occult import Ugly
  from cutienator.QtGui import QImage
  from cutienator.QtWidgets import QWidget
  class Child(QWidget):
    pass
  parent = QWidget()
  child = Child()
  child.setParent(parent)
  address = child.uglySide.getAddress()
  del child
  gc.collect()
  assert type(Ugly.at(address).getCuteSide()).__name__ == 'Child'
  other = Child()
  other.setParent(parent, other.windowFlags())
  address = other.uglySide.getAddress()
  del other
  gc.collect()
  assert type(Ugly.at(address).getCuteSide()).__name__ == 'Child'
  widget = QWidget()
  widget.resize(8, 8)
  image = QImage(8, 8, QImage.Format.Format_ARGB32)
  widget.render(image)
  assert image.uglySide.isOwned(), 'render lent the image'
"""

#  QPainter.begin and end: a temporary device paints until 'end', and a
#  device given stays Python's.
_PAINTER = """
  from cutienator.QtCore import QRect
  from cutienator.QtGui import QColor, QImage, QPainter
  painter = QPainter()
  assert painter.begin(QImage(8, 8, QImage.Format.Format_ARGB32))
  gc.collect()
  painter.fillRect(QRect(0, 0, 8, 8), QColor(255, 0, 0))
  assert painter.end()
  assert not painter.__lent_objects__
  image = QImage(8, 8, QImage.Format.Format_ARGB32)
  image.fill(QColor(0, 0, 0))
  assert painter.begin(image)
  assert painter.__lent_objects__ == (image,)
  painter.fillRect(QRect(0, 0, 8, 8), QColor(0, 0, 255))
  assert painter.end()
  assert image.uglySide.isOwned(), 'begin lent the image'
  assert image.pixelColor(1, 1).blue() == 255
"""

#  QStylePainter.begin lends the device and the widget.
_STYLE_PAINTER = """
  from cutienator.QtGui import QImage
  from cutienator.QtWidgets import QStylePainter, QWidget
  widget = QWidget()
  image = QImage(8, 8, QImage.Format.Format_ARGB32)
  painter = QStylePainter()
  assert painter.begin(image, widget)
  assert painter.__lent_objects__ == (image, widget)
  assert painter.end()
  assert not painter.__lent_objects__
  assert image.uglySide.isOwned(), 'begin lent the image'
"""

#  QChronoTimer.callOnTimeout with a context and a join of types.
_CHRONO = """
  from worktoy.waitaminute import TypeException
  from cutienator.QtCore import QChronoTimer, QObject, Qt
  timer = QChronoTimer()
  context = QObject()
  def tick():
    pass
  unique = (Qt.ConnectionType.QueuedConnection
            | Qt.ConnectionType.UniqueConnection)
  first = timer.callOnTimeout(context, tick, unique)
  assert first, 'the first connection is made'
  second = timer.callOnTimeout(context, tick, unique)
  assert not second, 'UniqueConnection gives an empty one'
  third = timer.callOnTimeout(context, print)
  assert third
  both = (Qt.ConnectionType.DirectConnection
          | Qt.ConnectionType.QueuedConnection)
  try:
    timer.callOnTimeout(context, print, both)
  except ValueError:
    pass
  else:
    raise AssertionError('two ways of calling were taken')
  other = Qt.ConnectionType.QueuedConnection | Qt.TimerType.PreciseTimer
  try:
    timer.callOnTimeout(context, print, other)
  except (TypeException, TypeError):
    pass
  else:
    raise AssertionError('a join with another enum was taken')
"""

#  QLocale, QDebug, QNoDebug, QTextStream and QDataStream.
_TEXT = """
  from cutienator.QtCore import QBuffer, QByteArray, QDataStream, QDebug
  from cutienator.QtCore import QIODevice, QLocale, QNoDebug, QTextStream
  locale = QLocale.c()
  assert locale.toString(1.5) == '1.5', locale.toString(1.5)
  assert locale.toString(1234.5678, 'f', 2) == '1234.57'
  try:
    locale.toString(1.5, 'fg')
  except ValueError:
    pass
  else:
    raise AssertionError('two letters were taken as a char')
  buffer = QBuffer()
  assert buffer.open(QIODevice.OpenModeFlag.WriteOnly)
  debug = QDebug(buffer)
  debug << 'hello'
  del debug
  gc.collect()
  assert buffer.data().toStdString() == b'"hello" ', buffer.data()
  buffer = QBuffer()
  assert buffer.open(QIODevice.OpenModeFlag.WriteOnly)
  debug = QDebug(buffer)
  debug.nospace().maybeQuote()
  debug.noquote().maybeQuote('x')
  try:
    debug.maybeQuote('xy')
  except ValueError:
    pass
  else:
    raise AssertionError('two letters were taken as a char')
  del debug
  gc.collect()
  assert buffer.data().toStdString() == b'"', buffer.data()
  data = QByteArray()
  stream = QTextStream(data, QIODevice.OpenModeFlag.WriteOnly)
  stream << 'hello world'
  stream.flush()
  assert data.toStdString() == b'hello world', data
  data = QByteArray()
  out = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
  out << 'hello'
  del out
  gc.collect()
  assert data.toStdString() == b'\\x00\\x00\\x00\\x06hello\\x00', data
"""


class TestIntegrate20261212Other1(BaseTest):
  """The hand edits of 2026-12-12 of the integration group other1."""

  @staticmethod
  def _env() -> Dict[str, str]:
    """The environment of a process of its own: the package found as in
    this one, and the platform without a screen."""
    import cutienator
    found = os.path.dirname(os.path.dirname(os.path.abspath(
        cutienator.__file__)))
    paths = [found] + [
        os.path.abspath(each)
        for each in os.environ.get('PYTHONPATH', '').split(os.pathsep)
        if each]
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(paths))
    env.setdefault('QT_QPA_PLATFORM', 'offscreen')
    return env

  def _run(self, part: str, application: str, body: str) -> None:
    """Runs the body in a process of its own, with an application of the
    class named, which must end well."""
    script = _HEAD % (part, application, NOT_BUILT, body.strip('\n'),
                      NOT_BUILT_MARK)
    done = subprocess.run(
        [sys.executable, '-B', '-c', script], env=self._env(),
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True, timeout=600)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    for line in done.stdout.splitlines():
      if line.startswith(NOT_BUILT_MARK):
        self.skipTest(line[len(NOT_BUILT_MARK):])
    self.assertIn('done', done.stdout)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Abstract methods Qt's own fill in privately   # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_private_overrides_written(self) -> None:
    """The four classes lack no implementation, and their bases stay
    abstract."""
    from cutienator import Qt3DExtras
    from cutienator.QtProtobuf import QAbstractProtobufSerializer
    from cutienator.QtProtobuf import QProtobufJsonSerializer
    from cutienator.QtProtobuf import QProtobufSerializer
    for cls in (Qt3DExtras.QOrbitCameraController,
                Qt3DExtras.QFirstPersonCameraController,
                QProtobufSerializer, QProtobufJsonSerializer):
      missing = type.__getattribute__(cls, '__missing_implementations__')
      self.assertEqual(missing, (), cls.__name__)
    for cls in (Qt3DExtras.QAbstractCameraController,
                QAbstractProtobufSerializer):
      missing = type.__getattribute__(cls, '__missing_implementations__')
      self.assertTrue(missing, cls.__name__)

  def test_private_overrides_refuse_a_call(self) -> None:
    """Called from Python, the functions Qt declares private raise
    NotImplementedError naming them."""
    from cutienator.QtCore import QByteArrayView
    from cutienator.QtProtobuf import QProtobufJsonSerializer
    from cutienator.QtProtobuf import QProtobufSerializer
    for cls in (QProtobufSerializer, QProtobufJsonSerializer):
      #  Since 2026-12-14 (the ledger's P44) a serializer is made at
      #  once, to be Python's own, which a machine with no QtProtobuf
      #  refuses. The two functions ask nothing of the C++ object.
      try:
        serializer = cls()
      except NotImplementedError:
        serializer = cls.__new__(cls)
      with self.assertRaises(NotImplementedError) as caught:
        serializer.serializeMessage(None)
      self.assertIn('serializeMessage', str(caught.exception))
      with self.assertRaises(NotImplementedError) as caught:
        serializer.deserializeMessage(None, QByteArrayView())
      self.assertIn('deserializeMessage', str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QTest.QTouchEventWidgetSequence.stationary  # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_widget_sequence_stationary_handed(self) -> None:
    """A class of a program writing 'stationary' hands C++ one function
    under the key the Cute++ class takes, held to give a
    QTest.QTouchEventWidgetSequence, by the table of the class, the
    nearest."""
    from cutienator.cute import CuteMixin
    from cutienator.QtWidgets import QTest
    sequenceClass = QTest.QTouchEventWidgetSequence
    (key, gives, _), = sequenceClass.__virtual_functions__['stationary']
    self.assertEqual(key, '_ZN5QTest19QTouchEventSequence10stationaryEi')
    self.assertIs(CuteMixin._findNamed(gives[2]), sequenceClass)

    class Program(sequenceClass):
      """Writes 'stationary' anew."""

      def stationary(self, touchId: int) -> Any:
        """Gives the sequence itself."""
        return self

    class FakeUgly:
      """Stands for the C++ object made."""

      @staticmethod
      def setOurs() -> None:
        """Nothing to note."""

      @staticmethod
      def getAddress() -> int:
        """Any address: no ritual runs."""
        return 4096

      @staticmethod
      def hasTaken(asked: bytes) -> bool:
        """Nothing was handed over before."""
        return False

      @staticmethod
      def noteTaken(*asked: Any) -> None:
        """Nothing to take back."""

    calls = []  # type: List[tuple]
    made = []  # type: List[tuple]
    real = CuteMixin._createTakenCall.__func__

    def spy(cls: type, name: str, gives: Any, takes: Any,
            key: Any = None, className: Any = None) -> Any:
      """Notes what the function is made by."""
      made.append((name, gives))
      return real(cls, name, gives, takes, key, className)

    def fakeCall(part: str, ritual: str, *args: Any) -> bool:
      """Notes the ritual and takes everything."""
      calls.append((part, ritual, *args))
      return True

    program = object.__new__(Program)
    with mock.patch('cutienator.occult.Rituals.callFrom',
                    side_effect=fakeCall):
      with mock.patch.object(
          CuteMixin, '_createTakenCall', classmethod(spy)):
        program._takeOver(FakeUgly())
    self.assertEqual(made, [('stationary', gives)])
    handed = [call for call in calls if call[3] == key.encode()]
    self.assertEqual(len(handed), 2)
    self.assertEqual(handed[0][4], handed[1][4])

  def test_widget_sequence_stationary_own_ritual(self) -> None:
    """On a sequence Python made, 'stationary' calls Qt's own by the hand
    ritual, which the sigil file of QtWidgets lists."""
    from cutienator.occult import Rituals
    from cutienator.QtWidgets import QTest
    own = 'ritual_cute_touch_widget_sequence_stationary_own'
    self.assertEqual(
        [*Rituals.getSigils('QtWidgets')[own]],
        ['address', 'address', 'int'])
    sequence = object.__new__(QTest.QTouchEventWidgetSequence)
    ugly = mock.MagicMock()
    ugly.isOurs.return_value = True
    ugly.call.return_value = None
    with mock.patch.object(
        QTest.QTouchEventWidgetSequence, 'uglySide', ugly, create=True):
      self.assertIsNone(sequence.stationary(3))
      ugly.call.assert_called_with(own, 3)
      ugly.isOurs.return_value = False
      sequence.stationary(4)
      ugly.call.assert_called_with(
          'ritual_ZN5QTest25QTouchEventWidgetSequence10stationaryEi', 4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QAccessibleObject.__virtual_left_out__  # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_relations_refused(self) -> None:
    """A class of a program on QAccessibleObject, QAccessibleApplication,
    QAccessibleWidget or QAccessibleWidgetV2 writing 'relations' is
    refused before its C++ object is made; one that does not, is not."""
    from cutienator.QtGui import QAccessibleApplication, QAccessibleObject
    from cutienator.QtWidgets import QAccessibleWidget, QAccessibleWidgetV2
    for base in (QAccessibleObject, QAccessibleApplication,
                 QAccessibleWidget, QAccessibleWidgetV2):

      class Writing(base):
        """Writes 'relations' anew."""

        def relations(self, match: Any = None) -> list:
          """No relations."""
          return []

      class Plain(base):
        """Writes nothing anew."""

      with self.assertRaises(NotImplementedError) as caught:
        object.__new__(Writing)._refuseLeftOut()
      self.assertIn("'relations'", str(caught.exception))
      self.assertIsNone(object.__new__(Plain)._refuseLeftOut())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QObject, QWidget, QPainter, QStylePainter   # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_set_parent_keeps_cute_side(self) -> None:
    """After 'child.setParent(parent)' the program may let go of the
    child: Ugly.at gives the cute child Qt holds."""
    self._run('QtCore', 'QCoreApplication', _SET_PARENT)

  def test_delete_later_counted(self) -> None:
    """'deleteLater' is counted, and a removal asked for while Python
    ends, by a function connected to 'destroyed', ends well."""
    self._run('QtGui', 'QGuiApplication', _LATER_IN_SLOT)

  def test_widget_set_parent_and_render(self) -> None:
    """QWidget.setParent keeps the cute side, in both forms, and a
    QImage given to 'render' stays Python's."""
    self._run('QtWidgets', 'QApplication', _WIDGET)

  def test_painter_lends_device(self) -> None:
    """QPainter.begin holds a temporary device until 'end', and a device
    given stays Python's."""
    self._run('QtGui', 'QGuiApplication', _PAINTER)

  def test_style_painter_lends(self) -> None:
    """QStylePainter.begin holds the device and the widget until 'end',
    and the device stays Python's."""
    self._run('QtWidgets', 'QApplication', _STYLE_PAINTER)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QChronoTimer.callOnTimeout  # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_chrono_call_on_timeout(self) -> None:
    """A join of types of connection is taken; a unique connection made
    again gives an empty one; a join of two ways is refused."""
    self._run('QtCore', 'QCoreApplication', _CHRONO)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Text and char defaults  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_text_streams_and_defaults(self) -> None:
    """QLocale.toString and QDebug.maybeQuote have Qt's defaults, and
    refuse two letters for a char; a str written to a QDebug, a
    QTextStream or a QDataStream is text."""
    self._run('QtCore', 'QCoreApplication', _TEXT)

  def test_no_debug_maybe_quote(self) -> None:
    """QNoDebug.maybeQuote has Qt's default, and refuses two letters
    before C++."""
    from cutienator.QtCore import QNoDebug
    noDebug = object.__new__(QNoDebug)
    ugly = mock.MagicMock()
    ugly.call.return_value = None
    with mock.patch.object(QNoDebug, 'uglySide', ugly, create=True):
      noDebug.maybeQuote()
      ugly.call.assert_called_with('ritual_ZN8QNoDebug10maybeQuoteEc', b'"')
      ugly.call.reset_mock()
      with self.assertRaises(ValueError):
        noDebug.maybeQuote('xy')
      self.assertFalse(ugly.call.called)

  def test_qml_info_text(self) -> None:
    """A str written to a QQmlInfo goes to Qt's operator taking a
    QString, whole."""
    from cutienator.QtQml import QQmlInfo
    info = object.__new__(QQmlInfo)
    ugly = mock.MagicMock()
    ugly.call.return_value = None
    with mock.patch.object(QQmlInfo, 'uglySide', ugly, create=True):
      info << 'hello world'
    ugly.call.assert_called_with(
        'ritual_ZN8QQmlInfolsERK7QString', 'hello world')

  def test_qml_file_data_bytes(self) -> None:
    """QQmlFile.data gives 'size()' bytes, a zero among them."""
    from cutienator.QtQml import QQmlFile
    held = ctypes.create_string_buffer(b'ab\x00cd', 5)
    qmlFile = object.__new__(QQmlFile)
    ugly = mock.MagicMock()

    def call(ritual: str, *args: Any) -> Any:
      """The address of the bytes, and their count."""
      if ritual == 'ritual_ZNK8QQmlFile4dataEv':
        return ctypes.addressof(held)
      return 5

    ugly.call.side_effect = call
    with mock.patch.object(QQmlFile, 'uglySide', ugly, create=True):
      self.assertEqual(qmlFile.data(), b'ab\x00cd')
      ugly.call.side_effect = None
      ugly.call.return_value = None
      self.assertIsNone(qmlFile.data())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QFuture.takeResult in QtHelp  # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_help_take_result_sigils(self) -> None:
    """The sigil file of QtHelp lists the two rituals QFuture.takeResult
    calls, each taking the address of the future and giving one."""
    from cutienator.occult import Rituals
    sigils = Rituals.getSigils('QtHelp')
    for tag in ('help_index', 'help_content'):
      name = 'ritual_cute_future_take_result_%s' % tag
      self.assertEqual([*sigils[name]], ['address', 'address'])
