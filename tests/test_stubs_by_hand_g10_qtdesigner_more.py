"""
TestStubsByHandG10QtDesignerMore tests the stubs written by hand on
2026-12-06 in QDesignerLayoutDecorationExtension ('currentCell',
'insertWidget'), QGrpcInterceptorChain ('addImpl', 'capabilities',
'capabilitiesAt') and the constructors of QGrpcBidiStream,
QGrpcCallReply, QGrpcClientStream and QGrpcServerStream. They run
against the real target files. Where a check stands on a ritual the
target files here do not have (one written by hand on 2026-12-06, or any
of a part of Qt that is not installed here, as QtGrpc may not be), it is
skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestStubsByHandG10QtDesignerMore(BaseTest):
  """The stubs of QtDesigner and QtGrpc of the group, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  @staticmethod
  def _createInterceptors() -> Tuple[Any, Any]:
    """Gives an interceptor built on two of Qt's interceptor classes and
    one built on another."""
    from cutienator.QtGrpc import (
        QGrpcCancelInterceptor, QGrpcFinishedInterceptor,
        QGrpcStartInterceptor)

    class Guard(QGrpcStartInterceptor, QGrpcFinishedInterceptor):
      """Starts and finishes."""

      def onStart(self, context: Any, message: Any, options: Any) -> Any:
        """Lets the call go on."""
        return QGrpcStartInterceptor.Continuation.Proceed

      def onFinished(self, context: Any, status: Any) -> None:
        """Does nothing."""

    class Tap(QGrpcCancelInterceptor):
      """Cancels."""

      def onCancel(self, context: Any) -> None:
        """Does nothing."""

    return Guard(), Tap()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QDesignerLayoutDecorationExtension   # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_layout_cell_refused_before_cpp(self) -> None:
    """'insertWidget' refuses a cell that is no pair of ints of C before
    it asks for the C++ object, which this one, made by '__new__', never
    gets."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
    cls = QDesignerLayoutDecorationExtension
    extension = cls.__new__(cls)
    for cell in [(1,), (1, 2, 3), 'ab', b'ab', 5, None, {1, 2},
                 {1: 2, 3: 4}]:
      with self.assertRaises(TypeError):
        extension.insertWidget(None, cell)
    for cell in [(1.5, 2), (True, 1), (1, '2')]:
      with self.assertRaises(TypeException):
        extension.insertWidget(None, cell)
    for cell in [(2 ** 31, 0), (0, -2 ** 31 - 1)]:
      with self.assertRaises(OverflowError):
        extension.insertWidget(None, cell)
    #  A good cell reaches the C++ object. This one was made by
    #  '__new__' and never noted its creation, so CuteMixin refuses to
    #  make its C++ object, saying it 'cannot be made from Python',
    #  though the class has a constructor ritual since 2026-12-12.
    for cell in [(2 ** 31 - 1, -2 ** 31), [0, 1]]:
      with self.assertRaises(TypeError) as caught:
        extension.insertWidget(None, cell)
      self.assertIn('cannot be made from Python', str(caught.exception))
    with self.assertRaises(TypeError) as caught:
      extension.currentCell()
    self.assertIn('cannot be made from Python', str(caught.exception))

  def test_layout_left_out_for_a_class_of_python(self) -> None:
    """No function Qt calls itself stays one a class of Python cannot
    write anew: 'currentCell' and 'insertWidget' are in
    '__virtual_functions__' since 2026-12-12."""
    from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
    space = vars(QDesignerLayoutDecorationExtension)
    self.assertNotIn('__virtual_left_out__', space)
    for name in ('currentCell', 'insertWidget'):
      self.assertIn(name, space['__virtual_functions__'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QGrpcInterceptorChain  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_chain_capabilities(self) -> None:
    """What the chain does, all together and at each place; a place it
    does not have is refused."""
    from cutienator import QtGrpc
    from cutienator.QtGrpc import QGrpcInterceptorChain
    capability = QtGrpc.InterceptorCapability
    chain = self._orSkip(QGrpcInterceptorChain)
    self.assertEqual(
        self._orSkip(chain.capabilities), QtGrpc.InterceptorCapabilities(0))
    guard, tap = self._createInterceptors()
    self._orSkip(lambda: chain.add(guard))
    chain.add(tap)
    both = capability.Start | capability.Finished
    self.assertEqual(chain.capabilities(), both | capability.Cancel)
    self.assertEqual(chain.capabilitiesAt(0), both)
    self.assertEqual(chain.capabilitiesAt(1), capability.Cancel)
    for index in (2, -1):
      with self.assertRaises(IndexError):
        chain.capabilitiesAt(index)
    with self.assertRaises(OverflowError):
      chain.capabilitiesAt(2 ** 63)
    chain.clear()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The constructors of the four operations  # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
