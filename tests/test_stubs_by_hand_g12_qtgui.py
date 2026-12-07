"""
TestStubsByHandG12QtGui tests the stubs of QtGui written by hand on
2026-12-06 (group g12-qtgui): the callbacks of QOpenGLContext, QRhi and
QTextDocument, which take any function of Python, the pairs of
QSurfaceFormat, QAccessible and QAccessibleInterface, which give tuples,
and the colors of QColorDialogOptions, which give a ctypes array in
place. They run against the real target files. Where a check stands on
a ritual the target files here do not have yet (one written by hand on
2026-12-06), it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QApplication of the tests, made once: the accessible
  interfaces of widgets want one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


class TestStubsByHandG12QtGui(BaseTest):
  """The stubs of QtGui of group g12-qtgui, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()
    from cutienator.QtWidgets import QApplication
    if not isinstance(cls.app, QApplication):
      raise unittest.SkipTest(
          'these tests need a QApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _held(self, module: Any, name: str) -> dict:
    """The functions of Python a module holds for Qt under 'name', by
    their keys; an empty dict before the first."""
    state = vars(module).get(name, None)
    return dict() if state is None else state[0]

  def test_surface_format_version(self) -> None:
    """The version of OpenGL asked for, as a tuple."""
    from cutienator.QtGui import QSurfaceFormat
    format_ = QSurfaceFormat()
    self.assertEqual(format_.version(), (2, 0))
    format_.setVersion(4, 6)
    self.assertEqual(format_.version(), (4, 6))
    format_.setMajorVersion(3)
    self.assertEqual(format_.version(), (3, 6))
    major, minor = format_.version()
    self.assertIsInstance(major, int)
    self.assertIsInstance(minor, int)

  def test_text_boundary_helper(self) -> None:
    """The boundaries of each type at a position, as tuples; a null
    cursor is refused."""
    from cutienator.QtGui import QAccessible, QTextCursor, QTextDocument
    document = QTextDocument()
    document.setPlainText('Hello world. Second one here.')
    cursor = QTextCursor(document)
    cursor.setPosition(7)
    helper = QAccessible.qAccessibleTextBoundaryHelper
    self.assertEqual(helper(cursor, QAccessible.CharBoundary), (7, 8))
    self.assertEqual(helper(cursor, QAccessible.WordBoundary), (6, 11))
    self.assertEqual(helper(cursor, QAccessible.SentenceBoundary), (0, 13))
    self.assertEqual(
        helper(cursor, QAccessible.ParagraphBoundary), (0, 29))
    self.assertEqual(helper(cursor, QAccessible.NoBoundary), (0, 29))
    self.assertEqual(cursor.position(), 7)
    cursor.setPosition(0)
    self.assertEqual(helper(cursor, QAccessible.WordBoundary), (0, 5))
    with self.assertRaises(ValueError):
      helper(QTextCursor(), QAccessible.WordBoundary)

  def test_color_dialog_colors(self) -> None:
    """The colors of every color dialog in place: what is written
    through the array is what Qt reads, and the other way."""
    import ctypes
    from cutienator.QtGui import QColorDialogOptions
    custom = QColorDialogOptions.customColors()
    self.assertEqual(len(custom), QColorDialogOptions.customColorCount())
    self.assertEqual(len(custom), 16)
    self.assertIsInstance(custom[0], int)
    self.assertIs(custom._type_, ctypes.c_uint32)
    before = (custom[3], QColorDialogOptions.customColor(15))
    try:
      custom[3] = 0xff123456
      self.assertEqual(QColorDialogOptions.customColor(3), 0xff123456)
      QColorDialogOptions.setCustomColor(15, 0x80abcdef)
      self.assertEqual(custom[15], 0x80abcdef)
      again = QColorDialogOptions.customColors()
      self.assertEqual(ctypes.addressof(again), ctypes.addressof(custom))
    finally:
      custom[3] = before[0]
      QColorDialogOptions.setCustomColor(15, before[1])
    standard = QColorDialogOptions.standardColors()
    self.assertEqual(len(standard), 48)
    for index in range(48):
      self.assertEqual(
          standard[index], QColorDialogOptions.standardColor(index))
    with self.assertRaises(IndexError):
      standard[48]

  def test_accessible_relations(self) -> None:
    """The relations of an interface as a list of tuples: a line edit
    has the label whose buddy it is as its label, and the label labels
    the line edit."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtGui import QAccessible, QAccessibleInterface
    from cutienator.QtWidgets import QApplication
    from cutienator.QtWidgets import QLabel, QLineEdit, QWidget
    if not isinstance(QCoreApplication.instance(), QApplication):
      self.skipTest('a widget needs a QApplication, and another '
                    'application was made before these tests')
    window = QWidget()
    label = QLabel('Name', window)
    edit = QLineEdit(window)
    label.setBuddy(edit)
    interface = QAccessible.queryAccessibleInterface(edit)
    labelInterface = QAccessible.queryAccessibleInterface(label)

    def where(given: Any) -> int:
      """The address of the C++ interface behind a cute one: Qt makes
      one interface for each object, and gives it each time."""
      return given._addressOf(given)

    found = self._orSkip(lambda: interface.relations())
    self.assertIsInstance(found, list)
    self.assertEqual(len(found), 1)
    other, relation = found[0]
    self.assertIsInstance(other, QAccessibleInterface)
    self.assertEqual(where(other), where(labelInterface))
    self.assertIsInstance(relation, QAccessible.Relation)
    self.assertEqual(relation, QAccessible.Label)
    self.assertEqual(len(interface.relations(QAccessible.Label)), 1)
    self.assertEqual(interface.relations(QAccessible.Labelled), [])
    pairs = labelInterface.relations(QAccessible.Labelled)
    self.assertEqual([where(o) for o, _ in pairs], [where(interface)])
    self.assertEqual([r for _, r in pairs], [QAccessible.Labelled])
    both = labelInterface.relations(
        QAccessible.Label | QAccessible.Labelled)
    self.assertEqual(len(both), 1)
    self.assertEqual(labelInterface.relations(QAccessible.Label), [])

  def test_texture_functions(self) -> None:
    """A function Qt calls at 'destroy' of a context, held exactly as
    long as Qt keeps it."""
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtGui import _q_open_g_l_context as module
    context = QOpenGLContext()
    calls = []
    self._orSkip(lambda: context.setTextureFunctions(
        None, lambda: calls.append('first')))
    held = self._held(module, '__texture_callbacks__')
    self.assertEqual(len(held), 1)
    context.setTextureFunctions(None, lambda: calls.append('second'))
    self.assertEqual(len(held), 1)
    self.assertEqual(calls, [])
    context.destroy()
    self.assertEqual(calls, ['second'])
    self.assertEqual(len(held), 0)
    context.destroy()
    self.assertEqual(calls, ['second'])
    context.setTextureFunctions(None, None)
    context.destroy()
    self.assertEqual(calls, ['second'])

    def failing() -> None:
      """Raises inside Qt's call."""
      raise KeyError('lost')

    context.setTextureFunctions(None, failing)
    with self.assertRaises(KeyError):
      context.destroy()
    self.assertEqual(len(held), 0)
    with self.assertRaises(TypeException):
      context.setTextureFunctions(None, 5)
    with self.assertRaises(TypeError):
      context.setTextureFunctions(None, lambda one: None)
    self.assertEqual(len(held), 0)

  def test_rhi_cleanup_callbacks(self) -> None:
    """Functions Qt calls with the QRhi as it is removed, with and
    without a key, held exactly as long as Qt keeps them."""
    from cutienator.occult import Rituals
    from cutienator.QtGui import QRhi
    from cutienator.QtGui import _q_rhi as module
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    self.assertIsNotNone(rhi)
    calls = []
    self._orSkip(lambda: rhi.addCleanupCallback(
        lambda given: calls.append(('plain', given))))
    held = self._held(module, '__rhi_cleanup_callbacks__')
    key = bytearray(1)
    rhi.addCleanupCallback(key, lambda given: calls.append(('old', given)))
    self.assertEqual(len(held), 2)
    rhi.addCleanupCallback(key, lambda given: calls.append(('new', given)))
    self.assertEqual(len(held), 2)
    rhi.addCleanupCallback(77, lambda given: calls.append(('gone', given)))
    self.assertEqual(len(held), 3)
    rhi.removeCleanupCallback(77)
    self.assertEqual(len(held), 2)
    rhi.addCleanupCallback(None, lambda given: calls.append(('none', 0)))
    self.assertEqual(len(held), 3)
    self.assertEqual(calls, [])
    with self.assertRaises(TypeError):
      rhi.addCleanupCallback(memoryview(b'ab'), lambda given: None)
    with self.assertRaises(TypeError):
      rhi.addCleanupCallback(lambda: None)
    with self.assertRaises(TypeException):
      rhi.addCleanupCallback(5)
    self.assertEqual(len(held), 3)
    #  Python never removes a QRhi; C++ does, here by its destructor.
    Rituals.callFrom('QtGui', 'ritual_ZN4QRhiD1Ev', rhi._addressOf(rhi))
    names = sorted(name for name, _ in calls)
    self.assertEqual(names, ['new', 'none', 'plain'])
    for name, given in calls:
      if name != 'none':
        self.assertIs(given, rhi)
    self.assertEqual(len(held), 0)

  def test_resource_provider(self) -> None:
    """A function of Python a document asks for resources, given back
    as itself, held exactly as long as Qt keeps it."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QUrl, QVariant
    from cutienator.QtGui import QTextDocument
    from cutienator.QtGui import _q_text_document as module
    document = QTextDocument()
    self.assertIsNone(self._orSkip(lambda: document.resourceProvider()))
    asked = []

    def provider(url: QUrl) -> str:
      """Gives text for each URL."""
      asked.append(url)
      return 'text of %s' % url.toString()

    document.setResourceProvider(provider)
    held = self._held(module, '__resource_providers__')
    self.assertEqual(len(held), 1)
    self.assertIs(document.resourceProvider(), provider)
    found = document.resource(QTextDocument.StyleSheetResource, QUrl('a'))
    self.assertEqual(found.value(), 'text of a')
    self.assertIsInstance(asked[0], QUrl)
    self.assertEqual(asked[0].toString(), 'a')
    copy = document.clone()
    document.setResourceProvider(lambda url: None)
    self.assertEqual(len(held), 2)
    empty = document.resource(QTextDocument.ImageResource, QUrl('b'))
    self.assertFalse(empty.isValid())
    self.assertIs(copy.resourceProvider(), provider)
    self.assertEqual(
        copy.resource(QTextDocument.StyleSheetResource, QUrl('c')).value(),
        'text of c')
    copy.setResourceProvider(None)
    self.assertIsNone(copy.resourceProvider())
    self.assertEqual(len(held), 1)
    #  Qt's provider called through C++, as for one of C++.
    address = document.uglySide.call(
        'ritual_ZNK13QTextDocument16resourceProviderEv')
    url = QUrl('d')
    try:
      answer = QVariant._cuteOwning(Rituals.callFrom(
          'QtGui', 'ritual_cute_resource_provider_call', address,
          url._valueOf(url)))
      self.assertFalse(answer.isValid())
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QTextDocument__QTextDocument_ResourceProvider',
          address)

    def failing(url: QUrl) -> None:
      """Raises inside Qt's call."""
      raise LookupError('no %s' % url.toString())

    document.setResourceProvider(failing)
    with self.assertRaises(LookupError):
      document.resource(QTextDocument.ImageResource, QUrl('e'))
    document.setResourceProvider(None)
    self.assertEqual(len(held), 0)
    with self.assertRaises(TypeException):
      document.setResourceProvider(5)
    with self.assertRaises(TypeError):
      document.setResourceProvider(lambda: None)

  def test_default_resource_provider(self) -> None:
    """The function every document without one of its own asks."""
    from cutienator.QtCore import QUrl
    from cutienator.QtGui import QTextDocument
    from cutienator.QtGui import _q_text_document as module
    self.assertIsNone(
        self._orSkip(lambda: QTextDocument.defaultResourceProvider()))

    def provider(url: QUrl) -> bytes:
      """Gives bytes for each URL."""
      return url.toString().encode()

    QTextDocument.setDefaultResourceProvider(provider)
    try:
      self.assertIs(QTextDocument.defaultResourceProvider(), provider)
      document = QTextDocument()
      found = document.resource(QTextDocument.ImageResource, QUrl('f'))
      self.assertEqual(bytes(found.value()), b'f')
      document.setResourceProvider(lambda url: 'own')
      own = document.resource(QTextDocument.ImageResource, QUrl('g'))
      self.assertEqual(own.value(), 'own')
      document.setResourceProvider(None)
    finally:
      QTextDocument.setDefaultResourceProvider(None)
    self.assertIsNone(QTextDocument.defaultResourceProvider())
    self.assertEqual(len(self._held(module, '__resource_providers__')), 0)

  def test_provider_while_kept(self) -> None:
    """While an exception of a provider is kept, Qt asks no provider of
    Python, and the exception is raised where Python comes back, not
    lost: a document with three images asks once."""
    from cutienator.QtCore import QUrl
    from cutienator.QtGui import QTextDocument
    document = QTextDocument()
    self.assertIsNone(self._orSkip(lambda: document.resourceProvider()))
    asked = []

    def failing(url: QUrl) -> None:
      """Raises at every image."""
      asked.append(url.toString())
      raise LookupError(url.toString())

    document.setResourceProvider(failing)
    with self.assertRaises(LookupError):
      document.setHtml(
          '<img src="one.png"><img src="two.png"><img src="three.png">')
      document.size()
    self.assertEqual(len(asked), 1)
    document.setResourceProvider(None)

  def test_cleanup_key_too_large(self) -> None:
    """A key of a whole number no address of C++ can be is refused,
    where 'ctypes' would cut it to another key."""
    from cutienator.QtGui import QRhi
    from cutienator.QtGui import _q_rhi as module
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    self.assertIsNotNone(rhi)
    self._orSkip(lambda: rhi.addCleanupCallback(0, lambda given: None))
    rhi.removeCleanupCallback(0)
    held = self._held(module, '__rhi_cleanup_callbacks__')
    count = len(held)
    for key in (-1, 2 ** 64, 2 ** 65 + 5):
      with self.assertRaises(OverflowError):
        rhi.addCleanupCallback(key, lambda given: None)
    self.assertEqual(len(held), count)
    rhi.addCleanupCallback(2 ** 64 - 1, lambda given: None)
    rhi.removeCleanupCallback(2 ** 64 - 1)
    self.assertEqual(len(held), count)
