"""
QCustom3DItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qcustom3ditem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QCustom3DItemPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QImage, QQuaternion, QVector3D
  from . import QCustom3DItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuaternion = WAIT['QQuaternion']
  QVector3D = WAIT['QVector3D']


class QCustom3DItemPrivate(QObjectPrivate):
  """
  The cute side of Qt's QCustom3DItemPrivate: a plain Python object standing
  in front of one C++ QCustom3DItemPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QCustom3DItemPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCustom3DItemPrivate that has a ritual and that
  Python can call so far, 4 names in all: 'q_func', 'textureImage',
  'clearTextureImage', 'resetDirtyBits'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCustom3DItemPrivate that
  Python can read are attributes, 14 in all: 'm_textureImage',
  'm_textureFile', 'm_meshFile', 'm_position', 'm_positionAbsolute',
  'm_scaling', 'm_scalingAbsolute', 'm_rotation', 'm_rotationAbsolute',
  'm_visible', 'm_shadowCasting', 'm_isLabelItem', 'm_isVolumeItem',
  'm_dirtyBits'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCustom3DItem *QCustom3DItemPrivate::q_func() const': takes
    in Python what 'QCustom3DItem *QCustom3DItemPrivate::q_func()' takes.
  - Qt's 'QCustom3DItemPrivate::~QCustom3DItemPrivate()': the destructor:
    Python never removes a C++ QCustom3DItemPrivate.

  What has no ritual
  ------------------

  1 of the 9 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QCustom3DItemPrivate is created at the first use, not by
    'QCustom3DItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCustom3DItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCustom3DItemPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ QCustom3DItemPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCustom3DItemPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCustom3DItemPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_textureImage = Field()
  m_textureFile = Field()
  m_meshFile = Field()
  m_position = Field()
  m_positionAbsolute = Field()
  m_scaling = Field()
  m_scalingAbsolute = Field()
  m_rotation = Field()
  m_rotationAbsolute = Field()
  m_visible = Field()
  m_shadowCasting = Field()
  m_isLabelItem = Field()
  m_isVolumeItem = Field()
  m_dirtyBits = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textureImage.GET
  def _getM_textureImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage QCustom3DItemPrivate::m_textureImage' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCustom3DItemPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QImage QCustom3DItemPrivate::m_textureImage
    address = self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate14m_textureImage',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_textureFile.GET
  def _getM_textureFile(self) -> str:
    """
    Reads Qt's data member 'QString QCustom3DItemPrivate::m_textureFile'.
    """
    #  reads the data member QString QCustom3DItemPrivate::m_textureFile
    return self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate13m_textureFile',
    )

  @m_meshFile.GET
  def _getM_meshFile(self) -> str:
    """
    Reads Qt's data member 'QString QCustom3DItemPrivate::m_meshFile'.
    """
    #  reads the data member QString QCustom3DItemPrivate::m_meshFile
    return self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate10m_meshFile',
    )

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QCustom3DItemPrivate::m_position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCustom3DItemPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QCustom3DItemPrivate::m_position
    address = self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate10m_position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_positionAbsolute.GET
  def _getM_positionAbsolute(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DItemPrivate::m_positionAbsolute'.
    """
    #  reads the data member bool QCustom3DItemPrivate::m_positionAbsolute
    return self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate18m_positionAbsolute',
    )

  @m_scaling.GET
  def _getM_scaling(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QCustom3DItemPrivate::m_scaling' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCustom3DItemPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QCustom3DItemPrivate::m_scaling
    address = self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate9m_scaling',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_scalingAbsolute.GET
  def _getM_scalingAbsolute(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DItemPrivate::m_scalingAbsolute'.
    """
    #  reads the data member bool QCustom3DItemPrivate::m_scalingAbsolute
    return self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate17m_scalingAbsolute',
    )

  @m_rotation.GET
  def _getM_rotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion QCustom3DItemPrivate::m_rotation' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCustom3DItemPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQuaternion QCustom3DItemPrivate::m_rotation
    address = self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate10m_rotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_rotationAbsolute.GET
  def _getM_rotationAbsolute(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DItemPrivate::m_rotationAbsolute'.
    """
    #  reads the data member bool QCustom3DItemPrivate::m_rotationAbsolute
    return self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate18m_rotationAbsolute',
    )

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DItemPrivate::m_visible'.
    """
    #  reads the data member bool QCustom3DItemPrivate::m_visible
    return self.uglySide.call('ritual_get_20QCustom3DItemPrivate9m_visible')

  @m_shadowCasting.GET
  def _getM_shadowCasting(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DItemPrivate::m_shadowCasting'.
    """
    #  reads the data member bool QCustom3DItemPrivate::m_shadowCasting
    return self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate15m_shadowCasting',
    )

  @m_isLabelItem.GET
  def _getM_isLabelItem(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DItemPrivate::m_isLabelItem'.
    """
    #  reads the data member bool QCustom3DItemPrivate::m_isLabelItem
    return self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate13m_isLabelItem',
    )

  @m_isVolumeItem.GET
  def _getM_isVolumeItem(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DItemPrivate::m_isVolumeItem'.
    """
    #  reads the data member bool QCustom3DItemPrivate::m_isVolumeItem
    return self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate14m_isVolumeItem',
    )

  @m_dirtyBits.GET
  def _getM_dirtyBits(self) -> QCustomItemDirtyBitField:
    """
    Reads Qt's data member 'QCustomItemDirtyBitField
    QCustom3DItemPrivate::m_dirtyBits' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCustom3DItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCustomItemDirtyBitField
    #      QCustom3DItemPrivate::m_dirtyBits
    address = self.uglySide.call(
        'ritual_get_20QCustom3DItemPrivate11m_dirtyBits',
    )
    from . import QCustomItemDirtyBitField
    return QCustomItemDirtyBitField._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textureImage.SET
  def _setM_textureImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QCustom3DItemPrivate::m_textureImage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_textureImage', value, QImage)
    #  writes the data member QImage QCustom3DItemPrivate::m_textureImage
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate14m_textureImage',
        self._valueOf(value),
    )

  @m_textureFile.SET
  def _setM_textureFile(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCustom3DItemPrivate::m_textureFile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_textureFile', value, str)
    #  writes the data member QString QCustom3DItemPrivate::m_textureFile
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate13m_textureFile', value,
    )

  @m_meshFile.SET
  def _setM_meshFile(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCustom3DItemPrivate::m_meshFile'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_meshFile', value, str)
    #  writes the data member QString QCustom3DItemPrivate::m_meshFile
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate10m_meshFile', value,
    )

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QCustom3DItemPrivate::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D QCustom3DItemPrivate::m_position
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate10m_position',
        self._valueOf(value),
    )

  @m_positionAbsolute.SET
  def _setM_positionAbsolute(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DItemPrivate::m_positionAbsolute'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_positionAbsolute', value, bool)
    #  writes the data member bool QCustom3DItemPrivate::m_positionAbsolute
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate18m_positionAbsolute', value,
    )

  @m_scaling.SET
  def _setM_scaling(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QCustom3DItemPrivate::m_scaling'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_scaling', value, QVector3D)
    #  writes the data member QVector3D QCustom3DItemPrivate::m_scaling
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate9m_scaling', self._valueOf(value),
    )

  @m_scalingAbsolute.SET
  def _setM_scalingAbsolute(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DItemPrivate::m_scalingAbsolute'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_scalingAbsolute', value, bool)
    #  writes the data member bool QCustom3DItemPrivate::m_scalingAbsolute
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate17m_scalingAbsolute', value,
    )

  @m_rotation.SET
  def _setM_rotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion QCustom3DItemPrivate::m_rotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_rotation', value, QQuaternion)
    #  writes the data member QQuaternion QCustom3DItemPrivate::m_rotation
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate10m_rotation',
        self._valueOf(value),
    )

  @m_rotationAbsolute.SET
  def _setM_rotationAbsolute(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DItemPrivate::m_rotationAbsolute'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_rotationAbsolute', value, bool)
    #  writes the data member bool QCustom3DItemPrivate::m_rotationAbsolute
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate18m_rotationAbsolute', value,
    )

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DItemPrivate::m_visible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool QCustom3DItemPrivate::m_visible
    self.uglySide.call('ritual_set_20QCustom3DItemPrivate9m_visible', value)

  @m_shadowCasting.SET
  def _setM_shadowCasting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DItemPrivate::m_shadowCasting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_shadowCasting', value, bool)
    #  writes the data member bool QCustom3DItemPrivate::m_shadowCasting
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate15m_shadowCasting', value,
    )

  @m_isLabelItem.SET
  def _setM_isLabelItem(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DItemPrivate::m_isLabelItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isLabelItem', value, bool)
    #  writes the data member bool QCustom3DItemPrivate::m_isLabelItem
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate13m_isLabelItem', value,
    )

  @m_isVolumeItem.SET
  def _setM_isVolumeItem(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DItemPrivate::m_isVolumeItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isVolumeItem', value, bool)
    #  writes the data member bool QCustom3DItemPrivate::m_isVolumeItem
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate14m_isVolumeItem', value,
    )

  @m_dirtyBits.SET
  def _setM_dirtyBits(self, value: QCustomItemDirtyBitField) -> None:
    """
    Writes Qt's data member 'QCustomItemDirtyBitField
    QCustom3DItemPrivate::m_dirtyBits'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCustomItemDirtyBitField
    if not isinstance(value, QCustomItemDirtyBitField):
      raise TypeException('m_dirtyBits', value, QCustomItemDirtyBitField)
    #  writes the data member QCustomItemDirtyBitField
    #      QCustom3DItemPrivate::m_dirtyBits
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate11m_dirtyBits',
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
    'QCustom3DItemPrivate::QCustom3DItemPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3ditemprivate.html#QCustom3DItemPrivate
    """
    #  QCustom3DItemPrivate::QCustom3DItemPrivate()
    self._noteCreation(QCustom3DItemPrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN20QCustom3DItemPrivateC1Ev',
    ))

  @overload(str, QVector3D, QVector3D, QQuaternion)
  def __init__(
      self,
      meshFile: str,
      position: QVector3D,
      scaling: QVector3D,
      rotation: QQuaternion,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCustom3DItemPrivate::QCustom3DItemPrivate(const QString &meshFile,
    QVector3D position, QVector3D scaling, const QQuaternion &rotation)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3ditemprivate.html#QCustom3DItemPrivate

    Parameters
    ----------

    meshFile : str
      Passed on as it is: a QString is made of it for the call.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    scaling : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  QCustom3DItemPrivate::QCustom3DItemPrivate(const QString &meshFile,
    #      QVector3D position, QVector3D scaling, const QQuaternion
    #      &rotation)
    self._noteCreation(QCustom3DItemPrivate, lambda: Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN20QCustom3DItemPrivateC1ERK7QString9QVector3DS3_RK11QQuat'
        'ernion',
        meshFile, self._valueOf(position), self._valueOf(scaling),
        self._valueOf(rotation),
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

  def q_func(self) -> Optional[QCustom3DItem]:
    """
    Calls Qt's 'QCustom3DItem *QCustom3DItemPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3ditemprivate.html#q_func

    Returns
    -------

    Optional[QCustom3DItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCustom3DItem *QCustom3DItemPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QCustom3DItemPrivate6q_funcEv')
    from . import QCustom3DItem
    return QCustom3DItem._cuteAt(address)

  def textureImage(self) -> QImage:
    """
    Calls Qt's 'QImage QCustom3DItemPrivate::textureImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3ditemprivate.html#textureImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QCustom3DItemPrivate::textureImage()
    address = self.uglySide.call(
        'ritual_ZN20QCustom3DItemPrivate12textureImageEv',
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def clearTextureImage(self) -> None:
    """
    Calls Qt's 'void QCustom3DItemPrivate::clearTextureImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3ditemprivate.html#clearTextureImage
    """
    #  void QCustom3DItemPrivate::clearTextureImage()
    self.uglySide.call(
        'ritual_ZN20QCustom3DItemPrivate17clearTextureImageEv',
    )

  def resetDirtyBits(self) -> None:
    """
    Calls Qt's 'void QCustom3DItemPrivate::resetDirtyBits()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3ditemprivate.html#resetDirtyBits
    """
    #  void QCustom3DItemPrivate::resetDirtyBits()
    self.uglySide.call('ritual_ZN20QCustom3DItemPrivate14resetDirtyBitsEv')
