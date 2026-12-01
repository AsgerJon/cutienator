"""
QCustom3DItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qcustom3ditem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCustom3DItemPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QImage

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCustom3DItemPrivate(QObject):
  """
  The cute side of Qt's QCustom3DItemPrivate: a plain Python object standing
  in front of one C++ QCustom3DItemPrivate.

  It is built on the cute 'QObject', as Qt's QCustom3DItemPrivate is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCustom3DItemPrivate that has a ritual and that
  Python can call so far, 5 names in all: 'metaObject', 'textureImage',
  'clearTextureImage', 'resetDirtyBits', 'needUpdate'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QCustom3DItemPrivate that Python can read are
  attributes, 14 in all: 'q_ptr', 'm_textureImage', 'm_textureFile',
  'm_meshFile', 'm_position', 'm_positionAbsolute', 'm_scaling',
  'm_scalingAbsolute', 'm_rotation', 'm_visible', 'm_shadowCasting',
  'm_isLabelItem', 'm_isVolumeItem', 'm_dirtyBits'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCustom3DItemPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QCustom3DItemPrivate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QCustom3DItemPrivate::~QCustom3DItemPrivate()': the destructor:
    Python never removes a C++ QCustom3DItemPrivate.

  What has no ritual
  ------------------

  6 of the 14 functions Qt declares: 4 leans on 'QCustom3DItemPrivate; 2 not
  a gap.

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
  - Qt tells when it has removed the C++ QCustom3DItemPrivate. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QCustom3DItemPrivate that has no cute function yet,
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
  __qt_class__ = 'QCustom3DItemPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'
  #  The signals Qt declares in QCustom3DItemPrivate, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('needUpdate',)

  #  A C++ QCustom3DItemPrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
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
  q_ptr = Field()
  m_textureImage = Field()
  m_textureFile = Field()
  m_meshFile = Field()
  m_position = Field()
  m_positionAbsolute = Field()
  m_scaling = Field()
  m_scalingAbsolute = Field()
  m_rotation = Field()
  m_visible = Field()
  m_shadowCasting = Field()
  m_isLabelItem = Field()
  m_isVolumeItem = Field()
  m_dirtyBits = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QCustom3DItem]:
    """
    Reads Qt's data member 'QCustom3DItem * QCustom3DItemPrivate::q_ptr'.
    """
    #  reads the data member QCustom3DItem * QCustom3DItemPrivate::q_ptr
    address = self.uglySide.call('ritual_get_20QCustom3DItemPrivate5q_ptr')
    from . import QCustom3DItem
    return QCustom3DItem._cuteAt(address)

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

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCustom3DItemPrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3ditemprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCustom3DItemPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QCustom3DItemPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QCustom3DItem) -> None:
    """
    Writes Qt's data member 'QCustom3DItem * QCustom3DItemPrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCustom3DItem
    if not isinstance(value, (QCustom3DItem, NoneType)):
      raise TypeException('q_ptr', value, QCustom3DItem, NoneType)
    #  writes the data member QCustom3DItem * QCustom3DItemPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_20QCustom3DItemPrivate5q_ptr', self._addressOf(value),
    )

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QCustom3DItemPrivate::QCustom3DItemPrivate(QCustom3DItem *q)':
      leans on 'QCustom3DItemPrivate::qt_metacall(QMetaObject::Call, int,
      void**)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    - Qt's 'QCustom3DItemPrivate::QCustom3DItemPrivate(QCustom3DItem *q,
      const QString &meshFile, const QVector3D &position, const QVector3D
      &scaling, const QQuaternion &rotation)': leans on
      'QCustom3DItemPrivate::qt_metacall(QMetaObject::Call, int, void**)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    - Qt's 'QCustom3DItemPrivate::QCustom3DItemPrivate(QCustom3DItemPrivate
      *d)': leans on 'QCustom3DItemPrivate::qt_metacall(QMetaObject::Call,
      int, void**)', which Qt's source does not mark for use from outside Qt
      and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCustom3DItemPrivate.__init__' has no cute function yet. Qt's "
        "'QCustom3DItemPrivate::QCustom3DItemPrivate(QCustom3DItem *q)': "
        "leans on 'QCustom3DItemPrivate::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken. Qt's "
        "'QCustom3DItemPrivate::QCustom3DItemPrivate(QCustom3DItem *q, "
        "const QString &meshFile, const QVector3D &position, const "
        "QVector3D &scaling, const QQuaternion &rotation)': leans on "
        "'QCustom3DItemPrivate::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken. Qt's "
        "'QCustom3DItemPrivate::QCustom3DItemPrivate(QCustom3DItemPrivate "
        "*d)': leans on "
        "'QCustom3DItemPrivate::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def needUpdate(self) -> None:
    """
    Calls Qt's 'void QCustom3DItemPrivate::needUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3ditemprivate.html#needUpdate
    """
    #  void QCustom3DItemPrivate::needUpdate()
    self.uglySide.call('ritual_ZN20QCustom3DItemPrivate10needUpdateEv')
