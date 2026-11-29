"""
QSSGModelContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGModelContext to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QSSGModelContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGModelContext: a plain Python object standing in
  front of one C++ QSSGModelContext.

  What exists
  -----------

  No function of Qt's QSSGModelContext yet. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QSSGModelContext that Python can read are attributes, 2 in
  all: 'model', 'globalTransform'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGModelContext::QSSGModelContext(const QSSGRenderModel &inModel,
    const QMatrix4x4 &globalTransform, const QMatrix3x3 &inNormalMatrix,
    const QSSGRenderMvpArray &inModelViewProjections)': names 'QMatrix3x3',
    which has no cute class yet.

  What has no ritual
  ------------------

  4 of the 5 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSSGModelContext is created at the first use, not by
    'QSSGModelContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGModelContext.
  - Each name of Qt's QSSGModelContext that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGModelContext'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGModelContext, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  model = Field()
  globalTransform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.GET
  def _getModel(self) -> Optional[QSSGRenderModel]:
    """
    Reads Qt's data member 'const QSSGRenderModel & QSSGModelContext::model'.
    """
    #  reads the data member const QSSGRenderModel & QSSGModelContext::model
    address = self.uglySide.call('ritual_get_16QSSGModelContext5model')
    from . import QSSGRenderModel
    return QSSGRenderModel._cuteAt(address)

  @globalTransform.GET
  def _getGlobalTransform(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QSSGModelContext::globalTransform'.
    """
    #  reads the data member const QMatrix4x4
    #      QSSGModelContext::globalTransform
    address = self.uglySide.call(
        'ritual_get_16QSSGModelContext15globalTransform',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSSGModelContext::QSSGModelContext(const QSSGRenderModel &inModel,
    const QMatrix4x4 &globalTransform, const QMatrix3x3 &inNormalMatrix,
    const QSSGRenderMvpArray &inModelViewProjections)': names 'QMatrix3x3',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGModelContext.__init__' has no cute function yet. Qt's "
        "'QSSGModelContext::QSSGModelContext(const QSSGRenderModel "
        "&inModel, const QMatrix4x4 &globalTransform, const QMatrix3x3 "
        "&inNormalMatrix, const QSSGRenderMvpArray "
        "&inModelViewProjections)': names 'QMatrix3x3', which has no cute "
        "class yet.")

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
