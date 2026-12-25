"""
TestSmallFiles tests the rarer lines of small files of 'cutienator.occult':
'HalfAddress', 'LayoutUgly', 'GraphUgly', 'GlUgly', 'SoughtUgly',
'SceneUgly', 'Rituals', 'Summon' and what is said of each system. Moments
that last no longer than a step, and machines that are not here, are stood in
for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import struct
import sys
import tempfile
import threading
from contextlib import contextmanager
from types import SimpleNamespace
from typing import TYPE_CHECKING, Iterator
from unittest import SkipTest
from unittest.mock import Mock, patch

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEvent, QObject, QPoint
from cutienator.occult import Exorcist, GlUgly, GraphUgly, HalfAddress
from cutienator.occult import LayoutUgly, Linux, MacOS, Rituals, SceneUgly
from cutienator.occult import SoughtUgly, Summon, System, Ugly, Windows

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

SIZING = 'ritual_ZN14QOpenGLTexture7setSizeEiii'


class TestSmallFiles(BaseTest):
  """Tests of the small files."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  @staticmethod
  def _needs(partName: str) -> None:
    """Skips the test where a part of Qt is not installed."""
    if partName not in Rituals.getInstalledParts():
      raise SkipTest('%s is not installed here' % partName)

  @staticmethod
  def _remove(target: Any) -> None:
    """Has Qt remove an object now."""
    target.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _bare(kind: type, address: int) -> Any:
    """Gives one of a class of Uglies of an address nothing is at, with no
    cute side: nothing is ever run on it."""
    ugly = kind()
    ugly.setPartName('QtCore')
    ugly.setAddress(address)
    return ugly

  @staticmethod
  @contextmanager
  def _answering(ritual: str = '', given: Any = None) -> Iterator[list]:
    """Stands in for every ritual: one answers, any other gives None, and the
    names of those asked are noted, but for the one Python's collector asks
    at any time."""
    asked = []

    def run(partName: str, name: str, *args: Any) -> Any:
      """Answers."""
      if name != Ugly.__next_moved_ritual__:
        asked.append(name)
      return given if name == ritual else None

    with patch.object(Rituals, 'callFrom', run):
      yield asked

  #@ HalfAddress

  def test_address_of_two(self) -> None:
    """The address of an object with two halves is the number of the first
    until it is known which is meant."""
    from cutienator.QtWidgets import QGraphicsTextItem

    class Both(QGraphicsTextItem, QPoint):
      """An item, whose QGraphicsItem stands behind its QObject, and a
      point."""

    both = Both()
    first = HalfAddress.of(both)
    where = both.uglySide.__cpp_address__
    self.assertEqual(first, int(where))
    self.assertEqual(first, HalfAddress.of(both))
    self.assertIs(first == 'text', False)
    self.assertEqual(repr(first), '<HalfAddress %#x>' % int(where))
    settle = HalfAddress.settle
    self.assertEqual(
        settle('QtCore', 'ritual_ZNK6QPoint1xEv', (first,)),
        (both._addressAs('QPoint'),))
    self.assertEqual(
        settle('QtWidgets', 'ritual_ZNK13QGraphicsItem7opacityEv',
               (first, 5)), (int(first), 5))
    self.assertEqual(
        settle('QtWidgets', 'ritual_ZNK13QGraphicsItem7opacityEv',
               (first,)), (both._addressAs('QGraphicsItem'),))

  def test_ritual_that_says_nothing(self) -> None:
    """A ritual written by hand is of the class its name names; one that
    names none runs on the first half, and takes neither as anything
    else."""
    from cutienator.QtWidgets import QGraphicsRectItem

    class Both(QObject, QGraphicsRectItem):
      """An object with two halves."""

    both = Both()
    first = HalfAddress.of(both)
    at = first.sideAt
    self.assertEqual(at('QtCore', 'ritual_take_QObject', 1, 7),
                     (both, None))
    half = both._halfAs('QGraphicsRectItem')
    self.assertEqual(at('QtCore', 'ritual_take_QGraphicsRectItem', 1, 7),
                     (half, None))
    with patch.object(Rituals, '_findPart', return_value='QtCore'):
      self.assertEqual(at('QtCore', 'ritual_cute_nothing', 0, 7),
                       (both, None))
      with self.assertRaises(TypeError) as caught:
        at('QtCore', 'ritual_cute_nothing', 1, 7)
    self.assertEqual(
        ' '.join(str(caught.exception).split()),
        "A 'Both' stands for a C++ QObject and a C++ QGraphicsRectItem, and "
        "nothing says which of them the ritual 'ritual_cute_nothing' takes "
        "at place 1.")

  #@ LayoutUgly

  def test_layout_of_an_item(self) -> None:
    """The layout an item was handed to is known as long as it is there."""
    from cutienator.QtWidgets import QHBoxLayout, QWidget, QWidgetItem
    self.assertIsNone(LayoutUgly.layoutAt(0x1000))
    layout, watcher = QHBoxLayout(), Ugly.__watch_make_ritual__
    where = layout._addressAs('QObject')
    Ugly.__laid_items__[0x1000] = (
        where, Rituals.callFrom('QtCore', watcher, where))
    self.assertEqual(LayoutUgly.layoutAt(0x1000), where)
    self._remove(layout)
    self.assertIsNone(LayoutUgly.layoutAt(0x1000))
    self.assertNotIn(0x1000, Ugly.__laid_items__)
    widget = QWidget()
    item = QWidgetItem(widget)
    self.assertIsNone(item.uglySide.refuseWidgetless())
    self._remove(widget)
    with self.assertRaises(RuntimeError) as caught:
      item.uglySide.refuseWidgetless()
    self.assertIn('is gone', str(caught.exception))

  #@ GraphUgly

  def test_graph_that_cannot_be_drawn(self) -> None:
    """Where Qt's platform gives no OpenGL 2.1, that is said before Qt ends
    the program: by the platform, or by the format handed over."""
    self._needs('QtGui')
    from cutienator.QtGui import QGuiApplication, QSurfaceFormat
    name = QGuiApplication.platformName()
    call = Rituals.callFrom

    def run(partName: str, ritualName: str, *args: Any) -> Any:
      """Says no."""
      if ritualName == 'ritual_cute_graph_can_draw':
        return False
      return call(partName, ritualName, *args)

    with patch.object(Rituals, 'callFrom', run):
      with self.assertRaises(RuntimeError) as caught:
        GraphUgly.lookAtFormat(None)
      self.assertIn("Qt's platform '%s' gives" % name, str(
          caught.exception))
      with self.assertRaises(RuntimeError) as caught:
        GraphUgly.lookAtFormat(QSurfaceFormat())
      self.assertIn('the format gives', str(caught.exception))

  #@ GlUgly

  def test_context_of_an_object(self) -> None:
    """An object belongs to a context Qt tells the end of, and ends with
    that one alone."""
    first, second = QObject().uglySide, QObject().uglySide
    one, two = self._bare(GlUgly, 0x2000), self._bare(GlUgly, 0x3000)
    with self.assertRaises(TypeException):
      one.setContext(5)
    with self.assertRaises(RuntimeError) as caught:
      one.setContext(QPoint(1, 2).uglySide)
    self.assertIn('is not watched by Qt', str(caught.exception))
    contexts = QObject(), QObject()
    first, second = (each.uglySide for each in contexts)
    one.setContext(first)
    two.setContext(second)
    self.assertIs(one.isGone(), False)
    GlUgly.endContext(first, 'it was made anew')
    self.assertIs(one.isEmptied(), True)
    self.assertIs(two.isEmptied(), False)
    GlUgly.endContext(second, 'it was made anew')
    self.assertIs(two.isEmptied(), True)

  def test_size_of_a_texture_without_a_context(self) -> None:
    """A size of powers of two is only noted, and so is that of a rectangle;
    any other has Qt call OpenGL, and is refused."""
    ugly, rectangle = GlUgly(), GlUgly.__gl_rectangle__
    for target, args, isTaken in (
        (0x0DE1, (64, 32, 1), True), (rectangle, (65, 3, 1), True),
        (0x0DE1, (65, 64, 1), False)):
      with self.subTest(target=target, args=args):
        with self._answering('ritual_ZNK14QOpenGLTexture6targetEv', target):
          if isTaken:
            self.assertIsNone(ugly._refuse(0x2000, SIZING, 2, args))
          else:
            with self.assertRaises(RuntimeError):
              ugly._refuse(0x2000, SIZING, 2, args)

  def test_call_with_what_is_handed_over(self) -> None:
    """Where something is handed over with a call, 'Ugly.call' settles it,
    and what is made is noted only where there is something to note."""
    ugly = self._bare(GlUgly, 0x4000)
    with patch.dict(GlUgly.__gl_looks__, {'ritual_own': ('look',)}):
      with patch.object(Ugly, '__handed_over__', {1: 'noted'}):
        for look, count in ((None, 0), (('look',), 1)):
          with patch.object(ugly, '_look', return_value=look), patch.object(
              ugly, '_noteMade') as note, patch.object(
                  Ugly, 'call', return_value='made') as call:
            self.assertEqual(ugly.call('ritual_own', 1), 'made')
          call.assert_called_once_with(ugly, 'ritual_own', 1)
          self.assertEqual(note.call_count, count)

  #@ SoughtUgly AND SceneUgly

  def test_sought_at_one_place(self) -> None:
    """One that is looked for ends as another object stands at its address,
    once; and none is looked for from what was found by itself."""
    one = self._bare(SoughtUgly, 0x5000)
    holder = QObject()
    one.reachThrough(holder, 'child')
    self.assertIs(one.isSought(), True)
    two = self._bare(SoughtUgly, 0x5000)
    self.assertIs(one.isEmptied(), True)
    two.reachThrough(holder, 'child')
    two.setEmptied('it was ended')
    self.assertIsInstance(self._bare(SoughtUgly, 0x5000), SoughtUgly)
    three = self._bare(SoughtUgly, 0x6000)
    side = SimpleNamespace(uglySide=three)
    three.reachThrough(side, 'child')
    self.assertIs(three.isSought(), False)

  def test_scene_told_once(self) -> None:
    """Two windows that draw their first frame at once hand C++ the function
    to tell of ends once."""
    class Late:
      """A lock another thread held until it was done."""

      def __enter__(self) -> None:
        """The other was first."""
        SceneUgly.__end_call__ = 'told by the other'

      def __exit__(self, *_: Any) -> None:
        """Done."""

    with patch.object(SceneUgly, '__end_call__', None), patch.object(
        SceneUgly, '__telling_lock__', Late()):
      with self._answering() as asked:
        SceneUgly._startTelling()
      self.assertEqual(asked, [])
      self.assertEqual(SceneUgly.__end_call__, 'told by the other')

  def test_end_of_a_node(self) -> None:
    """Every cute object at the address of a node ends with it, and what goes
    wrong is raised where Python was."""
    one, two = (self._bare(SceneUgly, 0x7000) for _ in range(2))
    self.assertEqual(
        set(SceneUgly.__several_at__[0x7000]), {one, two})
    self.assertIs(SceneUgly._noteEnd(0x7000, None), False)
    self.assertEqual((one.isEmptied(), two.isEmptied()), (True, True))
    three = self._bare(SceneUgly, 0x7000)
    with patch.object(Ugly, 'sideAt', side_effect=KeyError('wrong')):
      SceneUgly._noteEnd(0x7000, 0x8000)
    with self.assertRaises(KeyError):
      QObject().objectName()
    self.assertIs(three.isEmptied(), False)

  def test_node_noted_in_another(self) -> None:
    """A node Qt noted in another one as it last drew it is given where it is
    still above it. A cute object of the class asked for is made where that
    known is of another."""
    node = SimpleNamespace(uglySide=self._bare(SceneUgly, 0x9000))
    with patch.object(SoughtUgly, 'isThere', return_value=False):
      with self.assertRaises(RuntimeError) as caught:
        SceneUgly.reachedAbove(QPoint, 0xa000, node)
    self.assertIn('is no more above it', ' '.join(str(
        caught.exception).split()))
    self.assertIsNone(SceneUgly.reachedAbove(QPoint, None, node))
    for known, wanted in ((None, None), (QPoint(1, 2), 'known'),
                          (QObject(), 'anew')):
      with patch.object(QPoint, '_cuteAt', return_value=known), patch.object(
          QPoint, '_cuteAnew', return_value='anew'):
        found = SceneUgly._sideOf(QPoint, 0xa000)
      self.assertEqual(found, known if wanted == 'known' else wanted)

  def test_geometry_and_texture_of_a_node(self) -> None:
    """A geometry keeps its memory where its end is told of; that of a node
    where the node's is. A texture is noted for a node that is told of
    alone."""
    ugly = self._bare(SceneUgly, 0xb000)
    texture = QObject()
    self.assertIs(ugly.isSettled(), False)
    ugly.noteTexture(texture)
    self.assertIsNone(ugly.getTexture())
    self.assertIs(SceneUgly.isTextureHad(texture), False)
    with patch.dict(SceneUgly.__told_of__, {0xb000: None}):
      self.assertIs(ugly.isSettled(), True)
      ugly.noteTexture(texture)
      self.assertIs(ugly.getTexture(), texture)
      self.assertIs(SceneUgly.isTextureHad(texture), True)
      ugly.noteTexture(None)
      self.assertIs(SceneUgly.isTextureHad(texture), False)

  #@ Rituals

  def test_refused_before_qt(self) -> None:
    """What the program breaks off, and what may come from anywhere, does not
    say that Qt was never called."""
    for raised in (KeyboardInterrupt(), MemoryError(), RecursionError()):
      with self.subTest(raised=raised):
        self.assertIs(Rituals.wasRefused(raised), False)

  def test_numbers_checked(self) -> None:
    """A number is looked at where a ritual was handed one."""
    checks = ((0, 'int', -5, 5), (1, 'int', -5, 5))
    self.assertIsNone(Rituals._checkNumbers('ritual_own', checks, (5,)))
    self.assertIsNone(Rituals._checkNumbers('ritual_own', checks, (1, 'a')))
    with self.assertRaises(OverflowError):
      Rituals._checkNumbers('ritual_own', checks, (5, 6))

  def test_order_told_once(self) -> None:
    """A part is handed the function for its sorts once."""
    partName = next(iter(Rituals.__order_parts__))
    with patch.dict(Rituals.__order_calls__, {partName: 'handed'}):
      with self._answering() as asked:
        self.assertIsNone(Rituals.startOrders(partName))
        self.assertIsNone(Rituals.startOrders('QtNoSuch'))
      self.assertEqual(asked, [])

  def test_words_of_a_plugin_once(self) -> None:
    """Two plugins that need the same library name it once."""
    here = SimpleNamespace(getQmlPluginLinkWords=lambda plugin: (
        plugin, '-lshared'))
    files = {'One': 'libOne', 'Two': 'libTwo', 'Own': 'libOwn'}
    with patch.object(Rituals, 'getPartsFirst', return_value=('One',)):
      with patch.object(
          Rituals, 'getQtDependencies', return_value=('Two', 'None')):
        with patch.object(Rituals, '_findQmlPlugin', side_effect=files.get):
          with patch.object(System, 'getHere', return_value=here):
            words = Rituals.getPartPluginWords('Own')
    self.assertEqual(words, ('libOwn', '-lshared', 'libOne', 'libTwo'))

  def test_exception_of_another_library(self) -> None:
    """An exception lost in a function another library handed C++ goes to
    whoever was told of them before."""
    heard, lost = [], None
    try:
      raise ValueError('there')
    except ValueError as valueError:
      lost = SimpleNamespace(
          exc_value=valueError, err_msg='Exception in ctypes callback')
    with patch.object(Rituals, '__lost_before__', heard.append):
      Rituals._keepLost(lost)
      Rituals._keepLost(SimpleNamespace(exc_value=None, err_msg=None))
    self.assertEqual(heard[0], lost)
    self.assertEqual(len(heard), 2)
    self.assertIs(Rituals.hasKeptException(), False)

  def test_exception_kept_as_python_ends(self) -> None:
    """One a thread that is still in Qt has kept is raised as Python ends."""
    raised = ValueError('there')
    with patch.object(
        Rituals, '__kept_exceptions__', {1: (raised, None)}):
      kept = Rituals.__kept_exceptions__
      with patch('cutienator.occult._rituals.RaisedElsewhere') as elsewhere:
        elsewhere.take.return_value = None
        with self.assertRaises(RuntimeError) as caught:
          Rituals._raiseKeptAtExit()
        self.assertIs(caught.exception.__cause__, raised)
        self.assertIn('Qt called raised ValueError', str(caught.exception))
        self.assertEqual(kept, {})
        self.assertIsNone(Rituals._raiseKeptAtExit())
        #  One this thread kept goes first.
        with patch.object(Rituals, '_takeKept', return_value=raised):
          with self.assertRaises(RuntimeError) as caught:
            Rituals._raiseKeptAtExit()
        self.assertIs(caught.exception.__cause__, raised)
    self.assertNotEqual(threading.get_ident(), 1)

  #@ Summon AND THE SYSTEMS

  def test_folder_that_is_not_there(self) -> None:
    """That a target file could not be built is told beside it: in a folder
    that is there."""
    folder = tempfile.mkdtemp()
    path = os.path.join(folder, 'none', 'own.left_out.json')
    with self.assertRaises(FileNotFoundError):
      Summon.writeNotBuilt(path, 'no Qt')
    path = os.path.join(folder, 'own.left_out.json')
    Summon.writeNotBuilt(path, 'no Qt')
    self.assertEqual(Summon.readNotBuilt(path), 'no Qt')
    os.remove(path)
    os.rmdir(folder)

  def test_errors_in_what_is_dropped(self) -> None:
    """Where each error lies in what is dropped already, nothing more is
    dropped, and the copy is compiled as it is."""
    folder = tempfile.mkdtemp()
    copy = os.path.join(folder, 'copy.cpp')
    exorcist = Mock(
        getWholeReason=lambda: None, readBlame=lambda *_: ([], []),
        getCopyText=lambda: 'the copy')
    build = Summon()
    with patch.object(Summon, 'getExorcisedFile', return_value=copy):
      with patch.object(Summon, 'getObjectFile', return_value='none.o'):
        with patch.object(Summon, '_refuseUnplaced'), patch.object(
            Summon, '_compileCopy', return_value=None) as compiled:
          with patch.object(Exorcist, 'readCompilerErrors', return_value=[
              {'text': 'an error'}]):
            build._exorcise('own.cpp', exorcist, 'an error', 'own.cpp')
    compiled.assert_called_once_with('own.cpp', copy)
    self.assertEqual(exorcist.drop.call_count, 0)
    self.assertEqual(exorcist.dropWhole.call_count, 0)
    with open(copy, encoding='utf-8') as file:
      self.assertEqual(file.read(), 'the copy')
    os.remove(copy)
    os.rmdir(folder)

  def test_libraries_kept(self) -> None:
    """Linux alone names zlib before Qt's own files."""
    for system in (MacOS(), Windows()):
      self.assertEqual(system.getKeptLibraries(('/usr/lib/libz.so',)), ())

  def test_names_in_the_second_segment(self) -> None:
    """The table of names of a shared object lies in whichever of its loaded
    segments has its address."""
    ident = b'\x7fELF\x02\x01'.ljust(16, b'\0')
    header, segment, entry = '<HHIQQQIHHHHHH', '<IIQQQQQQ', '<qQ'
    names = b'\0libneeded.so\0libown.so\0'
    first = 16 + struct.calcsize(header)
    tableAt = first + 3 * struct.calcsize(segment)
    body = b''.join(struct.pack(entry, *pair) for pair in (
        (1, 1), (14, 14), (5, 0x2000 + tableAt), (0, 0)))
    dynamicAt = tableAt + len(names)
    total = dynamicAt + len(body)
    text = ident + struct.pack(
        header, 3, 62, 1, 0, first, 0, 0, 64, struct.calcsize(segment), 3,
        0, 0, 0)
    for kind, offset, address, size in (
        (1, 0, 0x1000, 16), (1, 0, 0x2000, total),
        (2, dynamicAt, 0x2000 + dynamicAt, len(body))):
      text += struct.pack(
          segment, kind, 4, offset, address, address, size, size, 8)
    folder = tempfile.mkdtemp()
    path = os.path.join(folder, 'libown.so')
    with open(path, 'wb') as file:
      file.write(text + names + body)
    self.assertEqual(
        Linux.readDynamicNames(path), (('libneeded.so',), 'libown.so'))
    os.remove(path)
    os.rmdir(folder)
