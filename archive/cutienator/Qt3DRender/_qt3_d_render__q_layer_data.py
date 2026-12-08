"""
Qt3DRender::QLayerData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qlayer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::QLayerData to be private: it declares the class in a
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


class QLayerData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QLayerData: a plain Python object
  standing in front of one C++ Qt3DRender::QLayerData.

  C++ hands a Qt3DRender::QLayerData around as a copy, so every C++
  Qt3DRender::QLayerData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QLayerData yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's Qt3DRender::QLayerData
  that Python can read are attributes, 1 in all: 'm_recursive'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QLayerData::~QLayerData()': the destructor: Python
    removes its C++ Qt3DRender::QLayerData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DRender::QLayerData is created at the first use, not by
    'Qt3DRender::QLayerData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QLayerData back gives a copy the ritual
    made for Python, in a new cute Qt3DRender::QLayerData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QLayerData'

  #  Qt's '~Qt3DRender::QLayerData()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DRender::QLayerData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender10QLayerDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QLayerData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_recursive = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_recursive.GET
  def _getM_recursive(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::QLayerData::m_recursive'.
    """
    #  reads the data member bool Qt3DRender::QLayerData::m_recursive
    return self.uglySide.call(
        'ritual_get_10Qt3DRender10QLayerData11m_recursive',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_recursive.SET
  def _setM_recursive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::QLayerData::m_recursive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_recursive', value, bool)
    #  writes the data member bool Qt3DRender::QLayerData::m_recursive
    self.uglySide.call(
        'ritual_set_10Qt3DRender10QLayerData11m_recursive', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLayerData:
    """
    Gives a new Qt3DRender::QLayerData made by Qt's copy constructor: a C++
    Qt3DRender::QLayerData of its own, which Python owns, holding what this
    one holds.
    """
    return QLayerData(self)

  def __deepcopy__(self, memo: dict) -> QLayerData:
    """As '__copy__': C++ copies a Qt3DRender::QLayerData whole."""
    return QLayerData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt3DRender::QLayerData::QLayerData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlayerdata.html#QLayerData
    """
    #  Qt3DRender::QLayerData::QLayerData()
    self._noteCreation(QLayerData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender10QLayerDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLayerData) -> None:
    """
    Notes what was given, for Qt's 'Qt3DRender::QLayerData::QLayerData(const
    Qt3DRender::QLayerData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlayerdata.html#QLayerData

    Parameters
    ----------

    other : QLayerData
      Passed on as a value: Qt reads the C++ Qt3DRender::QLayerData, which
      stays Python's own.
    """
    #  Qt3DRender::QLayerData::QLayerData(const Qt3DRender::QLayerData
    #      &other)
    self._noteCreation(QLayerData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender10QLayerDataC1ERKS0_',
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
