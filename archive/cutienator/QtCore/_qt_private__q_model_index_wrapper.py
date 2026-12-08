"""
QtPrivate::QModelIndexWrapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qabstractitemmodel_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QtPrivate::QModelIndexWrapper to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QModelIndex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']


class QModelIndexWrapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QModelIndexWrapper: a plain Python object
  standing in front of one C++ QtPrivate::QModelIndexWrapper.

  C++ hands a QtPrivate::QModelIndexWrapper around as a copy, so every C++
  QtPrivate::QModelIndexWrapper behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::QModelIndexWrapper that has a ritual and
  that Python can call so far, 2 names in all: '__eq__', '__ne__'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtPrivate::QModelIndexWrapper that Python can read are attributes, 1 in
  all: 'index'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QModelIndex QtPrivate::QModelIndexWrapper::operator QModelIndex()
    const': an operator Python has no name for.
  - Qt's 'bool operator==(const QModelIndex &l, const QModelIndexWrapper
    &r)': takes in Python what 'bool operator==(const QModelIndexWrapper &l,
    const QModelIndex &r)' takes.
  - Qt's 'bool operator!=(const QModelIndex &l, const QModelIndexWrapper
    &r)': takes in Python what 'bool operator!=(const QModelIndexWrapper &l,
    const QModelIndex &r)' takes.
  - Qt's 'QtPrivate::QModelIndexWrapper::~QModelIndexWrapper()': the
    destructor: Python removes its C++ QtPrivate::QModelIndexWrapper by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QtPrivate::QModelIndexWrapper is created at the first use, not by
    'QtPrivate::QModelIndexWrapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QModelIndexWrapper back gives a copy the
    ritual made for Python, in a new cute QtPrivate::QModelIndexWrapper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QModelIndexWrapper'

  #  What C++ makes a QtPrivate::QModelIndexWrapper of, unasked, where a
  #  QtPrivate::QModelIndexWrapper is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QtPrivate::QModelIndexWrapper is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QModelIndex',)

  #  Qt's '~QtPrivate::QModelIndexWrapper()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::QModelIndexWrapper behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate18QModelIndexWrapperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QModelIndexWrapper, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex QtPrivate::QModelIndexWrapper::index'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtPrivate::QModelIndexWrapper. It keeps this
    object alive while it is held.
    """
    #  reads the data member QModelIndex QtPrivate::QModelIndexWrapper::index
    address = self.uglySide.call(
        'ritual_get_9QtPrivate18QModelIndexWrapper5index',
    )
    from . import QModelIndex
    return QModelIndex._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex
    QtPrivate::QModelIndexWrapper::index'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('index', value, QModelIndex)
    #  writes the data member QModelIndex
    #      QtPrivate::QModelIndexWrapper::index
    self.uglySide.call(
        'ritual_set_9QtPrivate18QModelIndexWrapper5index',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QModelIndexWrapper:
    """
    Gives a new QtPrivate::QModelIndexWrapper made by Qt's copy constructor:
    a C++ QtPrivate::QModelIndexWrapper of its own, which Python owns,
    holding what this one holds.
    """
    return QModelIndexWrapper(self)

  def __deepcopy__(self, memo: dict) -> QModelIndexWrapper:
    """As '__copy__': C++ copies a QtPrivate::QModelIndexWrapper whole."""
    return QModelIndexWrapper(self)

  @overload(THIS)
  def __eq__(self, r: QModelIndexWrapper) -> bool:
    """
    Calls Qt's 'bool operator==(const QModelIndexWrapper &l, const
    QModelIndexWrapper &r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qmodelindexwrapper.html#operator==

    Parameters
    ----------

    r : QModelIndexWrapper
      Passed on as a value: Qt reads the C++ QtPrivate::QModelIndexWrapper,
      which stays Python's own.
    """
    #  bool operator==(const QModelIndexWrapper &l, const QModelIndexWrapper
    #      &r)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateeqERKNS_18QModelIndexWrapperES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(r),
    )

  @overload(QModelIndex)
  def __eq__(self, r: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator==(const QModelIndexWrapper &l, const
    QModelIndex &r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qmodelindexwrapper.html#operator==

    Parameters
    ----------

    r : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator==(const QModelIndexWrapper &l, const QModelIndex &r)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivateeqERKNS_18QModelIndexWrapperERK11QModelIndex',
        CuteMixin._valueOf(self), CuteMixin._valueOf(r),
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
  def __ne__(self, r: QModelIndexWrapper) -> bool:
    """
    Calls Qt's 'bool operator!=(const QModelIndexWrapper &l, const
    QModelIndexWrapper &r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qmodelindexwrapper.html#operator!=

    Parameters
    ----------

    r : QModelIndexWrapper
      Passed on as a value: Qt reads the C++ QtPrivate::QModelIndexWrapper,
      which stays Python's own.
    """
    #  bool operator!=(const QModelIndexWrapper &l, const QModelIndexWrapper
    #      &r)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivateneERKNS_18QModelIndexWrapperES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(r),
    )

  @overload(QModelIndex)
  def __ne__(self, r: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator!=(const QModelIndexWrapper &l, const
    QModelIndex &r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qmodelindexwrapper.html#operator!=

    Parameters
    ----------

    r : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator!=(const QModelIndexWrapper &l, const QModelIndex &r)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivateneERKNS_18QModelIndexWrapperERK11QModelIndex',
        CuteMixin._valueOf(self), CuteMixin._valueOf(r),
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

  @overload(QModelIndex)
  def __init__(self, i: QModelIndex) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QModelIndexWrapper::QModelIndexWrapper(const QModelIndex
    &i)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qmodelindexwrapper.html

    Parameters
    ----------

    i : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  QtPrivate::QModelIndexWrapper::QModelIndexWrapper(const QModelIndex
    #      &i)
    self._noteCreation(QModelIndexWrapper, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivate18QModelIndexWrapperC1ERK11QModelIndex',
        self._valueOf(i),
    ))

  @overload(THIS)
  def __init__(self, other: QModelIndexWrapper) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QModelIndexWrapper::QModelIndexWrapper(const
    QtPrivate::QModelIndexWrapper &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qmodelindexwrapper.html

    Parameters
    ----------

    other : QModelIndexWrapper
      Passed on as a value: Qt reads the C++ QtPrivate::QModelIndexWrapper,
      which stays Python's own.
    """
    #  QtPrivate::QModelIndexWrapper::QModelIndexWrapper(const
    #      QtPrivate::QModelIndexWrapper &other)
    self._noteCreation(QModelIndexWrapper, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate18QModelIndexWrapperC1ERKS0_',
        self._valueOf(other),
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
