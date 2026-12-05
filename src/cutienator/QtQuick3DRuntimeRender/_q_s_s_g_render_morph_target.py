"""
QSSGRenderMorphTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermorphtarget_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderMorphTarget to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags
from ..occult import Rituals
from . import QSSGRenderGraphObject


class QSSGRenderMorphTarget(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderMorphTarget: a plain Python object standing
  in front of one C++ QSSGRenderMorphTarget.

  It is built on the cute 'QSSGRenderGraphObject', as Qt's
  QSSGRenderMorphTarget is built on Qt's QSSGRenderGraphObject, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QSSGRenderMorphTarget yet. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QSSGRenderMorphTarget
  that Python can read are attributes, 2 in all: 'weight', 'attributes'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderMorphTarget::~QSSGRenderMorphTarget()': the destructor:
    Python never removes a C++ QSSGRenderMorphTarget.

  What to expect
  --------------

  - The C++ QSSGRenderMorphTarget is created at the first use, not by
    'QSSGRenderMorphTarget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderMorphTarget.
  """

  #  The enums Qt writes inside QSSGRenderMorphTarget, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class InputAttribute(CuteFlags, number='unsigned char', scoped=True):
    """
    The flags enum 'QSSGRenderMorphTarget::InputAttribute' of Qt, with the 7
    names Qt gives in it. Qt names the type of its combinations
    'QSSGRenderMorphTarget::InputAttributes'. C++ keeps these names inside
    the enum, so the class that holds the enum does not have them.
    """

    Position = 0x1
    Normal = 0x2
    Tangent = 0x4
    Binormal = 0x8
    TexCoord0 = 0x10
    TexCoord1 = 0x20
    Color = 0x40

  InputAttributes = InputAttribute

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderMorphTarget'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderMorphTarget, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  weight = Field()
  attributes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @weight.GET
  def _getWeight(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderMorphTarget::weight'.
    """
    #  reads the data member float QSSGRenderMorphTarget::weight
    return self.uglySide.call('ritual_get_21QSSGRenderMorphTarget6weight')

  @attributes.GET
  def _getAttributes(self) -> InputAttributes:
    """
    Reads Qt's data member 'QSSGRenderMorphTarget::InputAttributes
    QSSGRenderMorphTarget::attributes'.
    """
    #  reads the data member InputAttributes
    #      QSSGRenderMorphTarget::attributes
    return QSSGRenderMorphTarget.InputAttributes(self.uglySide.call(
        'ritual_get_21QSSGRenderMorphTarget10attributes',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @weight.SET
  def _setWeight(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderMorphTarget::weight'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('weight', value, int, float)
    #  writes the data member float QSSGRenderMorphTarget::weight
    self.uglySide.call('ritual_set_21QSSGRenderMorphTarget6weight', value)

  @attributes.SET
  def _setAttributes(self, value: InputAttributes) -> None:
    """
    Writes Qt's data member 'QSSGRenderMorphTarget::InputAttributes
    QSSGRenderMorphTarget::attributes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderMorphTarget.InputAttributes):
      raise TypeException(
          'attributes', value, QSSGRenderMorphTarget.InputAttributes)
    #  writes the data member InputAttributes
    #      QSSGRenderMorphTarget::attributes
    self.uglySide.call(
        'ritual_set_21QSSGRenderMorphTarget10attributes', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderMorphTarget::QSSGRenderMorphTarget()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermorphtarget.html#QSSGRenderMorphTarget
    """
    #  QSSGRenderMorphTarget::QSSGRenderMorphTarget()
    self._noteCreation(QSSGRenderMorphTarget, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN21QSSGRenderMorphTargetC1Ev',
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
