"""
TestLedgerEldritchRhiCleanup tests what was written by hand on
2026-12-15 so that a program is told when a QRhi of Qt's rendering layer
goes, and asks at which rates it may shade: 'addCleanupCallback' in its
two forms, 'removeCleanupCallback' and 'supportedShadingRates' of QRhi.
They run against the real target files, on a QRhi of the Null backend,
which draws nothing and needs no graphics card, and on the QRhi Qt Quick
makes for a window.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import json
import os
import re
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict

#  The four rituals of the three functions, in the ritual file of QRhi.
_RITUALS = (
  'ritual_cute_rhi_supported_shading_rates',
  'ritual_cute_rhi_add_cleanup_callback',
  'ritual_cute_rhi_add_keyed_cleanup_callback',
  'ritual_cute_rhi_remove_cleanup_callback',
)


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchRhiCleanup(BaseTest):
  """A program is told when a QRhi goes."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw through a QRhi of the
    Null backend, before its first window."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    cls.app = _app()
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)

  @staticmethod
  def _createRhi() -> Any:
    """A QRhi of the Null backend, which Python owns: it goes when its
    cute object goes."""
    from cutienator.QtGui import QRhi
    return QRhi.create(QRhi.Implementation.Null, None)

  @staticmethod
  def _held() -> Dict[int, Any]:
    """The functions Python holds for Qt, each by its number."""
    from cutienator.QtGui import QRhi
    return QRhi._cuteRhiCleanup()[0]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The files  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_four_rituals_are_written_and_named(self) -> None:
    """The four rituals are in the ritual file of QRhi and in its sigil
    file, and the class file names them; the class file leaves none of
    the three functions out any more."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    with open(os.path.join(folder, 'q_rhi.cpp')) as file:
      cpp = file.read()
    with open(os.path.join(folder, 'q_rhi.json')) as file:
      sigils = json.load(file)['sigils']
    with open(os.path.join(package, 'QtGui', '_q_rhi.py')) as file:
      text = file.read()
    named = set(re.findall(r"'(ritual_cute_\w+)'", text))
    self.assertEqual(named, set(sigils))
    self.assertGreaterEqual(len(sigils), 38)
    for ritual in _RITUALS:
      self.assertIn('%s(' % ritual, cpp, ritual)
      self.assertIn(ritual, sigils, ritual)
      self.assertIn(ritual, named, ritual)
    self.assertNotIn('not written yet', text)
    from cutienator.QtGui import QRhi
    doc = ' '.join(QRhi.__doc__.split())
    exists, _, leftOut = doc.partition('What is left out, and why')
    for name in ('supportedShadingRates', 'addCleanupCallback',
                 'removeCleanupCallback'):
      self.assertIn("'%s'" % name, exists, name)
      self.assertNotIn(name, leftOut, name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The shading rates  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_qrhi_gives_its_shading_rates(self) -> None:
    """'supportedShadingRates' gives a list of QSize that Python owns, a
    new one at each call; the Null backend shades at 1 by 1 alone."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QList, QSize
    rhi = self._createRhi()
    rates = rhi.supportedShadingRates(1)
    self.assertIs(type(rates), QList[QSize])
    self.assertEqual(len(rates), 1)
    self.assertIsInstance(rates[0], QSize)
    self.assertEqual((rates[0].width(), rates[0].height()), (1, 1))
    self.assertIsNot(rhi.supportedShadingRates(1), rates)
    self.assertEqual(len(rhi.supportedShadingRates(4)), 1)
    for wrong in ((), ('a',), (None,), (1.5,), (1, 2)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        rhi.supportedShadingRates(*wrong)
    with self.assertRaises(OverflowError):
      rhi.supportedShadingRates(2 ** 40)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Told as the QRhi goes  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_function_is_called_as_the_qrhi_goes(self) -> None:
    """A function added is called once as the QRhi goes, with a cute
    QRhi standing for it that still answers; Python holds the function
    until then and no longer."""
    from cutienator.QtGui import QRhi
    rhi = self._createRhi()
    address = rhi.uglySide.getAddress()
    before = len(self._held())
    seen = []

    def note(given: Any) -> None:
      """Notes what Qt handed over, asked while it is still there."""
      seen.append((type(given), given.uglySide.getAddress(),
                   given.backend(), given.isRecordingFrame()))

    self.assertIsNone(rhi.addCleanupCallback(note))
    self.assertEqual(len(self._held()), before + 1)
    self.assertEqual(seen, [])
    del rhi
    gc.collect()
    self.assertEqual(
        seen, [(QRhi, address, QRhi.Implementation.Null, False)])
    self.assertEqual(len(self._held()), before)

  def test_those_without_a_key_come_first_and_in_order(self) -> None:
    """Qt calls the functions added without a key in the order they were
    added, and those under a key after them."""
    rhi = self._createRhi()
    order = []
    rhi.addCleanupCallback(lambda given: order.append('first'))
    rhi.addCleanupCallback(21, lambda given: order.append('keyed'))
    rhi.addCleanupCallback(lambda given: order.append('second'))
    rhi.addCleanupCallback(lambda given: order.append('third'))
    del rhi
    gc.collect()
    self.assertEqual(order, ['first', 'second', 'third', 'keyed'])

  def test_a_function_under_a_key_is_replaced_and_taken_out(self) -> None:
    """Qt holds one function under a key: a second one takes its place,
    and Python lets go of the first; 'removeCleanupCallback' takes a
    function out, which is then not called. A key nothing is held under
    removes nothing."""
    rhi = self._createRhi()
    before = len(self._held())
    order = []
    rhi.addCleanupCallback(5, lambda given: order.append('five'))
    rhi.addCleanupCallback(7, lambda given: order.append('seven, first'))
    self.assertEqual(len(self._held()), before + 2)
    rhi.addCleanupCallback(7, lambda given: order.append('seven, second'))
    self.assertEqual(len(self._held()), before + 2)
    self.assertIsNone(rhi.removeCleanupCallback(5))
    self.assertEqual(len(self._held()), before + 1)
    rhi.removeCleanupCallback(99)
    rhi.removeCleanupCallback(5)
    self.assertEqual(len(self._held()), before + 1)
    del rhi
    gc.collect()
    self.assertEqual(order, ['seven, second'])
    self.assertEqual(len(self._held()), before)

  def test_none_and_zero_are_one_key(self) -> None:
    """None is a key as any other, and the same key as 0; the largest
    address is a key too."""
    rhi = self._createRhi()
    before = len(self._held())
    top = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
    order = []
    rhi.addCleanupCallback(None, lambda given: order.append('none'))
    rhi.addCleanupCallback(0, lambda given: order.append('zero'))
    self.assertEqual(len(self._held()), before + 1)
    rhi.addCleanupCallback(top, lambda given: order.append('top'))
    self.assertEqual(len(self._held()), before + 2)
    rhi.removeCleanupCallback(top)
    self.assertEqual(len(self._held()), before + 1)
    del rhi
    gc.collect()
    self.assertEqual(order, ['zero'])
    rhi = self._createRhi()
    rhi.addCleanupCallback(0, lambda given: order.append('zero again'))
    rhi.removeCleanupCallback(None)
    self.assertEqual(len(self._held()), before)
    del rhi
    gc.collect()
    self.assertEqual(order, ['zero'])

  def test_memory_is_a_key_by_where_it_lies(self) -> None:
    """Bytes and a bytearray are keys by the address they begin at: two
    bytes objects that are equal are two keys, and Qt reads neither."""
    rhi = self._createRhi()
    before = len(self._held())
    some = b'some bytes'
    other = bytes(bytearray(some))
    self.assertEqual(some, other)
    self.assertIsNot(some, other)
    array = bytearray(b'an array')
    order = []
    rhi.addCleanupCallback(some, lambda given: order.append('some'))
    rhi.addCleanupCallback(other, lambda given: order.append('other'))
    rhi.addCleanupCallback(array, lambda given: order.append('array'))
    self.assertEqual(len(self._held()), before + 3)
    rhi.addCleanupCallback(some, lambda given: order.append('some again'))
    self.assertEqual(len(self._held()), before + 3)
    rhi.removeCleanupCallback(other)
    rhi.removeCleanupCallback(array)
    self.assertEqual(len(self._held()), before + 1)
    self.assertEqual(array, bytearray(b'an array'))
    array.append(1)
    del rhi
    gc.collect()
    self.assertEqual(order, ['some again'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What is refused  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_is_no_key_is_refused(self) -> None:
    """An int that is no address raises OverflowError, and what is no
    int, not None and no memory Python leaves where it is raises
    TypeError, from both functions, before Python holds anything."""
    rhi = self._createRhi()
    before = len(self._held())
    top = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
    for wrong in (-1, top + 1):
      with self.assertRaises(OverflowError, msg=repr(wrong)) as caught:
        rhi.addCleanupCallback(wrong, print)
      self.assertIn(str(wrong), str(caught.exception))
      with self.assertRaises(OverflowError, msg=repr(wrong)):
        rhi.removeCleanupCallback(wrong)
    readOnly = memoryview(bytearray(b'abc')).toreadonly()
    for wrong in ('a', 1.5, True, (1, 2), [1], object(), readOnly,
                  memoryview(b'abc')):
      with self.assertRaises(TypeError, msg=repr(wrong)) as caught:
        rhi.addCleanupCallback(wrong, print)
      self.assertIn(type(wrong).__name__, str(caught.exception))
      with self.assertRaises(TypeError, msg=repr(wrong)):
        rhi.removeCleanupCallback(wrong)
    self.assertEqual(len(self._held()), before)

  def test_what_cannot_be_called_is_refused(self) -> None:
    """What cannot be called raises TypeException in both forms, and a
    wrong number of arguments DispatchException; Python holds nothing
    then."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    rhi = self._createRhi()
    before = len(self._held())
    for wrong in ((5,), (None,), ('text',), (5, 6), (None, None)):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        rhi.addCleanupCallback(*wrong)
    for wrong in ((), (1, print, 3)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        rhi.addCleanupCallback(*wrong)
    for wrong in ((), (1, 2)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        rhi.removeCleanupCallback(*wrong)
    self.assertEqual(len(self._held()), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What a function raises, and what it holds  # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_a_function_raises_is_raised_at_the_next_ritual(self) -> None:
    """What a function raises is kept, the functions after it are not
    called while it is kept, and the next ritual the program calls raises
    it; so does a function that takes nothing."""
    from cutienator.QtCore import QSize
    from cutienator.occult import Rituals
    rhi = self._createRhi()
    before = len(self._held())
    calls = []

    def bad(given: Any) -> None:
      """Raises, as Qt calls it."""
      calls.append('bad')
      raise ValueError('said by the function')

    rhi.addCleanupCallback(bad)
    rhi.addCleanupCallback(lambda given: calls.append('after bad'))
    self.assertFalse(Rituals.hasKeptException())
    del rhi
    gc.collect()
    self.assertEqual(calls, ['bad'])
    self.assertTrue(Rituals.hasKeptException())
    self.assertEqual(len(self._held()), before)
    with self.assertRaises(ValueError) as caught:
      QSize(1, 2).width()
    self.assertEqual(str(caught.exception), 'said by the function')
    self.assertFalse(Rituals.hasKeptException())
    self.assertEqual(QSize(1, 2).width(), 1)
    rhi = self._createRhi()
    rhi.addCleanupCallback(lambda: calls.append('takes nothing'))
    del rhi
    gc.collect()
    with self.assertRaises(TypeError):
      QSize(1, 2).width()
    self.assertEqual(calls, ['bad'])
    self.assertFalse(Rituals.hasKeptException())

  def test_a_function_holding_the_qrhi_keeps_it(self) -> None:
    """A QRhi Python made goes when its cute object goes: a function
    that holds that cute object keeps the QRhi, and is not called, until
    the function is taken out."""
    rhi = self._createRhi()
    before = len(self._held())
    reference = weakref.ref(rhi)
    calls = []

    def holding(given: Any, kept: Any = rhi) -> None:
      """Holds the cute QRhi by a default."""
      calls.append(kept)

    rhi.addCleanupCallback(3, holding)
    del rhi, holding
    gc.collect()
    self.assertIsNotNone(reference())
    self.assertEqual(calls, [])
    self.assertEqual(len(self._held()), before + 1)
    reference().removeCleanupCallback(3)
    gc.collect()
    self.assertIsNone(reference())
    self.assertEqual(calls, [])
    self.assertEqual(len(self._held()), before)

  def test_a_texture_keeps_its_qrhi_and_the_function_waits(self) -> None:
    """A texture holds the cute QRhi that made it, so the function is
    called when the last texture of the program is gone as well."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    rhi = self._createRhi()
    texture = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(4, 4))
    self.assertTrue(texture.create())
    calls = []
    rhi.addCleanupCallback(lambda given: calls.append('called'))
    del rhi
    gc.collect()
    self.assertEqual(calls, [])
    texture.deleteLater()
    del texture
    gc.collect()
    self.assertEqual(calls, ['called'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A QRhi of Qt's own   # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_qt_s_own_qrhi_hands_over_the_cute_qrhi_held(self) -> None:
    """The QRhi Qt Quick makes for a window is Qt's own: as Qt removes
    it with the render control, the functions are called with the very
    cute QRhi the program holds."""
    from cutienator.QtCore import QCoreApplication, QEvent
    from cutienator.QtGui import QRhi
    from cutienator.QtQuick import QQuickRenderControl, QQuickWindow
    control = QQuickRenderControl()
    window = QQuickWindow(control)
    window.resize(64, 48)
    self.assertTrue(control.initialize())
    own = window.rhi()
    self.assertIsInstance(own, QRhi)
    before = len(self._held())
    seen = []
    own.addCleanupCallback(
        lambda given: seen.append(('plain', given is own, given.backend())))
    own.addCleanupCallback(
        12, lambda given: seen.append(('keyed', given is own)))
    own.addCleanupCallback(13, lambda given: seen.append(('taken out',)))
    own.removeCleanupCallback(13)
    self.assertEqual(len(self._held()), before + 2)
    self.assertEqual(seen, [])
    control.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertEqual(seen, [
        ('plain', True, QRhi.Implementation.Null), ('keyed', True)])
    self.assertEqual(len(self._held()), before)
    window.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
