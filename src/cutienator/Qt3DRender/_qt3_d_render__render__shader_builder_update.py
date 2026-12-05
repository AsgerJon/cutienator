"""
Qt3DRender::Render::ShaderBuilderUpdate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/shaderbuilder_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::ShaderBuilderUpdate to be private: it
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
from . import Qt3DRender


class ShaderBuilderUpdate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::ShaderBuilderUpdate: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::ShaderBuilderUpdate.

  C++ hands a Qt3DRender::Render::ShaderBuilderUpdate around as a copy, so
  every C++ Qt3DRender::Render::ShaderBuilderUpdate behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Render::ShaderBuilderUpdate yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::ShaderBuilderUpdate that Python can read are
  attributes, 3 in all: 'builderId', 'shaderType', 'shaderCode'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::ShaderBuilderUpdate::~ShaderBuilderUpdate()':
    the destructor: Python removes its C++
    Qt3DRender::Render::ShaderBuilderUpdate by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::ShaderBuilderUpdate is created at the first
    use, not by 'Qt3DRender::Render::ShaderBuilderUpdate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::ShaderBuilderUpdate back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::Render::ShaderBuilderUpdate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::ShaderBuilderUpdate'

  #  Qt's '~Qt3DRender::Render::ShaderBuilderUpdate()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DRender::Render::ShaderBuilderUpdate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render19ShaderBuilderUpdateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::ShaderBuilderUpdate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  builderId = Field()
  shaderType = Field()
  shaderCode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @builderId.GET
  def _getBuilderId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::ShaderBuilderUpdate::builderId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::ShaderBuilderUpdate. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::ShaderBuilderUpdate::builderId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render19ShaderBuilderUpdate9builderId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @shaderType.GET
  def _getShaderType(self) -> Qt3DRender.QShaderProgram.ShaderType:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram::ShaderType
    Qt3DRender::Render::ShaderBuilderUpdate::shaderType'.
    """
    #  reads the data member Qt3DRender::QShaderProgram::ShaderType
    #      Qt3DRender::Render::ShaderBuilderUpdate::shaderType
    return Qt3DRender.QShaderProgram.ShaderType(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render19ShaderBuilderUpdate10shaderType',
    ))

  @shaderCode.GET
  def _getShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::Render::ShaderBuilderUpdate::shaderCode' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::ShaderBuilderUpdate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::Render::ShaderBuilderUpdate::shaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render19ShaderBuilderUpdate10shaderCode',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @builderId.SET
  def _setBuilderId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::ShaderBuilderUpdate::builderId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('builderId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::ShaderBuilderUpdate::builderId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render19ShaderBuilderUpdate9builderId',
        self._valueOf(value),
    )

  @shaderType.SET
  def _setShaderType(
      self,
      value: Qt3DRender.QShaderProgram.ShaderType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram::ShaderType
    Qt3DRender::Render::ShaderBuilderUpdate::shaderType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QShaderProgram.ShaderType):
      raise TypeException(
          'shaderType', value, Qt3DRender.QShaderProgram.ShaderType)
    #  writes the data member Qt3DRender::QShaderProgram::ShaderType
    #      Qt3DRender::Render::ShaderBuilderUpdate::shaderType
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render19ShaderBuilderUpdate10shaderType',
        value.value,
    )

  @shaderCode.SET
  def _setShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::Render::ShaderBuilderUpdate::shaderCode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('shaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::Render::ShaderBuilderUpdate::shaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render19ShaderBuilderUpdate10shaderCode',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ShaderBuilderUpdate:
    """
    Gives a new Qt3DRender::Render::ShaderBuilderUpdate made by Qt's copy
    constructor: a C++ Qt3DRender::Render::ShaderBuilderUpdate of its own,
    which Python owns, holding what this one holds.
    """
    return ShaderBuilderUpdate(self)

  def __deepcopy__(self, memo: dict) -> ShaderBuilderUpdate:
    """As '__copy__': C++ copies a Qt3DRender::Render::ShaderBuilderUpdate whole."""
    return ShaderBuilderUpdate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::ShaderBuilderUpdate::ShaderBuilderUpdate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderbuilderupdate.html
    """
    #  Qt3DRender::Render::ShaderBuilderUpdate::ShaderBuilderUpdate()
    self._noteCreation(ShaderBuilderUpdate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render19ShaderBuilderUpdateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ShaderBuilderUpdate) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::ShaderBuilderUpdate::ShaderBuilderUpdate(const
    Qt3DRender::Render::ShaderBuilderUpdate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderbuilderupdate.html

    Parameters
    ----------

    other : ShaderBuilderUpdate
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::ShaderBuilderUpdate, which stays Python's own.
    """
    #  Qt3DRender::Render::ShaderBuilderUpdate::ShaderBuilderUpdate(const
    #      Qt3DRender::Render::ShaderBuilderUpdate &other)
    self._noteCreation(ShaderBuilderUpdate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render19ShaderBuilderUpdateC1ERKS1_',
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
