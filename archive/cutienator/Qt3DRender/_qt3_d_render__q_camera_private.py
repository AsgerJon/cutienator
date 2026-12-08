"""
Qt3DRender::QCameraPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qcamera_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::QCameraPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCameraPrivate(Qt3DCore.QEntityPrivate):
  """
  The cute side of Qt's Qt3DRender::QCameraPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QCameraPrivate.

  It is built on the cute 'Qt3DCore::QEntityPrivate', as Qt's
  Qt3DRender::QCameraPrivate is built on Qt's Qt3DCore::QEntityPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QCameraPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'q_func',
  'updateViewMatrixAndTransform'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DRender::QCameraPrivate that Python
  can read are attributes, 8 in all: 'm_position', 'm_viewCenter',
  'm_upVector', 'm_cameraToCenter', 'm_viewMatrixDirty', 'm_lens',
  'm_transform', 'm_viewMatrix'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCamera *Qt3DRender::QCameraPrivate::q_func() const': takes
    in Python what 'QCamera *Qt3DRender::QCameraPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QCameraPrivate is created at the first use, not by
    'Qt3DRender::QCameraPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QCameraPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QCameraPrivate'

  #  A C++ Qt3DRender::QCameraPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QCameraPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QCameraPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_position = Field()
  m_viewCenter = Field()
  m_upVector = Field()
  m_cameraToCenter = Field()
  m_viewMatrixDirty = Field()
  m_lens = Field()
  m_transform = Field()
  m_viewMatrix = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DRender::QCameraPrivate::m_position'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QCameraPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D Qt3DRender::QCameraPrivate::m_position
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender14QCameraPrivate10m_position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_viewCenter.GET
  def _getM_viewCenter(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::QCameraPrivate::m_viewCenter' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QCameraPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::QCameraPrivate::m_viewCenter
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender14QCameraPrivate12m_viewCenter',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_upVector.GET
  def _getM_upVector(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DRender::QCameraPrivate::m_upVector'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QCameraPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D Qt3DRender::QCameraPrivate::m_upVector
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender14QCameraPrivate10m_upVector',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_cameraToCenter.GET
  def _getM_cameraToCenter(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::QCameraPrivate::m_cameraToCenter' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QCameraPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::QCameraPrivate::m_cameraToCenter
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender14QCameraPrivate16m_cameraToCenter',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_viewMatrixDirty.GET
  def _getM_viewMatrixDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QCameraPrivate::m_viewMatrixDirty'.
    """
    #  reads the data member bool
    #      Qt3DRender::QCameraPrivate::m_viewMatrixDirty
    return self.uglySide.call(
        'ritual_get_10Qt3DRender14QCameraPrivate17m_viewMatrixDirty',
    )

  @m_lens.GET
  def _getM_lens(self) -> Optional[Qt3DRender.QCameraLens]:
    """
    Reads Qt's data member 'Qt3DRender::QCameraLens *
    Qt3DRender::QCameraPrivate::m_lens'.
    """
    #  reads the data member QCameraLens * Qt3DRender::QCameraPrivate::m_lens
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender14QCameraPrivate6m_lens',
    )
    return Qt3DRender.QCameraLens._cuteAt(address)

  @m_transform.GET
  def _getM_transform(self) -> Optional[Qt3DCore.QTransform]:
    """
    Reads Qt's data member 'Qt3DCore::QTransform *
    Qt3DRender::QCameraPrivate::m_transform'.
    """
    #  reads the data member Qt3DCore::QTransform *
    #      Qt3DRender::QCameraPrivate::m_transform
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender14QCameraPrivate11m_transform',
    )
    return Qt3DCore.QTransform._cuteAt(address)

  @m_viewMatrix.GET
  def _getM_viewMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    Qt3DRender::QCameraPrivate::m_viewMatrix' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QCameraPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      Qt3DRender::QCameraPrivate::m_viewMatrix
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender14QCameraPrivate12m_viewMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::QCameraPrivate::m_position'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::QCameraPrivate::m_position
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QCameraPrivate10m_position',
        self._valueOf(value),
    )

  @m_viewCenter.SET
  def _setM_viewCenter(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::QCameraPrivate::m_viewCenter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_viewCenter', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::QCameraPrivate::m_viewCenter
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QCameraPrivate12m_viewCenter',
        self._valueOf(value),
    )

  @m_upVector.SET
  def _setM_upVector(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::QCameraPrivate::m_upVector'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_upVector', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::QCameraPrivate::m_upVector
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QCameraPrivate10m_upVector',
        self._valueOf(value),
    )

  @m_cameraToCenter.SET
  def _setM_cameraToCenter(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::QCameraPrivate::m_cameraToCenter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_cameraToCenter', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::QCameraPrivate::m_cameraToCenter
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QCameraPrivate16m_cameraToCenter',
        self._valueOf(value),
    )

  @m_viewMatrixDirty.SET
  def _setM_viewMatrixDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QCameraPrivate::m_viewMatrixDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_viewMatrixDirty', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QCameraPrivate::m_viewMatrixDirty
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QCameraPrivate17m_viewMatrixDirty', value,
    )

  @m_lens.SET
  def _setM_lens(self, value: Qt3DRender.QCameraLens) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QCameraLens *
    Qt3DRender::QCameraPrivate::m_lens'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QCameraLens, NoneType)):
      raise TypeException('m_lens', value, Qt3DRender.QCameraLens, NoneType)
    #  writes the data member QCameraLens *
    #      Qt3DRender::QCameraPrivate::m_lens
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QCameraPrivate6m_lens',
        self._addressOf(value),
    )

  @m_transform.SET
  def _setM_transform(self, value: Qt3DCore.QTransform) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QTransform *
    Qt3DRender::QCameraPrivate::m_transform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QTransform, NoneType)):
      raise TypeException(
          'm_transform', value, Qt3DCore.QTransform, NoneType)
    #  writes the data member Qt3DCore::QTransform *
    #      Qt3DRender::QCameraPrivate::m_transform
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QCameraPrivate11m_transform',
        self._addressOf(value),
    )

  @m_viewMatrix.SET
  def _setM_viewMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    Qt3DRender::QCameraPrivate::m_viewMatrix'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_viewMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      Qt3DRender::QCameraPrivate::m_viewMatrix
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QCameraPrivate12m_viewMatrix',
        self._valueOf(value),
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
    'Qt3DRender::QCameraPrivate::QCameraPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameraprivate.html#QCameraPrivate
    """
    #  Qt3DRender::QCameraPrivate::QCameraPrivate()
    self._noteCreation(QCameraPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender14QCameraPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QCamera]:
    """
    Calls Qt's 'QCamera *Qt3DRender::QCameraPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameraprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QCamera]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCamera *Qt3DRender::QCameraPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender14QCameraPrivate6q_funcEv',
    )
    return Qt3DRender.QCamera._cuteAt(address)

  @overload()
  @overload(bool)
  def updateViewMatrixAndTransform(self, doEmit: bool = True) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QCameraPrivate::updateViewMatrixAndTransform(bool doEmit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcameraprivate.html

    Parameters
    ----------

    doEmit : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void Qt3DRender::QCameraPrivate::updateViewMatrixAndTransform(bool
    #      doEmit)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender14QCameraPrivate28updateViewMatrixAndTransfor'
        'mEb',
        doEmit,
    )
