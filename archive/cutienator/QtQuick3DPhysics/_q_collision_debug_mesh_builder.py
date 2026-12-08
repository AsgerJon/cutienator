"""
QCollisionDebugMeshBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qcollisiondebugmeshbuilder_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCollisionDebugMeshBuilder to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from ..QtGui import QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVector3D = WAIT['QVector3D']


class QCollisionDebugMeshBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCollisionDebugMeshBuilder: a plain Python object
  standing in front of one C++ QCollisionDebugMeshBuilder.

  C++ hands a QCollisionDebugMeshBuilder around as a copy, so every C++
  QCollisionDebugMeshBuilder behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QCollisionDebugMeshBuilder that has a ritual and
  that Python can call so far, 3 names in all: 'reset', 'addLine',
  'generateVertexArray'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QCollisionDebugMeshBuilder that Python
  can read are attributes, 2 in all: 'm_vertices', 'm_normals'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCollisionDebugMeshBuilder::~QCollisionDebugMeshBuilder()': the
    destructor: Python removes its C++ QCollisionDebugMeshBuilder by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QCollisionDebugMeshBuilder is created at the first use, not by
    'QCollisionDebugMeshBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCollisionDebugMeshBuilder back gives a copy the
    ritual made for Python, in a new cute QCollisionDebugMeshBuilder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCollisionDebugMeshBuilder'

  #  Qt's '~QCollisionDebugMeshBuilder()'. Naming it makes this a value
  #  class: Python owns every C++ QCollisionDebugMeshBuilder behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QCollisionDebugMeshBuilderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCollisionDebugMeshBuilder, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_vertices = Field()
  m_normals = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertices.GET
  def _getM_vertices(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QVector<QVector3D>
    QCollisionDebugMeshBuilder::m_vertices' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCollisionDebugMeshBuilder. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QVector3D>
    #      QCollisionDebugMeshBuilder::m_vertices
    address = self.uglySide.call(
        'ritual_get_26QCollisionDebugMeshBuilder10m_vertices',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  @m_normals.GET
  def _getM_normals(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QVector<QVector3D>
    QCollisionDebugMeshBuilder::m_normals' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QCollisionDebugMeshBuilder. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QVector3D>
    #      QCollisionDebugMeshBuilder::m_normals
    address = self.uglySide.call(
        'ritual_get_26QCollisionDebugMeshBuilder9m_normals',
    )
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertices.SET
  def _setM_vertices(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QVector<QVector3D>
    QCollisionDebugMeshBuilder::m_vertices'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_vertices', value, QList[QVector3D])
    #  writes the data member QVector<QVector3D>
    #      QCollisionDebugMeshBuilder::m_vertices
    self.uglySide.call(
        'ritual_set_26QCollisionDebugMeshBuilder10m_vertices',
        self._valueOf(value),
    )

  @m_normals.SET
  def _setM_normals(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QVector<QVector3D>
    QCollisionDebugMeshBuilder::m_normals'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_normals', value, QList[QVector3D])
    #  writes the data member QVector<QVector3D>
    #      QCollisionDebugMeshBuilder::m_normals
    self.uglySide.call(
        'ritual_set_26QCollisionDebugMeshBuilder9m_normals',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCollisionDebugMeshBuilder:
    """
    Gives a new QCollisionDebugMeshBuilder made by Qt's copy constructor: a
    C++ QCollisionDebugMeshBuilder of its own, which Python owns, holding
    what this one holds.
    """
    return QCollisionDebugMeshBuilder(self)

  def __deepcopy__(self, memo: dict) -> QCollisionDebugMeshBuilder:
    """As '__copy__': C++ copies a QCollisionDebugMeshBuilder whole."""
    return QCollisionDebugMeshBuilder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCollisionDebugMeshBuilder::QCollisionDebugMeshBuilder()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcollisiondebugmeshbuilder.html
    """
    #  QCollisionDebugMeshBuilder::QCollisionDebugMeshBuilder()
    self._noteCreation(QCollisionDebugMeshBuilder, lambda: Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN26QCollisionDebugMeshBuilderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCollisionDebugMeshBuilder) -> None:
    """
    Notes what was given, for Qt's
    'QCollisionDebugMeshBuilder::QCollisionDebugMeshBuilder(const
    QCollisionDebugMeshBuilder &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcollisiondebugmeshbuilder.html

    Parameters
    ----------

    other : QCollisionDebugMeshBuilder
      Passed on as a value: Qt reads the C++ QCollisionDebugMeshBuilder,
      which stays Python's own.
    """
    #  QCollisionDebugMeshBuilder::QCollisionDebugMeshBuilder(const
    #      QCollisionDebugMeshBuilder &other)
    self._noteCreation(QCollisionDebugMeshBuilder, lambda: Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN26QCollisionDebugMeshBuilderC1ERKS_',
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QCollisionDebugMeshBuilder::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcollisiondebugmeshbuilder.html#reset
    """
    #  void QCollisionDebugMeshBuilder::reset()
    self.uglySide.call('ritual_ZN26QCollisionDebugMeshBuilder5resetEv')

  @overload(QVector3D, QVector3D)
  @overload(QVector3D, QVector3D, QVector3D)
  def addLine(
      self,
      start: QVector3D,
      end: QVector3D,
      normal: Optional[QVector3D] = None,
  ) -> None:
    """
    Calls Qt's 'void QCollisionDebugMeshBuilder::addLine(const QVector3D
    &start, const QVector3D &end, const QVector3D &normal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcollisiondebugmeshbuilder.html#addLine

    Parameters
    ----------

    start : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    end : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    normal : Optional[QVector3D]
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own. May be left out, as in Qt: a new 'QVector3D(0, 0, 1)' is then
      passed on.
    """
    #  void QCollisionDebugMeshBuilder::addLine(const QVector3D &start, const
    #      QVector3D &end, const QVector3D &normal)
    if normal is None:
      from ..QtGui import QVector3D
      normal = QVector3D(0, 0, 1)
    self.uglySide.call(
        'ritual_ZN26QCollisionDebugMeshBuilder7addLineERK9QVector3DS2_S2_',
        self._valueOf(start), self._valueOf(end), self._valueOf(normal),
    )

  def generateVertexArray(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QCollisionDebugMeshBuilder::generateVertexArray()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcollisiondebugmeshbuilder.html

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QCollisionDebugMeshBuilder::generateVertexArray()
    address = self.uglySide.call(
        'ritual_ZN26QCollisionDebugMeshBuilder19generateVertexArrayEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)
