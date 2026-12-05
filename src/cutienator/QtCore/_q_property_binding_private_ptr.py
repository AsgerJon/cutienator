"""
QPropertyBindingPrivatePtr binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPropertyBindingPrivatePtr(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPropertyBindingPrivatePtr: a plain Python object
  standing in front of one C++ QPropertyBindingPrivatePtr.

  C++ hands a QPropertyBindingPrivatePtr around as a copy, so every C++
  QPropertyBindingPrivatePtr behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QPropertyBindingPrivatePtr that has a ritual and
  that Python can call so far, 10 names in all: 'data', 'get', 'constData',
  'take', 'destroyAndFreeMemory', 'reset', '__bool__', 'swap', '__eq__',
  '__ne__'. It can be made from Python, in 3 ways; see '__init__'. The data
  members of Qt's QPropertyBindingPrivatePtr that Python can read are
  attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'T &QPropertyBindingPrivatePtr::operator*() const': an operator
    Python has no name for.
  - Qt's 'T *QPropertyBindingPrivatePtr::operator->()': an operator Python
    has no name for.
  - Qt's 'T *QPropertyBindingPrivatePtr::operator->() const': an operator
    Python has no name for.
  - Qt's 'T *QPropertyBindingPrivatePtr::operator QtPrivate::RefCounted *()':
    an operator Python has no name for.
  - Qt's 'const T *QPropertyBindingPrivatePtr::operator const
    QtPrivate::RefCounted *() const': an operator Python has no name for.
  - Qt's 'QPropertyBindingPrivatePtr::~QPropertyBindingPrivatePtr()': the
    destructor: Python removes its C++ QPropertyBindingPrivatePtr by it, and
    has no other use for it.
  - Qt's 'QPropertyBindingPrivatePtr
    &QPropertyBindingPrivatePtr::operator=(const QPropertyBindingPrivatePtr
    &o)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QPropertyBindingPrivatePtr &QPropertyBindingPrivatePtr::operator=(T
    *o)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QPropertyBindingPrivatePtr::QPropertyBindingPrivatePtr(
    QPropertyBindingPrivatePtr &&o)': takes a type Python has no way to hand
    over yet.
  - Qt's 'QPropertyBindingPrivatePtr
    &QPropertyBindingPrivatePtr::operator=(QPropertyBindingPrivatePtr
    &&other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'bool QPropertyBindingPrivatePtr::operator!() const': an operator
    Python has no name for.
  - Qt's 'bool operator==(const QPropertyBindingPrivatePtr &lhs, T *const
    &rhs)': names 'QPropertyBindingPrivatePtr::T *const', which has no cute
    class yet.
  - Qt's 'bool operator!=(const QPropertyBindingPrivatePtr &lhs, T *const
    &rhs)': names 'QPropertyBindingPrivatePtr::T *const', which has no cute
    class yet.
  - Qt's 'bool operator==(T *const &lhs, const QPropertyBindingPrivatePtr
    &rhs)': names 'QPropertyBindingPrivatePtr::T *const', which has no cute
    class yet.
  - Qt's 'bool operator!=(T *const &lhs, const QPropertyBindingPrivatePtr
    &rhs)': names 'QPropertyBindingPrivatePtr::T *const', which has no cute
    class yet.
  - Qt's 'bool operator==(const QPropertyBindingPrivatePtr &lhs, const
    std::nullptr_t &rhs)': an operator Python has no name for.
  - Qt's 'bool operator!=(const QPropertyBindingPrivatePtr &lhs, const
    std::nullptr_t &rhs)': an operator Python has no name for.
  - Qt's 'bool operator==(const std::nullptr_t &lhs, const
    QPropertyBindingPrivatePtr &rhs)': an operator Python has no name for.
  - Qt's 'bool operator!=(const std::nullptr_t &lhs, const
    QPropertyBindingPrivatePtr &rhs)': an operator Python has no name for.

  What to expect
  --------------

  - The C++ QPropertyBindingPrivatePtr is created at the first use, not by
    'QPropertyBindingPrivatePtr(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPropertyBindingPrivatePtr back gives a copy the
    ritual made for Python, in a new cute QPropertyBindingPrivatePtr.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyBindingPrivatePtr'

  #  Qt's '~QPropertyBindingPrivatePtr()'. Naming it makes this a value
  #  class: Python owns every C++ QPropertyBindingPrivatePtr behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QPropertyBindingPrivatePtrD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPropertyBindingPrivatePtr, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QtPrivate.RefCounted]:
    """
    Reads Qt's data member 'QtPrivate::RefCounted *
    QPropertyBindingPrivatePtr::d'.
    """
    #  reads the data member QtPrivate::RefCounted *
    #      QPropertyBindingPrivatePtr::d
    address = self.uglySide.call('ritual_get_26QPropertyBindingPrivatePtr1d')
    return QtPrivate.RefCounted._cuteAt(address)

  def data(self) -> Optional[QtPrivate.RefCounted]:
    """
    Calls Qt's 'T *QPropertyBindingPrivatePtr::data() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html#data

    Returns
    -------

    Optional[QtPrivate.RefCounted]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  T *QPropertyBindingPrivatePtr::data() const
    address = self.uglySide.call(
        'ritual_ZNK26QPropertyBindingPrivatePtr4dataEv',
    )
    return QtPrivate.RefCounted._cuteAt(address)

  def get(self) -> Optional[QtPrivate.RefCounted]:
    """
    Calls Qt's 'T *QPropertyBindingPrivatePtr::get() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html#get

    Returns
    -------

    Optional[QtPrivate.RefCounted]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  T *QPropertyBindingPrivatePtr::get() const
    address = self.uglySide.call(
        'ritual_ZNK26QPropertyBindingPrivatePtr3getEv',
    )
    return QtPrivate.RefCounted._cuteAt(address)

  def constData(self) -> Optional[QtPrivate.RefCounted]:
    """
    Calls Qt's 'const T *QPropertyBindingPrivatePtr::constData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html#constData

    Returns
    -------

    Optional[QtPrivate.RefCounted]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const T *QPropertyBindingPrivatePtr::constData() const
    address = self.uglySide.call(
        'ritual_ZNK26QPropertyBindingPrivatePtr9constDataEv',
    )
    return QtPrivate.RefCounted._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QtPrivate.RefCounted) -> None:
    """
    Writes Qt's data member 'QtPrivate::RefCounted *
    QPropertyBindingPrivatePtr::d'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.RefCounted, NoneType)):
      raise TypeException('d', value, QtPrivate.RefCounted, NoneType)
    #  writes the data member QtPrivate::RefCounted *
    #      QPropertyBindingPrivatePtr::d
    self.uglySide.call(
        'ritual_set_26QPropertyBindingPrivatePtr1d', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPropertyBindingPrivatePtr:
    """
    Gives a new QPropertyBindingPrivatePtr made by Qt's copy constructor: a
    C++ QPropertyBindingPrivatePtr of its own, which Python owns, holding
    what this one holds.
    """
    return QPropertyBindingPrivatePtr(self)

  def __deepcopy__(self, memo: dict) -> QPropertyBindingPrivatePtr:
    """As '__copy__': C++ copies a QPropertyBindingPrivatePtr whole."""
    return QPropertyBindingPrivatePtr(self)

  def __bool__(self) -> bool:
    """
    Calls Qt's 'bool QPropertyBindingPrivatePtr::operator bool() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html#operator bool
    """
    #  bool QPropertyBindingPrivatePtr::operator bool() const
    return self.uglySide.call('ritual_ZNK26QPropertyBindingPrivatePtrcvbEv')

  @overload(THIS)
  def __eq__(self, rhs: QPropertyBindingPrivatePtr) -> bool:
    """
    Calls Qt's 'bool operator==(const QPropertyBindingPrivatePtr &lhs, const
    QPropertyBindingPrivatePtr &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html#operator==

    Parameters
    ----------

    rhs : QPropertyBindingPrivatePtr
      Passed on as a value: Qt reads the C++ QPropertyBindingPrivatePtr,
      which stays Python's own.
    """
    #  bool operator==(const QPropertyBindingPrivatePtr &lhs, const
    #      QPropertyBindingPrivatePtr &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK26QPropertyBindingPrivatePtrS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QPropertyBindingPrivatePtr) -> bool:
    """
    Calls Qt's 'bool operator!=(const QPropertyBindingPrivatePtr &lhs, const
    QPropertyBindingPrivatePtr &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html#operator!=

    Parameters
    ----------

    rhs : QPropertyBindingPrivatePtr
      Passed on as a value: Qt reads the C++ QPropertyBindingPrivatePtr,
      which stays Python's own.
    """
    #  bool operator!=(const QPropertyBindingPrivatePtr &lhs, const
    #      QPropertyBindingPrivatePtr &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK26QPropertyBindingPrivatePtrS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyBindingPrivatePtr::QPropertyBindingPrivatePtr()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html
    """
    #  QPropertyBindingPrivatePtr::QPropertyBindingPrivatePtr()
    self._noteCreation(QPropertyBindingPrivatePtr, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QPropertyBindingPrivatePtrC1Ev',
    ))

  @overload(THIS)
  def __init__(self, o: QPropertyBindingPrivatePtr) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyBindingPrivatePtr::QPropertyBindingPrivatePtr(const
    QPropertyBindingPrivatePtr &o)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html

    Parameters
    ----------

    o : QPropertyBindingPrivatePtr
      Passed on as a value: Qt reads the C++ QPropertyBindingPrivatePtr,
      which stays Python's own.
    """
    #  QPropertyBindingPrivatePtr::QPropertyBindingPrivatePtr(const
    #      QPropertyBindingPrivatePtr &o)
    self._noteCreation(QPropertyBindingPrivatePtr, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QPropertyBindingPrivatePtrC1ERKS_',
        self._valueOf(o),
    ))

  @overload(int)
  @overload(NoneType)
  def __init__(self, data: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyBindingPrivatePtr::QPropertyBindingPrivatePtr(T *data)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html

    Parameters
    ----------

    data : Optional[int]
      The address of a 'QPropertyBindingPrivatePtr::T', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  QPropertyBindingPrivatePtr::QPropertyBindingPrivatePtr(T *data)
    self._noteCreation(QPropertyBindingPrivatePtr, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN26QPropertyBindingPrivatePtrC1EPN9QtPrivate10RefCountedE',
        data,
    ))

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

  def take(self) -> Optional[QtPrivate.RefCounted]:
    """
    Calls Qt's 'T *QPropertyBindingPrivatePtr::take()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html#take

    Returns
    -------

    Optional[QtPrivate.RefCounted]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  T *QPropertyBindingPrivatePtr::take()
    address = self.uglySide.call(
        'ritual_ZN26QPropertyBindingPrivatePtr4takeEv',
    )
    return QtPrivate.RefCounted._cuteAt(address)

  def destroyAndFreeMemory(self) -> None:
    """
    Calls Qt's 'void QPropertyBindingPrivatePtr::destroyAndFreeMemory()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html
    """
    #  void QPropertyBindingPrivatePtr::destroyAndFreeMemory()
    self.uglySide.call(
        'ritual_ZN26QPropertyBindingPrivatePtr20destroyAndFreeMemoryEv',
    )

  @overload()
  @overload(int)
  @overload(NoneType)
  def reset(self, ptr: Optional[int] = None) -> None:
    """
    Calls Qt's 'void QPropertyBindingPrivatePtr::reset(T *ptr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html#reset

    Parameters
    ----------

    ptr : Optional[int]
      The address of a 'QPropertyBindingPrivatePtr::T', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address. May be left out, as in Qt: it is then None.
    """
    #  void QPropertyBindingPrivatePtr::reset(T *ptr)
    self.uglySide.call(
        'ritual_ZN26QPropertyBindingPrivatePtr5resetEPN9QtPrivate10RefCount'
        'edE',
        ptr,
    )

  @overload(THIS)
  def swap(self, other: QPropertyBindingPrivatePtr) -> None:
    """
    Calls Qt's 'void
    QPropertyBindingPrivatePtr::swap(QPropertyBindingPrivatePtr &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingprivateptr.html#swap

    Parameters
    ----------

    other : QPropertyBindingPrivatePtr
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QPropertyBindingPrivatePtr::swap(QPropertyBindingPrivatePtr
    #      &other)
    self.uglySide.call(
        'ritual_ZN26QPropertyBindingPrivatePtr4swapERS_',
        self._addressOf(other),
    )
