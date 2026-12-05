"""
QtPrivate::MetaAndDataEntries binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtPrivate::MetaAndDataEntries to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QtPrivate


class MetaAndDataEntries(QtPrivate.DataEntries):
  """
  The cute side of Qt's QtPrivate::MetaAndDataEntries: a plain Python object
  standing in front of one C++ QtPrivate::MetaAndDataEntries.

  It is built on the cute 'QtPrivate::DataEntries', as Qt's
  QtPrivate::MetaAndDataEntries is built on Qt's QtPrivate::DataEntries, and
  has everything that class has.

  C++ hands a QtPrivate::MetaAndDataEntries around as a copy, so every C++
  QtPrivate::MetaAndDataEntries behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtPrivate::MetaAndDataEntries yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QtPrivate::MetaAndDataEntries that Python can read are attributes, 2 in
  all: 'roles', 'size'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::MetaAndDataEntries::~MetaAndDataEntries()': the
    destructor: Python removes its C++ QtPrivate::MetaAndDataEntries by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QtPrivate::MetaAndDataEntries is created at the first use, not by
    'QtPrivate::MetaAndDataEntries(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::MetaAndDataEntries back gives a copy the
    ritual made for Python, in a new cute QtPrivate::MetaAndDataEntries.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::MetaAndDataEntries'

  #  Qt's '~QtPrivate::MetaAndDataEntries()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::MetaAndDataEntries behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate18MetaAndDataEntriesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::MetaAndDataEntries, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  roles = Field()
  size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @roles.GET
  def _getRoles(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QtPrivate::MetaAndDataEntries::roles'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtPrivate::MetaAndDataEntries. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<int> QtPrivate::MetaAndDataEntries::roles
    address = self.uglySide.call(
        'ritual_get_9QtPrivate18MetaAndDataEntries5roles',
    )
    return QList[int]._cuteInside(address, self)

  @size.GET
  def _getSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QtPrivate::MetaAndDataEntries::size' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QtPrivate::MetaAndDataEntries. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSize QtPrivate::MetaAndDataEntries::size
    address = self.uglySide.call(
        'ritual_get_9QtPrivate18MetaAndDataEntries4size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @roles.SET
  def _setRoles(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QtPrivate::MetaAndDataEntries::roles'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('roles', value, QList[int])
    #  writes the data member QList<int> QtPrivate::MetaAndDataEntries::roles
    self.uglySide.call(
        'ritual_set_9QtPrivate18MetaAndDataEntries5roles',
        self._valueOf(value),
    )

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QtPrivate::MetaAndDataEntries::size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('size', value, QSize)
    #  writes the data member QSize QtPrivate::MetaAndDataEntries::size
    self.uglySide.call(
        'ritual_set_9QtPrivate18MetaAndDataEntries4size',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MetaAndDataEntries:
    """
    Gives a new QtPrivate::MetaAndDataEntries made by Qt's copy constructor:
    a C++ QtPrivate::MetaAndDataEntries of its own, which Python owns,
    holding what this one holds.
    """
    return MetaAndDataEntries(self)

  def __deepcopy__(self, memo: dict) -> MetaAndDataEntries:
    """As '__copy__': C++ copies a QtPrivate::MetaAndDataEntries whole."""
    return MetaAndDataEntries(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::MetaAndDataEntries::MetaAndDataEntries()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-metaanddataentries.html
    """
    #  QtPrivate::MetaAndDataEntries::MetaAndDataEntries()
    self._noteCreation(MetaAndDataEntries, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN9QtPrivate18MetaAndDataEntriesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: MetaAndDataEntries) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::MetaAndDataEntries::MetaAndDataEntries(const
    QtPrivate::MetaAndDataEntries &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-metaanddataentries.html

    Parameters
    ----------

    other : MetaAndDataEntries
      Passed on as a value: Qt reads the C++ QtPrivate::MetaAndDataEntries,
      which stays Python's own.
    """
    #  QtPrivate::MetaAndDataEntries::MetaAndDataEntries(const
    #      QtPrivate::MetaAndDataEntries &other)
    self._noteCreation(MetaAndDataEntries, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN9QtPrivate18MetaAndDataEntriesC1ERKS0_',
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
