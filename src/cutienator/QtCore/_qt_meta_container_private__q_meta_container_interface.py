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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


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
  are attributes, 16 in all: 'revision', 'iteratorCapabilities', 'sizeFn',
  'clearFn', 'createIteratorFn', 'destroyIteratorFn', 'compareIteratorFn',
  'copyIteratorFn', 'advanceIteratorFn', 'diffIteratorFn',
  'createConstIteratorFn', 'destroyConstIteratorFn',
  'compareConstIteratorFn', 'copyConstIteratorFn', 'advanceConstIteratorFn',
  'diffConstIteratorFn'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::QMetaContainerInterface::
    ~QMetaContainerInterface()': the destructor: Python removes its C++
    QtMetaContainerPrivate::QMetaContainerInterface by it, and has no other
    use for it.
  - Qt's 'writes the data member SizeFn
    QtMetaContainerPrivate::QMetaContainerInterface::sizeFn': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member ClearFn
    QtMetaContainerPrivate::QMetaContainerInterface::clearFn': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member CreateIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::createIteratorFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member DestroyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::destroyIteratorFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member CompareIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::compareIteratorFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member CopyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::copyIteratorFn': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member AdvanceIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::advanceIteratorFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member DiffIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::diffIteratorFn': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member CreateConstIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::createConstIteratorFn':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member DestroyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::destroyConstIteratorFn':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member CompareIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::compareConstIteratorFn':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member CopyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::copyConstIteratorFn': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member AdvanceIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::advanceConstIteratorFn':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member DiffIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::diffConstIteratorFn': a
    data member of a type Python has no way to hand over yet.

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
  sizeFn = Field()
  clearFn = Field()
  createIteratorFn = Field()
  destroyIteratorFn = Field()
  compareIteratorFn = Field()
  copyIteratorFn = Field()
  advanceIteratorFn = Field()
  diffIteratorFn = Field()
  createConstIteratorFn = Field()
  destroyConstIteratorFn = Field()
  compareConstIteratorFn = Field()
  copyConstIteratorFn = Field()
  advanceConstIteratorFn = Field()
  diffConstIteratorFn = Field()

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

  @sizeFn.GET
  def _getSizeFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::SizeFn
    QtMetaContainerPrivate::QMetaContainerInterface::sizeFn'.
    """
    #  reads the data member SizeFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::sizeFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface6sizeF'
        'n',
    )

  @clearFn.GET
  def _getClearFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::ClearFn
    QtMetaContainerPrivate::QMetaContainerInterface::clearFn'.
    """
    #  reads the data member ClearFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::clearFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface7clear'
        'Fn',
    )

  @createIteratorFn.GET
  def _getCreateIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::CreateIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::createIteratorFn'.
    """
    #  reads the data member CreateIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::createIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface16crea'
        'teIteratorFn',
    )

  @destroyIteratorFn.GET
  def _getDestroyIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::DestroyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::destroyIteratorFn'.
    """
    #  reads the data member DestroyIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::destroyIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface17dest'
        'royIteratorFn',
    )

  @compareIteratorFn.GET
  def _getCompareIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::CompareIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::compareIteratorFn'.
    """
    #  reads the data member CompareIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::compareIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface17comp'
        'areIteratorFn',
    )

  @copyIteratorFn.GET
  def _getCopyIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::CopyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::copyIteratorFn'.
    """
    #  reads the data member CopyIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::copyIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface14copy'
        'IteratorFn',
    )

  @advanceIteratorFn.GET
  def _getAdvanceIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::AdvanceIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::advanceIteratorFn'.
    """
    #  reads the data member AdvanceIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::advanceIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface17adva'
        'nceIteratorFn',
    )

  @diffIteratorFn.GET
  def _getDiffIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::DiffIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::diffIteratorFn'.
    """
    #  reads the data member DiffIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::diffIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface14diff'
        'IteratorFn',
    )

  @createConstIteratorFn.GET
  def _getCreateConstIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::CreateConstIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::createConstIteratorFn'.
    """
    #  reads the data member CreateConstIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::
    #      createConstIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface21crea'
        'teConstIteratorFn',
    )

  @destroyConstIteratorFn.GET
  def _getDestroyConstIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::DestroyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::destroyConstIteratorFn'.
    """
    #  reads the data member DestroyIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::
    #      destroyConstIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface22dest'
        'royConstIteratorFn',
    )

  @compareConstIteratorFn.GET
  def _getCompareConstIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::CompareIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::compareConstIteratorFn'.
    """
    #  reads the data member CompareIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::
    #      compareConstIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface22comp'
        'areConstIteratorFn',
    )

  @copyConstIteratorFn.GET
  def _getCopyConstIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::CopyIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::copyConstIteratorFn'.
    """
    #  reads the data member CopyIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::
    #      copyConstIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface19copy'
        'ConstIteratorFn',
    )

  @advanceConstIteratorFn.GET
  def _getAdvanceConstIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::AdvanceIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::advanceConstIteratorFn'.
    """
    #  reads the data member AdvanceIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::
    #      advanceConstIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface22adva'
        'nceConstIteratorFn',
    )

  @diffConstIteratorFn.GET
  def _getDiffConstIteratorFn(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtMetaContainerPrivate::QMetaContainerInterface::DiffIteratorFn
    QtMetaContainerPrivate::QMetaContainerInterface::diffConstIteratorFn'.
    """
    #  reads the data member DiffIteratorFn
    #      QtMetaContainerPrivate::QMetaContainerInterface::
    #      diffConstIteratorFn
    return self.uglySide.call(
        'ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface19diff'
        'ConstIteratorFn',
    )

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
    self._noteCreation(QMetaContainerInterface, lambda: Rituals.callFrom(
        'QtCore',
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
    self._noteCreation(QMetaContainerInterface, lambda: Rituals.callFrom(
        'QtCore',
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
