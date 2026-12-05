"""
QQuick3DGeometryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dgeometry_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DGeometryPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick3DUtils import QSSGRenderComponentType
from . import QQuick3DGeometry, QQuick3DObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QQuick3DGeometryPrivate(QQuick3DObjectPrivate):
  """
  The cute side of Qt's QQuick3DGeometryPrivate: a plain Python object
  standing in front of one C++ QQuick3DGeometryPrivate.

  It is built on the cute 'QQuick3DObjectPrivate', as Qt's
  QQuick3DGeometryPrivate is built on Qt's QQuick3DObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DGeometryPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'semanticFromName',
  'toComponentType'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQuick3DGeometryPrivate that Python can read are
  attributes, 14 in all: 'm_vertexBuffer', 'm_targetBuffer', 'm_indexBuffer',
  'm_subsets', 'm_attributeCount', 'm_targetAttributeCount',
  'm_primitiveType', 'm_min', 'm_max', 'm_stride', 'm_geometryChanged',
  'm_geometryBoundsChanged', 'm_targetChanged', 'm_usesOldTargetSemantics';
  see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuick3DGeometryPrivate is created at the first use, not by
    'QQuick3DGeometryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DGeometryPrivate.
  """

  #  The classes Qt writes inside QQuick3DGeometryPrivate, each a class in
  #  here as in C++.

  class Subset(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DGeometryPrivate::Subset: a plain Python
    object standing in front of one C++ QQuick3DGeometryPrivate::Subset.

    C++ hands a QQuick3DGeometryPrivate::Subset around as a copy, so every
    C++ QQuick3DGeometryPrivate::Subset behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuick3DGeometryPrivate::Subset yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DGeometryPrivate::Subset that Python can read are attributes, 5 in
    all: 'name', 'boundsMin', 'boundsMax', 'offset', 'count'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DGeometryPrivate::Subset::~Subset()': the destructor:
      Python removes its C++ QQuick3DGeometryPrivate::Subset by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuick3DGeometryPrivate::Subset is created at the first use,
      not by 'QQuick3DGeometryPrivate::Subset(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DGeometryPrivate::Subset back gives a copy
      the ritual made for Python, in a new cute
      QQuick3DGeometryPrivate::Subset.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DGeometryPrivate::Subset'

    #  Qt's '~QQuick3DGeometryPrivate::Subset()'. Naming it makes this a
    #  value class: Python owns every C++ QQuick3DGeometryPrivate::Subset
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QQuick3DGeometryPrivate6SubsetD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DGeometryPrivate::Subset, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    boundsMin = Field()
    boundsMax = Field()
    offset = Field()
    count = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QQuick3DGeometryPrivate::Subset::name'.
      """
      #  reads the data member QString QQuick3DGeometryPrivate::Subset::name
      return self.uglySide.call(
          'ritual_get_23QQuick3DGeometryPrivate6Subset4name',
      )

    @boundsMin.GET
    def _getBoundsMin(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DGeometryPrivate::Subset::boundsMin' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuick3DGeometryPrivate::Subset. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      QQuick3DGeometryPrivate::Subset::boundsMin
      address = self.uglySide.call(
          'ritual_get_23QQuick3DGeometryPrivate6Subset9boundsMin',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @boundsMax.GET
    def _getBoundsMax(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DGeometryPrivate::Subset::boundsMax' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuick3DGeometryPrivate::Subset. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      QQuick3DGeometryPrivate::Subset::boundsMax
      address = self.uglySide.call(
          'ritual_get_23QQuick3DGeometryPrivate6Subset9boundsMax',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QQuick3DGeometryPrivate::Subset::offset'.
      """
      #  reads the data member quint32
      #      QQuick3DGeometryPrivate::Subset::offset
      return self.uglySide.call(
          'ritual_get_23QQuick3DGeometryPrivate6Subset6offset',
      )

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'quint32
      QQuick3DGeometryPrivate::Subset::count'.
      """
      #  reads the data member quint32 QQuick3DGeometryPrivate::Subset::count
      return self.uglySide.call(
          'ritual_get_23QQuick3DGeometryPrivate6Subset5count',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQuick3DGeometryPrivate::Subset::name'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QQuick3DGeometryPrivate::Subset::name
      self.uglySide.call(
          'ritual_set_23QQuick3DGeometryPrivate6Subset4name', value,
      )

    @boundsMin.SET
    def _setBoundsMin(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DGeometryPrivate::Subset::boundsMin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMin', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DGeometryPrivate::Subset::boundsMin
      self.uglySide.call(
          'ritual_set_23QQuick3DGeometryPrivate6Subset9boundsMin',
          self._valueOf(value),
      )

    @boundsMax.SET
    def _setBoundsMax(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DGeometryPrivate::Subset::boundsMax'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('boundsMax', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DGeometryPrivate::Subset::boundsMax
      self.uglySide.call(
          'ritual_set_23QQuick3DGeometryPrivate6Subset9boundsMax',
          self._valueOf(value),
      )

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QQuick3DGeometryPrivate::Subset::offset'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member quint32
      #      QQuick3DGeometryPrivate::Subset::offset
      self.uglySide.call(
          'ritual_set_23QQuick3DGeometryPrivate6Subset6offset', value,
      )

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QQuick3DGeometryPrivate::Subset::count'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member quint32
      #      QQuick3DGeometryPrivate::Subset::count
      self.uglySide.call(
          'ritual_set_23QQuick3DGeometryPrivate6Subset5count', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Subset:
      """
      Gives a new QQuick3DGeometryPrivate::Subset made by Qt's copy
      constructor: a C++ QQuick3DGeometryPrivate::Subset of its own, which
      Python owns, holding what this one holds.
      """
      return QQuick3DGeometryPrivate.Subset(self)

    def __deepcopy__(self, memo: dict) -> Subset:
      """As '__copy__': C++ copies a QQuick3DGeometryPrivate::Subset whole."""
      return QQuick3DGeometryPrivate.Subset(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DGeometryPrivate::Subset::Subset()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dgeometryprivate-subset.html#Subset
      """
      #  QQuick3DGeometryPrivate::Subset::Subset()
      self._noteCreation(
          QQuick3DGeometryPrivate.Subset, lambda: Rituals.callFrom(
              'QtQuick3D', 'ritual_ZN23QQuick3DGeometryPrivate6SubsetC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DGeometryPrivate.Subset) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DGeometryPrivate::Subset::Subset(const
      QQuick3DGeometryPrivate::Subset &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dgeometryprivate-subset.html#Subset

      Parameters
      ----------

      other : QQuick3DGeometryPrivate.Subset
        Passed on as a value: Qt reads the C++
        QQuick3DGeometryPrivate::Subset, which stays Python's own.
      """
      #  QQuick3DGeometryPrivate::Subset::Subset(const
      #      QQuick3DGeometryPrivate::Subset &other)
      self._noteCreation(
          QQuick3DGeometryPrivate.Subset, lambda: Rituals.callFrom(
              'QtQuick3D',
              'ritual_ZN23QQuick3DGeometryPrivate6SubsetC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QQuick3DGeometryPrivate::Subset>': the list of
  #  QQuick3DGeometryPrivate::Subset, which 'QList[Subset]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QQuick3DGeometryPrivate::Subset.
  QList.createSpecialization(
      Subset, 'value',
      make='ritual_list_make_QQuick3DGeometryPrivate__Subset',
      add='ritual_list_add_QQuick3DGeometryPrivate__Subset',
      size='ritual_list_size_QQuick3DGeometryPrivate__Subset',
      at='ritual_list_at_QQuick3DGeometryPrivate__Subset',
      drop='ritual_list_drop_QQuick3DGeometryPrivate__Subset',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArray)
  def semanticFromName(
      name: QByteArray,
  ) -> QQuick3DGeometry.Attribute.Semantic:
    """
    Calls Qt's 'QQuick3DGeometry::Attribute::Semantic
    QQuick3DGeometryPrivate::semanticFromName(const QByteArray &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dgeometryprivate.html#semanticFromName

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QQuick3DGeometry.Attribute.Semantic
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuick3DGeometry.Attribute.Semantic(number)' gives.
    """
    #  QQuick3DGeometry::Attribute::Semantic
    #      QQuick3DGeometryPrivate::semanticFromName(const QByteArray &name)
    return QQuick3DGeometry.Attribute.Semantic(Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN23QQuick3DGeometryPrivate16semanticFromNameERK10QByteArra'
        'y',
        CuteMixin._valueOf(name),
    ))

  @staticmethod
  @overload(QSSGRenderComponentType)
  def toComponentType(
      componentType: QSSGRenderComponentType,
  ) -> QQuick3DGeometry.Attribute.ComponentType:
    """
    Calls Qt's 'QQuick3DGeometry::Attribute::ComponentType
    QQuick3DGeometryPrivate::toComponentType(QSSGMesh::Mesh::ComponentType
    componentType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dgeometryprivate.html#toComponentType

    Parameters
    ----------

    componentType : QSSGRenderComponentType
      Passed on as its number.

    Returns
    -------

    QQuick3DGeometry.Attribute.ComponentType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuick3DGeometry.Attribute.ComponentType(number)' gives.
    """
    #  QQuick3DGeometry::Attribute::ComponentType
    #      QQuick3DGeometryPrivate::toComponentType(QSSGMesh::Mesh::
    #      ComponentType componentType)
    return QQuick3DGeometry.Attribute.ComponentType(Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN23QQuick3DGeometryPrivate15toComponentTypeE23QSSGRenderCo'
        'mponentType',
        componentType.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DGeometryPrivate'

  #  A C++ QQuick3DGeometryPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DGeometryPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DGeometryPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_vertexBuffer = Field()
  m_targetBuffer = Field()
  m_indexBuffer = Field()
  m_subsets = Field()
  m_attributeCount = Field()
  m_targetAttributeCount = Field()
  m_primitiveType = Field()
  m_min = Field()
  m_max = Field()
  m_stride = Field()
  m_geometryChanged = Field()
  m_geometryBoundsChanged = Field()
  m_targetChanged = Field()
  m_usesOldTargetSemantics = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexBuffer.GET
  def _getM_vertexBuffer(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QQuick3DGeometryPrivate::m_vertexBuffer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DGeometryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QQuick3DGeometryPrivate::m_vertexBuffer
    address = self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate14m_vertexBuffer',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_targetBuffer.GET
  def _getM_targetBuffer(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QQuick3DGeometryPrivate::m_targetBuffer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DGeometryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QQuick3DGeometryPrivate::m_targetBuffer
    address = self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate14m_targetBuffer',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_indexBuffer.GET
  def _getM_indexBuffer(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QQuick3DGeometryPrivate::m_indexBuffer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DGeometryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QQuick3DGeometryPrivate::m_indexBuffer
    address = self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate13m_indexBuffer',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_subsets.GET
  def _getM_subsets(self) -> QList[Subset]:
    """
    Reads Qt's data member 'QVector<QQuick3DGeometryPrivate::Subset>
    QQuick3DGeometryPrivate::m_subsets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DGeometryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<Subset>
    #      QQuick3DGeometryPrivate::m_subsets
    address = self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate9m_subsets',
    )
    return QList[QQuick3DGeometryPrivate.Subset]._cuteInside(address, self)

  @m_attributeCount.GET
  def _getM_attributeCount(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DGeometryPrivate::m_attributeCount'.
    """
    #  reads the data member int QQuick3DGeometryPrivate::m_attributeCount
    return self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate16m_attributeCount',
    )

  @m_targetAttributeCount.GET
  def _getM_targetAttributeCount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DGeometryPrivate::m_targetAttributeCount'.
    """
    #  reads the data member int
    #      QQuick3DGeometryPrivate::m_targetAttributeCount
    return self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate22m_targetAttributeCount',
    )

  @m_primitiveType.GET
  def _getM_primitiveType(self) -> QQuick3DGeometry.PrimitiveType:
    """
    Reads Qt's data member 'QQuick3DGeometry::PrimitiveType
    QQuick3DGeometryPrivate::m_primitiveType'.
    """
    #  reads the data member QQuick3DGeometry::PrimitiveType
    #      QQuick3DGeometryPrivate::m_primitiveType
    return QQuick3DGeometry.PrimitiveType(self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate15m_primitiveType',
    ))

  @m_min.GET
  def _getM_min(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DGeometryPrivate::m_min' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DGeometryPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QQuick3DGeometryPrivate::m_min
    address = self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate5m_min',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_max.GET
  def _getM_max(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DGeometryPrivate::m_max' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DGeometryPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QQuick3DGeometryPrivate::m_max
    address = self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate5m_max',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_stride.GET
  def _getM_stride(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DGeometryPrivate::m_stride'.
    """
    #  reads the data member int QQuick3DGeometryPrivate::m_stride
    return self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate8m_stride',
    )

  @m_geometryChanged.GET
  def _getM_geometryChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DGeometryPrivate::m_geometryChanged'.
    """
    #  reads the data member bool QQuick3DGeometryPrivate::m_geometryChanged
    return self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate17m_geometryChanged',
    )

  @m_geometryBoundsChanged.GET
  def _getM_geometryBoundsChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DGeometryPrivate::m_geometryBoundsChanged'.
    """
    #  reads the data member bool
    #      QQuick3DGeometryPrivate::m_geometryBoundsChanged
    return self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate23m_geometryBoundsChanged',
    )

  @m_targetChanged.GET
  def _getM_targetChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DGeometryPrivate::m_targetChanged'.
    """
    #  reads the data member bool QQuick3DGeometryPrivate::m_targetChanged
    return self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate15m_targetChanged',
    )

  @m_usesOldTargetSemantics.GET
  def _getM_usesOldTargetSemantics(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DGeometryPrivate::m_usesOldTargetSemantics'.
    """
    #  reads the data member bool
    #      QQuick3DGeometryPrivate::m_usesOldTargetSemantics
    return self.uglySide.call(
        'ritual_get_23QQuick3DGeometryPrivate24m_usesOldTargetSemantics',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexBuffer.SET
  def _setM_vertexBuffer(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QQuick3DGeometryPrivate::m_vertexBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_vertexBuffer', value, QByteArray)
    #  writes the data member QByteArray
    #      QQuick3DGeometryPrivate::m_vertexBuffer
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate14m_vertexBuffer',
        self._valueOf(value),
    )

  @m_targetBuffer.SET
  def _setM_targetBuffer(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QQuick3DGeometryPrivate::m_targetBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_targetBuffer', value, QByteArray)
    #  writes the data member QByteArray
    #      QQuick3DGeometryPrivate::m_targetBuffer
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate14m_targetBuffer',
        self._valueOf(value),
    )

  @m_indexBuffer.SET
  def _setM_indexBuffer(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QQuick3DGeometryPrivate::m_indexBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_indexBuffer', value, QByteArray)
    #  writes the data member QByteArray
    #      QQuick3DGeometryPrivate::m_indexBuffer
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate13m_indexBuffer',
        self._valueOf(value),
    )

  @m_subsets.SET
  def _setM_subsets(self, value: QList[Subset]) -> None:
    """
    Writes Qt's data member 'QVector<QQuick3DGeometryPrivate::Subset>
    QQuick3DGeometryPrivate::m_subsets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DGeometryPrivate.Subset](value)
    if not isinstance(value, QList[QQuick3DGeometryPrivate.Subset]):
      raise TypeException(
          'm_subsets', value, QList[QQuick3DGeometryPrivate.Subset])
    #  writes the data member QVector<Subset>
    #      QQuick3DGeometryPrivate::m_subsets
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate9m_subsets',
        self._valueOf(value),
    )

  @m_attributeCount.SET
  def _setM_attributeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DGeometryPrivate::m_attributeCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_attributeCount', value, int)
    #  writes the data member int QQuick3DGeometryPrivate::m_attributeCount
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate16m_attributeCount', value,
    )

  @m_targetAttributeCount.SET
  def _setM_targetAttributeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DGeometryPrivate::m_targetAttributeCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_targetAttributeCount', value, int)
    #  writes the data member int
    #      QQuick3DGeometryPrivate::m_targetAttributeCount
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate22m_targetAttributeCount',
        value,
    )

  @m_primitiveType.SET
  def _setM_primitiveType(
      self,
      value: QQuick3DGeometry.PrimitiveType,
  ) -> None:
    """
    Writes Qt's data member 'QQuick3DGeometry::PrimitiveType
    QQuick3DGeometryPrivate::m_primitiveType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DGeometry.PrimitiveType):
      raise TypeException(
          'm_primitiveType', value, QQuick3DGeometry.PrimitiveType)
    #  writes the data member QQuick3DGeometry::PrimitiveType
    #      QQuick3DGeometryPrivate::m_primitiveType
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate15m_primitiveType', value.value,
    )

  @m_min.SET
  def _setM_min(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DGeometryPrivate::m_min'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_min', value, QVector3D)
    #  writes the data member QVector3D QQuick3DGeometryPrivate::m_min
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate5m_min', self._valueOf(value),
    )

  @m_max.SET
  def _setM_max(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DGeometryPrivate::m_max'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_max', value, QVector3D)
    #  writes the data member QVector3D QQuick3DGeometryPrivate::m_max
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate5m_max', self._valueOf(value),
    )

  @m_stride.SET
  def _setM_stride(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DGeometryPrivate::m_stride'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_stride', value, int)
    #  writes the data member int QQuick3DGeometryPrivate::m_stride
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate8m_stride', value,
    )

  @m_geometryChanged.SET
  def _setM_geometryChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DGeometryPrivate::m_geometryChanged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryChanged', value, bool)
    #  writes the data member bool QQuick3DGeometryPrivate::m_geometryChanged
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate17m_geometryChanged', value,
    )

  @m_geometryBoundsChanged.SET
  def _setM_geometryBoundsChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DGeometryPrivate::m_geometryBoundsChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_geometryBoundsChanged', value, bool)
    #  writes the data member bool
    #      QQuick3DGeometryPrivate::m_geometryBoundsChanged
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate23m_geometryBoundsChanged',
        value,
    )

  @m_targetChanged.SET
  def _setM_targetChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DGeometryPrivate::m_targetChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_targetChanged', value, bool)
    #  writes the data member bool QQuick3DGeometryPrivate::m_targetChanged
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate15m_targetChanged', value,
    )

  @m_usesOldTargetSemantics.SET
  def _setM_usesOldTargetSemantics(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DGeometryPrivate::m_usesOldTargetSemantics'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_usesOldTargetSemantics', value, bool)
    #  writes the data member bool
    #      QQuick3DGeometryPrivate::m_usesOldTargetSemantics
    self.uglySide.call(
        'ritual_set_23QQuick3DGeometryPrivate24m_usesOldTargetSemantics',
        value,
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
    'QQuick3DGeometryPrivate::QQuick3DGeometryPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dgeometryprivate.html
    """
    #  QQuick3DGeometryPrivate::QQuick3DGeometryPrivate()
    self._noteCreation(QQuick3DGeometryPrivate, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN23QQuick3DGeometryPrivateC1Ev',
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
