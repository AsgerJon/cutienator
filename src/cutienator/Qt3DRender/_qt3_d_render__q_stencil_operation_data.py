"""
Qt3DRender::QStencilOperationData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qstenciloperation_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QStencilOperationData to be private: it declares the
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


class QStencilOperationData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QStencilOperationData: a plain Python
  object standing in front of one C++ Qt3DRender::QStencilOperationData.

  C++ hands a Qt3DRender::QStencilOperationData around as a copy, so every
  C++ Qt3DRender::QStencilOperationData behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QStencilOperationData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QStencilOperationData that Python can read are attributes, 2 in
  all: 'front', 'back'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QStencilOperationData::~QStencilOperationData()': the
    destructor: Python removes its C++ Qt3DRender::QStencilOperationData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QStencilOperationData is created at the first use,
    not by 'Qt3DRender::QStencilOperationData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QStencilOperationData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::QStencilOperationData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QStencilOperationData'

  #  Qt's '~Qt3DRender::QStencilOperationData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::QStencilOperationData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender21QStencilOperationDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QStencilOperationData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  front = Field()
  back = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @front.GET
  def _getFront(self) -> Qt3DRender.QStencilOperationArgumentsData:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArgumentsData
    Qt3DRender::QStencilOperationData::front' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QStencilOperationData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStencilOperationArgumentsData
    #      Qt3DRender::QStencilOperationData::front
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QStencilOperationData5front',
    )
    return Qt3DRender.QStencilOperationArgumentsData._cuteInside(address, self)

  @back.GET
  def _getBack(self) -> Qt3DRender.QStencilOperationArgumentsData:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArgumentsData
    Qt3DRender::QStencilOperationData::back' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QStencilOperationData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStencilOperationArgumentsData
    #      Qt3DRender::QStencilOperationData::back
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QStencilOperationData4back',
    )
    return Qt3DRender.QStencilOperationArgumentsData._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @front.SET
  def _setFront(
      self,
      value: Qt3DRender.QStencilOperationArgumentsData,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QStencilOperationArgumentsData
    Qt3DRender::QStencilOperationData::front'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilOperationArgumentsData):
      raise TypeException(
          'front', value, Qt3DRender.QStencilOperationArgumentsData)
    #  writes the data member QStencilOperationArgumentsData
    #      Qt3DRender::QStencilOperationData::front
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QStencilOperationData5front',
        self._valueOf(value),
    )

  @back.SET
  def _setBack(
      self,
      value: Qt3DRender.QStencilOperationArgumentsData,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QStencilOperationArgumentsData
    Qt3DRender::QStencilOperationData::back'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilOperationArgumentsData):
      raise TypeException(
          'back', value, Qt3DRender.QStencilOperationArgumentsData)
    #  writes the data member QStencilOperationArgumentsData
    #      Qt3DRender::QStencilOperationData::back
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QStencilOperationData4back',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStencilOperationData:
    """
    Gives a new Qt3DRender::QStencilOperationData made by Qt's copy
    constructor: a C++ Qt3DRender::QStencilOperationData of its own, which
    Python owns, holding what this one holds.
    """
    return QStencilOperationData(self)

  def __deepcopy__(self, memo: dict) -> QStencilOperationData:
    """As '__copy__': C++ copies a Qt3DRender::QStencilOperationData whole."""
    return QStencilOperationData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QStencilOperationData::QStencilOperationData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciloperationdata.html
    """
    #  Qt3DRender::QStencilOperationData::QStencilOperationData()
    self._noteCreation(QStencilOperationData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21QStencilOperationDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStencilOperationData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QStencilOperationData::QStencilOperationData(const
    Qt3DRender::QStencilOperationData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciloperationdata.html

    Parameters
    ----------

    other : QStencilOperationData
      Passed on as a value: Qt reads the C++
      Qt3DRender::QStencilOperationData, which stays Python's own.
    """
    #  Qt3DRender::QStencilOperationData::QStencilOperationData(const
    #      Qt3DRender::QStencilOperationData &other)
    self._noteCreation(QStencilOperationData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21QStencilOperationDataC1ERKS0_',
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
