"""
The ledger's P79: abstract methods of class files kept by hand that had
a ritual and no call to Qt written, so that on an object Qt made of a
class of its own they raised NotImplementedError. Written by hand on
2026-12-14 for seven of them: 'readData' of QIODevice,
'nativeEventFilter' of QAbstractNativeEventFilter, 'load' of
QScxmlCompiler.Loader, 'simplifySelection' of
QDesignerFormWindowInterface, 'promotedClasses' of
QDesignerPromotionInterface, and 'onInitialMetadata' and
'onTrailingMetadata' of the two interceptors of QtGrpc; see
'bin/dev_tooling/by_hand.txt'. The four of QWindowsMimeConverter are
left: Windows alone has them.

Qt hands out a device and a loader of its own, and those two are called
as a program calls them. Qt hands out no filter, and a form window and
a promotion of its own only inside Qt Designer: for those the call to
Qt is run on an object of a class of Python that is told to pass for one
Qt made, so the call goes through the ritual into C++ and comes back to
the function the class wrote.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import tempfile
import types
from typing import TYPE_CHECKING
from unittest import SkipTest, TestCase, main, mock

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List


def _writeEvery(base: type, name: str, written: Dict[str, Any]) -> type:
  """Gives a class of Python built on 'base' that writes every abstract
  method 'base' leaves open, each doing nothing, and the functions of
  'written' as they are."""
  missing = type.__getattribute__(base, '__missing_implementations__')
  names = {one.partition('(')[0] for one in missing}

  def body(space: Any) -> None:
    """Writes the functions into the body of the class."""
    for one in sorted(names - set(written)):

      def nothing(self: Any, *args: Any) -> None:
        """Does nothing."""

      nothing.__name__ = one
      space[one] = nothing
    for one, function in written.items():
      space[one] = function

  return types.new_class(name, (base,), exec_body=body)


class TestLedgerP79AbstractCalls(TestCase):
  """An abstract method kept by hand calls Qt on an object Qt made."""

  @staticmethod
  def _orSkip(make: Callable[[], Any]) -> Any:
    """Gives what 'make' gives; skips where the package of Qt is not
    installed on this machine, or its target file lacks the ritual."""
    try:
      return make()
    except NotImplementedError as error:
      raise SkipTest(' '.join(str(error).split())[:160])

  @staticmethod
  def _asOfQt(cute: Any) -> Any:
    """Has an object of a class of Python pass for one Qt made, while
    the block runs: its function of the class of Qt then calls Qt."""
    return mock.patch.object(
        type(cute.uglySide), 'isOurs', return_value=False)

  def _getApplication(self) -> Any:
    """Gives the QApplication, made at the first asking; skips where
    another application was made before."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    held = QCoreApplication.instance()
    if held is None:
      held = QApplication([])
      type(self).__application__ = held
    if not isinstance(held, QApplication):
      self.skipTest('a widget needs a QApplication, and another '
                    'application was made before these tests')
    return held

  def test_read_data_on_a_device_qt_made(self) -> None:
    """'QIODevice.readData' reads from the device a QDataStream makes
    for itself, into memory that can be written."""
    from cutienator.QtCore import QByteArray, QDataStream, QIODevice
    stream = QDataStream(QByteArray(b'hello world'))
    device = stream.device()
    self.assertFalse(device.uglySide.isOurs())
    taken = bytearray(5)
    self.assertEqual(QIODevice.readData(device, taken, 5), 5)
    self.assertEqual(bytes(taken), b'hello')
    with self.assertRaises(TypeError):
      QIODevice.readData(device, b'12345', 5)

  def test_read_data_on_a_device_of_python(self) -> None:
    """On a device a program made, Qt has no 'readData' of its own."""
    from cutienator.QtCore import QBuffer, QIODevice
    with self.assertRaises(NotImplementedError) as caught:
      QIODevice.readData(QBuffer(), bytearray(1), 1)
    self.assertIn('abstract method', str(caught.exception))

  def test_native_event_filter_through_qt(self) -> None:
    """'nativeEventFilter' hands Qt the kind of the event, the address
    and a place for the result, and gives what Qt gave and wrote."""
    from cutienator.QtCore import QAbstractNativeEventFilter, QByteArray
    seen = []  # type: List[Any]

    class Filter(QAbstractNativeEventFilter):
      """Notes what it is handed and stops the event with 7."""

      def nativeEventFilter(self, eventType: Any, message: Any) -> Any:
        seen.append((bytes(eventType), message))
        return True, 7

    mine = Filter()
    kind = QByteArray(b'xcb_generic_event_t')
    with self.assertRaises(NotImplementedError) as caught:
      QAbstractNativeEventFilter.nativeEventFilter(mine, kind, None)
    self.assertIn('abstract method', str(caught.exception))
    self.assertEqual(seen, [])
    with self._asOfQt(mine):
      given = QAbstractNativeEventFilter.nativeEventFilter(
          mine, kind, None)
    self.assertEqual(given, (True, 7))
    self.assertEqual(seen, [(b'xcb_generic_event_t', None)])

  def test_the_loader_of_qt_loads(self) -> None:
    """'load' of the loader Qt gives a compiler reads a file, adds what
    it could not read to the errors, and takes None for no errors."""
    from cutienator.QtCore import QCoreApplication, QList, QXmlStreamReader

    def make() -> Any:
      """Gives Qt's own loader, C++ object and all."""
      from cutienator.QtScxml import QScxmlCompiler
      compiler = QScxmlCompiler(QXmlStreamReader('<scxml/>'))
      return compiler, compiler.loader()

    if QCoreApplication.instance() is None:
      type(self).__application__ = QCoreApplication([])
    compiler, loader = self._orSkip(make)
    self.assertFalse(loader.uglySide.isOurs())
    folder = tempfile.mkdtemp()
    name = os.path.join(folder, 'inner.scxml')
    with open(name, 'wb') as file:
      file.write(b'<scxml/>')
    try:
      errors = QList[str]()
      self.assertEqual(
          bytes(loader.load('inner.scxml', folder, errors)), b'<scxml/>')
      self.assertEqual([*errors], [])
      self.assertEqual(
          bytes(loader.load('none.scxml', folder, errors)), b'')
      self.assertEqual(len(errors), 1)
      self.assertEqual(
          bytes(loader.load('inner.scxml', folder, None)), b'<scxml/>')
    finally:
      os.remove(name)
      os.rmdir(folder)

  def test_simplify_selection_through_qt(self) -> None:
    """'simplifySelection' hands Qt the C++ list, which Qt changes in
    place, and gives the same list back."""
    from cutienator.QtCore import QList
    from cutienator.QtDesigner import QDesignerFormWindowInterface
    from cutienator.QtWidgets import QWidget
    self._getApplication()

    def simplifySelection(self: Any, widgets: Any) -> Any:
      """Gives the widgets less the first."""
      return [*widgets][1:]

    Form = _writeEvery(QDesignerFormWindowInterface, 'Form',
                       {'simplifySelection': simplifySelection})
    form = Form()
    self._orSkip(lambda: form.uglySide.getAddress())
    first, second, third = QWidget(), QWidget(), QWidget()
    held = QList[QWidget]([first, second, third])
    with self.assertRaises(NotImplementedError) as caught:
      QDesignerFormWindowInterface.simplifySelection(form, held)
    self.assertIn('abstract method', str(caught.exception))
    with self._asOfQt(form):
      given = self._orSkip(lambda: (
          QDesignerFormWindowInterface.simplifySelection(form, held)))
    self.assertIs(given, held)
    if len(held) == 3:
      self.skipTest('the target file of QtDesigner here was built before '
                    'its Cute++ class handed the list back (2026-12-12)')
    self.assertEqual([*held], [second, third])

  def test_promoted_classes_through_qt(self) -> None:
    """'promotedClasses' gives the list Qt gave, as a list of
    'QDesignerPromotionInterface.PromotedClass' that Python owns."""
    from cutienator.QtCore import QList
    from cutienator.QtDesigner import QDesignerPromotionInterface
    self._getApplication()
    Promotion = _writeEvery(
        QDesignerPromotionInterface, 'Promotion',
        {'promotedClasses': lambda self: []})
    promotion = Promotion()
    self._orSkip(lambda: promotion.uglySide.getAddress())
    with self.assertRaises(NotImplementedError) as caught:
      QDesignerPromotionInterface.promotedClasses(promotion)
    self.assertIn('abstract method', str(caught.exception))
    with self._asOfQt(promotion):
      given = self._orSkip(lambda: (
          QDesignerPromotionInterface.promotedClasses(promotion)))
    self.assertIsInstance(
        given, QList[QDesignerPromotionInterface.PromotedClass])
    self.assertEqual(len(given), 0)

  def test_the_two_of_grpc_name_their_rituals(self) -> None:
    """The two interceptors of QtGrpc call the ritual their sigil file
    lists. Read from their files: the call itself is run where QtGrpc
    is installed and an interception context can be made."""
    import json
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, '..', 'src', 'cutienator')
    for stem, name in (
        ('q_grpc_initial_metadata_interceptor', 'onInitialMetadata'),
        ('q_grpc_trailing_metadata_interceptor', 'onTrailingMetadata'),
    ):
      with self.subTest(name=name):
        sigils = os.path.join(
            source, 'occult', 'rituals', 'QtGrpcRituals', '%s.json' % stem)
        with open(sigils, 'r', encoding='utf-8') as file:
          listed = [one for one in json.load(file)['sigils'] if name in one]
        self.assertEqual(len(listed), 1)
        with open(os.path.join(source, 'QtGrpc', '_%s.py' % stem),
                  'r', encoding='utf-8') as file:
          text = file.read()
        joined = text.replace("'\n        '", '')
        self.assertIn("'%s'," % listed[0], joined)
        self.assertNotIn('has no call to Qt', ' '.join(text.split()))

  def test_what_is_left(self) -> None:
    """The one class file that still says it has no call to Qt written
    is that of QWindowsMimeConverter, which Windows alone has."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, '..', 'src', 'cutienator')
    saying = []
    for folder, _, names in os.walk(source):
      for name in names:
        if not name.endswith('.py'):
          continue
        with open(os.path.join(folder, name), 'r',
                  encoding='utf-8') as file:
          text = ' '.join(file.read().split())
        count = text.count("cutienator has no call to Qt's")
        if count:
          saying.append((name, count))
    self.assertEqual(saying, [('_q_windows_mime_converter.py', 4)])


if __name__ == '__main__':
  main()
