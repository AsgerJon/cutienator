"""
QSSGRenderJoint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderjoint_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderJoint to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QSSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderJoint(QSSGRenderNode):
  """
  The cute side of Qt's QSSGRenderJoint: a plain Python object standing in
  front of one C++ QSSGRenderJoint.

  It is built on the cute 'QSSGRenderNode', as Qt's QSSGRenderJoint is built
  on Qt's QSSGRenderNode, and has everything that class has.

  What exists
  -----------

  No function of Qt's QSSGRenderJoint yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QSSGRenderJoint that Python
  can read are attributes, 2 in all: 'index', 'skeletonRoot'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderJoint::~QSSGRenderJoint()': the destructor: Python never
    removes a C++ QSSGRenderJoint.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderJoint is created at the first use, not by
    'QSSGRenderJoint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderJoint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderJoint'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderJoint, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  index = Field()
  skeletonRoot = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderJoint::index'.
    """
    #  reads the data member int QSSGRenderJoint::index
    return self.uglySide.call('ritual_get_15QSSGRenderJoint5index')

  @skeletonRoot.GET
  def _getSkeletonRoot(self) -> Optional[QSSGRenderSkeleton]:
    """
    Reads Qt's data member 'QSSGRenderSkeleton *
    QSSGRenderJoint::skeletonRoot'.
    """
    #  reads the data member QSSGRenderSkeleton *
    #      QSSGRenderJoint::skeletonRoot
    address = self.uglySide.call(
        'ritual_get_15QSSGRenderJoint12skeletonRoot',
    )
    from . import QSSGRenderSkeleton
    return QSSGRenderSkeleton._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderJoint::index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QSSGRenderJoint::index
    self.uglySide.call('ritual_set_15QSSGRenderJoint5index', value)

  @skeletonRoot.SET
  def _setSkeletonRoot(self, value: QSSGRenderSkeleton) -> None:
    """
    Writes Qt's data member 'QSSGRenderSkeleton *
    QSSGRenderJoint::skeletonRoot'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderSkeleton
    if not isinstance(value, (QSSGRenderSkeleton, NoneType)):
      raise TypeException(
          'skeletonRoot', value, QSSGRenderSkeleton, NoneType)
    #  writes the data member QSSGRenderSkeleton *
    #      QSSGRenderJoint::skeletonRoot
    self.uglySide.call(
        'ritual_set_15QSSGRenderJoint12skeletonRoot', self._addressOf(value),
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
    Notes what was given, for Qt's 'QSSGRenderJoint::QSSGRenderJoint()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderjoint.html#QSSGRenderJoint
    """
    #  QSSGRenderJoint::QSSGRenderJoint()
    self._noteCreation(QSSGRenderJoint, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN15QSSGRenderJointC1Ev',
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
