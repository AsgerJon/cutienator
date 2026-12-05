"""
Qt3DRender::QStencilTestData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qstenciltest_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QStencilTestData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


class QStencilTestData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QStencilTestData: a plain Python object
  standing in front of one C++ Qt3DRender::QStencilTestData.

  C++ hands a Qt3DRender::QStencilTestData around as a copy, so every C++
  Qt3DRender::QStencilTestData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QStencilTestData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QStencilTestData that Python can read are attributes, 2 in all:
  'front', 'back'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QStencilTestData::~QStencilTestData()': the destructor:
    Python removes its C++ Qt3DRender::QStencilTestData by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QStencilTestData is created at the first use, not by
    'Qt3DRender::QStencilTestData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QStencilTestData back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QStencilTestData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QStencilTestData'

  #  Qt's '~Qt3DRender::QStencilTestData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QStencilTestData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender16QStencilTestDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QStencilTestData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  front = Field()
  back = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @front.GET
  def _getFront(self) -> Qt3DRender.QStencilTestArgumentsData:
    """
    Reads Qt's data member 'Qt3DRender::QStencilTestArgumentsData
    Qt3DRender::QStencilTestData::front' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Qt3DRender::QStencilTestData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStencilTestArgumentsData
    #      Qt3DRender::QStencilTestData::front
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender16QStencilTestData5front',
    )
    return Qt3DRender.QStencilTestArgumentsData._cuteInside(address, self)

  @back.GET
  def _getBack(self) -> Qt3DRender.QStencilTestArgumentsData:
    """
    Reads Qt's data member 'Qt3DRender::QStencilTestArgumentsData
    Qt3DRender::QStencilTestData::back' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Qt3DRender::QStencilTestData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStencilTestArgumentsData
    #      Qt3DRender::QStencilTestData::back
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender16QStencilTestData4back',
    )
    return Qt3DRender.QStencilTestArgumentsData._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @front.SET
  def _setFront(self, value: Qt3DRender.QStencilTestArgumentsData) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QStencilTestArgumentsData
    Qt3DRender::QStencilTestData::front'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilTestArgumentsData):
      raise TypeException(
          'front', value, Qt3DRender.QStencilTestArgumentsData)
    #  writes the data member QStencilTestArgumentsData
    #      Qt3DRender::QStencilTestData::front
    self.uglySide.call(
        'ritual_set_10Qt3DRender16QStencilTestData5front',
        self._valueOf(value),
    )

  @back.SET
  def _setBack(self, value: Qt3DRender.QStencilTestArgumentsData) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QStencilTestArgumentsData
    Qt3DRender::QStencilTestData::back'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilTestArgumentsData):
      raise TypeException(
          'back', value, Qt3DRender.QStencilTestArgumentsData)
    #  writes the data member QStencilTestArgumentsData
    #      Qt3DRender::QStencilTestData::back
    self.uglySide.call(
        'ritual_set_10Qt3DRender16QStencilTestData4back',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStencilTestData:
    """
    Gives a new Qt3DRender::QStencilTestData made by Qt's copy constructor: a
    C++ Qt3DRender::QStencilTestData of its own, which Python owns, holding
    what this one holds.
    """
    return QStencilTestData(self)

  def __deepcopy__(self, memo: dict) -> QStencilTestData:
    """As '__copy__': C++ copies a Qt3DRender::QStencilTestData whole."""
    return QStencilTestData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QStencilTestData::QStencilTestData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciltestdata.html#QStencilTestData
    """
    #  Qt3DRender::QStencilTestData::QStencilTestData()
    self._noteCreation(QStencilTestData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender16QStencilTestDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStencilTestData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QStencilTestData::QStencilTestData(const
    Qt3DRender::QStencilTestData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciltestdata.html#QStencilTestData

    Parameters
    ----------

    other : QStencilTestData
      Passed on as a value: Qt reads the C++ Qt3DRender::QStencilTestData,
      which stays Python's own.
    """
    #  Qt3DRender::QStencilTestData::QStencilTestData(const
    #      Qt3DRender::QStencilTestData &other)
    self._noteCreation(QStencilTestData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender16QStencilTestDataC1ERKS0_',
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
