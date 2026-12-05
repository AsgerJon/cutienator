"""
Qt3DRender::QAbstractRayCasterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qabstractraycaster_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QAbstractRayCasterPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractRayCasterPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DRender::QAbstractRayCasterPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QAbstractRayCasterPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DRender::QAbstractRayCasterPrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QAbstractRayCasterPrivate that has a
  ritual and that Python can call so far, 5 names in all: 'get',
  'updateHitEntites', 'pick', 'dispatchHits', 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QAbstractRayCasterPrivate that Python can read are attributes,
  9 in all: 'm_rayCasterType', 'm_runMode', 'm_hits', 'm_position',
  'm_origin', 'm_direction', 'm_length', 'm_filterMode', 'm_layers'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractRayCasterPrivate
    *Qt3DRender::QAbstractRayCasterPrivate::get(const QAbstractRayCaster
    *obj)': takes in Python what 'QAbstractRayCasterPrivate
    *Qt3DRender::QAbstractRayCasterPrivate::get(QAbstractRayCaster *obj)'
    takes.
  - Qt's 'const QAbstractRayCaster
    *Qt3DRender::QAbstractRayCasterPrivate::q_func() const': takes in Python
    what 'QAbstractRayCaster
    *Qt3DRender::QAbstractRayCasterPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QAbstractRayCasterPrivate is created at the first
    use, not by 'Qt3DRender::QAbstractRayCasterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QAbstractRayCasterPrivate.
  """

  #  The enums Qt writes inside Qt3DRender::QAbstractRayCasterPrivate, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class RayCasterType(CuteNum):
    """
    The enum 'Qt3DRender::QAbstractRayCasterPrivate::RayCasterType' of Qt,
    with the 2 names Qt gives in it.
    """

    WorldSpaceRayCaster = Kee[int](0)
    ScreenScapeRayCaster = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DRender.QAbstractRayCaster'])
  @overload(NoneType)
  def get(
      obj: Optional[Qt3DRender.QAbstractRayCaster],
  ) -> Optional[QAbstractRayCasterPrivate]:
    """
    Calls Qt's 'QAbstractRayCasterPrivate
    *Qt3DRender::QAbstractRayCasterPrivate::get(QAbstractRayCaster *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstractraycasterprivate.html#get

    Parameters
    ----------

    obj : Optional[Qt3DRender.QAbstractRayCaster]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QAbstractRayCasterPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractRayCasterPrivate
    #      *Qt3DRender::QAbstractRayCasterPrivate::get(QAbstractRayCaster
    #      *obj)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate3getEPNS_18QAbstra'
        'ctRayCasterE',
        CuteMixin._addressOf(obj),
    )
    return QAbstractRayCasterPrivate._cuteAt(address)

  @staticmethod
  @overload(QList[WAIT['Qt3DRender.QRayCasterHit']], WAIT['Qt3DCore.QScene'])
  @overload(QList[WAIT['Qt3DRender.QRayCasterHit']], NoneType)
  def updateHitEntites(
      hits: QList[Qt3DRender.QRayCasterHit],
      scene: Optional[Qt3DCore.QScene],
  ) -> QList[Qt3DRender.QRayCasterHit]:
    """
    Calls Qt's 'void Qt3DRender::QAbstractRayCasterPrivate::updateHitEntites(
    QAbstractRayCaster::Hits &hits, Qt3DCore::QScene *scene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstractraycasterprivate.html

    Parameters
    ----------

    hits : QList[Qt3DRender.QRayCasterHit]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    scene : Optional[Qt3DCore.QScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[Qt3DRender.QRayCasterHit]
      What Qt left in 'hits', in that order.
    """
    #  void Qt3DRender::QAbstractRayCasterPrivate::updateHitEntites(
    #      QAbstractRayCaster::Hits &hits, Qt3DCore::QScene *scene)
    Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate16updateHitEntites'
        'ER5QListINS_13QRayCasterHitEEPN8Qt3DCore6QSceneE',
        CuteMixin._valueOf(hits), CuteMixin._addressOf(scene),
    )
    return hits

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QAbstractRayCasterPrivate'

  #  A C++ Qt3DRender::QAbstractRayCasterPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QAbstractRayCasterPrivate'

  #  The functions Qt calls itself that Qt3DRender::QAbstractRayCasterPrivate
  #  is the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'dispatchHits': (
          ('_ZN10Qt3DRender25QAbstractRayCasterPrivate12dispatchHitsERK5QLi'
           'stINS_13QRayCasterHitEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list',
                'QList|Qt3DRender:Qt3DRender.QRayCasterHit'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QAbstractRayCasterPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_rayCasterType = Field()
  m_runMode = Field()
  m_hits = Field()
  m_position = Field()
  m_origin = Field()
  m_direction = Field()
  m_length = Field()
  m_filterMode = Field()
  m_layers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rayCasterType.GET
  def _getM_rayCasterType(self) -> RayCasterType:
    """
    Reads Qt's data member
    'Qt3DRender::QAbstractRayCasterPrivate::RayCasterType
    Qt3DRender::QAbstractRayCasterPrivate::m_rayCasterType'.
    """
    #  reads the data member RayCasterType
    #      Qt3DRender::QAbstractRayCasterPrivate::m_rayCasterType
    return QAbstractRayCasterPrivate.RayCasterType(self.uglySide.call(
        'ritual_get_10Qt3DRender25QAbstractRayCasterPrivate15m_rayCasterTyp'
        'e',
    ))

  @m_runMode.GET
  def _getM_runMode(self) -> Qt3DRender.QAbstractRayCaster.RunMode:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractRayCaster::RunMode
    Qt3DRender::QAbstractRayCasterPrivate::m_runMode'.
    """
    #  reads the data member QAbstractRayCaster::RunMode
    #      Qt3DRender::QAbstractRayCasterPrivate::m_runMode
    return Qt3DRender.QAbstractRayCaster.RunMode(self.uglySide.call(
        'ritual_get_10Qt3DRender25QAbstractRayCasterPrivate9m_runMode',
    ))

  @m_hits.GET
  def _getM_hits(self) -> QList[Qt3DRender.QRayCasterHit]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractRayCaster::Hits
    Qt3DRender::QAbstractRayCasterPrivate::m_hits' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QAbstractRayCasterPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QAbstractRayCaster::Hits
    #      Qt3DRender::QAbstractRayCasterPrivate::m_hits
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender25QAbstractRayCasterPrivate6m_hits',
    )
    return QList[Qt3DRender.QRayCasterHit]._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    Qt3DRender::QAbstractRayCasterPrivate::m_position' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QAbstractRayCasterPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint
    #      Qt3DRender::QAbstractRayCasterPrivate::m_position
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender25QAbstractRayCasterPrivate10m_position',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_origin.GET
  def _getM_origin(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::QAbstractRayCasterPrivate::m_origin' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QAbstractRayCasterPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::QAbstractRayCasterPrivate::m_origin
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender25QAbstractRayCasterPrivate8m_origin',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_direction.GET
  def _getM_direction(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::QAbstractRayCasterPrivate::m_direction' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QAbstractRayCasterPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::QAbstractRayCasterPrivate::m_direction
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender25QAbstractRayCasterPrivate11m_direction',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_length.GET
  def _getM_length(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QAbstractRayCasterPrivate::m_length'.
    """
    #  reads the data member float
    #      Qt3DRender::QAbstractRayCasterPrivate::m_length
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QAbstractRayCasterPrivate8m_length',
    )

  @m_filterMode.GET
  def _getM_filterMode(self) -> Qt3DRender.QAbstractRayCaster.FilterMode:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractRayCaster::FilterMode
    Qt3DRender::QAbstractRayCasterPrivate::m_filterMode'.
    """
    #  reads the data member QAbstractRayCaster::FilterMode
    #      Qt3DRender::QAbstractRayCasterPrivate::m_filterMode
    return Qt3DRender.QAbstractRayCaster.FilterMode(self.uglySide.call(
        'ritual_get_10Qt3DRender25QAbstractRayCasterPrivate12m_filterMode',
    ))

  @m_layers.GET
  def _getM_layers(self) -> QList[Qt3DRender.QLayer]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QLayer *>
    Qt3DRender::QAbstractRayCasterPrivate::m_layers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QAbstractRayCasterPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QLayer *>
    #      Qt3DRender::QAbstractRayCasterPrivate::m_layers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender25QAbstractRayCasterPrivate8m_layers',
    )
    return QList[Qt3DRender.QLayer]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rayCasterType.SET
  def _setM_rayCasterType(self, value: RayCasterType) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QAbstractRayCasterPrivate::RayCasterType
    Qt3DRender::QAbstractRayCasterPrivate::m_rayCasterType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractRayCasterPrivate.RayCasterType):
      raise TypeException(
          'm_rayCasterType', value, QAbstractRayCasterPrivate.RayCasterType)
    #  writes the data member RayCasterType
    #      Qt3DRender::QAbstractRayCasterPrivate::m_rayCasterType
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QAbstractRayCasterPrivate15m_rayCasterTyp'
        'e',
        value.value,
    )

  @m_runMode.SET
  def _setM_runMode(
      self,
      value: Qt3DRender.QAbstractRayCaster.RunMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractRayCaster::RunMode
    Qt3DRender::QAbstractRayCasterPrivate::m_runMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractRayCaster.RunMode):
      raise TypeException(
          'm_runMode', value, Qt3DRender.QAbstractRayCaster.RunMode)
    #  writes the data member QAbstractRayCaster::RunMode
    #      Qt3DRender::QAbstractRayCasterPrivate::m_runMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QAbstractRayCasterPrivate9m_runMode',
        value.value,
    )

  @m_hits.SET
  def _setM_hits(self, value: QList[Qt3DRender.QRayCasterHit]) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractRayCaster::Hits
    Qt3DRender::QAbstractRayCasterPrivate::m_hits'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QRayCasterHit](value)
    if not isinstance(value, QList[Qt3DRender.QRayCasterHit]):
      raise TypeException('m_hits', value, QList[Qt3DRender.QRayCasterHit])
    #  writes the data member QAbstractRayCaster::Hits
    #      Qt3DRender::QAbstractRayCasterPrivate::m_hits
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QAbstractRayCasterPrivate6m_hits',
        self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    Qt3DRender::QAbstractRayCasterPrivate::m_position'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_position', value, QPoint)
    #  writes the data member QPoint
    #      Qt3DRender::QAbstractRayCasterPrivate::m_position
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QAbstractRayCasterPrivate10m_position',
        self._valueOf(value),
    )

  @m_origin.SET
  def _setM_origin(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::QAbstractRayCasterPrivate::m_origin'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_origin', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::QAbstractRayCasterPrivate::m_origin
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QAbstractRayCasterPrivate8m_origin',
        self._valueOf(value),
    )

  @m_direction.SET
  def _setM_direction(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::QAbstractRayCasterPrivate::m_direction'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_direction', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::QAbstractRayCasterPrivate::m_direction
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QAbstractRayCasterPrivate11m_direction',
        self._valueOf(value),
    )

  @m_length.SET
  def _setM_length(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QAbstractRayCasterPrivate::m_length'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_length', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QAbstractRayCasterPrivate::m_length
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QAbstractRayCasterPrivate8m_length', value,
    )

  @m_filterMode.SET
  def _setM_filterMode(
      self,
      value: Qt3DRender.QAbstractRayCaster.FilterMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractRayCaster::FilterMode
    Qt3DRender::QAbstractRayCasterPrivate::m_filterMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractRayCaster.FilterMode):
      raise TypeException(
          'm_filterMode', value, Qt3DRender.QAbstractRayCaster.FilterMode)
    #  writes the data member QAbstractRayCaster::FilterMode
    #      Qt3DRender::QAbstractRayCasterPrivate::m_filterMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QAbstractRayCasterPrivate12m_filterMode',
        value.value,
    )

  @m_layers.SET
  def _setM_layers(self, value: QList[Qt3DRender.QLayer]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QLayer *>
    Qt3DRender::QAbstractRayCasterPrivate::m_layers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QLayer](value)
    if not isinstance(value, QList[Qt3DRender.QLayer]):
      raise TypeException('m_layers', value, QList[Qt3DRender.QLayer])
    #  writes the data member QList<QLayer *>
    #      Qt3DRender::QAbstractRayCasterPrivate::m_layers
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QAbstractRayCasterPrivate8m_layers',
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
    'Qt3DRender::QAbstractRayCasterPrivate::QAbstractRayCasterPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstractraycasterprivate.html
    """
    #  Qt3DRender::QAbstractRayCasterPrivate::QAbstractRayCasterPrivate()
    self._noteCreation(QAbstractRayCasterPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender25QAbstractRayCasterPrivateC1Ev',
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

  def pick(self) -> QList[Qt3DRender.QRayCasterHit]:
    """
    Calls Qt's 'QAbstractRayCaster::Hits
    Qt3DRender::QAbstractRayCasterPrivate::pick()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstractraycasterprivate.html#pick

    Returns
    -------

    QList[Qt3DRender.QRayCasterHit]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QAbstractRayCaster::Hits Qt3DRender::QAbstractRayCasterPrivate::pick()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate4pickEv',
    )
    return QList[Qt3DRender.QRayCasterHit]._cuteOwning(address)

  @overload(QList[WAIT['Qt3DRender.QRayCasterHit']])
  def dispatchHits(self, hits: QList[Qt3DRender.QRayCasterHit]) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QAbstractRayCasterPrivate::dispatchHits(const
    QAbstractRayCaster::Hits &hits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstractraycasterprivate.html

    Parameters
    ----------

    hits : QList[Qt3DRender.QRayCasterHit]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::QAbstractRayCasterPrivate::dispatchHits(const
    #      QAbstractRayCaster::Hits &hits)
    ritual = (
        'ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate12dispatchHitsERK5'
        'QListINS_13QRayCasterHitEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender25QAbstractRayCasterPrivate12dispatchHi'
          'tsERK5QListINS_13QRayCasterHitEE')
    self.uglySide.call(ritual, self._valueOf(hits))

  def q_func(self) -> Optional[Qt3DRender.QAbstractRayCaster]:
    """
    Calls Qt's 'QAbstractRayCaster
    *Qt3DRender::QAbstractRayCasterPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qabstractraycasterprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QAbstractRayCaster]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractRayCaster *Qt3DRender::QAbstractRayCasterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender25QAbstractRayCasterPrivate6q_funcEv',
    )
    return Qt3DRender.QAbstractRayCaster._cuteAt(address)
