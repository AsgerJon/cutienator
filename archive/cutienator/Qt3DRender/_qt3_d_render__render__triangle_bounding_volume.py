"""
Qt3DRender::Render::TriangleBoundingVolume binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/triangleboundingvolume_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::TriangleBoundingVolume to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QMatrix4x4, QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TriangleBoundingVolume(Qt3DRender.RayCasting.QBoundingVolume):
  """
  The cute side of Qt's Qt3DRender::Render::TriangleBoundingVolume: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::TriangleBoundingVolume.

  It is built on the cute 'Qt3DRender::RayCasting::QBoundingVolume', as Qt's
  Qt3DRender::Render::TriangleBoundingVolume is built on Qt's
  Qt3DRender::RayCasting::QBoundingVolume, and has everything that class has.

  C++ hands a Qt3DRender::Render::TriangleBoundingVolume around as a copy, so
  every C++ Qt3DRender::Render::TriangleBoundingVolume behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::TriangleBoundingVolume that has
  a ritual and that Python can call so far, 11 names in all: 'id',
  'intersects', 'type', 'a', 'b', 'c', 'setA', 'setB', 'setC', 'transformed',
  'transform'. It can be made from Python, in 3 ways; see '__init__'. The
  data members of Qt's Qt3DRender::Render::TriangleBoundingVolume that Python
  can read are attributes, 4 in all: 'm_id', 'm_a', 'm_b', 'm_c'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::Render::TriangleBoundingVolume::~TriangleBoundingVolume()':
    the destructor: Python removes its C++
    Qt3DRender::Render::TriangleBoundingVolume by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::TriangleBoundingVolume is created at the
    first use, not by 'Qt3DRender::Render::TriangleBoundingVolume(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::TriangleBoundingVolume back gives
    a copy the ritual made for Python, in a new cute
    Qt3DRender::Render::TriangleBoundingVolume.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::TriangleBoundingVolume'

  #  Qt's '~Qt3DRender::Render::TriangleBoundingVolume()'. Naming it makes
  #  this a value class: Python owns every C++
  #  Qt3DRender::Render::TriangleBoundingVolume behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender6Render22TriangleBoundingVolumeD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::TriangleBoundingVolume,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_id = Field()
  m_a = Field()
  m_b = Field()
  m_c = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.GET
  def _getM_id(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::TriangleBoundingVolume::m_id' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::TriangleBoundingVolume. It keeps this object alive
    while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::TriangleBoundingVolume::m_id
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render22TriangleBoundingVolume4m_id',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_a.GET
  def _getM_a(self) -> QVector3D:
    """
    Reads Qt's data member 'Vector3D
    Qt3DRender::Render::TriangleBoundingVolume::m_a'.
    """
    #  reads the data member Vector3D
    #      Qt3DRender::Render::TriangleBoundingVolume::m_a
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render22TriangleBoundingVolume3m_a',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @m_b.GET
  def _getM_b(self) -> QVector3D:
    """
    Reads Qt's data member 'Vector3D
    Qt3DRender::Render::TriangleBoundingVolume::m_b'.
    """
    #  reads the data member Vector3D
    #      Qt3DRender::Render::TriangleBoundingVolume::m_b
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render22TriangleBoundingVolume3m_b',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @m_c.GET
  def _getM_c(self) -> QVector3D:
    """
    Reads Qt's data member 'Vector3D
    Qt3DRender::Render::TriangleBoundingVolume::m_c'.
    """
    #  reads the data member Vector3D
    #      Qt3DRender::Render::TriangleBoundingVolume::m_c
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render22TriangleBoundingVolume3m_c',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def id(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DRender::Render::TriangleBoundingVolume::id() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html#id

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::TriangleBoundingVolume::id()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume2idEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  @overload(WAIT['Qt3DRender.RayCasting.QRay3D'], int, int)
  @overload(WAIT['Qt3DRender.RayCasting.QRay3D'], int, NoneType)
  @overload(WAIT['Qt3DRender.RayCasting.QRay3D'], NoneType, int)
  @overload(WAIT['Qt3DRender.RayCasting.QRay3D'], NoneType, NoneType)
  def intersects(
      self,
      ray: Qt3DRender.RayCasting.QRay3D,
      q: Optional[int],
      uvw: Optional[int],
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::TriangleBoundingVolume::intersects(const
    RayCasting::QRay3D &ray, Vector3D *q, Vector3D *uvw) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html

    Parameters
    ----------

    ray : Qt3DRender.RayCasting.QRay3D
      Passed on as a value: Qt reads the C++ Qt3DRender::RayCasting::QRay3D,
      which stays Python's own.

    q : Optional[int]
      The address of a 'Vector3D', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    uvw : Optional[int]
      The address of a 'Vector3D', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  bool Qt3DRender::Render::TriangleBoundingVolume::intersects(const
    #      RayCasting::QRay3D &ray, Vector3D *q, Vector3D *uvw) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume10intersectsE'
        'RKNS_10RayCasting6QRay3DEP9QVector3DS7_',
        self._valueOf(ray), q, uvw,
    )

  def type(self) -> Qt3DRender.RayCasting.QBoundingVolume.Type:
    """
    Calls Qt's 'Type Qt3DRender::Render::TriangleBoundingVolume::type()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html#type

    Returns
    -------

    Qt3DRender.RayCasting.QBoundingVolume.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.RayCasting.QBoundingVolume.Type(number)' gives.
    """
    #  Type Qt3DRender::Render::TriangleBoundingVolume::type() const
    return Qt3DRender.RayCasting.QBoundingVolume.Type(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume4typeEv',
    ))

  def a(self) -> QVector3D:
    """
    Calls Qt's 'Vector3D Qt3DRender::Render::TriangleBoundingVolume::a()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html#a

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  Vector3D Qt3DRender::Render::TriangleBoundingVolume::a() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume1aEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def b(self) -> QVector3D:
    """
    Calls Qt's 'Vector3D Qt3DRender::Render::TriangleBoundingVolume::b()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html#b

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  Vector3D Qt3DRender::Render::TriangleBoundingVolume::b() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume1bEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def c(self) -> QVector3D:
    """
    Calls Qt's 'Vector3D Qt3DRender::Render::TriangleBoundingVolume::c()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html#c

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  Vector3D Qt3DRender::Render::TriangleBoundingVolume::c() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume1cEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QMatrix4x4)
  def transformed(self, mat: QMatrix4x4) -> TriangleBoundingVolume:
    """
    Calls Qt's 'TriangleBoundingVolume
    Qt3DRender::Render::TriangleBoundingVolume::transformed(const Matrix4x4
    &mat) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html

    Parameters
    ----------

    mat : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    TriangleBoundingVolume
      A new cute Qt3DRender::Render::TriangleBoundingVolume around the copy
      Qt gave back. Python owns it.
    """
    #  TriangleBoundingVolume
    #      Qt3DRender::Render::TriangleBoundingVolume::transformed(const
    #      Matrix4x4 &mat) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render22TriangleBoundingVolume11transformed'
        'ERK10QMatrix4x4',
        self._valueOf(mat),
    )
    return TriangleBoundingVolume._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.SET
  def _setM_id(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::TriangleBoundingVolume::m_id'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_id', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::TriangleBoundingVolume::m_id
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render22TriangleBoundingVolume4m_id',
        self._valueOf(value),
    )

  @m_a.SET
  def _setM_a(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'Vector3D
    Qt3DRender::Render::TriangleBoundingVolume::m_a'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_a', value, QVector3D)
    #  writes the data member Vector3D
    #      Qt3DRender::Render::TriangleBoundingVolume::m_a
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render22TriangleBoundingVolume3m_a',
        self._valueOf(value),
    )

  @m_b.SET
  def _setM_b(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'Vector3D
    Qt3DRender::Render::TriangleBoundingVolume::m_b'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_b', value, QVector3D)
    #  writes the data member Vector3D
    #      Qt3DRender::Render::TriangleBoundingVolume::m_b
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render22TriangleBoundingVolume3m_b',
        self._valueOf(value),
    )

  @m_c.SET
  def _setM_c(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'Vector3D
    Qt3DRender::Render::TriangleBoundingVolume::m_c'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_c', value, QVector3D)
    #  writes the data member Vector3D
    #      Qt3DRender::Render::TriangleBoundingVolume::m_c
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render22TriangleBoundingVolume3m_c',
        self._valueOf(value),
    )

  @overload(QVector3D)
  def setA(self, a: QVector3D) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::TriangleBoundingVolume::setA(const
    Vector3D &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html#setA

    Parameters
    ----------

    a : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void Qt3DRender::Render::TriangleBoundingVolume::setA(const Vector3D
    #      &a)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render22TriangleBoundingVolume4setAERK9QVect'
        'or3D',
        self._valueOf(a),
    )

  @overload(QVector3D)
  def setB(self, b: QVector3D) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::TriangleBoundingVolume::setB(const
    Vector3D &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html#setB

    Parameters
    ----------

    b : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void Qt3DRender::Render::TriangleBoundingVolume::setB(const Vector3D
    #      &b)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render22TriangleBoundingVolume4setBERK9QVect'
        'or3D',
        self._valueOf(b),
    )

  @overload(QVector3D)
  def setC(self, c: QVector3D) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::TriangleBoundingVolume::setC(const
    Vector3D &c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html#setC

    Parameters
    ----------

    c : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void Qt3DRender::Render::TriangleBoundingVolume::setC(const Vector3D
    #      &c)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render22TriangleBoundingVolume4setCERK9QVect'
        'or3D',
        self._valueOf(c),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TriangleBoundingVolume:
    """
    Gives a new Qt3DRender::Render::TriangleBoundingVolume made by Qt's copy
    constructor: a C++ Qt3DRender::Render::TriangleBoundingVolume of its own,
    which Python owns, holding what this one holds.
    """
    return TriangleBoundingVolume(self)

  def __deepcopy__(self, memo: dict) -> TriangleBoundingVolume:
    """As '__copy__': C++ copies a Qt3DRender::Render::TriangleBoundingVolume whole."""
    return TriangleBoundingVolume(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::TriangleBoundingVolume::TriangleBoundingVolume()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html
    """
    #  Qt3DRender::Render::TriangleBoundingVolume::TriangleBoundingVolume()
    self._noteCreation(TriangleBoundingVolume, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render22TriangleBoundingVolumeC1Ev',
    ))

  @overload(WAIT['Qt3DCore.QNodeId'], QVector3D, QVector3D, QVector3D)
  def __init__(
      self,
      id: Qt3DCore.QNodeId,
      a: QVector3D,
      b: QVector3D,
      c: QVector3D,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::TriangleBoundingVolume::TriangleBoundingVolume(
    Qt3DCore::QNodeId id, const Vector3D &a, const Vector3D &b, const
    Vector3D &c)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    a : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    b : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    c : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  Qt3DRender::Render::TriangleBoundingVolume::
    #      TriangleBoundingVolume(Qt3DCore::QNodeId id, const Vector3D &a,
    #      const Vector3D &b, const Vector3D &c)
    self._noteCreation(TriangleBoundingVolume, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render22TriangleBoundingVolumeC1EN8Qt3DCore7'
        'QNodeIdERK9QVector3DS6_S6_',
        self._valueOf(id), self._valueOf(a), self._valueOf(b),
        self._valueOf(c),
    ))

  @overload(THIS)
  def __init__(self, other: TriangleBoundingVolume) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::TriangleBoundingVolume::TriangleBoundingVolume(const
    Qt3DRender::Render::TriangleBoundingVolume &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html

    Parameters
    ----------

    other : TriangleBoundingVolume
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::TriangleBoundingVolume, which stays Python's own.
    """
    #  Qt3DRender::Render::TriangleBoundingVolume::
    #      TriangleBoundingVolume(const
    #      Qt3DRender::Render::TriangleBoundingVolume &other)
    self._noteCreation(TriangleBoundingVolume, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render22TriangleBoundingVolumeC1ERKS1_',
        self._valueOf(other),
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

  @overload(QMatrix4x4)
  def transform(self, mat: QMatrix4x4) -> Optional[TriangleBoundingVolume]:
    """
    Calls Qt's 'TriangleBoundingVolume
    &Qt3DRender::Render::TriangleBoundingVolume::transform(const Matrix4x4
    &mat)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-triangleboundingvolume.html

    Parameters
    ----------

    mat : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    Returns
    -------

    Optional[TriangleBoundingVolume]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  TriangleBoundingVolume
    #      &Qt3DRender::Render::TriangleBoundingVolume::transform(const
    #      Matrix4x4 &mat)
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render22TriangleBoundingVolume9transformERK1'
        '0QMatrix4x4',
        self._valueOf(mat),
    )
    return TriangleBoundingVolume._cuteAt(address)
