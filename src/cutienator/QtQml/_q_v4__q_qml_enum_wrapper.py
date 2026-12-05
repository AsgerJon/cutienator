"""
QV4::QQmlEnumWrapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypewrapper_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::QQmlEnumWrapper to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlEnumWrapper(QV4.Object):
  """
  The cute side of Qt's QV4::QQmlEnumWrapper: a plain Python object standing
  in front of one C++ QV4::QQmlEnumWrapper.

  It is built on the cute 'QV4::Object', as Qt's QV4::QQmlEnumWrapper is
  built on Qt's QV4::Object, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::QQmlEnumWrapper that has a ritual and that
  Python can call so far, 6 names in all: 'staticVTable', '__dataTest',
  'd_unchecked', 'd', 'virtualDestroy', 'virtualGet'. None can be made from
  Python: one comes out of a function of another class that gives one back.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 3 forbidden; 1 not a gap.

  What to expect
  --------------

  - The C++ QV4::QQmlEnumWrapper is created at the first use, not by
    'QV4::QQmlEnumWrapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::QQmlEnumWrapper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def staticVTable() -> Optional[QV4.VTable]:
    """
    Calls Qt's 'const QV4::VTable *QV4::QQmlEnumWrapper::staticVTable()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-qqmlenumwrapper.html#staticVTable

    Returns
    -------

    Optional[QV4.VTable]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QV4::VTable *QV4::QQmlEnumWrapper::staticVTable()
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV415QQmlEnumWrapper12staticVTableEv',
    )
    return QV4.VTable._cuteAt(address)

  @staticmethod
  @overload(WAIT['QV4.Heap.Base'])
  @overload(NoneType)
  def virtualDestroy(b: Optional[QV4.Heap.Base]) -> None:
    """
    Calls Qt's 'void QV4::QQmlEnumWrapper::virtualDestroy(QV4::Heap::Base
    *b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-qqmlenumwrapper.html#virtualDestroy

    Parameters
    ----------

    b : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::QQmlEnumWrapper::virtualDestroy(QV4::Heap::Base *b)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV415QQmlEnumWrapper14virtualDestroyEPNS_4Heap4BaseE',
        CuteMixin._addressOf(b),
    )

  @staticmethod
  @overload(QV4.Managed, WAIT['QV4.PropertyKey'], QV4.Value)
  @overload(QV4.Managed, WAIT['QV4.PropertyKey'], NoneType)
  @overload(NoneType, WAIT['QV4.PropertyKey'], QV4.Value)
  @overload(NoneType, WAIT['QV4.PropertyKey'], NoneType)
  def virtualGet(
      m: Optional[QV4.Managed],
      id: QV4.PropertyKey,
      receiver: Optional[QV4.Value],
  ) -> Tuple[int, bool]:
    """
    Calls Qt's 'ReturnedValue QV4::QQmlEnumWrapper::virtualGet(const Managed
    *m, PropertyKey id, const Value *receiver, bool *hasProperty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-qqmlenumwrapper.html#virtualGet

    Parameters
    ----------

    m : Optional[QV4.Managed]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    id : QV4.PropertyKey
      Passed on as a value: Qt reads the C++ QV4::PropertyKey, which stays
      Python's own.

    receiver : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'hasProperty'.
    """
    #  ReturnedValue QV4::QQmlEnumWrapper::virtualGet(const Managed *m,
    #      PropertyKey id, const Value *receiver, bool *hasProperty)
    hasProperty = ctypes.c_bool()
    given = Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV415QQmlEnumWrapper10virtualGetEPKNS_7ManagedENS_11Prop'
        'ertyKeyEPKNS_5ValueEPb',
        CuteMixin._addressOf(m), CuteMixin._valueOf(id),
        CuteMixin._addressOf(receiver), ctypes.addressof(hasProperty),
    )
    return given, hasProperty.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::QQmlEnumWrapper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def d_unchecked(self) -> Optional[QV4.Heap.QQmlEnumWrapper]:
    """
    Calls Qt's 'QV4::Heap::QQmlEnumWrapper
    *QV4::QQmlEnumWrapper::d_unchecked() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-qqmlenumwrapper.html#d_unchecked

    Returns
    -------

    Optional[QV4.Heap.QQmlEnumWrapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Heap::QQmlEnumWrapper *QV4::QQmlEnumWrapper::d_unchecked() const
    address = self.uglySide.call(
        'ritual_ZNK3QV415QQmlEnumWrapper11d_uncheckedEv',
    )
    return QV4.Heap.QQmlEnumWrapper._cuteAt(address)

  def d(self) -> Optional[QV4.Heap.QQmlEnumWrapper]:
    """
    Calls Qt's 'QV4::Heap::QQmlEnumWrapper *QV4::QQmlEnumWrapper::d() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-qqmlenumwrapper.html#d

    Returns
    -------

    Optional[QV4.Heap.QQmlEnumWrapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Heap::QQmlEnumWrapper *QV4::QQmlEnumWrapper::d() const
    address = self.uglySide.call('ritual_ZNK3QV415QQmlEnumWrapper1dEv')
    return QV4.Heap.QQmlEnumWrapper._cuteAt(address)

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
    Calls Qt's 'void QV4::QQmlEnumWrapper::__dataTest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-qqmlenumwrapper.html#__dataTest
    """
    #  void QV4::QQmlEnumWrapper::__dataTest()
    self.uglySide.call('ritual_ZN3QV415QQmlEnumWrapper10__dataTestEv')
