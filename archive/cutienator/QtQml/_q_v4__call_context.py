"""
QV4::CallContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4context_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::CallContext to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CallContext(QV4.ExecutionContext):
  """
  The cute side of Qt's QV4::CallContext: a plain Python object standing in
  front of one C++ QV4::CallContext.

  It is built on the cute 'QV4::ExecutionContext', as Qt's QV4::CallContext
  is built on Qt's QV4::ExecutionContext, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::CallContext that has a ritual and that Python
  can call so far, 7 names in all: 'staticVTable', '__dataTest',
  'd_unchecked', 'd', 'defaultInternalClass', 'argc', 'args'. None can be
  made from Python: one comes out of a function of another class that gives
  one back.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 3 forbidden; 1 not a gap.

  What to expect
  --------------

  - The C++ QV4::CallContext is created at the first use, not by
    'QV4::CallContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::CallContext.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def staticVTable() -> Optional[QV4.VTable]:
    """
    Calls Qt's 'const QV4::VTable *QV4::CallContext::staticVTable()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-callcontext.html#staticVTable

    Returns
    -------

    Optional[QV4.VTable]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QV4::VTable *QV4::CallContext::staticVTable()
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV411CallContext12staticVTableEv',
    )
    return QV4.VTable._cuteAt(address)

  @staticmethod
  @overload(WAIT['QV4.EngineBase'])
  @overload(NoneType)
  def defaultInternalClass(
      e: Optional[QV4.EngineBase],
  ) -> Optional[QV4.Heap.InternalClass]:
    """
    Calls Qt's 'Heap::InternalClass
    *QV4::CallContext::defaultInternalClass(QV4::EngineBase *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-callcontext.html#defaultInternalClass

    Parameters
    ----------

    e : Optional[QV4.EngineBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QV4.Heap.InternalClass]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::InternalClass
    #      *QV4::CallContext::defaultInternalClass(QV4::EngineBase *e)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV411CallContext20defaultInternalClassEPNS_10EngineBaseE',
        CuteMixin._addressOf(e),
    )
    return QV4.Heap.InternalClass._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CallContext'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def d_unchecked(self) -> Optional[QV4.Heap.CallContext]:
    """
    Calls Qt's 'QV4::Heap::CallContext *QV4::CallContext::d_unchecked()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-callcontext.html#d_unchecked

    Returns
    -------

    Optional[QV4.Heap.CallContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Heap::CallContext *QV4::CallContext::d_unchecked() const
    address = self.uglySide.call(
        'ritual_ZNK3QV411CallContext11d_uncheckedEv',
    )
    return QV4.Heap.CallContext._cuteAt(address)

  def d(self) -> Optional[QV4.Heap.CallContext]:
    """
    Calls Qt's 'QV4::Heap::CallContext *QV4::CallContext::d() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-callcontext.html#d

    Returns
    -------

    Optional[QV4.Heap.CallContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Heap::CallContext *QV4::CallContext::d() const
    address = self.uglySide.call('ritual_ZNK3QV411CallContext1dEv')
    return QV4.Heap.CallContext._cuteAt(address)

  def argc(self) -> int:
    """
    Calls Qt's 'int QV4::CallContext::argc() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-callcontext.html#argc
    """
    #  int QV4::CallContext::argc() const
    return self.uglySide.call('ritual_ZNK3QV411CallContext4argcEv')

  def args(self) -> Optional[QV4.Value]:
    """
    Calls Qt's 'const Value *QV4::CallContext::args() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-callcontext.html#args

    Returns
    -------

    Optional[QV4.Value]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Value *QV4::CallContext::args() const
    address = self.uglySide.call('ritual_ZNK3QV411CallContext4argsEv')
    return QV4.Value._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __dataTest(self) -> None:
    """
    Calls Qt's 'void QV4::CallContext::__dataTest()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-callcontext.html#__dataTest
    """
    #  void QV4::CallContext::__dataTest()
    self.uglySide.call('ritual_ZN3QV411CallContext10__dataTestEv')
