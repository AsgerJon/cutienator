"""
Qt3DCore::QBufferUpdate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qbuffer_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means Qt3DCore::QBufferUpdate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QBufferUpdate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QBufferUpdate: a plain Python object
  standing in front of one C++ Qt3DCore::QBufferUpdate.

  C++ hands a Qt3DCore::QBufferUpdate around as a copy, so every C++
  Qt3DCore::QBufferUpdate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::QBufferUpdate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DCore::QBufferUpdate that Python can read are attributes, 2 in all:
  'offset', 'data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QBufferUpdate::~QBufferUpdate()': the destructor: Python
    removes its C++ Qt3DCore::QBufferUpdate by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DCore::QBufferUpdate is created at the first use, not by
    'Qt3DCore::QBufferUpdate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QBufferUpdate back gives a copy the ritual
    made for Python, in a new cute Qt3DCore::QBufferUpdate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QBufferUpdate'

  #  Qt's '~Qt3DCore::QBufferUpdate()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DCore::QBufferUpdate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore13QBufferUpdateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QBufferUpdate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  offset = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype Qt3DCore::QBufferUpdate::offset'.
    """
    #  reads the data member qsizetype Qt3DCore::QBufferUpdate::offset
    return self.uglySide.call('ritual_get_8Qt3DCore13QBufferUpdate6offset')

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray Qt3DCore::QBufferUpdate::data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QBufferUpdate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray Qt3DCore::QBufferUpdate::data
    address = self.uglySide.call('ritual_get_8Qt3DCore13QBufferUpdate4data')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype Qt3DCore::QBufferUpdate::offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member qsizetype Qt3DCore::QBufferUpdate::offset
    self.uglySide.call('ritual_set_8Qt3DCore13QBufferUpdate6offset', value)

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray Qt3DCore::QBufferUpdate::data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray Qt3DCore::QBufferUpdate::data
    self.uglySide.call(
        'ritual_set_8Qt3DCore13QBufferUpdate4data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBufferUpdate:
    """
    Gives a new Qt3DCore::QBufferUpdate made by Qt's copy constructor: a C++
    Qt3DCore::QBufferUpdate of its own, which Python owns, holding what this
    one holds.
    """
    return QBufferUpdate(self)

  def __deepcopy__(self, memo: dict) -> QBufferUpdate:
    """As '__copy__': C++ copies a Qt3DCore::QBufferUpdate whole."""
    return QBufferUpdate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QBufferUpdate::QBufferUpdate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qbufferupdate.html#QBufferUpdate
    """
    #  Qt3DCore::QBufferUpdate::QBufferUpdate()
    self._noteCreation(QBufferUpdate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore13QBufferUpdateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBufferUpdate) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QBufferUpdate::QBufferUpdate(const Qt3DCore::QBufferUpdate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qbufferupdate.html#QBufferUpdate

    Parameters
    ----------

    other : QBufferUpdate
      Passed on as a value: Qt reads the C++ Qt3DCore::QBufferUpdate, which
      stays Python's own.
    """
    #  Qt3DCore::QBufferUpdate::QBufferUpdate(const Qt3DCore::QBufferUpdate
    #      &other)
    self._noteCreation(QBufferUpdate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore13QBufferUpdateC1ERKS0_',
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
