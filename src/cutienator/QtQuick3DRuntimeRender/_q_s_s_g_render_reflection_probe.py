"""
QSSGRenderReflectionProbe binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderreflectionprobe_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderReflectionProbe to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QSSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderReflectionProbe(QSSGRenderNode):
  """
  The cute side of Qt's QSSGRenderReflectionProbe: a plain Python object
  standing in front of one C++ QSSGRenderReflectionProbe.

  It is built on the cute 'QSSGRenderNode', as Qt's QSSGRenderReflectionProbe
  is built on Qt's QSSGRenderNode, and has everything that class has.

  What exists
  -----------

  No function of Qt's QSSGRenderReflectionProbe yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGRenderReflectionProbe that Python can read are attributes, 9 in all:
  'reflectionMapRes', 'clearColor', 'refreshMode', 'timeSlicing',
  'parallaxCorrection', 'boxSize', 'boxOffset', 'hasScheduledUpdate',
  'texture'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QSSGRenderReflectionProbe is created at the first use, not by
    'QSSGRenderReflectionProbe(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderReflectionProbe.
  """

  #  The enums Qt writes inside QSSGRenderReflectionProbe, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class ReflectionRefreshMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderReflectionProbe::ReflectionRefreshMode' of Qt, with
    the 2 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    FirstFrame = Kee[int](0)
    EveryFrame = Kee[int](1)

  class ReflectionTimeSlicing(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderReflectionProbe::ReflectionTimeSlicing' of Qt, with
    the 3 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    NULL = Kee[int](0)
    AllFacesAtOnce = Kee[int](1)
    IndividualFaces = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderReflectionProbe'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderReflectionProbe, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  reflectionMapRes = Field()
  clearColor = Field()
  refreshMode = Field()
  timeSlicing = Field()
  parallaxCorrection = Field()
  boxSize = Field()
  boxOffset = Field()
  hasScheduledUpdate = Field()
  texture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reflectionMapRes.GET
  def _getReflectionMapRes(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGRenderReflectionProbe::reflectionMapRes'.
    """
    #  reads the data member quint32
    #      QSSGRenderReflectionProbe::reflectionMapRes
    return self.uglySide.call(
        'ritual_get_25QSSGRenderReflectionProbe16reflectionMapRes',
    )

  @clearColor.GET
  def _getClearColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSSGRenderReflectionProbe::clearColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderReflectionProbe. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QSSGRenderReflectionProbe::clearColor
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderReflectionProbe10clearColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @refreshMode.GET
  def _getRefreshMode(self) -> ReflectionRefreshMode:
    """
    Reads Qt's data member 'QSSGRenderReflectionProbe::ReflectionRefreshMode
    QSSGRenderReflectionProbe::refreshMode'.
    """
    #  reads the data member ReflectionRefreshMode
    #      QSSGRenderReflectionProbe::refreshMode
    return QSSGRenderReflectionProbe.ReflectionRefreshMode(
        self.uglySide.call(
            'ritual_get_25QSSGRenderReflectionProbe11refreshMode',
        ))

  @timeSlicing.GET
  def _getTimeSlicing(self) -> ReflectionTimeSlicing:
    """
    Reads Qt's data member 'QSSGRenderReflectionProbe::ReflectionTimeSlicing
    QSSGRenderReflectionProbe::timeSlicing'.
    """
    #  reads the data member ReflectionTimeSlicing
    #      QSSGRenderReflectionProbe::timeSlicing
    return QSSGRenderReflectionProbe.ReflectionTimeSlicing(
        self.uglySide.call(
            'ritual_get_25QSSGRenderReflectionProbe11timeSlicing',
        ))

  @parallaxCorrection.GET
  def _getParallaxCorrection(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderReflectionProbe::parallaxCorrection'.
    """
    #  reads the data member bool
    #      QSSGRenderReflectionProbe::parallaxCorrection
    return self.uglySide.call(
        'ritual_get_25QSSGRenderReflectionProbe18parallaxCorrection',
    )

  @boxSize.GET
  def _getBoxSize(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderReflectionProbe::boxSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderReflectionProbe. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QSSGRenderReflectionProbe::boxSize
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderReflectionProbe7boxSize',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @boxOffset.GET
  def _getBoxOffset(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGRenderReflectionProbe::boxOffset'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderReflectionProbe. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QSSGRenderReflectionProbe::boxOffset
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderReflectionProbe9boxOffset',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @hasScheduledUpdate.GET
  def _getHasScheduledUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderReflectionProbe::hasScheduledUpdate'.
    """
    #  reads the data member bool
    #      QSSGRenderReflectionProbe::hasScheduledUpdate
    return self.uglySide.call(
        'ritual_get_25QSSGRenderReflectionProbe18hasScheduledUpdate',
    )

  @texture.GET
  def _getTexture(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'QSSGRenderImage *
    QSSGRenderReflectionProbe::texture'.
    """
    #  reads the data member QSSGRenderImage *
    #      QSSGRenderReflectionProbe::texture
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderReflectionProbe7texture',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reflectionMapRes.SET
  def _setReflectionMapRes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGRenderReflectionProbe::reflectionMapRes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('reflectionMapRes', value, int)
    #  writes the data member quint32
    #      QSSGRenderReflectionProbe::reflectionMapRes
    self.uglySide.call(
        'ritual_set_25QSSGRenderReflectionProbe16reflectionMapRes', value,
    )

  @clearColor.SET
  def _setClearColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSSGRenderReflectionProbe::clearColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('clearColor', value, QColor)
    #  writes the data member QColor QSSGRenderReflectionProbe::clearColor
    self.uglySide.call(
        'ritual_set_25QSSGRenderReflectionProbe10clearColor',
        self._valueOf(value),
    )

  @refreshMode.SET
  def _setRefreshMode(self, value: ReflectionRefreshMode) -> None:
    """
    Writes Qt's data member 'QSSGRenderReflectionProbe::ReflectionRefreshMode
    QSSGRenderReflectionProbe::refreshMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderReflectionProbe.ReflectionRefreshMode):
      raise TypeException(
          'refreshMode', value, QSSGRenderReflectionProbe.ReflectionRefreshMode)
    #  writes the data member ReflectionRefreshMode
    #      QSSGRenderReflectionProbe::refreshMode
    self.uglySide.call(
        'ritual_set_25QSSGRenderReflectionProbe11refreshMode', value.value,
    )

  @timeSlicing.SET
  def _setTimeSlicing(self, value: ReflectionTimeSlicing) -> None:
    """
    Writes Qt's data member 'QSSGRenderReflectionProbe::ReflectionTimeSlicing
    QSSGRenderReflectionProbe::timeSlicing'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderReflectionProbe.ReflectionTimeSlicing):
      raise TypeException(
          'timeSlicing', value, QSSGRenderReflectionProbe.ReflectionTimeSlicing)
    #  writes the data member ReflectionTimeSlicing
    #      QSSGRenderReflectionProbe::timeSlicing
    self.uglySide.call(
        'ritual_set_25QSSGRenderReflectionProbe11timeSlicing', value.value,
    )

  @parallaxCorrection.SET
  def _setParallaxCorrection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderReflectionProbe::parallaxCorrection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('parallaxCorrection', value, bool)
    #  writes the data member bool
    #      QSSGRenderReflectionProbe::parallaxCorrection
    self.uglySide.call(
        'ritual_set_25QSSGRenderReflectionProbe18parallaxCorrection', value,
    )

  @boxSize.SET
  def _setBoxSize(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderReflectionProbe::boxSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('boxSize', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderReflectionProbe::boxSize
    self.uglySide.call(
        'ritual_set_25QSSGRenderReflectionProbe7boxSize',
        self._valueOf(value),
    )

  @boxOffset.SET
  def _setBoxOffset(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGRenderReflectionProbe::boxOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('boxOffset', value, QVector3D)
    #  writes the data member QVector3D QSSGRenderReflectionProbe::boxOffset
    self.uglySide.call(
        'ritual_set_25QSSGRenderReflectionProbe9boxOffset',
        self._valueOf(value),
    )

  @hasScheduledUpdate.SET
  def _setHasScheduledUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderReflectionProbe::hasScheduledUpdate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasScheduledUpdate', value, bool)
    #  writes the data member bool
    #      QSSGRenderReflectionProbe::hasScheduledUpdate
    self.uglySide.call(
        'ritual_set_25QSSGRenderReflectionProbe18hasScheduledUpdate', value,
    )

  @texture.SET
  def _setTexture(self, value: QSSGRenderImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderImage *
    QSSGRenderReflectionProbe::texture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderImage
    if not isinstance(value, (QSSGRenderImage, NoneType)):
      raise TypeException('texture', value, QSSGRenderImage, NoneType)
    #  writes the data member QSSGRenderImage *
    #      QSSGRenderReflectionProbe::texture
    self.uglySide.call(
        'ritual_set_25QSSGRenderReflectionProbe7texture',
        self._addressOf(value),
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
    'QSSGRenderReflectionProbe::QSSGRenderReflectionProbe()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderreflectionprobe.html
    """
    #  QSSGRenderReflectionProbe::QSSGRenderReflectionProbe()
    self._noteCreation(QSSGRenderReflectionProbe, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGRenderReflectionProbeC1Ev'))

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
