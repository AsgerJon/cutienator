"""
QQuick3DPhysicsMesh binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qphysicsmeshutils_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DPhysicsMesh to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtQuick3D import QQuick3DGeometry
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DGeometry = WAIT['QQuick3DGeometry']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DPhysicsMesh(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DPhysicsMesh: a plain Python object standing
  in front of one C++ QQuick3DPhysicsMesh.

  C++ hands a QQuick3DPhysicsMesh around as a copy, so every C++
  QQuick3DPhysicsMesh behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuick3DPhysicsMesh that has a ritual and that
  Python can call so far, 2 names in all: 'ref', 'deref'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQuick3DPhysicsMesh that Python can read are attributes, 7 in all:
  'm_meshPath', 'm_meshGeometry', 'm_ssgMesh', 'm_posOffset', 'm_convexMesh',
  'm_triangleMesh', 'refCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DPhysicsMesh::~QQuick3DPhysicsMesh()': the destructor:
    Python removes its C++ QQuick3DPhysicsMesh by it, and has no other use
    for it.
  - Qt's 'writes the data member physx::PxConvexMesh *
    QQuick3DPhysicsMesh::m_convexMesh': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member physx::PxTriangleMesh *
    QQuick3DPhysicsMesh::m_triangleMesh': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  9 of the 15 functions Qt declares: 4 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 leans on
  'lcQuick3dPhysics()', which Qt's source does not mark for use from outside
  Qt and has no code for that could be taken; 2 leans on
  'QQuick3DPhysicsMesh; 1 cannot be called and cannot be called through the
  meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQuick3DPhysicsMesh is created at the first use, not by
    'QQuick3DPhysicsMesh(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DPhysicsMesh back gives a copy the ritual made
    for Python, in a new cute QQuick3DPhysicsMesh.
  - Each name of Qt's QQuick3DPhysicsMesh that has no cute function yet,
    'bounds', 'convexMesh', 'convexMeshGeometrySource',
    'convexMeshQmlSource', 'loadSsgMesh', 'positions', 'triangleMesh',
    'triangleMeshGeometrySource', 'triangleMeshQmlSource', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuick3DPhysicsMesh, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class MeshType(CuteNum):
    """
    The enum 'QQuick3DPhysicsMesh::MeshType' of Qt, with the 2 names Qt gives
    in it.
    """

    Convex = Kee[int](0)
    Triangle = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DPhysicsMesh'

  #  What C++ makes a QQuick3DPhysicsMesh of, unasked, where a
  #  QQuick3DPhysicsMesh is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuick3DPhysicsMesh is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str', 'QQuick3DGeometry',)

  #  Qt's '~QQuick3DPhysicsMesh()'. Naming it makes this a value class:
  #  Python owns every C++ QQuick3DPhysicsMesh behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QQuick3DPhysicsMeshD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DPhysicsMesh, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_meshPath = Field()
  m_meshGeometry = Field()
  m_ssgMesh = Field()
  m_posOffset = Field()
  m_convexMesh = Field()
  m_triangleMesh = Field()
  refCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_meshPath.GET
  def _getM_meshPath(self) -> str:
    """
    Reads Qt's data member 'QString QQuick3DPhysicsMesh::m_meshPath'.
    """
    #  reads the data member QString QQuick3DPhysicsMesh::m_meshPath
    return self.uglySide.call('ritual_get_19QQuick3DPhysicsMesh10m_meshPath')

  @m_meshGeometry.GET
  def _getM_meshGeometry(self) -> Optional[QQuick3DGeometry]:
    """
    Reads Qt's data member 'const QQuick3DGeometry *
    QQuick3DPhysicsMesh::m_meshGeometry'.
    """
    #  reads the data member const QQuick3DGeometry *
    #      QQuick3DPhysicsMesh::m_meshGeometry
    address = self.uglySide.call(
        'ritual_get_19QQuick3DPhysicsMesh14m_meshGeometry',
    )
    from ..QtQuick3D import QQuick3DGeometry
    return QQuick3DGeometry._cuteAt(address)

  @m_ssgMesh.GET
  def _getM_ssgMesh(self) -> QSSGMesh.Mesh:
    """
    Reads Qt's data member 'QSSGMesh::Mesh QQuick3DPhysicsMesh::m_ssgMesh' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DPhysicsMesh. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGMesh::Mesh QQuick3DPhysicsMesh::m_ssgMesh
    address = self.uglySide.call(
        'ritual_get_19QQuick3DPhysicsMesh9m_ssgMesh',
    )
    return QSSGMesh.Mesh._cuteInside(address, self)

  @m_posOffset.GET
  def _getM_posOffset(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DPhysicsMesh::m_posOffset'.
    """
    #  reads the data member int QQuick3DPhysicsMesh::m_posOffset
    return self.uglySide.call(
        'ritual_get_19QQuick3DPhysicsMesh11m_posOffset',
    )

  @m_convexMesh.GET
  def _getM_convexMesh(self) -> Optional[int]:
    """
    Reads Qt's data member 'physx::PxConvexMesh *
    QQuick3DPhysicsMesh::m_convexMesh'.
    """
    #  reads the data member physx::PxConvexMesh *
    #      QQuick3DPhysicsMesh::m_convexMesh
    return self.uglySide.call(
        'ritual_get_19QQuick3DPhysicsMesh12m_convexMesh',
    )

  @m_triangleMesh.GET
  def _getM_triangleMesh(self) -> Optional[int]:
    """
    Reads Qt's data member 'physx::PxTriangleMesh *
    QQuick3DPhysicsMesh::m_triangleMesh'.
    """
    #  reads the data member physx::PxTriangleMesh *
    #      QQuick3DPhysicsMesh::m_triangleMesh
    return self.uglySide.call(
        'ritual_get_19QQuick3DPhysicsMesh14m_triangleMesh',
    )

  @refCount.GET
  def _getRefCount(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DPhysicsMesh::refCount'.
    """
    #  reads the data member int QQuick3DPhysicsMesh::refCount
    return self.uglySide.call('ritual_get_19QQuick3DPhysicsMesh8refCount')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_meshPath.SET
  def _setM_meshPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuick3DPhysicsMesh::m_meshPath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_meshPath', value, str)
    #  writes the data member QString QQuick3DPhysicsMesh::m_meshPath
    self.uglySide.call('ritual_set_19QQuick3DPhysicsMesh10m_meshPath', value)

  @m_meshGeometry.SET
  def _setM_meshGeometry(self, value: QQuick3DGeometry) -> None:
    """
    Writes Qt's data member 'const QQuick3DGeometry *
    QQuick3DPhysicsMesh::m_meshGeometry'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DGeometry
    if not isinstance(value, (QQuick3DGeometry, NoneType)):
      raise TypeException(
          'm_meshGeometry', value, QQuick3DGeometry, NoneType)
    #  writes the data member const QQuick3DGeometry *
    #      QQuick3DPhysicsMesh::m_meshGeometry
    self.uglySide.call(
        'ritual_set_19QQuick3DPhysicsMesh14m_meshGeometry',
        self._addressOf(value),
    )

  @m_ssgMesh.SET
  def _setM_ssgMesh(self, value: QSSGMesh.Mesh) -> None:
    """
    Writes Qt's data member 'QSSGMesh::Mesh QQuick3DPhysicsMesh::m_ssgMesh'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGMesh.Mesh):
      raise TypeException('m_ssgMesh', value, QSSGMesh.Mesh)
    #  writes the data member QSSGMesh::Mesh QQuick3DPhysicsMesh::m_ssgMesh
    self.uglySide.call(
        'ritual_set_19QQuick3DPhysicsMesh9m_ssgMesh', self._valueOf(value),
    )

  @m_posOffset.SET
  def _setM_posOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DPhysicsMesh::m_posOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_posOffset', value, int)
    #  writes the data member int QQuick3DPhysicsMesh::m_posOffset
    self.uglySide.call(
        'ritual_set_19QQuick3DPhysicsMesh11m_posOffset', value,
    )

  @refCount.SET
  def _setRefCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DPhysicsMesh::refCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('refCount', value, int)
    #  writes the data member int QQuick3DPhysicsMesh::refCount
    self.uglySide.call('ritual_set_19QQuick3DPhysicsMesh8refCount', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DPhysicsMesh:
    """
    Gives a new QQuick3DPhysicsMesh made by Qt's copy constructor: a C++
    QQuick3DPhysicsMesh of its own, which Python owns, holding what this one
    holds.
    """
    return QQuick3DPhysicsMesh(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DPhysicsMesh:
    """As '__copy__': C++ copies a QQuick3DPhysicsMesh whole."""
    return QQuick3DPhysicsMesh(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, qmlSource: str) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DPhysicsMesh::QQuick3DPhysicsMesh(const QString &qmlSource)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dphysicsmesh.html#QQuick3DPhysicsMesh

    Parameters
    ----------

    qmlSource : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQuick3DPhysicsMesh::QQuick3DPhysicsMesh(const QString &qmlSource)
    self._noteCreation(QQuick3DPhysicsMesh, lambda: Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN19QQuick3DPhysicsMeshC1ERK7QString',
        qmlSource,
    ))

  @overload(QQuick3DGeometry)
  @overload(NoneType)
  def __init__(self, geometrySource: Optional[QQuick3DGeometry]) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DPhysicsMesh::QQuick3DPhysicsMesh(const QQuick3DGeometry
    *geometrySource)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dphysicsmesh.html#QQuick3DPhysicsMesh

    Parameters
    ----------

    geometrySource : Optional[QQuick3DGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuick3DPhysicsMesh::QQuick3DPhysicsMesh(const QQuick3DGeometry
    #      *geometrySource)
    self._noteCreation(QQuick3DPhysicsMesh, lambda: Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN19QQuick3DPhysicsMeshC1EPK16QQuick3DGeometry',
        self._addressOf(geometrySource),
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DPhysicsMesh) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DPhysicsMesh::QQuick3DPhysicsMesh(const QQuick3DPhysicsMesh
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dphysicsmesh.html#QQuick3DPhysicsMesh

    Parameters
    ----------

    other : QQuick3DPhysicsMesh
      Passed on as a value: Qt reads the C++ QQuick3DPhysicsMesh, which stays
      Python's own.
    """
    #  QQuick3DPhysicsMesh::QQuick3DPhysicsMesh(const QQuick3DPhysicsMesh
    #      &other)
    self._noteCreation(QQuick3DPhysicsMesh, lambda: Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN19QQuick3DPhysicsMeshC1ERKS_',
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

  def ref(self) -> None:
    """
    Calls Qt's 'void QQuick3DPhysicsMesh::ref()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dphysicsmesh.html#ref
    """
    #  void QQuick3DPhysicsMesh::ref()
    self.uglySide.call('ritual_ZN19QQuick3DPhysicsMesh3refEv')

  def deref(self) -> int:
    """
    Calls Qt's 'int QQuick3DPhysicsMesh::deref()'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dphysicsmesh.html#deref
    """
    #  int QQuick3DPhysicsMesh::deref()
    return self.uglySide.call('ritual_ZN19QQuick3DPhysicsMesh5derefEv')

  @staticmethod
  def bounds(*__, **_) -> Never:
    """
    Qt's 'QPair<QVector3D, QVector3D> QQuick3DPhysicsMesh::bounds()': leans
    on 'lcQuick3dPhysics()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DPhysicsMesh.bounds' has no cute function yet. Qt's "
        "'QPair<QVector3D, QVector3D> QQuick3DPhysicsMesh::bounds()': leans "
        "on 'lcQuick3dPhysics()', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def convexMesh(*__, **_) -> Never:
    """
    Qt's 'physx::PxConvexMesh *QQuick3DPhysicsMesh::convexMesh()': leans on
    'QQuick3DPhysicsMesh::convexMeshQmlSource()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DPhysicsMesh.convexMesh' has no cute function yet. Qt's "
        "'physx::PxConvexMesh *QQuick3DPhysicsMesh::convexMesh()': leans on "
        "'QQuick3DPhysicsMesh::convexMeshQmlSource()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def convexMeshGeometrySource(*__, **_) -> Never:
    """
    Qt's 'physx::PxConvexMesh
    *QQuick3DPhysicsMesh::convexMeshGeometrySource()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: no type named 'PxConvexMeshDesc' in namespace 'physx'; did you mean
    'PxConvexMesh'?.
    """
    raise NotImplementedError(
        "'QQuick3DPhysicsMesh.convexMeshGeometrySource' has no cute "
        "function yet. Qt's 'physx::PxConvexMesh "
        "*QQuick3DPhysicsMesh::convexMeshGeometrySource()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: no type named 'PxConvexMeshDesc' in namespace "
        "'physx'; did you mean 'PxConvexMesh'?.")

  @staticmethod
  def convexMeshQmlSource(*__, **_) -> Never:
    """
    Qt's 'physx::PxConvexMesh *QQuick3DPhysicsMesh::convexMeshQmlSource()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: no type named 'PxConvexMeshDesc' in
    namespace 'physx'; did you mean 'PxConvexMesh'?.
    """
    raise NotImplementedError(
        "'QQuick3DPhysicsMesh.convexMeshQmlSource' has no cute function "
        "yet. Qt's 'physx::PxConvexMesh "
        "*QQuick3DPhysicsMesh::convexMeshQmlSource()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: no type named 'PxConvexMeshDesc' in namespace "
        "'physx'; did you mean 'PxConvexMesh'?.")

  @staticmethod
  def loadSsgMesh(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DPhysicsMesh::loadSsgMesh()': leans on
    'lcQuick3dPhysics()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DPhysicsMesh.loadSsgMesh' has no cute function yet. Qt's "
        "'void QQuick3DPhysicsMesh::loadSsgMesh()': leans on "
        "'lcQuick3dPhysics()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def positions(*__, **_) -> Never:
    """
    Qt's 'QList<QVector3D> QQuick3DPhysicsMesh::positions()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQuick3DPhysicsMesh.positions' has no cute function yet. Qt's "
        "'QList<QVector3D> QQuick3DPhysicsMesh::positions()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def triangleMesh(*__, **_) -> Never:
    """
    Qt's 'physx::PxTriangleMesh *QQuick3DPhysicsMesh::triangleMesh()': leans
    on 'QQuick3DPhysicsMesh::triangleMeshQmlSource()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DPhysicsMesh.triangleMesh' has no cute function yet. Qt's "
        "'physx::PxTriangleMesh *QQuick3DPhysicsMesh::triangleMesh()': "
        "leans on 'QQuick3DPhysicsMesh::triangleMeshQmlSource()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def triangleMeshGeometrySource(*__, **_) -> Never:
    """
    Qt's 'physx::PxTriangleMesh
    *QQuick3DPhysicsMesh::triangleMeshGeometrySource()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: no type named 'PxTriangleMeshDesc' in namespace 'physx'; did you
    mean 'PxTriangleMesh'?.
    """
    raise NotImplementedError(
        "'QQuick3DPhysicsMesh.triangleMeshGeometrySource' has no cute "
        "function yet. Qt's 'physx::PxTriangleMesh "
        "*QQuick3DPhysicsMesh::triangleMeshGeometrySource()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: no type named 'PxTriangleMeshDesc' in "
        "namespace 'physx'; did you mean 'PxTriangleMesh'?.")

  @staticmethod
  def triangleMeshQmlSource(*__, **_) -> Never:
    """
    Qt's 'physx::PxTriangleMesh
    *QQuick3DPhysicsMesh::triangleMeshQmlSource()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    no type named 'PxTriangleMeshDesc' in namespace 'physx'; did you mean
    'PxTriangleMesh'?.
    """
    raise NotImplementedError(
        "'QQuick3DPhysicsMesh.triangleMeshQmlSource' has no cute function "
        "yet. Qt's 'physx::PxTriangleMesh "
        "*QQuick3DPhysicsMesh::triangleMeshQmlSource()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: no type named 'PxTriangleMeshDesc' in namespace "
        "'physx'; did you mean 'PxTriangleMesh'?.")
