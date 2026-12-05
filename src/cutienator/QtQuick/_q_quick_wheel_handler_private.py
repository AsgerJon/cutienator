"""
QQuickWheelHandlerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickwheelhandler_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickWheelHandlerPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QQuickSinglePointHandlerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaProperty
  from . import QQuickWheelHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickWheelHandler = WAIT['QQuickWheelHandler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickWheelHandlerPrivate(QQuickSinglePointHandlerPrivate):
  """
  The cute side of Qt's QQuickWheelHandlerPrivate: a plain Python object
  standing in front of one C++ QQuickWheelHandlerPrivate.

  It is built on the cute 'QQuickSinglePointHandlerPrivate', as Qt's
  QQuickWheelHandlerPrivate is built on Qt's QQuickSinglePointHandlerPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickWheelHandlerPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func', 'get',
  'targetMetaProperty'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQuickWheelHandlerPrivate that Python can read are
  attributes, 11 in all: 'activeTimeout', 'rotationScale', 'rotation',
  'targetScaleMultiplier', 'propertyName', 'metaProperty', 'orientation',
  'metaPropertyDirty', 'invertible', 'targetTransformAroundCursor',
  'blocking'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickWheelHandler *QQuickWheelHandlerPrivate::q_func()
    const': takes in Python what 'QQuickWheelHandler
    *QQuickWheelHandlerPrivate::q_func()' takes.
  - Qt's 'const QQuickWheelHandlerPrivate
    *QQuickWheelHandlerPrivate::get(const QQuickWheelHandler *q)': takes in
    Python what 'QQuickWheelHandlerPrivate
    *QQuickWheelHandlerPrivate::get(QQuickWheelHandler *q)' takes.

  What to expect
  --------------

  - The C++ QQuickWheelHandlerPrivate is created at the first use, not by
    'QQuickWheelHandlerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickWheelHandlerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickWheelHandler)
  @overload(NoneType)
  def get(
      q: Optional[QQuickWheelHandler],
  ) -> Optional[QQuickWheelHandlerPrivate]:
    """
    Calls Qt's 'QQuickWheelHandlerPrivate
    *QQuickWheelHandlerPrivate::get(QQuickWheelHandler *q)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelhandlerprivate.html#get

    Parameters
    ----------

    q : Optional[QQuickWheelHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickWheelHandlerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWheelHandlerPrivate
    #      *QQuickWheelHandlerPrivate::get(QQuickWheelHandler *q)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN25QQuickWheelHandlerPrivate3getEP18QQuickWheelHandler',
        CuteMixin._addressOf(q),
    )
    return QQuickWheelHandlerPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWheelHandlerPrivate'

  #  A C++ QQuickWheelHandlerPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickWheelHandlerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickWheelHandlerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  activeTimeout = Field()
  rotationScale = Field()
  rotation = Field()
  targetScaleMultiplier = Field()
  propertyName = Field()
  metaProperty = Field()
  orientation = Field()
  metaPropertyDirty = Field()
  invertible = Field()
  targetTransformAroundCursor = Field()
  blocking = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @activeTimeout.GET
  def _getActiveTimeout(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickWheelHandlerPrivate::activeTimeout'.
    """
    #  reads the data member qreal QQuickWheelHandlerPrivate::activeTimeout
    return self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate13activeTimeout',
    )

  @rotationScale.GET
  def _getRotationScale(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickWheelHandlerPrivate::rotationScale'.
    """
    #  reads the data member qreal QQuickWheelHandlerPrivate::rotationScale
    return self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate13rotationScale',
    )

  @rotation.GET
  def _getRotation(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickWheelHandlerPrivate::rotation'.
    """
    #  reads the data member qreal QQuickWheelHandlerPrivate::rotation
    return self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate8rotation',
    )

  @targetScaleMultiplier.GET
  def _getTargetScaleMultiplier(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickWheelHandlerPrivate::targetScaleMultiplier'.
    """
    #  reads the data member qreal
    #      QQuickWheelHandlerPrivate::targetScaleMultiplier
    return self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate21targetScaleMultiplier',
    )

  @propertyName.GET
  def _getPropertyName(self) -> str:
    """
    Reads Qt's data member 'QString QQuickWheelHandlerPrivate::propertyName'.
    """
    #  reads the data member QString QQuickWheelHandlerPrivate::propertyName
    return self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate12propertyName',
    )

  @metaProperty.GET
  def _getMetaProperty(self) -> QMetaProperty:
    """
    Reads Qt's data member 'QMetaProperty
    QQuickWheelHandlerPrivate::metaProperty' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickWheelHandlerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaProperty
    #      QQuickWheelHandlerPrivate::metaProperty
    address = self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate12metaProperty',
    )
    from ..QtCore import QMetaProperty
    return QMetaProperty._cuteInside(address, self)

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QQuickWheelHandlerPrivate::orientation'.
    """
    #  reads the data member Qt::Orientation
    #      QQuickWheelHandlerPrivate::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate11orientation',
    ))

  @metaPropertyDirty.GET
  def _getMetaPropertyDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickWheelHandlerPrivate::metaPropertyDirty'.
    """
    #  reads the data member bool
    #      QQuickWheelHandlerPrivate::metaPropertyDirty
    return self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate17metaPropertyDirty',
    )

  @invertible.GET
  def _getInvertible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWheelHandlerPrivate::invertible'.
    """
    #  reads the data member bool QQuickWheelHandlerPrivate::invertible
    return self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate10invertible',
    )

  @targetTransformAroundCursor.GET
  def _getTargetTransformAroundCursor(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickWheelHandlerPrivate::targetTransformAroundCursor'.
    """
    #  reads the data member bool
    #      QQuickWheelHandlerPrivate::targetTransformAroundCursor
    return self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate27targetTransformAroundCurso'
        'r',
    )

  @blocking.GET
  def _getBlocking(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWheelHandlerPrivate::blocking'.
    """
    #  reads the data member bool QQuickWheelHandlerPrivate::blocking
    return self.uglySide.call(
        'ritual_get_25QQuickWheelHandlerPrivate8blocking',
    )

  def targetMetaProperty(self) -> Optional[QMetaProperty]:
    """
    Calls Qt's 'QMetaProperty
    &QQuickWheelHandlerPrivate::targetMetaProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwheelhandlerprivate.html#targetMetaProperty

    Returns
    -------

    Optional[QMetaProperty]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QMetaProperty &QQuickWheelHandlerPrivate::targetMetaProperty() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickWheelHandlerPrivate18targetMetaPropertyEv',
    )
    from ..QtCore import QMetaProperty
    return QMetaProperty._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @activeTimeout.SET
  def _setActiveTimeout(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickWheelHandlerPrivate::activeTimeout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('activeTimeout', value, int, float)
    #  writes the data member qreal QQuickWheelHandlerPrivate::activeTimeout
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate13activeTimeout', value,
    )

  @rotationScale.SET
  def _setRotationScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickWheelHandlerPrivate::rotationScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rotationScale', value, int, float)
    #  writes the data member qreal QQuickWheelHandlerPrivate::rotationScale
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate13rotationScale', value,
    )

  @rotation.SET
  def _setRotation(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickWheelHandlerPrivate::rotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rotation', value, int, float)
    #  writes the data member qreal QQuickWheelHandlerPrivate::rotation
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate8rotation', value,
    )

  @targetScaleMultiplier.SET
  def _setTargetScaleMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickWheelHandlerPrivate::targetScaleMultiplier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('targetScaleMultiplier', value, int, float)
    #  writes the data member qreal
    #      QQuickWheelHandlerPrivate::targetScaleMultiplier
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate21targetScaleMultiplier',
        value,
    )

  @propertyName.SET
  def _setPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickWheelHandlerPrivate::propertyName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('propertyName', value, str)
    #  writes the data member QString QQuickWheelHandlerPrivate::propertyName
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate12propertyName', value,
    )

  @metaProperty.SET
  def _setMetaProperty(self, value: QMetaProperty) -> None:
    """
    Writes Qt's data member 'QMetaProperty
    QQuickWheelHandlerPrivate::metaProperty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaProperty
    if not isinstance(value, QMetaProperty):
      raise TypeException('metaProperty', value, QMetaProperty)
    #  writes the data member QMetaProperty
    #      QQuickWheelHandlerPrivate::metaProperty
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate12metaProperty',
        self._valueOf(value),
    )

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QQuickWheelHandlerPrivate::orientation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QQuickWheelHandlerPrivate::orientation
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate11orientation', value.value,
    )

  @metaPropertyDirty.SET
  def _setMetaPropertyDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickWheelHandlerPrivate::metaPropertyDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('metaPropertyDirty', value, bool)
    #  writes the data member bool
    #      QQuickWheelHandlerPrivate::metaPropertyDirty
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate17metaPropertyDirty', value,
    )

  @invertible.SET
  def _setInvertible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWheelHandlerPrivate::invertible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('invertible', value, bool)
    #  writes the data member bool QQuickWheelHandlerPrivate::invertible
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate10invertible', value,
    )

  @targetTransformAroundCursor.SET
  def _setTargetTransformAroundCursor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickWheelHandlerPrivate::targetTransformAroundCursor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('targetTransformAroundCursor', value, bool)
    #  writes the data member bool
    #      QQuickWheelHandlerPrivate::targetTransformAroundCursor
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate27targetTransformAroundCurso'
        'r',
        value,
    )

  @blocking.SET
  def _setBlocking(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWheelHandlerPrivate::blocking'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('blocking', value, bool)
    #  writes the data member bool QQuickWheelHandlerPrivate::blocking
    self.uglySide.call(
        'ritual_set_25QQuickWheelHandlerPrivate8blocking', value,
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
    'QQuickWheelHandlerPrivate::QQuickWheelHandlerPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwheelhandlerprivate.html
    """
    #  QQuickWheelHandlerPrivate::QQuickWheelHandlerPrivate()
    self._noteCreation(QQuickWheelHandlerPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickWheelHandlerPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickWheelHandler]:
    """
    Calls Qt's 'QQuickWheelHandler *QQuickWheelHandlerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwheelhandlerprivate.html#q_func

    Returns
    -------

    Optional[QQuickWheelHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWheelHandler *QQuickWheelHandlerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QQuickWheelHandlerPrivate6q_funcEv',
    )
    from . import QQuickWheelHandler
    return QQuickWheelHandler._cuteAt(address)
