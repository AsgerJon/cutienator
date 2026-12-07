"""
QAbstractCollisionShape binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qabstractcollisionshape_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAbstractCollisionShape to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QList, QObject
from ..QtQuick3D import QQuick3DNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractCollisionShape(QQuick3DNode):
  """
  The cute side of Qt's QAbstractCollisionShape: a plain Python object
  standing in front of one C++ QAbstractCollisionShape.

  It is built on the cute 'QQuick3DNode', as Qt's QAbstractCollisionShape is
  built on Qt's QQuick3DNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractCollisionShape that has a ritual and that
  Python can call so far, 9 names in all: 'metaObject', 'tr',
  'getPhysXGeometry', 'enableDebugDraw', 'isStaticShape',
  'setEnableDebugDraw', 'enableDebugDrawChanged', 'needsRebuild',
  'handleScaleChange'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QAbstractCollisionShape that Python can read are
  attributes, 3 in all: 'm_scaleDirty', 'm_prevScale', 'm_enableDebugDraw';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractCollisionShape::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QAbstractCollisionShape::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QAbstractCollisionShape::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.
  - Qt's 'QAbstractCollisionShape::~QAbstractCollisionShape()': the
    destructor: Python never removes a C++ QAbstractCollisionShape.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QAbstractCollisionShape is created at the first use, not by
    'QAbstractCollisionShape(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractCollisionShape.
  - Qt tells when it has removed the C++ QAbstractCollisionShape. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A class of a program built on QAbstractCollisionShape writes a function
    of '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QAbstractCollisionShape, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QAbstractCollisionShape::QmlIsUncreatable' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QAbstractCollisionShape::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractcollisionshape.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractCollisionShape::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN23QAbstractCollisionShape2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractCollisionShape'
  #  The signals Qt declares in QAbstractCollisionShape, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('enableDebugDrawChanged', 'needsRebuild')

  #  A C++ QAbstractCollisionShape Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractCollisionShape'

  #  The functions Qt calls itself that QAbstractCollisionShape is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'getPhysXGeometry': (
          ('_ZN23QAbstractCollisionShape16getPhysXGeometryEv',
           ('address', 'memory', ''),
           ()),
      ),
      'isStaticShape': (
          ('_ZNK23QAbstractCollisionShape13isStaticShapeEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractCollisionShape, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_scaleDirty = Field()
  m_prevScale = Field()
  m_enableDebugDraw = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scaleDirty.GET
  def _getM_scaleDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractCollisionShape::m_scaleDirty'.
    """
    #  reads the data member bool QAbstractCollisionShape::m_scaleDirty
    return self.uglySide.call(
        'ritual_get_23QAbstractCollisionShape12m_scaleDirty',
    )

  @m_prevScale.GET
  def _getM_prevScale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QAbstractCollisionShape::m_prevScale'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractCollisionShape. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QAbstractCollisionShape::m_prevScale
    address = self.uglySide.call(
        'ritual_get_23QAbstractCollisionShape11m_prevScale',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_enableDebugDraw.GET
  def _getM_enableDebugDraw(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractCollisionShape::m_enableDebugDraw'.
    """
    #  reads the data member bool QAbstractCollisionShape::m_enableDebugDraw
    return self.uglySide.call(
        'ritual_get_23QAbstractCollisionShape17m_enableDebugDraw',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractCollisionShape::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractcollisionshape.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractCollisionShape::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QAbstractCollisionShape10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def enableDebugDraw(self) -> bool:
    """
    Calls Qt's 'bool QAbstractCollisionShape::enableDebugDraw() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractcollisionshape.html#enableDebugDraw
    """
    #  bool QAbstractCollisionShape::enableDebugDraw() const
    return self.uglySide.call(
        'ritual_ZNK23QAbstractCollisionShape15enableDebugDrawEv',
    )

  @abstract
  def isStaticShape(self) -> bool:
    """
    Qt's 'bool QAbstractCollisionShape::isStaticShape() const', an abstract
    method: a class built on QAbstractCollisionShape writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractcollisionshape.html#isStaticShape
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scaleDirty.SET
  def _setM_scaleDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractCollisionShape::m_scaleDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_scaleDirty', value, bool)
    #  writes the data member bool QAbstractCollisionShape::m_scaleDirty
    self.uglySide.call(
        'ritual_set_23QAbstractCollisionShape12m_scaleDirty', value,
    )

  @m_prevScale.SET
  def _setM_prevScale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QAbstractCollisionShape::m_prevScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_prevScale', value, QVector3D)
    #  writes the data member QVector3D QAbstractCollisionShape::m_prevScale
    self.uglySide.call(
        'ritual_set_23QAbstractCollisionShape11m_prevScale',
        self._valueOf(value),
    )

  @m_enableDebugDraw.SET
  def _setM_enableDebugDraw(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractCollisionShape::m_enableDebugDraw'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enableDebugDraw', value, bool)
    #  writes the data member bool QAbstractCollisionShape::m_enableDebugDraw
    self.uglySide.call(
        'ritual_set_23QAbstractCollisionShape17m_enableDebugDraw', value,
    )

  @overload(bool)
  def setEnableDebugDraw(self, enableDebugDraw: bool) -> None:
    """
    Calls Qt's 'void QAbstractCollisionShape::setEnableDebugDraw(bool
    enableDebugDraw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractcollisionshape.html#setEnableDebugDraw

    Parameters
    ----------

    enableDebugDraw : bool
      Passed on as it is.
    """
    #  void QAbstractCollisionShape::setEnableDebugDraw(bool enableDebugDraw)
    self.uglySide.call(
        'ritual_ZN23QAbstractCollisionShape18setEnableDebugDrawEb',
        enableDebugDraw,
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
  @overload(QQuick3DNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractCollisionShape::QAbstractCollisionShape(QQuick3DNode *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractcollisionshape.html

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractCollisionShape::QAbstractCollisionShape(QQuick3DNode *parent)
    self._noteCreation(QAbstractCollisionShape, lambda: Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN23QAbstractCollisionShapeC1EP12QQuick3DNode',
        self._addressOf(parent),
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

  @abstract
  def getPhysXGeometry(self) -> Optional[int]:
    """
    Qt's 'physx::PxGeometry *QAbstractCollisionShape::getPhysXGeometry()', an
    abstract method: a class built on QAbstractCollisionShape writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractcollisionshape.html#getPhysXGeometry

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.
    """

  @overload(bool)
  def enableDebugDrawChanged(self, enableDebugDraw: bool) -> None:
    """
    Calls Qt's 'void QAbstractCollisionShape::enableDebugDrawChanged(bool
    enableDebugDraw)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractcollisionshape.html

    Parameters
    ----------

    enableDebugDraw : bool
      Passed on as it is.
    """
    #  void QAbstractCollisionShape::enableDebugDrawChanged(bool
    #      enableDebugDraw)
    self.uglySide.call(
        'ritual_ZN23QAbstractCollisionShape22enableDebugDrawChangedEb',
        enableDebugDraw,
    )

  @overload(QObject)
  @overload(NoneType)
  def needsRebuild(self, a0: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QAbstractCollisionShape::needsRebuild(QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractcollisionshape.html#needsRebuild

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractCollisionShape::needsRebuild(QObject *a0)
    self.uglySide.call(
        'ritual_ZN23QAbstractCollisionShape12needsRebuildEP7QObject',
        self._addressOf(a0, 'QObject'),
    )

  def handleScaleChange(self) -> None:
    """
    Calls Qt's 'void QAbstractCollisionShape::handleScaleChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractcollisionshape.html#handleScaleChange
    """
    #  void QAbstractCollisionShape::handleScaleChange()
    self.uglySide.call(
        'ritual_ZN23QAbstractCollisionShape17handleScaleChangeEv',
    )


#  Qt's 'QList<QAbstractCollisionShape *>': the list of
#  QAbstractCollisionShape, which 'QList[QAbstractCollisionShape]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QAbstractCollisionShape.
QList.createSpecialization(
    QAbstractCollisionShape, 'address',
    make='ritual_list_make_QAbstractCollisionShape_ptr',
    add='ritual_list_add_QAbstractCollisionShape_ptr',
    size='ritual_list_size_QAbstractCollisionShape_ptr',
    at='ritual_list_at_QAbstractCollisionShape_ptr',
    drop='ritual_list_drop_QAbstractCollisionShape_ptr',
)
