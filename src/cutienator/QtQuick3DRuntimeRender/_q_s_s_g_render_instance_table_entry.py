"""
QSSGRenderInstanceTableEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderinstancetable_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderInstanceTableEntry to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGRenderInstanceTableEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderInstanceTableEntry: a plain Python object
  standing in front of one C++ QSSGRenderInstanceTableEntry.

  C++ hands a QSSGRenderInstanceTableEntry around as a copy, so every C++
  QSSGRenderInstanceTableEntry behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGRenderInstanceTableEntry yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRenderInstanceTableEntry that Python can read are attributes, 5 in all:
  'row0', 'row1', 'row2', 'color', 'instanceData'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderInstanceTableEntry::~QSSGRenderInstanceTableEntry()': the
    destructor: Python removes its C++ QSSGRenderInstanceTableEntry by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderInstanceTableEntry is created at the first use, not by
    'QSSGRenderInstanceTableEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderInstanceTableEntry back gives a copy the
    ritual made for Python, in a new cute QSSGRenderInstanceTableEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderInstanceTableEntry'

  #  Qt's '~QSSGRenderInstanceTableEntry()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGRenderInstanceTableEntry behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QSSGRenderInstanceTableEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderInstanceTableEntry, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  row0 = Field()
  row1 = Field()
  row2 = Field()
  color = Field()
  instanceData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @row0.GET
  def _getRow0(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D QSSGRenderInstanceTableEntry::row0' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderInstanceTableEntry. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector4D QSSGRenderInstanceTableEntry::row0
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderInstanceTableEntry4row0',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @row1.GET
  def _getRow1(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D QSSGRenderInstanceTableEntry::row1' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderInstanceTableEntry. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector4D QSSGRenderInstanceTableEntry::row1
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderInstanceTableEntry4row1',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @row2.GET
  def _getRow2(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D QSSGRenderInstanceTableEntry::row2' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderInstanceTableEntry. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector4D QSSGRenderInstanceTableEntry::row2
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderInstanceTableEntry4row2',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @color.GET
  def _getColor(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D QSSGRenderInstanceTableEntry::color' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderInstanceTableEntry. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector4D QSSGRenderInstanceTableEntry::color
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderInstanceTableEntry5color',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @instanceData.GET
  def _getInstanceData(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D
    QSSGRenderInstanceTableEntry::instanceData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderInstanceTableEntry. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector4D
    #      QSSGRenderInstanceTableEntry::instanceData
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderInstanceTableEntry12instanceData',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @row0.SET
  def _setRow0(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D QSSGRenderInstanceTableEntry::row0'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('row0', value, QVector4D)
    #  writes the data member QVector4D QSSGRenderInstanceTableEntry::row0
    self.uglySide.call(
        'ritual_set_28QSSGRenderInstanceTableEntry4row0',
        self._valueOf(value),
    )

  @row1.SET
  def _setRow1(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D QSSGRenderInstanceTableEntry::row1'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('row1', value, QVector4D)
    #  writes the data member QVector4D QSSGRenderInstanceTableEntry::row1
    self.uglySide.call(
        'ritual_set_28QSSGRenderInstanceTableEntry4row1',
        self._valueOf(value),
    )

  @row2.SET
  def _setRow2(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D QSSGRenderInstanceTableEntry::row2'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('row2', value, QVector4D)
    #  writes the data member QVector4D QSSGRenderInstanceTableEntry::row2
    self.uglySide.call(
        'ritual_set_28QSSGRenderInstanceTableEntry4row2',
        self._valueOf(value),
    )

  @color.SET
  def _setColor(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D QSSGRenderInstanceTableEntry::color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('color', value, QVector4D)
    #  writes the data member QVector4D QSSGRenderInstanceTableEntry::color
    self.uglySide.call(
        'ritual_set_28QSSGRenderInstanceTableEntry5color',
        self._valueOf(value),
    )

  @instanceData.SET
  def _setInstanceData(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D
    QSSGRenderInstanceTableEntry::instanceData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('instanceData', value, QVector4D)
    #  writes the data member QVector4D
    #      QSSGRenderInstanceTableEntry::instanceData
    self.uglySide.call(
        'ritual_set_28QSSGRenderInstanceTableEntry12instanceData',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderInstanceTableEntry:
    """
    Gives a new QSSGRenderInstanceTableEntry made by Qt's copy constructor: a
    C++ QSSGRenderInstanceTableEntry of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGRenderInstanceTableEntry(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderInstanceTableEntry:
    """As '__copy__': C++ copies a QSSGRenderInstanceTableEntry whole."""
    return QSSGRenderInstanceTableEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderInstanceTableEntry::QSSGRenderInstanceTableEntry()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderinstancetableentry.html
    """
    #  QSSGRenderInstanceTableEntry::QSSGRenderInstanceTableEntry()
    self._noteCreation(
        QSSGRenderInstanceTableEntry, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN28QSSGRenderInstanceTableEntryC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderInstanceTableEntry) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderInstanceTableEntry::QSSGRenderInstanceTableEntry(const
    QSSGRenderInstanceTableEntry &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderinstancetableentry.html

    Parameters
    ----------

    other : QSSGRenderInstanceTableEntry
      Passed on as a value: Qt reads the C++ QSSGRenderInstanceTableEntry,
      which stays Python's own.
    """
    #  QSSGRenderInstanceTableEntry::QSSGRenderInstanceTableEntry(const
    #      QSSGRenderInstanceTableEntry &other)
    self._noteCreation(
        QSSGRenderInstanceTableEntry, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN28QSSGRenderInstanceTableEntryC1ERKS_',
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
