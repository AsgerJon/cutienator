"""
Tests of the functions of QWaylandTextInput, QWaylandTextInputV3 and
QWaylandQtTextInputMethod written by hand on 2026-12-07 in place of their
stubs: 'surfaceDisabled', 'surfaceEnabled' and 'updateInputMethod', which
emit the signals of those names, and 'tr'. Qt's library keeps the three
classes to themselves; the rituals run the functions moc writes for them,
copied into each ritual file. They run against the real target files.
Where a check stands on a ritual the target files here do not have yet, or
on the Qt Wayland Compositor library this machine lacks, it is skipped,
saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  A translation file, as 'lrelease' of Qt 6.12.0 makes it of one text,
#  'Text input', translated in the context of each of the three classes:
#  'Tekstinput v2' for QWaylandTextInput, 'Tekstinput v3' for
#  QWaylandTextInputV3 and 'Tekstinput qt' for QWaylandQtTextInputMethod,
#  and, told apart by the words 'other', 'Andet input v2', 'Andet input
#  v3' and 'Andet input qt'.
TRANSLATIONS = base64.b64decode(''.join((
    'PLhkGMrvnJXNIRy/YKG93acAAAACZGFCAAAAMAPQEXIAAABSA9ARcgAAAPUD0BFyAA',
    'ABkgZr+zQAAAAABmv7NAAAAKsGa/s0AAABRmkAAAHlAwAAABoAVABlAGsAcwB0AGkA',
    'bgBwAHUAdAAgAHEAdAgAAAAABgAAAApUZXh0IGlucHV0BwAAABlRV2F5bGFuZFF0VG',
    'V4dElucHV0TWV0aG9kAQMAAAAcAEEAbgBkAGUAdAAgAGkAbgBwAHUAdAAgAHEAdAgA',
    'AAAFb3RoZXIGAAAAClRleHQgaW5wdXQHAAAAGVFXYXlsYW5kUXRUZXh0SW5wdXRNZX',
    'Rob2QBAwAAABoAVABlAGsAcwB0AGkAbgBwAHUAdAAgAHYAMggAAAAABgAAAApUZXh0',
    'IGlucHV0BwAAABFRV2F5bGFuZFRleHRJbnB1dAEDAAAAHABBAG4AZABlAHQAIABpAG',
    '4AcAB1AHQAIAB2ADIIAAAABW90aGVyBgAAAApUZXh0IGlucHV0BwAAABFRV2F5bGFu',
    'ZFRleHRJbnB1dAEDAAAAGgBUAGUAawBzAHQAaQBuAHAAdQB0ACAAdgAzCAAAAAAGAA',
    'AAClRleHQgaW5wdXQHAAAAE1FXYXlsYW5kVGV4dElucHV0VjMBAwAAABwAQQBuAGQA',
    'ZQB0ACAAaQBuAHAAdQB0ACAAdgAzCAAAAAVvdGhlcgYAAAAKVGV4dCBpbnB1dAcAAA',
    'ATUVdheWxhbmRUZXh0SW5wdXRWMwGIAAAAAgEB',
)))


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class _SignalsAndTr:
  """The checks of the four functions, for the class of
  QtWaylandCompositor named by 'className'; each test class below names
  one."""

  className = ''
  suffix = ''

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])
    except OSError as missing:
      self.skipTest('needs Qt\'s Wayland Compositor library: %s'
                    % str(missing)[:120])

  def _class(self) -> type:
    """The cute class the test class checks."""
    from cutienator import QtWaylandCompositor
    return getattr(QtWaylandCompositor, self.className)

  def _newObject(self) -> Any:
    """A compositor and an object of the class made of it, by Python."""
    from cutienator.QtWaylandCompositor import QWaylandCompositor
    compositor = self._orSkip(QWaylandCompositor)
    made = self._orSkip(lambda: self._class()(compositor, compositor))
    return compositor, made

  def _emitted(self, made: Any, name: str, *args: Any) -> List:
    """What a function connected to the signal 'name' of 'made' is handed
    when 'emit' emits it with 'args', each call's arguments in a list."""
    got = []  # type: List
    signal = getattr(made, name)
    signal.connect(lambda *handed: got.append(handed))
    self._orSkip(lambda: signal.emit(*args))
    return got

  def test_surfaceEnabled(self) -> None:
    """'surfaceEnabled' emits the signal with the surface, or with no
    surface."""
    from cutienator.QtWaylandCompositor import QWaylandSurface
    compositor, made = self._newObject()
    surface = QWaylandSurface()
    got = self._emitted(made, 'surfaceEnabled', surface)
    self.assertEqual(len(got), 1)
    self.assertIs(got[0][0], surface)
    got = self._emitted(made, 'surfaceEnabled', None)
    self.assertEqual(got, [(None,)])

  def test_surfaceDisabled(self) -> None:
    """'surfaceDisabled' emits the signal with the surface, or with no
    surface, and not the signal 'surfaceEnabled'."""
    from cutienator.QtWaylandCompositor import QWaylandSurface
    compositor, made = self._newObject()
    enabled = []  # type: List
    made.surfaceEnabled.connect(lambda *handed: enabled.append(handed))
    surface = QWaylandSurface()
    got = self._emitted(made, 'surfaceDisabled', surface)
    self.assertEqual(len(got), 1)
    self.assertIs(got[0][0], surface)
    got = self._emitted(made, 'surfaceDisabled', None)
    self.assertEqual(got, [(None,)])
    self.assertEqual(enabled, [])

  def test_updateInputMethod(self) -> None:
    """'updateInputMethod' emits the signal with a member or a join of
    members of Qt.InputMethodQuery, which reaches Qt as its number."""
    from cutienator.QtCore import Qt
    compositor, made = self._newObject()
    query = Qt.InputMethodQuery
    got = self._emitted(
        made, 'updateInputMethod',
        query.ImHints | query.ImCursorRectangle)
    self.assertEqual(len(got), 1)
    self.assertEqual(int(got[0][0]), 258)
    got = self._emitted(made, 'updateInputMethod', query.ImSurroundingText)
    self.assertEqual(int(got[0][0]), query.ImSurroundingText.value)
    #  Qt's 'ImQueryAll' is 0xffffffff: all its bits reach Qt.
    got = self._emitted(made, 'updateInputMethod', query.ImQueryAll)
    self.assertEqual(int(got[0][0]) & 0xFFFFFFFF, 0xFFFFFFFF)

  def test_tr(self) -> None:
    """'tr' translates in the context of the name of the class, as Qt's
    own meta-object of the class would."""
    from cutienator.QtCore import QCoreApplication, QTranslator
    cls = self._class()
    found = self._orSkip(lambda: cls.tr('Text input'))
    self.assertEqual(found, 'Text input')
    self.assertEqual(cls.tr('%n item(s)', None, 3), '3 item(s)')
    self.assertEqual(cls.tr('%n item(s)', 'how many', 1), '1 item(s)')
    self.assertEqual(cls.tr(None), '')
    self.assertEqual(cls.tr('Text input', None), 'Text input')
    translator = QTranslator()
    self.assertTrue(translator.load(TRANSLATIONS, len(TRANSLATIONS)))
    QCoreApplication.installTranslator(translator)
    try:
      self.assertEqual(cls.tr('Text input'), 'Tekstinput ' + self.suffix)
      #  The words 'other' tell apart a text of its own.
      self.assertEqual(
          cls.tr('Text input', 'other'), 'Andet input ' + self.suffix)
      #  Words that tell apart no text of the file: Qt takes the text
      #  without them.
      self.assertEqual(
          cls.tr('Text input', 'none such'), 'Tekstinput ' + self.suffix)
      #  Another text: no translation.
      self.assertEqual(cls.tr('Text output'), 'Text output')
    finally:
      QCoreApplication.removeTranslator(translator)
    self.assertEqual(cls.tr('Text input'), 'Text input')

  def test_refused_before_cpp(self) -> None:
    """What Qt does not take is refused in Python, before C++ is asked."""
    from cutienator.QtCore import Qt
    cls = self._class()
    with self.assertRaises(TypeException):
      cls.tr(3)
    with self.assertRaises(TypeException):
      cls.tr(b'Text input')
    with self.assertRaises(TypeException):
      cls.tr('Text input', 5)
    with self.assertRaises(TypeException):
      cls.tr('Text input', None, 1.5)
    with self.assertRaises(ValueError):
      cls.tr('Text\x00input')
    with self.assertRaises(ValueError):
      cls.tr('Text input', 'a\x00b')
    with self.assertRaises(OverflowError):
      cls.tr('Text input', None, 2 ** 31)
    with self.assertRaises(OverflowError):
      cls.tr('Text input', None, -2 ** 31 - 1)
    #  An object never made: each refusal comes before C++ is asked.
    unmade = cls.__new__(cls)
    with self.assertRaises(TypeException):
      unmade.surfaceEnabled.emit('surface')
    with self.assertRaises(TypeException):
      unmade.surfaceDisabled.emit(3)
    with self.assertRaises(TypeException):
      unmade.updateInputMethod.emit(2)
    with self.assertRaises(TypeException):
      unmade.updateInputMethod.emit(Qt.AlignmentFlag.AlignLeft)
    with self.assertRaises(TypeError):
      unmade.surfaceEnabled.emit()


class TestLedgerByHandQWaylandTextInput(_SignalsAndTr, BaseTest):
  """QWaylandTextInput, on moc's code copied into its ritual file."""

  className = 'QWaylandTextInput'
  suffix = 'v2'


class TestLedgerByHandQWaylandTextInputV3(_SignalsAndTr, BaseTest):
  """QWaylandTextInputV3, on moc's code copied into its ritual file."""

  className = 'QWaylandTextInputV3'
  suffix = 'v3'


class TestLedgerByHandQWaylandQtTextInputMethod(_SignalsAndTr, BaseTest):
  """QWaylandQtTextInputMethod, on moc's code copied into its ritual
  file."""

  className = 'QWaylandQtTextInputMethod'
  suffix = 'qt'
