"""
QTextFragmentData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextdocument_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextFragmentData to be private: it declares the class in a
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


class QTextFragmentData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextFragmentData: a plain Python object standing in
  front of one C++ QTextFragmentData.

  C++ hands a QTextFragmentData around as a copy, so every C++
  QTextFragmentData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextFragmentData that has a ritual and that Python
  can call so far, 3 names in all: 'initialize', 'invalidate', 'free'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QTextFragmentData that Python can read are attributes, 2 in all:
  'stringPosition', 'format'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextFragmentData::~QTextFragmentData()': the destructor: Python
    removes its C++ QTextFragmentData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTextFragmentData is created at the first use, not by
    'QTextFragmentData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextFragmentData back gives a copy the ritual made
    for Python, in a new cute QTextFragmentData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextFragmentData'

  #  Qt's '~QTextFragmentData()'. Naming it makes this a value class: Python
  #  owns every C++ QTextFragmentData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QTextFragmentDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextFragmentData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  stringPosition = Field()
  format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stringPosition.GET
  def _getStringPosition(self) -> int:
    """
    Reads Qt's data member 'int QTextFragmentData::stringPosition'.
    """
    #  reads the data member int QTextFragmentData::stringPosition
    return self.uglySide.call(
        'ritual_get_17QTextFragmentData14stringPosition',
    )

  @format.GET
  def _getFormat(self) -> int:
    """
    Reads Qt's data member 'int QTextFragmentData::format'.
    """
    #  reads the data member int QTextFragmentData::format
    return self.uglySide.call('ritual_get_17QTextFragmentData6format')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stringPosition.SET
  def _setStringPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextFragmentData::stringPosition'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stringPosition', value, int)
    #  writes the data member int QTextFragmentData::stringPosition
    self.uglySide.call(
        'ritual_set_17QTextFragmentData14stringPosition', value,
    )

  @format.SET
  def _setFormat(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextFragmentData::format'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('format', value, int)
    #  writes the data member int QTextFragmentData::format
    self.uglySide.call('ritual_set_17QTextFragmentData6format', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextFragmentData:
    """
    Gives a new QTextFragmentData made by Qt's copy constructor: a C++
    QTextFragmentData of its own, which Python owns, holding what this one
    holds.
    """
    return QTextFragmentData(self)

  def __deepcopy__(self, memo: dict) -> QTextFragmentData:
    """As '__copy__': C++ copies a QTextFragmentData whole."""
    return QTextFragmentData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextFragmentData::QTextFragmentData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextfragmentdata.html#QTextFragmentData
    """
    #  QTextFragmentData::QTextFragmentData()
    self._noteCreation(QTextFragmentData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QTextFragmentDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextFragmentData) -> None:
    """
    Notes what was given, for Qt's
    'QTextFragmentData::QTextFragmentData(const QTextFragmentData &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextfragmentdata.html#QTextFragmentData

    Parameters
    ----------

    other : QTextFragmentData
      Passed on as a value: Qt reads the C++ QTextFragmentData, which stays
      Python's own.
    """
    #  QTextFragmentData::QTextFragmentData(const QTextFragmentData &other)
    self._noteCreation(QTextFragmentData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QTextFragmentDataC1ERKS_', self._valueOf(other),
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

  def initialize(self) -> None:
    """
    Calls Qt's 'void QTextFragmentData::initialize()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextfragmentdata.html#initialize
    """
    #  void QTextFragmentData::initialize()
    self.uglySide.call('ritual_ZN17QTextFragmentData10initializeEv')

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QTextFragmentData::invalidate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextfragmentdata.html#invalidate
    """
    #  void QTextFragmentData::invalidate() const
    self.uglySide.call('ritual_ZNK17QTextFragmentData10invalidateEv')

  def free(self) -> None:
    """
    Calls Qt's 'void QTextFragmentData::free()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextfragmentdata.html#free
    """
    #  void QTextFragmentData::free()
    self.uglySide.call('ritual_ZN17QTextFragmentData4freeEv')
