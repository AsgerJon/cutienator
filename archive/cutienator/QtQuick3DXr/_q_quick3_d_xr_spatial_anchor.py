"""
QQuick3DXrSpatialAnchor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxrspatialanchor_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DXrSpatialAnchor to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtCore import QHash, QList, QObject, QSet
from . import QtQuick3DXr

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QUuid
  from ..QtGui import QQuaternion, QVector2D, QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUuid = WAIT['QUuid']


class QQuick3DXrSpatialAnchor(QObject):
  """
  The cute side of Qt's QQuick3DXrSpatialAnchor: a plain Python object
  standing in front of one C++ QQuick3DXrSpatialAnchor.

  It is built on the cute 'QObject', as Qt's QQuick3DXrSpatialAnchor is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DXrSpatialAnchor that has a ritual and that
  Python can call so far, 28 names in all: 'metaObject', 'offset3D',
  'extent3D', 'position', 'rotation', 'classification',
  'classificationString', 'has2DBounds', 'has3DBounds', 'offset2D',
  'extent2D', 'identifier', 'roomLayoutUuids', 'setRoomLayoutUuids',
  'spaceContainerUuids', 'setSpaceContainerUuids', 'space',
  'offset3DChanged', 'extent3DChanged', 'positionChanged', 'rotationChanged',
  'classificationChanged', 'classificationStringChanged',
  'has2DBoundsChanged', 'has3DBoundsChanged', 'offset2DChanged',
  'extent2DChanged', 'uuid'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQuick3DXrSpatialAnchor that Python can read are attributes, 14 in all:
  'm_space', 'm_uuid', 'm_offset3D', 'm_extent3D', 'm_position',
  'm_rotation', 'm_classification', 'm_classificationString',
  'm_roomLayoutUuids', 'm_spaceContainerUuids', 'm_has2DBounds',
  'm_has3DBounds', 'm_offset2D', 'm_extent2D'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DXrSpatialAnchor::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DXrSpatialAnchor::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuick3DXrSpatialAnchor::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.
  - Qt's 'QQuick3DXrSpatialAnchor::~QQuick3DXrSpatialAnchor()': the
    destructor: Python never removes a C++ QQuick3DXrSpatialAnchor.

  What has no ritual
  ------------------

  12 of the 44 functions Qt declares: 10 leans on 'QQuick3DXrSpatialAnchor; 2
  not a gap.

  What to expect
  --------------

  - The C++ QQuick3DXrSpatialAnchor is created at the first use, not by
    'QQuick3DXrSpatialAnchor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DXrSpatialAnchor.
  - Qt tells when it has removed the C++ QQuick3DXrSpatialAnchor. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DXrSpatialAnchor that has no cute function yet,
    '__init__', 'setBounds2D', 'setBounds3D', 'setClassification',
    'setClassificationString', 'setExtent3D', 'setOffset3D', 'setPosition',
    'setRotation', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QQuick3DXrSpatialAnchor, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Classification(CuteNum, scoped=True):
    """
    The enum 'QQuick3DXrSpatialAnchor::Classification' of Qt, with the 9
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Unknown = Kee[int](0)
    Wall = Kee[int](1)
    Ceiling = Kee[int](2)
    Floor = Kee[int](3)
    Table = Kee[int](4)
    Seat = Kee[int](5)
    Window = Kee[int](6)
    Door = Kee[int](7)
    Other = Kee[int](8)

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuick3DXrSpatialAnchor::QmlIsUncreatable' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DXrSpatialAnchor'
  #  The signals Qt declares in QQuick3DXrSpatialAnchor, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'offset3DChanged', 'extent3DChanged', 'positionChanged',
      'rotationChanged', 'classificationChanged',
      'classificationStringChanged', 'has2DBoundsChanged',
      'has3DBoundsChanged', 'offset2DChanged', 'extent2DChanged',
  )

  #  A C++ QQuick3DXrSpatialAnchor Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DXrSpatialAnchor'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DXrSpatialAnchor, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_space = Field()
  m_uuid = Field()
  m_offset3D = Field()
  m_extent3D = Field()
  m_position = Field()
  m_rotation = Field()
  m_classification = Field()
  m_classificationString = Field()
  m_roomLayoutUuids = Field()
  m_spaceContainerUuids = Field()
  m_has2DBounds = Field()
  m_has3DBounds = Field()
  m_offset2D = Field()
  m_extent2D = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_space.GET
  def _getM_space(self) -> QtQuick3DXr.XrSpaceId:
    """
    Reads Qt's data member 'QtQuick3DXr::XrSpaceId
    QQuick3DXrSpatialAnchor::m_space'.
    """
    #  reads the data member QtQuick3DXr::XrSpaceId
    #      QQuick3DXrSpatialAnchor::m_space
    return QtQuick3DXr.XrSpaceId(self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor7m_space',
    ))

  @m_uuid.GET
  def _getM_uuid(self) -> QUuid:
    """
    Reads Qt's data member 'QUuid QQuick3DXrSpatialAnchor::m_uuid' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DXrSpatialAnchor. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUuid QQuick3DXrSpatialAnchor::m_uuid
    address = self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor6m_uuid',
    )
    from ..QtCore import QUuid
    return QUuid._cuteInside(address, self)

  @m_offset3D.GET
  def _getM_offset3D(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DXrSpatialAnchor::m_offset3D' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DXrSpatialAnchor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QQuick3DXrSpatialAnchor::m_offset3D
    address = self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor10m_offset3D',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_extent3D.GET
  def _getM_extent3D(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DXrSpatialAnchor::m_extent3D' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DXrSpatialAnchor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QQuick3DXrSpatialAnchor::m_extent3D
    address = self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor10m_extent3D',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DXrSpatialAnchor::m_position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DXrSpatialAnchor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QQuick3DXrSpatialAnchor::m_position
    address = self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor10m_position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_rotation.GET
  def _getM_rotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion QQuick3DXrSpatialAnchor::m_rotation'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DXrSpatialAnchor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QQuaternion QQuick3DXrSpatialAnchor::m_rotation
    address = self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor10m_rotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_classification.GET
  def _getM_classification(self) -> Classification:
    """
    Reads Qt's data member 'QQuick3DXrSpatialAnchor::Classification
    QQuick3DXrSpatialAnchor::m_classification'.
    """
    #  reads the data member Classification
    #      QQuick3DXrSpatialAnchor::m_classification
    return QQuick3DXrSpatialAnchor.Classification(self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor16m_classification',
    ))

  @m_classificationString.GET
  def _getM_classificationString(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuick3DXrSpatialAnchor::m_classificationString'.
    """
    #  reads the data member QString
    #      QQuick3DXrSpatialAnchor::m_classificationString
    return self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor22m_classificationString',
    )

  @m_roomLayoutUuids.GET
  def _getM_roomLayoutUuids(self) -> QSet[QUuid]:
    """
    Reads Qt's data member 'QSet<QUuid>
    QQuick3DXrSpatialAnchor::m_roomLayoutUuids' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DXrSpatialAnchor. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QUuid>
    #      QQuick3DXrSpatialAnchor::m_roomLayoutUuids
    address = self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor17m_roomLayoutUuids',
    )
    from ..QtCore import QUuid
    return QSet[QUuid]._cuteInside(address, self)

  @m_spaceContainerUuids.GET
  def _getM_spaceContainerUuids(self) -> QSet[QUuid]:
    """
    Reads Qt's data member 'QSet<QUuid>
    QQuick3DXrSpatialAnchor::m_spaceContainerUuids' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DXrSpatialAnchor. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QUuid>
    #      QQuick3DXrSpatialAnchor::m_spaceContainerUuids
    address = self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor21m_spaceContainerUuids',
    )
    from ..QtCore import QUuid
    return QSet[QUuid]._cuteInside(address, self)

  @m_has2DBounds.GET
  def _getM_has2DBounds(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DXrSpatialAnchor::m_has2DBounds'.
    """
    #  reads the data member bool QQuick3DXrSpatialAnchor::m_has2DBounds
    return self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor13m_has2DBounds',
    )

  @m_has3DBounds.GET
  def _getM_has3DBounds(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DXrSpatialAnchor::m_has3DBounds'.
    """
    #  reads the data member bool QQuick3DXrSpatialAnchor::m_has3DBounds
    return self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor13m_has3DBounds',
    )

  @m_offset2D.GET
  def _getM_offset2D(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QQuick3DXrSpatialAnchor::m_offset2D' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DXrSpatialAnchor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector2D QQuick3DXrSpatialAnchor::m_offset2D
    address = self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor10m_offset2D',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_extent2D.GET
  def _getM_extent2D(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QQuick3DXrSpatialAnchor::m_extent2D' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DXrSpatialAnchor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector2D QQuick3DXrSpatialAnchor::m_extent2D
    address = self.uglySide.call(
        'ritual_get_23QQuick3DXrSpatialAnchor10m_extent2D',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DXrSpatialAnchor::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DXrSpatialAnchor::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def offset3D(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DXrSpatialAnchor::offset3D() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#offset3D

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DXrSpatialAnchor::offset3D() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor8offset3DEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def extent3D(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DXrSpatialAnchor::extent3D() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#extent3D

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DXrSpatialAnchor::extent3D() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor8extent3DEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def position(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DXrSpatialAnchor::position() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#position

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DXrSpatialAnchor::position() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor8positionEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def rotation(self) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion QQuick3DXrSpatialAnchor::rotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#rotation

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion QQuick3DXrSpatialAnchor::rotation() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor8rotationEv',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteOwning(address)

  def classification(self) -> Classification:
    """
    Calls Qt's 'Classification QQuick3DXrSpatialAnchor::classification()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#classification

    Returns
    -------

    Classification
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Classification(number)'
      gives.
    """
    #  Classification QQuick3DXrSpatialAnchor::classification() const
    return QQuick3DXrSpatialAnchor.Classification(self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor14classificationEv',
    ))

  def classificationString(self) -> str:
    """
    Calls Qt's 'QString QQuick3DXrSpatialAnchor::classificationString()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#classificationString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DXrSpatialAnchor::classificationString() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor20classificationStringEv',
    )

  def has2DBounds(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DXrSpatialAnchor::has2DBounds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#has2DBounds
    """
    #  bool QQuick3DXrSpatialAnchor::has2DBounds() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor11has2DBoundsEv',
    )

  def has3DBounds(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DXrSpatialAnchor::has3DBounds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#has3DBounds
    """
    #  bool QQuick3DXrSpatialAnchor::has3DBounds() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor11has3DBoundsEv',
    )

  def offset2D(self) -> QVector2D:
    """
    Calls Qt's 'QVector2D QQuick3DXrSpatialAnchor::offset2D() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#offset2D

    Returns
    -------

    QVector2D
      A new cute QVector2D around the copy Qt gave back. Python owns it.
    """
    #  QVector2D QQuick3DXrSpatialAnchor::offset2D() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor8offset2DEv',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)

  def extent2D(self) -> QVector2D:
    """
    Calls Qt's 'QVector2D QQuick3DXrSpatialAnchor::extent2D() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#extent2D

    Returns
    -------

    QVector2D
      A new cute QVector2D around the copy Qt gave back. Python owns it.
    """
    #  QVector2D QQuick3DXrSpatialAnchor::extent2D() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor8extent2DEv',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)

  def identifier(self) -> str:
    """
    Calls Qt's 'QString QQuick3DXrSpatialAnchor::identifier() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#identifier

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DXrSpatialAnchor::identifier() const
    return self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor10identifierEv',
    )

  def roomLayoutUuids(self) -> QSet[QUuid]:
    """
    Calls Qt's 'QSet<QUuid> QQuick3DXrSpatialAnchor::roomLayoutUuids()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#roomLayoutUuids

    Returns
    -------

    QSet[QUuid]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QUuid> QQuick3DXrSpatialAnchor::roomLayoutUuids() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor15roomLayoutUuidsEv',
    )
    from ..QtCore import QUuid
    return QSet[QUuid]._cuteOwning(address)

  def spaceContainerUuids(self) -> QSet[QUuid]:
    """
    Calls Qt's 'QSet<QUuid> QQuick3DXrSpatialAnchor::spaceContainerUuids()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#spaceContainerUuids

    Returns
    -------

    QSet[QUuid]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QUuid> QQuick3DXrSpatialAnchor::spaceContainerUuids() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor19spaceContainerUuidsEv',
    )
    from ..QtCore import QUuid
    return QSet[QUuid]._cuteOwning(address)

  def space(self) -> QtQuick3DXr.XrSpaceId:
    """
    Calls Qt's 'QtQuick3DXr::XrSpaceId QQuick3DXrSpatialAnchor::space()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#space

    Returns
    -------

    QtQuick3DXr.XrSpaceId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtQuick3DXr.XrSpaceId(number)' gives.
    """
    #  QtQuick3DXr::XrSpaceId QQuick3DXrSpatialAnchor::space() const
    return QtQuick3DXr.XrSpaceId(self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor5spaceEv',
    ))

  def uuid(self) -> QUuid:
    """
    Calls Qt's 'QUuid QQuick3DXrSpatialAnchor::uuid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#uuid

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QQuick3DXrSpatialAnchor::uuid() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DXrSpatialAnchor4uuidEv',
    )
    from ..QtCore import QUuid
    return QUuid._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_space.SET
  def _setM_space(self, value: QtQuick3DXr.XrSpaceId) -> None:
    """
    Writes Qt's data member 'QtQuick3DXr::XrSpaceId
    QQuick3DXrSpatialAnchor::m_space'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtQuick3DXr.XrSpaceId):
      raise TypeException('m_space', value, QtQuick3DXr.XrSpaceId)
    #  writes the data member QtQuick3DXr::XrSpaceId
    #      QQuick3DXrSpatialAnchor::m_space
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor7m_space', value.value,
    )

  @m_uuid.SET
  def _setM_uuid(self, value: QUuid) -> None:
    """
    Writes Qt's data member 'QUuid QQuick3DXrSpatialAnchor::m_uuid'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUuid
    if not isinstance(value, QUuid):
      raise TypeException('m_uuid', value, QUuid)
    #  writes the data member QUuid QQuick3DXrSpatialAnchor::m_uuid
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor6m_uuid', self._valueOf(value),
    )

  @m_offset3D.SET
  def _setM_offset3D(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DXrSpatialAnchor::m_offset3D'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_offset3D', value, QVector3D)
    #  writes the data member QVector3D QQuick3DXrSpatialAnchor::m_offset3D
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor10m_offset3D',
        self._valueOf(value),
    )

  @m_extent3D.SET
  def _setM_extent3D(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DXrSpatialAnchor::m_extent3D'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_extent3D', value, QVector3D)
    #  writes the data member QVector3D QQuick3DXrSpatialAnchor::m_extent3D
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor10m_extent3D',
        self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DXrSpatialAnchor::m_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_position', value, QVector3D)
    #  writes the data member QVector3D QQuick3DXrSpatialAnchor::m_position
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor10m_position',
        self._valueOf(value),
    )

  @m_rotation.SET
  def _setM_rotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    QQuick3DXrSpatialAnchor::m_rotation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_rotation', value, QQuaternion)
    #  writes the data member QQuaternion QQuick3DXrSpatialAnchor::m_rotation
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor10m_rotation',
        self._valueOf(value),
    )

  @m_classification.SET
  def _setM_classification(self, value: Classification) -> None:
    """
    Writes Qt's data member 'QQuick3DXrSpatialAnchor::Classification
    QQuick3DXrSpatialAnchor::m_classification'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DXrSpatialAnchor.Classification):
      raise TypeException(
          'm_classification', value, QQuick3DXrSpatialAnchor.Classification)
    #  writes the data member Classification
    #      QQuick3DXrSpatialAnchor::m_classification
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor16m_classification',
        value.value,
    )

  @m_classificationString.SET
  def _setM_classificationString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuick3DXrSpatialAnchor::m_classificationString'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_classificationString', value, str)
    #  writes the data member QString
    #      QQuick3DXrSpatialAnchor::m_classificationString
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor22m_classificationString',
        value,
    )

  @m_roomLayoutUuids.SET
  def _setM_roomLayoutUuids(self, value: QSet[QUuid]) -> None:
    """
    Writes Qt's data member 'QSet<QUuid>
    QQuick3DXrSpatialAnchor::m_roomLayoutUuids'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QUuid
    if isinstance(value, (list, tuple)):
      value = QSet[QUuid](value)
    if not isinstance(value, QSet[QUuid]):
      raise TypeException('m_roomLayoutUuids', value, QSet[QUuid])
    #  writes the data member QSet<QUuid>
    #      QQuick3DXrSpatialAnchor::m_roomLayoutUuids
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor17m_roomLayoutUuids',
        self._valueOf(value),
    )

  @m_spaceContainerUuids.SET
  def _setM_spaceContainerUuids(self, value: QSet[QUuid]) -> None:
    """
    Writes Qt's data member 'QSet<QUuid>
    QQuick3DXrSpatialAnchor::m_spaceContainerUuids'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUuid
    if isinstance(value, (list, tuple)):
      value = QSet[QUuid](value)
    if not isinstance(value, QSet[QUuid]):
      raise TypeException('m_spaceContainerUuids', value, QSet[QUuid])
    #  writes the data member QSet<QUuid>
    #      QQuick3DXrSpatialAnchor::m_spaceContainerUuids
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor21m_spaceContainerUuids',
        self._valueOf(value),
    )

  @m_has2DBounds.SET
  def _setM_has2DBounds(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DXrSpatialAnchor::m_has2DBounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has2DBounds', value, bool)
    #  writes the data member bool QQuick3DXrSpatialAnchor::m_has2DBounds
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor13m_has2DBounds', value,
    )

  @m_has3DBounds.SET
  def _setM_has3DBounds(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DXrSpatialAnchor::m_has3DBounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has3DBounds', value, bool)
    #  writes the data member bool QQuick3DXrSpatialAnchor::m_has3DBounds
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor13m_has3DBounds', value,
    )

  @m_offset2D.SET
  def _setM_offset2D(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QQuick3DXrSpatialAnchor::m_offset2D'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_offset2D', value, QVector2D)
    #  writes the data member QVector2D QQuick3DXrSpatialAnchor::m_offset2D
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor10m_offset2D',
        self._valueOf(value),
    )

  @m_extent2D.SET
  def _setM_extent2D(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QQuick3DXrSpatialAnchor::m_extent2D'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_extent2D', value, QVector2D)
    #  writes the data member QVector2D QQuick3DXrSpatialAnchor::m_extent2D
    self.uglySide.call(
        'ritual_set_23QQuick3DXrSpatialAnchor10m_extent2D',
        self._valueOf(value),
    )

  @overload(QSet[QUuid])
  def setRoomLayoutUuids(self, newRoomLayoutUuids: QSet[QUuid]) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::setRoomLayoutUuids(const
    QSet<QUuid> &newRoomLayoutUuids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#setRoomLayoutUuids

    Parameters
    ----------

    newRoomLayoutUuids : QSet[QUuid]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QQuick3DXrSpatialAnchor::setRoomLayoutUuids(const QSet<QUuid>
    #      &newRoomLayoutUuids)
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor18setRoomLayoutUuidsERK4QSetI5QU'
        'uidE',
        self._valueOf(newRoomLayoutUuids),
    )

  @overload(QSet[QUuid])
  def setSpaceContainerUuids(
      self,
      newSpaceContainerUuids: QSet[QUuid],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::setSpaceContainerUuids(const
    QSet<QUuid> &newSpaceContainerUuids)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html

    Parameters
    ----------

    newSpaceContainerUuids : QSet[QUuid]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QQuick3DXrSpatialAnchor::setSpaceContainerUuids(const QSet<QUuid>
    #      &newSpaceContainerUuids)
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor22setSpaceContainerUuidsERK4QSet'
        'I5QUuidE',
        self._valueOf(newSpaceContainerUuids),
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
    Qt's
    'QQuick3DXrSpatialAnchor::QQuick3DXrSpatialAnchor(QtQuick3DXr::XrSpaceId
    space, QUuid &uuid, QObject *parent)': leans on
    'QQuick3DXrSpatialAnchor::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrSpatialAnchor.__init__' has no cute function yet. Qt's "
        "'QQuick3DXrSpatialAnchor::QQuick3DXrSpatialAnchor(QtQuick3DXr::XrSp"
        "aceId space, QUuid &uuid, QObject *parent)': leans on "
        "'QQuick3DXrSpatialAnchor::qt_metacall(QMetaObject::Call, int, "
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

  def offset3DChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::offset3DChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#offset3DChanged
    """
    #  void QQuick3DXrSpatialAnchor::offset3DChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor15offset3DChangedEv',
    )

  def extent3DChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::extent3DChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#extent3DChanged
    """
    #  void QQuick3DXrSpatialAnchor::extent3DChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor15extent3DChangedEv',
    )

  def positionChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::positionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#positionChanged
    """
    #  void QQuick3DXrSpatialAnchor::positionChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor15positionChangedEv',
    )

  def rotationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::rotationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#rotationChanged
    """
    #  void QQuick3DXrSpatialAnchor::rotationChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor15rotationChangedEv',
    )

  def classificationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::classificationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#classificationChanged
    """
    #  void QQuick3DXrSpatialAnchor::classificationChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor21classificationChangedEv',
    )

  def classificationStringChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::classificationStringChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html
    """
    #  void QQuick3DXrSpatialAnchor::classificationStringChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor27classificationStringChangedEv',
    )

  def has2DBoundsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::has2DBoundsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#has2DBoundsChanged
    """
    #  void QQuick3DXrSpatialAnchor::has2DBoundsChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor18has2DBoundsChangedEv',
    )

  def has3DBoundsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::has3DBoundsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#has3DBoundsChanged
    """
    #  void QQuick3DXrSpatialAnchor::has3DBoundsChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor18has3DBoundsChangedEv',
    )

  def offset2DChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::offset2DChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#offset2DChanged
    """
    #  void QQuick3DXrSpatialAnchor::offset2DChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor15offset2DChangedEv',
    )

  def extent2DChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrSpatialAnchor::extent2DChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrspatialanchor.html#extent2DChanged
    """
    #  void QQuick3DXrSpatialAnchor::extent2DChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DXrSpatialAnchor15extent2DChangedEv',
    )

  @staticmethod
  def setBounds2D(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrSpatialAnchor::setBounds2D(const QVector2D &offset,
    const QVector2D &extent)': leans on
    'QQuick3DXrSpatialAnchor::has2DBoundsChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrSpatialAnchor.setBounds2D' has no cute function yet. "
        "Qt's 'void QQuick3DXrSpatialAnchor::setBounds2D(const QVector2D "
        "&offset, const QVector2D &extent)': leans on "
        "'QQuick3DXrSpatialAnchor::has2DBoundsChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setBounds3D(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrSpatialAnchor::setBounds3D(const QVector3D &offset,
    const QVector3D &extent)': leans on
    'QQuick3DXrSpatialAnchor::has3DBoundsChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrSpatialAnchor.setBounds3D' has no cute function yet. "
        "Qt's 'void QQuick3DXrSpatialAnchor::setBounds3D(const QVector3D "
        "&offset, const QVector3D &extent)': leans on "
        "'QQuick3DXrSpatialAnchor::has3DBoundsChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setClassification(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrSpatialAnchor::setClassification(Classification
    newClassification)': leans on
    'QQuick3DXrSpatialAnchor::classificationChanged()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrSpatialAnchor.setClassification' has no cute function "
        "yet. Qt's 'void "
        "QQuick3DXrSpatialAnchor::setClassification(Classification "
        "newClassification)': leans on "
        "'QQuick3DXrSpatialAnchor::classificationChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setClassificationString(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrSpatialAnchor::setClassificationString(const QString
    &newClassificationString)': leans on
    'QQuick3DXrSpatialAnchor::classificationStringChanged()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrSpatialAnchor.setClassificationString' has no cute "
        "function yet. Qt's 'void "
        "QQuick3DXrSpatialAnchor::setClassificationString(const QString "
        "&newClassificationString)': leans on "
        "'QQuick3DXrSpatialAnchor::classificationStringChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setExtent3D(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrSpatialAnchor::setExtent3D(const QVector3D
    &newExtent)': leans on 'QQuick3DXrSpatialAnchor::extent3DChanged()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrSpatialAnchor.setExtent3D' has no cute function yet. "
        "Qt's 'void QQuick3DXrSpatialAnchor::setExtent3D(const QVector3D "
        "&newExtent)': leans on "
        "'QQuick3DXrSpatialAnchor::extent3DChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setOffset3D(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrSpatialAnchor::setOffset3D(const QVector3D
    &newOffset)': leans on 'QQuick3DXrSpatialAnchor::offset3DChanged()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrSpatialAnchor.setOffset3D' has no cute function yet. "
        "Qt's 'void QQuick3DXrSpatialAnchor::setOffset3D(const QVector3D "
        "&newOffset)': leans on "
        "'QQuick3DXrSpatialAnchor::offset3DChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setPosition(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrSpatialAnchor::setPosition(const QVector3D
    &newPosition)': leans on 'QQuick3DXrSpatialAnchor::positionChanged()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrSpatialAnchor.setPosition' has no cute function yet. "
        "Qt's 'void QQuick3DXrSpatialAnchor::setPosition(const QVector3D "
        "&newPosition)': leans on "
        "'QQuick3DXrSpatialAnchor::positionChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setRotation(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DXrSpatialAnchor::setRotation(const QQuaternion
    &newRotation)': leans on 'QQuick3DXrSpatialAnchor::rotationChanged()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DXrSpatialAnchor.setRotation' has no cute function yet. "
        "Qt's 'void QQuick3DXrSpatialAnchor::setRotation(const QQuaternion "
        "&newRotation)': leans on "
        "'QQuick3DXrSpatialAnchor::rotationChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")


#  Qt's 'QList<QQuick3DXrSpatialAnchor *>': the list of
#  QQuick3DXrSpatialAnchor, which 'QList[QQuick3DXrSpatialAnchor]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QQuick3DXrSpatialAnchor.
QList.createSpecialization(
    QQuick3DXrSpatialAnchor, 'address',
    make='ritual_list_make_QQuick3DXrSpatialAnchor_ptr',
    add='ritual_list_add_QQuick3DXrSpatialAnchor_ptr',
    size='ritual_list_size_QQuick3DXrSpatialAnchor_ptr',
    at='ritual_list_at_QQuick3DXrSpatialAnchor_ptr',
    drop='ritual_list_drop_QQuick3DXrSpatialAnchor_ptr',
)


#  Qt's 'QHash<QUuid, QQuick3DXrSpatialAnchor *>', which 'QHash[QUuid,
#  QQuick3DXrSpatialAnchor]' gives. It is completed here, in the file of the
#  class whose rituals it has.
from ..QtCore import QUuid
QHash.createSpecialization(
    QUuid, QQuick3DXrSpatialAnchor, 'address',
    keyCrossing='value',
    make='ritual_map_make_QHash_QUuid_QQuick3DXrSpatialAnchor_ptr',
    put='ritual_map_put_QHash_QUuid_QQuick3DXrSpatialAnchor_ptr',
    size='ritual_map_size_QHash_QUuid_QQuick3DXrSpatialAnchor_ptr',
    key='ritual_map_key_QHash_QUuid_QQuick3DXrSpatialAnchor_ptr',
    value='ritual_map_value_QHash_QUuid_QQuick3DXrSpatialAnchor_ptr',
    has='ritual_map_has_QHash_QUuid_QQuick3DXrSpatialAnchor_ptr',
    get='ritual_map_get_QHash_QUuid_QQuick3DXrSpatialAnchor_ptr',
    drop='ritual_map_drop_QHash_QUuid_QQuick3DXrSpatialAnchor_ptr',
)
