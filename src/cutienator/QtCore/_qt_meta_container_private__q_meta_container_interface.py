"""
QtMetaContainerPrivate::QMetaContainerInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetacontainer.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QtMetaContainerPrivate


class QMetaContainerInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMetaContainerPrivate::QMetaContainerInterface: a
  plain Python object standing in front of one C++
  QtMetaContainerPrivate::QMetaContainerInterface.

  C++ hands a QtMetaContainerPrivate::QMetaContainerInterface around as a
  copy, so every C++ QtMetaContainerPrivate::QMetaContainerInterface behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMetaContainerPrivate::QMetaContainerInterface yet. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QtMetaContainerPrivate::QMetaContainerInterface that Python can read
  are attributes, 2 in all: 'revision', 'iteratorCapabilities'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::QMetaContainerInterface::
    ~QMetaContainerInterface()': the destructor: Python removes its C++
    QtMetaContainerPrivate::QMetaContainerInterface by it, and has no other
    use for it.
  - Qt's 'reads the data member SizeFn
    QtMetaContainerPrivate::QMetaContainerInterface::sizeFn': gives a type
    Python has no way to take yet.
  - Qt's 'reads the data member ClearFn
    QtMetaContainerPrivate::QMetaContainerInterface::clearFn': gives a type
    Python has no way to take yet.
  - Qt's 'reads the data member CreateIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::createIteratorFn': gives
    a type Python has no way to take yet.
  - Qt's 'reads the data member DestroyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::destroyIteratorFn':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member CompareIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::compareIteratorFn':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member CopyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::copyIteratorFn': gives a
    type Python has no way to take yet.
  - Qt's 'reads the data member AdvanceIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::advanceIteratorFn':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member DiffIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::diffIteratorFn': gives a
    type Python has no way to take yet.
  - Qt's 'reads the data member CreateConstIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::createConstIteratorFn':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member DestroyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::destroyConstIteratorFn':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member CompareIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::compareConstIteratorFn':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member CopyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::copyConstIteratorFn':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member AdvanceIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::advanceConstIteratorFn':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member DiffIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::diffConstIteratorFn':
    gives a type Python has no way to take yet.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QtMetaContainerPrivate::QMetaContainerInterface is created at the
    first use, not by 'QtMetaContainerPrivate::QMetaContainerInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaContainerPrivate::QMetaContainerInterface back
    gives a copy the ritual made for Python, in a new cute
    QtMetaContainerPrivate::QMetaContainerInterface.
  """

  #  The enums Qt writes inside
  #  QtMetaContainerPrivate::QMetaContainerInterface, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Position(CuteNum):
    """
    The enum 'QtMetaContainerPrivate::QMetaContainerInterface::Position' of
    Qt, with the 3 names Qt gives in it.
    """

    AtBegin = Kee[int](0)
    AtEnd = Kee[int](1)
    Unspecified = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaContainerPrivate::QMetaContainerInterface'

  #  Qt's '~QtMetaContainerPrivate::QMetaContainerInterface()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QtMetaContainerPrivate::QMetaContainerInterface behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN22QtMetaContainerPrivate23QMetaContainerInterfaceD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QtMetaContainerPrivate::QMetaContainerInterface, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  revision = Field()
  iteratorCapabilities = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @revision.GET
  def _getRevision(self) -> int:
    """
    Reads Qt's data member 'ushort
    QtMetaContainerPrivate::QMetaContainerInterface::revision'.
    """
    #  reads the data member ushort
    #      QtMetaContainerPrivate::QMetaContainerInterface::revision
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface8revis'
        'ion',
    )

  @iteratorCapabilities.GET
  def _getIteratorCapabilities(
      self,
  ) -> QtMetaContainerPrivate.IteratorCapabilities:
    """
    Reads Qt's data member 'QtMetaContainerPrivate::IteratorCapabilities
    QtMetaContainerPrivate::QMetaContainerInterface::iteratorCapabilities'.
    """
    #  reads the data member IteratorCapabilities
    #      QtMetaContainerPrivate::QMetaContainerInterface::
    #      iteratorCapabilities
    return QtMetaContainerPrivate.IteratorCapabilities(self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface20iter'
        'atorCapabilities',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @revision.SET
  def _setRevision(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort
    QtMetaContainerPrivate::QMetaContainerInterface::revision'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('revision', value, int)
    #  writes the data member ushort
    #      QtMetaContainerPrivate::QMetaContainerInterface::revision
    self.uglySide.call(
        'ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface8revis'
        'ion',
        value,
    )

  @iteratorCapabilities.SET
  def _setIteratorCapabilities(
      self,
      value: QtMetaContainerPrivate.IteratorCapabilities,
  ) -> None:
    """
    Writes Qt's data member 'QtMetaContainerPrivate::IteratorCapabilities
    QtMetaContainerPrivate::QMetaContainerInterface::iteratorCapabilities'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtMetaContainerPrivate.IteratorCapabilities):
      raise TypeException(
          'iteratorCapabilities', value, QtMetaContainerPrivate.IteratorCapabilities)
    #  writes the data member IteratorCapabilities
    #      QtMetaContainerPrivate::QMetaContainerInterface::
    #      iteratorCapabilities
    self.uglySide.call(
        'ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface20iter'
        'atorCapabilities',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaContainerInterface:
    """
    Gives a new QtMetaContainerPrivate::QMetaContainerInterface made by Qt's
    copy constructor: a C++ QtMetaContainerPrivate::QMetaContainerInterface
    of its own, which Python owns, holding what this one holds.
    """
    return QMetaContainerInterface(self)

  def __deepcopy__(self, memo: dict) -> QMetaContainerInterface:
    """As '__copy__': C++ copies a QtMetaContainerPrivate::QMetaContainerInterface whole."""
    return QMetaContainerInterface(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::QMetaContainerInterface::
    QMetaContainerInterface()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-qmetacontainerinterface.html
    """
    #  QtMetaContainerPrivate::QMetaContainerInterface::
    #      QMetaContainerInterface()
    self._noteCreation(QMetaContainerInterface, lambda: Rituals.call(
        'ritual_ZN22QtMetaContainerPrivate23QMetaContainerInterfaceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaContainerInterface) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::QMetaContainerInterface::
    QMetaContainerInterface(const
    QtMetaContainerPrivate::QMetaContainerInterface &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-qmetacontainerinterface.html

    Parameters
    ----------

    other : QMetaContainerInterface
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::QMetaContainerInterface, which stays Python's
      own.
    """
    #  QtMetaContainerPrivate::QMetaContainerInterface::
    #      QMetaContainerInterface(const
    #      QtMetaContainerPrivate::QMetaContainerInterface &other)
    self._noteCreation(QMetaContainerInterface, lambda: Rituals.call(
        'ritual_ZN22QtMetaContainerPrivate23QMetaContainerInterfaceC1ERKS0_',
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
