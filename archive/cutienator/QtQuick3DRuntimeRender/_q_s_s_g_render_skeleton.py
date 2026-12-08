"""
QSSGRenderSkeleton binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskeleton_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderSkeleton to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QSSGRenderNode


class QSSGRenderSkeleton(QSSGRenderNode):
  """
  The cute side of Qt's QSSGRenderSkeleton: a plain Python object standing in
  front of one C++ QSSGRenderSkeleton.

  It is built on the cute 'QSSGRenderNode', as Qt's QSSGRenderSkeleton is
  built on Qt's QSSGRenderNode, and has everything that class has.

  What exists
  -----------

  No function of Qt's QSSGRenderSkeleton yet. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QSSGRenderSkeleton that
  Python can read are attributes, 6 in all: 'maxIndex',
  'boneTransformsDirty', 'skinningDirty', 'containsNonJointNodes',
  'boneData', 'boneCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderSkeleton::~QSSGRenderSkeleton()': the destructor: Python
    never removes a C++ QSSGRenderSkeleton.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderSkeleton is created at the first use, not by
    'QSSGRenderSkeleton(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderSkeleton.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderSkeleton'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderSkeleton, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  maxIndex = Field()
  boneTransformsDirty = Field()
  skinningDirty = Field()
  containsNonJointNodes = Field()
  boneData = Field()
  boneCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @maxIndex.GET
  def _getMaxIndex(self) -> int:
    """
    Reads Qt's data member 'int QSSGRenderSkeleton::maxIndex'.
    """
    #  reads the data member int QSSGRenderSkeleton::maxIndex
    return self.uglySide.call('ritual_get_18QSSGRenderSkeleton8maxIndex')

  @boneTransformsDirty.GET
  def _getBoneTransformsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderSkeleton::boneTransformsDirty'.
    """
    #  reads the data member bool QSSGRenderSkeleton::boneTransformsDirty
    return self.uglySide.call(
        'ritual_get_18QSSGRenderSkeleton19boneTransformsDirty',
    )

  @skinningDirty.GET
  def _getSkinningDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderSkeleton::skinningDirty'.
    """
    #  reads the data member bool QSSGRenderSkeleton::skinningDirty
    return self.uglySide.call(
        'ritual_get_18QSSGRenderSkeleton13skinningDirty',
    )

  @containsNonJointNodes.GET
  def _getContainsNonJointNodes(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderSkeleton::containsNonJointNodes'.
    """
    #  reads the data member bool QSSGRenderSkeleton::containsNonJointNodes
    return self.uglySide.call(
        'ritual_get_18QSSGRenderSkeleton21containsNonJointNodes',
    )

  @boneData.GET
  def _getBoneData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGRenderSkeleton::boneData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderSkeleton. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QSSGRenderSkeleton::boneData
    address = self.uglySide.call('ritual_get_18QSSGRenderSkeleton8boneData')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @boneCount.GET
  def _getBoneCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderSkeleton::boneCount'.
    """
    #  reads the data member quint32 QSSGRenderSkeleton::boneCount
    return self.uglySide.call('ritual_get_18QSSGRenderSkeleton9boneCount')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @maxIndex.SET
  def _setMaxIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRenderSkeleton::maxIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxIndex', value, int)
    #  writes the data member int QSSGRenderSkeleton::maxIndex
    self.uglySide.call('ritual_set_18QSSGRenderSkeleton8maxIndex', value)

  @boneTransformsDirty.SET
  def _setBoneTransformsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderSkeleton::boneTransformsDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('boneTransformsDirty', value, bool)
    #  writes the data member bool QSSGRenderSkeleton::boneTransformsDirty
    self.uglySide.call(
        'ritual_set_18QSSGRenderSkeleton19boneTransformsDirty', value,
    )

  @skinningDirty.SET
  def _setSkinningDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderSkeleton::skinningDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skinningDirty', value, bool)
    #  writes the data member bool QSSGRenderSkeleton::skinningDirty
    self.uglySide.call(
        'ritual_set_18QSSGRenderSkeleton13skinningDirty', value,
    )

  @containsNonJointNodes.SET
  def _setContainsNonJointNodes(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderSkeleton::containsNonJointNodes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('containsNonJointNodes', value, bool)
    #  writes the data member bool QSSGRenderSkeleton::containsNonJointNodes
    self.uglySide.call(
        'ritual_set_18QSSGRenderSkeleton21containsNonJointNodes', value,
    )

  @boneData.SET
  def _setBoneData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGRenderSkeleton::boneData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('boneData', value, QByteArray)
    #  writes the data member QByteArray QSSGRenderSkeleton::boneData
    self.uglySide.call(
        'ritual_set_18QSSGRenderSkeleton8boneData', self._valueOf(value),
    )

  @boneCount.SET
  def _setBoneCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderSkeleton::boneCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('boneCount', value, int)
    #  writes the data member quint32 QSSGRenderSkeleton::boneCount
    self.uglySide.call('ritual_set_18QSSGRenderSkeleton9boneCount', value)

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
    'QSSGRenderSkeleton::QSSGRenderSkeleton()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskeleton.html#QSSGRenderSkeleton
    """
    #  QSSGRenderSkeleton::QSSGRenderSkeleton()
    self._noteCreation(QSSGRenderSkeleton, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN18QSSGRenderSkeletonC1Ev',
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
