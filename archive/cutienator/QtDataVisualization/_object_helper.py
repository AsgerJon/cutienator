"""
ObjectHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/objecthelper_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ObjectHelper to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import AbstractObjectHelper

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtGui import QVector2D, QVector3D


class ObjectHelper(AbstractObjectHelper):
  """
  The cute side of Qt's ObjectHelper: a plain Python object standing in front
  of one C++ ObjectHelper.

  It is built on the cute 'AbstractObjectHelper', as Qt's ObjectHelper is
  built on Qt's AbstractObjectHelper, and has everything that class has.

  C++ hands a ObjectHelper around as a copy, so every C++ ObjectHelper behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ObjectHelper that has a ritual and that Python can
  call so far, 5 names in all: 'objectFile', 'indices', 'indexedvertices',
  'indexedUVs', 'indexedNormals'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's ObjectHelper that Python can read are
  attributes, 5 in all: 'm_objectFile', 'm_indices', 'm_indexedVertices',
  'm_indexedUVs', 'm_indexedNormals'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ObjectHelper::~ObjectHelper()': the destructor: Python removes its
    C++ ObjectHelper by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 12 functions Qt declares: 3 leans on 'MeshLoader; 2 takes or gives
  a type that cannot be passed yet.

  What to expect
  --------------

  - The C++ ObjectHelper is created at the first use, not by
    'ObjectHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ObjectHelper back gives a copy the ritual made for
    Python, in a new cute ObjectHelper.
  - Each name of Qt's ObjectHelper that has no cute function yet,
    'getObjectHelper', 'load', 'releaseObjectHelper', 'resetObjectHelper',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ObjectHelper'

  #  A C++ ObjectHelper Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ObjectHelper'

  #  Qt's '~ObjectHelper()'. Naming it makes this a value class: Python owns
  #  every C++ ObjectHelper behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12ObjectHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ObjectHelper, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_objectFile = Field()
  m_indices = Field()
  m_indexedVertices = Field()
  m_indexedUVs = Field()
  m_indexedNormals = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectFile.GET
  def _getM_objectFile(self) -> str:
    """
    Reads Qt's data member 'QString ObjectHelper::m_objectFile'.
    """
    #  reads the data member QString ObjectHelper::m_objectFile
    return self.uglySide.call('ritual_get_12ObjectHelper12m_objectFile')

  @m_indices.GET
  def _getM_indices(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<GLuint> ObjectHelper::m_indices' in place:
    what it gives stands for the member itself, and a change made through it
    changes this ObjectHelper. It keeps this object alive while it is held.
    """
    #  reads the data member QList<GLuint> ObjectHelper::m_indices
    address = self.uglySide.call('ritual_get_12ObjectHelper9m_indices')
    return QList['quint32']._cuteInside(address, self)

  @m_indexedVertices.GET
  def _getM_indexedVertices(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QList<QVector3D> ObjectHelper::m_indexedVertices'
    in place: what it gives stands for the member itself, and a change made
    through it changes this ObjectHelper. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QVector3D> ObjectHelper::m_indexedVertices
    address = self.uglySide.call(
        'ritual_get_12ObjectHelper17m_indexedVertices',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  @m_indexedUVs.GET
  def _getM_indexedUVs(self) -> QList[QVector2D]:
    """
    Reads Qt's data member 'QList<QVector2D> ObjectHelper::m_indexedUVs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this ObjectHelper. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QVector2D> ObjectHelper::m_indexedUVs
    address = self.uglySide.call('ritual_get_12ObjectHelper12m_indexedUVs')
    from ..QtGui import QVector2D
    return QList[QVector2D]._cuteInside(address, self)

  @m_indexedNormals.GET
  def _getM_indexedNormals(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QList<QVector3D> ObjectHelper::m_indexedNormals'
    in place: what it gives stands for the member itself, and a change made
    through it changes this ObjectHelper. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QVector3D> ObjectHelper::m_indexedNormals
    address = self.uglySide.call(
        'ritual_get_12ObjectHelper16m_indexedNormals',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  def indices(self) -> QList['quint32']:
    """
    Calls Qt's 'const QList<GLuint> &ObjectHelper::indices() const'.

    Qt's own words: https://doc.qt.io/qt-6/objecthelper.html#indices

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<GLuint> &ObjectHelper::indices() const
    address = self.uglySide.call('ritual_ZNK12ObjectHelper7indicesEv')
    return QList['quint32']._cuteOwning(address)

  def indexedvertices(self) -> QList[QVector3D]:
    """
    Calls Qt's 'const QList<QVector3D> &ObjectHelper::indexedvertices()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/objecthelper.html#indexedvertices

    Returns
    -------

    QList[QVector3D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QVector3D> &ObjectHelper::indexedvertices() const
    address = self.uglySide.call(
        'ritual_ZNK12ObjectHelper15indexedverticesEv',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteOwning(address)

  def indexedUVs(self) -> QList[QVector2D]:
    """
    Calls Qt's 'const QList<QVector2D> &ObjectHelper::indexedUVs() const'.

    Qt's own words: https://doc.qt.io/qt-6/objecthelper.html#indexedUVs

    Returns
    -------

    QList[QVector2D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QVector2D> &ObjectHelper::indexedUVs() const
    address = self.uglySide.call('ritual_ZNK12ObjectHelper10indexedUVsEv')
    from ..QtGui import QVector2D
    return QList[QVector2D]._cuteOwning(address)

  def indexedNormals(self) -> QList[QVector3D]:
    """
    Calls Qt's 'const QList<QVector3D> &ObjectHelper::indexedNormals()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/objecthelper.html#indexedNormals

    Returns
    -------

    QList[QVector3D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QVector3D> &ObjectHelper::indexedNormals() const
    address = self.uglySide.call(
        'ritual_ZNK12ObjectHelper14indexedNormalsEv',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectFile.SET
  def _setM_objectFile(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ObjectHelper::m_objectFile'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_objectFile', value, str)
    #  writes the data member QString ObjectHelper::m_objectFile
    self.uglySide.call('ritual_set_12ObjectHelper12m_objectFile', value)

  @m_indices.SET
  def _setM_indices(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<GLuint> ObjectHelper::m_indices'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('m_indices', value, QList['quint32'])
    #  writes the data member QList<GLuint> ObjectHelper::m_indices
    self.uglySide.call(
        'ritual_set_12ObjectHelper9m_indices', self._valueOf(value),
    )

  @m_indexedVertices.SET
  def _setM_indexedVertices(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QList<QVector3D>
    ObjectHelper::m_indexedVertices'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_indexedVertices', value, QList[QVector3D])
    #  writes the data member QList<QVector3D>
    #      ObjectHelper::m_indexedVertices
    self.uglySide.call(
        'ritual_set_12ObjectHelper17m_indexedVertices', self._valueOf(value),
    )

  @m_indexedUVs.SET
  def _setM_indexedUVs(self, value: QList[QVector2D]) -> None:
    """
    Writes Qt's data member 'QList<QVector2D> ObjectHelper::m_indexedUVs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if isinstance(value, (list, tuple)):
      value = QList[QVector2D](value)
    if not isinstance(value, QList[QVector2D]):
      raise TypeException('m_indexedUVs', value, QList[QVector2D])
    #  writes the data member QList<QVector2D> ObjectHelper::m_indexedUVs
    self.uglySide.call(
        'ritual_set_12ObjectHelper12m_indexedUVs', self._valueOf(value),
    )

  @m_indexedNormals.SET
  def _setM_indexedNormals(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QList<QVector3D>
    ObjectHelper::m_indexedNormals'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_indexedNormals', value, QList[QVector3D])
    #  writes the data member QList<QVector3D> ObjectHelper::m_indexedNormals
    self.uglySide.call(
        'ritual_set_12ObjectHelper16m_indexedNormals', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ObjectHelper:
    """
    Gives a new ObjectHelper made by Qt's copy constructor: a C++
    ObjectHelper of its own, which Python owns, holding what this one holds.
    """
    return ObjectHelper(self)

  def __deepcopy__(self, memo: dict) -> ObjectHelper:
    """As '__copy__': C++ copies a ObjectHelper whole."""
    return ObjectHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: ObjectHelper) -> None:
    """
    Notes what was given, for Qt's 'ObjectHelper::ObjectHelper(const
    ObjectHelper &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/objecthelper.html#ObjectHelper

    Parameters
    ----------

    other : ObjectHelper
      Passed on as a value: Qt reads the C++ ObjectHelper, which stays
      Python's own.
    """
    #  ObjectHelper::ObjectHelper(const ObjectHelper &other)
    self._noteCreation(ObjectHelper, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN12ObjectHelperC1ERKS_',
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

  def objectFile(self) -> str:
    """
    Calls Qt's 'const QString &ObjectHelper::objectFile()'.

    Qt's own words: https://doc.qt.io/qt-6/objecthelper.html#objectFile

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &ObjectHelper::objectFile()
    return self.uglySide.call('ritual_ZN12ObjectHelper10objectFileEv')

  @staticmethod
  def getObjectHelper(*__, **_) -> Never:
    """
    Qt's 'ObjectHelper *ObjectHelper::getObjectHelper(const
    Abstract3DRenderer *cacheId, const QString &objectFile)': leans on
    'MeshLoader::loadOBJ(QString const&, QList<QVector3D>&,
    QList<QVector2D>&, QList<QVector3D>&)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ObjectHelper.getObjectHelper' has no cute function yet. Qt's "
        "'ObjectHelper *ObjectHelper::getObjectHelper(const "
        "Abstract3DRenderer *cacheId, const QString &objectFile)': leans on "
        "'MeshLoader::loadOBJ(QString const&, QList<QVector3D>&, "
        "QList<QVector2D>&, QList<QVector3D>&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def load(*__, **_) -> Never:
    """
    Qt's 'void ObjectHelper::load()': leans on 'MeshLoader::loadOBJ(QString
    const&, QList<QVector3D>&, QList<QVector2D>&, QList<QVector3D>&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'ObjectHelper.load' has no cute function yet. Qt's 'void "
        "ObjectHelper::load()': leans on 'MeshLoader::loadOBJ(QString "
        "const&, QList<QVector3D>&, QList<QVector2D>&, QList<QVector3D>&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def releaseObjectHelper(*__, **_) -> Never:
    """
    Qt's 'void ObjectHelper::releaseObjectHelper(const Abstract3DRenderer
    *cacheId, ObjectHelper *&obj)': takes or gives a type that cannot be
    passed yet: ObjectHelper *&.
    """
    raise NotImplementedError(
        "'ObjectHelper.releaseObjectHelper' has no cute function yet. Qt's "
        "'void ObjectHelper::releaseObjectHelper(const Abstract3DRenderer "
        "*cacheId, ObjectHelper *&obj)': takes or gives a type that cannot "
        "be passed yet: ObjectHelper *&.")

  @staticmethod
  def resetObjectHelper(*__, **_) -> Never:
    """
    Qt's 'void ObjectHelper::resetObjectHelper(const Abstract3DRenderer
    *cacheId, ObjectHelper *&obj, const QString &meshFile)': takes or gives a
    type that cannot be passed yet: ObjectHelper *&.
    """
    raise NotImplementedError(
        "'ObjectHelper.resetObjectHelper' has no cute function yet. Qt's "
        "'void ObjectHelper::resetObjectHelper(const Abstract3DRenderer "
        "*cacheId, ObjectHelper *&obj, const QString &meshFile)': takes or "
        "gives a type that cannot be passed yet: ObjectHelper *&.")
