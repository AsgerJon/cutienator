"""
Qt3DRender::Render::ParameterInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/renderviewjobutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::ParameterInfo to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ParameterInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::ParameterInfo: a plain Python
  object standing in front of one C++ Qt3DRender::Render::ParameterInfo.

  C++ hands a Qt3DRender::Render::ParameterInfo around as a copy, so every
  C++ Qt3DRender::Render::ParameterInfo behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::ParameterInfo that has a ritual
  and that Python can call so far, 1 name in all: '__lt__'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::ParameterInfo that Python can read are attributes, 1 in
  all: 'nameId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::ParameterInfo::ParameterInfo(const int nameId,
    const HParameter &handle)': names 'Qt3DRender::Render::HParameter', which
    has no cute class yet.
  - Qt's 'Qt3DRender::Render::ParameterInfo::~ParameterInfo()': the
    destructor: Python removes its C++ Qt3DRender::Render::ParameterInfo by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::ParameterInfo is created at the first use,
    not by 'Qt3DRender::Render::ParameterInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::ParameterInfo back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Render::ParameterInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::ParameterInfo'

  #  Qt's '~Qt3DRender::Render::ParameterInfo()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::ParameterInfo
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render13ParameterInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::ParameterInfo, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  nameId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nameId.GET
  def _getNameId(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::Render::ParameterInfo::nameId'.
    """
    #  reads the data member int Qt3DRender::Render::ParameterInfo::nameId
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13ParameterInfo6nameId',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nameId.SET
  def _setNameId(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::Render::ParameterInfo::nameId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nameId', value, int)
    #  writes the data member int Qt3DRender::Render::ParameterInfo::nameId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13ParameterInfo6nameId', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ParameterInfo:
    """
    Gives a new Qt3DRender::Render::ParameterInfo made by Qt's copy
    constructor: a C++ Qt3DRender::Render::ParameterInfo of its own, which
    Python owns, holding what this one holds.
    """
    return ParameterInfo(self)

  def __deepcopy__(self, memo: dict) -> ParameterInfo:
    """As '__copy__': C++ copies a Qt3DRender::Render::ParameterInfo whole."""
    return ParameterInfo(self)

  @overload(int)
  def __lt__(self, otherNameId: int) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::ParameterInfo::operator<(const int
    otherNameId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-parameterinfo.html#operator<

    Parameters
    ----------

    otherNameId : int
      Passed on as it is.
    """
    #  bool Qt3DRender::Render::ParameterInfo::operator<(const int
    #      otherNameId) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13ParameterInfoltEi', otherNameId,
    )

  @overload(THIS)
  def __lt__(self, other: ParameterInfo) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::ParameterInfo::operator<(const
    ParameterInfo &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-parameterinfo.html#operator<

    Parameters
    ----------

    other : ParameterInfo
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::ParameterInfo, which stays Python's own.
    """
    #  bool Qt3DRender::Render::ParameterInfo::operator<(const ParameterInfo
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13ParameterInfoltERKS1_',
        self._valueOf(other),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: ParameterInfo) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::ParameterInfo::ParameterInfo(const
    Qt3DRender::Render::ParameterInfo &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-parameterinfo.html#ParameterInfo

    Parameters
    ----------

    other : ParameterInfo
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::ParameterInfo, which stays Python's own.
    """
    #  Qt3DRender::Render::ParameterInfo::ParameterInfo(const
    #      Qt3DRender::Render::ParameterInfo &other)
    self._noteCreation(ParameterInfo, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render13ParameterInfoC1ERKS1_',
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
