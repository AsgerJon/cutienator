"""
Qt3DRender::Render::RenderPassParameterData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/renderviewjobutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::RenderPassParameterData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RenderPassParameterData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::RenderPassParameterData: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::RenderPassParameterData.

  C++ hands a Qt3DRender::Render::RenderPassParameterData around as a copy,
  so every C++ Qt3DRender::Render::RenderPassParameterData behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Render::RenderPassParameterData yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::RenderPassParameterData that Python can read are
  attributes, 2 in all: 'pass_', 'parameterInfo'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::Render::RenderPassParameterData::~RenderPassParameterData(
    )': the destructor: Python removes its C++
    Qt3DRender::Render::RenderPassParameterData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::RenderPassParameterData is created at the
    first use, not by 'Qt3DRender::Render::RenderPassParameterData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::RenderPassParameterData back
    gives a copy the ritual made for Python, in a new cute
    Qt3DRender::Render::RenderPassParameterData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::RenderPassParameterData'

  #  Qt's '~Qt3DRender::Render::RenderPassParameterData()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DRender::Render::RenderPassParameterData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender6Render23RenderPassParameterDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::RenderPassParameterData,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  pass_ = Field()
  parameterInfo = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pass_.GET
  def _getPass_(self) -> Optional[Qt3DRender.Render.RenderPass]:
    """
    Reads Qt's data member 'Qt3DRender::Render::RenderPass *
    Qt3DRender::Render::RenderPassParameterData::pass'.
    """
    #  reads the data member RenderPass *
    #      Qt3DRender::Render::RenderPassParameterData::pass
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render23RenderPassParameterData4pass',
    )
    return Qt3DRender.Render.RenderPass._cuteAt(address)

  @parameterInfo.GET
  def _getParameterInfo(self) -> QList[Qt3DRender.Render.ParameterInfo]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ParameterInfoList
    Qt3DRender::Render::RenderPassParameterData::parameterInfo' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::Render::RenderPassParameterData. It keeps this
    object alive while it is held.
    """
    #  reads the data member ParameterInfoList
    #      Qt3DRender::Render::RenderPassParameterData::parameterInfo
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render23RenderPassParameterData13parameter'
        'Info',
    )
    return QList[Qt3DRender.Render.ParameterInfo]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pass_.SET
  def _setPass_(self, value: Qt3DRender.Render.RenderPass) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::RenderPass *
    Qt3DRender::Render::RenderPassParameterData::pass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.RenderPass, NoneType)):
      raise TypeException(
          'pass_', value, Qt3DRender.Render.RenderPass, NoneType)
    #  writes the data member RenderPass *
    #      Qt3DRender::Render::RenderPassParameterData::pass
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render23RenderPassParameterData4pass',
        self._addressOf(value),
    )

  @parameterInfo.SET
  def _setParameterInfo(
      self,
      value: QList[Qt3DRender.Render.ParameterInfo],
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ParameterInfoList
    Qt3DRender::Render::RenderPassParameterData::parameterInfo'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.Render.ParameterInfo](value)
    if not isinstance(value, QList[Qt3DRender.Render.ParameterInfo]):
      raise TypeException(
          'parameterInfo', value, QList[Qt3DRender.Render.ParameterInfo])
    #  writes the data member ParameterInfoList
    #      Qt3DRender::Render::RenderPassParameterData::parameterInfo
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render23RenderPassParameterData13parameter'
        'Info',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RenderPassParameterData:
    """
    Gives a new Qt3DRender::Render::RenderPassParameterData made by Qt's copy
    constructor: a C++ Qt3DRender::Render::RenderPassParameterData of its
    own, which Python owns, holding what this one holds.
    """
    return RenderPassParameterData(self)

  def __deepcopy__(self, memo: dict) -> RenderPassParameterData:
    """As '__copy__': C++ copies a Qt3DRender::Render::RenderPassParameterData whole."""
    return RenderPassParameterData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::RenderPassParameterData::RenderPassParameterData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpassparameterdata.html
    """
    #  Qt3DRender::Render::RenderPassParameterData::RenderPassParameterData()
    self._noteCreation(RenderPassParameterData, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender6Render23RenderPassParameterDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RenderPassParameterData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::RenderPassParameterData::RenderPassParameterData(
    const Qt3DRender::Render::RenderPassParameterData &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpassparameterdata.html

    Parameters
    ----------

    other : RenderPassParameterData
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::RenderPassParameterData, which stays Python's own.
    """
    #  Qt3DRender::Render::RenderPassParameterData::
    #      RenderPassParameterData(const
    #      Qt3DRender::Render::RenderPassParameterData &other)
    self._noteCreation(RenderPassParameterData, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender6Render23RenderPassParameterDataC1ERKS1_',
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
