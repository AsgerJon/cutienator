"""
QAbstractPhysicsNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DPhysics/6.12.0/QtQuick3DPhysics/private/qabstractphysicsnode_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAbstractPhysicsNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QSet
from ..QtQuick3D import QQuick3DNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QVector3D
  from . import QAbstractCollisionShape
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractCollisionShape = WAIT['QAbstractCollisionShape']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractPhysicsNode(QQuick3DNode):
  """
  The cute side of Qt's QAbstractPhysicsNode: a plain Python object standing
  in front of one C++ QAbstractPhysicsNode.

  It is built on the cute 'QQuick3DNode', as Qt's QAbstractPhysicsNode is
  built on Qt's QQuick3DNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractPhysicsNode that has a ritual and that
  Python can call so far, 33 names in all: 'metaObject', 'tr',
  'getCollisionShapesList', 'registerContact', 'sendContactReports',
  'setSendContactReports', 'receiveContactReports',
  'setReceiveContactReports', 'sendTriggerReports', 'setSendTriggerReports',
  'receiveTriggerReports', 'setReceiveTriggerReports', 'hasStaticShapes',
  'createPhysXBackend', 'filterGroup', 'setfilterGroup',
  'filterIgnoreGroups', 'setFilterIgnoreGroups', 'onShapeDestroyed',
  'onShapeNeedsRebuild', 'bodyContact', 'sendContactReportsChanged',
  'receiveContactReportsChanged', 'sendTriggerReportsChanged',
  'receiveTriggerReportsChanged', 'enteredTriggerBody', 'exitedTriggerBody',
  'filterGroupChanged', 'filterIgnoreGroupsChanged', 'qmlAppendShape',
  'qmlShapeAt', 'qmlShapeCount', 'qmlClearShapes'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractPhysicsNode that Python can read are attributes, 11 in all:
  'm_collisionShapes', 'm_shapesDirty', 'm_sendContactReports',
  'm_receiveContactReports', 'm_sendTriggerReports',
  'm_receiveTriggerReports', 'm_hasStaticShapes', 'm_filterGroup',
  'm_filterIgnoreGroups', 'm_filtersDirty', 'm_backendObject'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractPhysicsNode::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QAbstractPhysicsNode::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'void QAbstractPhysicsNode::qt_qmlMarker_uncreatable()': one of Qt's
    own inner workings.
  - Qt's 'QAbstractPhysicsNode::~QAbstractPhysicsNode()': the destructor:
    Python never removes a C++ QAbstractPhysicsNode.
  - Qt's 'QQmlListProperty<QAbstractCollisionShape>
    QAbstractPhysicsNode::collisionShapes()': gives a type Python has no way
    to take yet.
  - Qt's 'void QAbstractPhysicsNode::updateFromPhysicsTransform(const
    physx::PxTransform &transform)': names 'physx::PxTransform', which has no
    cute class yet.
  - Qt's 'writes the data member QAbstractPhysXNode *
    QAbstractPhysicsNode::m_backendObject': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 42 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QAbstractPhysicsNode is created at the first use, not by
    'QAbstractPhysicsNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractPhysicsNode.
  - Qt tells when it has removed the C++ QAbstractPhysicsNode. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QAbstractPhysicsNode that has no cute function yet,
    'collisionShapes', 'updateFromPhysicsTransform', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  - A class of a program built on QAbstractPhysicsNode writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QAbstractPhysicsNode, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QAbstractPhysicsNode::QmlIsUncreatable' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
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
    Calls Qt's 'QString QAbstractPhysicsNode::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractphysicsnode.html#tr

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
    #  QString QAbstractPhysicsNode::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN20QAbstractPhysicsNode2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QAbstractCollisionShape)
  @overload(int, NoneType)
  @overload(NoneType, QAbstractCollisionShape)
  @overload(NoneType, NoneType)
  def qmlAppendShape(
      list: Optional[int],
      shape: Optional[QAbstractCollisionShape],
  ) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::qmlAppendShape(
    QQmlListProperty<QAbstractCollisionShape> *list, QAbstractCollisionShape
    *shape)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#qmlAppendShape

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QAbstractCollisionShape>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    shape : Optional[QAbstractCollisionShape]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractPhysicsNode::qmlAppendShape(
    #      QQmlListProperty<QAbstractCollisionShape> *list,
    #      QAbstractCollisionShape *shape)
    Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN20QAbstractPhysicsNode14qmlAppendShapeEP16QQmlListPropert'
        'yI23QAbstractCollisionShapeEPS1_',
        list, CuteMixin._addressOf(shape),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlShapeAt(
      list: Optional[int],
      index: int,
  ) -> Optional[QAbstractCollisionShape]:
    """
    Calls Qt's 'QAbstractCollisionShape *QAbstractPhysicsNode::qmlShapeAt(
    QQmlListProperty<QAbstractCollisionShape> *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#qmlShapeAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QAbstractCollisionShape>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QAbstractCollisionShape]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractCollisionShape *QAbstractPhysicsNode::qmlShapeAt(
    #      QQmlListProperty<QAbstractCollisionShape> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN20QAbstractPhysicsNode10qmlShapeAtEP16QQmlListPropertyI23'
        'QAbstractCollisionShapeEx',
        list, index,
    )
    from . import QAbstractCollisionShape
    return QAbstractCollisionShape._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlShapeCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QAbstractPhysicsNode::qmlShapeCount(
    QQmlListProperty<QAbstractCollisionShape> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#qmlShapeCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QAbstractCollisionShape>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QAbstractPhysicsNode::qmlShapeCount(
    #      QQmlListProperty<QAbstractCollisionShape> *list)
    return Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN20QAbstractPhysicsNode13qmlShapeCountEP16QQmlListProperty'
        'I23QAbstractCollisionShapeE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlClearShapes(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::qmlClearShapes(
    QQmlListProperty<QAbstractCollisionShape> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#qmlClearShapes

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QAbstractCollisionShape>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QAbstractPhysicsNode::qmlClearShapes(
    #      QQmlListProperty<QAbstractCollisionShape> *list)
    Rituals.callFrom(
        'QtQuick3DPhysics',
        'ritual_ZN20QAbstractPhysicsNode14qmlClearShapesEP16QQmlListPropert'
        'yI23QAbstractCollisionShapeE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractPhysicsNode'
  #  The signals Qt declares in QAbstractPhysicsNode, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'bodyContact', 'sendContactReportsChanged',
      'receiveContactReportsChanged', 'sendTriggerReportsChanged',
      'receiveTriggerReportsChanged', 'enteredTriggerBody',
      'exitedTriggerBody', 'filterGroupChanged', 'filterIgnoreGroupsChanged',
  )

  #  A C++ QAbstractPhysicsNode Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractPhysicsNode'

  #  The functions Qt calls itself that QAbstractPhysicsNode is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'createPhysXBackend': (
          ('_ZN20QAbstractPhysicsNode18createPhysXBackendEv',
           ('address', 'memory', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractPhysicsNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_collisionShapes = Field()
  m_shapesDirty = Field()
  m_sendContactReports = Field()
  m_receiveContactReports = Field()
  m_sendTriggerReports = Field()
  m_receiveTriggerReports = Field()
  m_hasStaticShapes = Field()
  m_filterGroup = Field()
  m_filterIgnoreGroups = Field()
  m_filtersDirty = Field()
  m_backendObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_collisionShapes.GET
  def _getM_collisionShapes(self) -> QList[QAbstractCollisionShape]:
    """
    Reads Qt's data member 'QVector<QAbstractCollisionShape *>
    QAbstractPhysicsNode::m_collisionShapes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractPhysicsNode. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QAbstractCollisionShape *>
    #      QAbstractPhysicsNode::m_collisionShapes
    address = self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode17m_collisionShapes',
    )
    from . import QAbstractCollisionShape
    return QList[QAbstractCollisionShape]._cuteInside(address, self)

  @m_shapesDirty.GET
  def _getM_shapesDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractPhysicsNode::m_shapesDirty'.
    """
    #  reads the data member bool QAbstractPhysicsNode::m_shapesDirty
    return self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode13m_shapesDirty',
    )

  @m_sendContactReports.GET
  def _getM_sendContactReports(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractPhysicsNode::m_sendContactReports'.
    """
    #  reads the data member bool QAbstractPhysicsNode::m_sendContactReports
    return self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode20m_sendContactReports',
    )

  @m_receiveContactReports.GET
  def _getM_receiveContactReports(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractPhysicsNode::m_receiveContactReports'.
    """
    #  reads the data member bool
    #      QAbstractPhysicsNode::m_receiveContactReports
    return self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode23m_receiveContactReports',
    )

  @m_sendTriggerReports.GET
  def _getM_sendTriggerReports(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractPhysicsNode::m_sendTriggerReports'.
    """
    #  reads the data member bool QAbstractPhysicsNode::m_sendTriggerReports
    return self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode20m_sendTriggerReports',
    )

  @m_receiveTriggerReports.GET
  def _getM_receiveTriggerReports(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractPhysicsNode::m_receiveTriggerReports'.
    """
    #  reads the data member bool
    #      QAbstractPhysicsNode::m_receiveTriggerReports
    return self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode23m_receiveTriggerReports',
    )

  @m_hasStaticShapes.GET
  def _getM_hasStaticShapes(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractPhysicsNode::m_hasStaticShapes'.
    """
    #  reads the data member bool QAbstractPhysicsNode::m_hasStaticShapes
    return self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode17m_hasStaticShapes',
    )

  @m_filterGroup.GET
  def _getM_filterGroup(self) -> int:
    """
    Reads Qt's data member 'int QAbstractPhysicsNode::m_filterGroup'.
    """
    #  reads the data member int QAbstractPhysicsNode::m_filterGroup
    return self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode13m_filterGroup',
    )

  @m_filterIgnoreGroups.GET
  def _getM_filterIgnoreGroups(self) -> int:
    """
    Reads Qt's data member 'int QAbstractPhysicsNode::m_filterIgnoreGroups'.
    """
    #  reads the data member int QAbstractPhysicsNode::m_filterIgnoreGroups
    return self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode20m_filterIgnoreGroups',
    )

  @m_filtersDirty.GET
  def _getM_filtersDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractPhysicsNode::m_filtersDirty'.
    """
    #  reads the data member bool QAbstractPhysicsNode::m_filtersDirty
    return self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode14m_filtersDirty',
    )

  @m_backendObject.GET
  def _getM_backendObject(self) -> Optional[int]:
    """
    Reads Qt's data member 'QAbstractPhysXNode *
    QAbstractPhysicsNode::m_backendObject'.
    """
    #  reads the data member QAbstractPhysXNode *
    #      QAbstractPhysicsNode::m_backendObject
    return self.uglySide.call(
        'ritual_get_20QAbstractPhysicsNode15m_backendObject',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractPhysicsNode::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractPhysicsNode::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QAbstractPhysicsNode10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def getCollisionShapesList(self) -> QList[QAbstractCollisionShape]:
    """
    Calls Qt's 'const QVector<QAbstractCollisionShape *>
    &QAbstractPhysicsNode::getCollisionShapesList() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#getCollisionShapesList

    Returns
    -------

    QList[QAbstractCollisionShape]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QVector<QAbstractCollisionShape *>
    #      &QAbstractPhysicsNode::getCollisionShapesList() const
    address = self.uglySide.call(
        'ritual_ZNK20QAbstractPhysicsNode22getCollisionShapesListEv',
    )
    from . import QAbstractCollisionShape
    return QList[QAbstractCollisionShape]._cuteOwning(address)

  def sendContactReports(self) -> bool:
    """
    Calls Qt's 'bool QAbstractPhysicsNode::sendContactReports() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#sendContactReports
    """
    #  bool QAbstractPhysicsNode::sendContactReports() const
    return self.uglySide.call(
        'ritual_ZNK20QAbstractPhysicsNode18sendContactReportsEv',
    )

  def receiveContactReports(self) -> bool:
    """
    Calls Qt's 'bool QAbstractPhysicsNode::receiveContactReports() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#receiveContactReports
    """
    #  bool QAbstractPhysicsNode::receiveContactReports() const
    return self.uglySide.call(
        'ritual_ZNK20QAbstractPhysicsNode21receiveContactReportsEv',
    )

  def sendTriggerReports(self) -> bool:
    """
    Calls Qt's 'bool QAbstractPhysicsNode::sendTriggerReports() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#sendTriggerReports
    """
    #  bool QAbstractPhysicsNode::sendTriggerReports() const
    return self.uglySide.call(
        'ritual_ZNK20QAbstractPhysicsNode18sendTriggerReportsEv',
    )

  def receiveTriggerReports(self) -> bool:
    """
    Calls Qt's 'bool QAbstractPhysicsNode::receiveTriggerReports() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#receiveTriggerReports
    """
    #  bool QAbstractPhysicsNode::receiveTriggerReports() const
    return self.uglySide.call(
        'ritual_ZNK20QAbstractPhysicsNode21receiveTriggerReportsEv',
    )

  def hasStaticShapes(self) -> bool:
    """
    Calls Qt's 'bool QAbstractPhysicsNode::hasStaticShapes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#hasStaticShapes
    """
    #  bool QAbstractPhysicsNode::hasStaticShapes() const
    return self.uglySide.call(
        'ritual_ZNK20QAbstractPhysicsNode15hasStaticShapesEv',
    )

  def filterGroup(self) -> int:
    """
    Calls Qt's 'int QAbstractPhysicsNode::filterGroup() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#filterGroup
    """
    #  int QAbstractPhysicsNode::filterGroup() const
    return self.uglySide.call(
        'ritual_ZNK20QAbstractPhysicsNode11filterGroupEv',
    )

  def filterIgnoreGroups(self) -> int:
    """
    Calls Qt's 'int QAbstractPhysicsNode::filterIgnoreGroups() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#filterIgnoreGroups
    """
    #  int QAbstractPhysicsNode::filterIgnoreGroups() const
    return self.uglySide.call(
        'ritual_ZNK20QAbstractPhysicsNode18filterIgnoreGroupsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_collisionShapes.SET
  def _setM_collisionShapes(
      self,
      value: QList[QAbstractCollisionShape],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QAbstractCollisionShape *>
    QAbstractPhysicsNode::m_collisionShapes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractCollisionShape
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractCollisionShape](value)
    if not isinstance(value, QList[QAbstractCollisionShape]):
      raise TypeException(
          'm_collisionShapes', value, QList[QAbstractCollisionShape])
    #  writes the data member QVector<QAbstractCollisionShape *>
    #      QAbstractPhysicsNode::m_collisionShapes
    self.uglySide.call(
        'ritual_set_20QAbstractPhysicsNode17m_collisionShapes',
        self._valueOf(value),
    )

  @m_shapesDirty.SET
  def _setM_shapesDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractPhysicsNode::m_shapesDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_shapesDirty', value, bool)
    #  writes the data member bool QAbstractPhysicsNode::m_shapesDirty
    self.uglySide.call(
        'ritual_set_20QAbstractPhysicsNode13m_shapesDirty', value,
    )

  @m_sendContactReports.SET
  def _setM_sendContactReports(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractPhysicsNode::m_sendContactReports'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sendContactReports', value, bool)
    #  writes the data member bool QAbstractPhysicsNode::m_sendContactReports
    self.uglySide.call(
        'ritual_set_20QAbstractPhysicsNode20m_sendContactReports', value,
    )

  @m_receiveContactReports.SET
  def _setM_receiveContactReports(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractPhysicsNode::m_receiveContactReports'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_receiveContactReports', value, bool)
    #  writes the data member bool
    #      QAbstractPhysicsNode::m_receiveContactReports
    self.uglySide.call(
        'ritual_set_20QAbstractPhysicsNode23m_receiveContactReports', value,
    )

  @m_sendTriggerReports.SET
  def _setM_sendTriggerReports(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractPhysicsNode::m_sendTriggerReports'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sendTriggerReports', value, bool)
    #  writes the data member bool QAbstractPhysicsNode::m_sendTriggerReports
    self.uglySide.call(
        'ritual_set_20QAbstractPhysicsNode20m_sendTriggerReports', value,
    )

  @m_receiveTriggerReports.SET
  def _setM_receiveTriggerReports(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractPhysicsNode::m_receiveTriggerReports'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_receiveTriggerReports', value, bool)
    #  writes the data member bool
    #      QAbstractPhysicsNode::m_receiveTriggerReports
    self.uglySide.call(
        'ritual_set_20QAbstractPhysicsNode23m_receiveTriggerReports', value,
    )

  @m_hasStaticShapes.SET
  def _setM_hasStaticShapes(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractPhysicsNode::m_hasStaticShapes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasStaticShapes', value, bool)
    #  writes the data member bool QAbstractPhysicsNode::m_hasStaticShapes
    self.uglySide.call(
        'ritual_set_20QAbstractPhysicsNode17m_hasStaticShapes', value,
    )

  @m_filterGroup.SET
  def _setM_filterGroup(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractPhysicsNode::m_filterGroup'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_filterGroup', value, int)
    #  writes the data member int QAbstractPhysicsNode::m_filterGroup
    self.uglySide.call(
        'ritual_set_20QAbstractPhysicsNode13m_filterGroup', value,
    )

  @m_filterIgnoreGroups.SET
  def _setM_filterIgnoreGroups(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractPhysicsNode::m_filterIgnoreGroups'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_filterIgnoreGroups', value, int)
    #  writes the data member int QAbstractPhysicsNode::m_filterIgnoreGroups
    self.uglySide.call(
        'ritual_set_20QAbstractPhysicsNode20m_filterIgnoreGroups', value,
    )

  @m_filtersDirty.SET
  def _setM_filtersDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractPhysicsNode::m_filtersDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_filtersDirty', value, bool)
    #  writes the data member bool QAbstractPhysicsNode::m_filtersDirty
    self.uglySide.call(
        'ritual_set_20QAbstractPhysicsNode14m_filtersDirty', value,
    )

  @overload(bool)
  def setSendContactReports(self, sendContactReports: bool) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::setSendContactReports(bool
    sendContactReports)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#setSendContactReports

    Parameters
    ----------

    sendContactReports : bool
      Passed on as it is.
    """
    #  void QAbstractPhysicsNode::setSendContactReports(bool
    #      sendContactReports)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode21setSendContactReportsEb',
        sendContactReports,
    )

  @overload(bool)
  def setReceiveContactReports(self, receiveContactReports: bool) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::setReceiveContactReports(bool
    receiveContactReports)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#setReceiveContactReports

    Parameters
    ----------

    receiveContactReports : bool
      Passed on as it is.
    """
    #  void QAbstractPhysicsNode::setReceiveContactReports(bool
    #      receiveContactReports)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode24setReceiveContactReportsEb',
        receiveContactReports,
    )

  @overload(bool)
  def setSendTriggerReports(self, sendTriggerReports: bool) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::setSendTriggerReports(bool
    sendTriggerReports)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#setSendTriggerReports

    Parameters
    ----------

    sendTriggerReports : bool
      Passed on as it is.
    """
    #  void QAbstractPhysicsNode::setSendTriggerReports(bool
    #      sendTriggerReports)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode21setSendTriggerReportsEb',
        sendTriggerReports,
    )

  @overload(bool)
  def setReceiveTriggerReports(self, receiveTriggerReports: bool) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::setReceiveTriggerReports(bool
    receiveTriggerReports)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#setReceiveTriggerReports

    Parameters
    ----------

    receiveTriggerReports : bool
      Passed on as it is.
    """
    #  void QAbstractPhysicsNode::setReceiveTriggerReports(bool
    #      receiveTriggerReports)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode24setReceiveTriggerReportsEb',
        receiveTriggerReports,
    )

  @overload(int)
  def setFilterIgnoreGroups(self, newFilterIgnoreGroups: int) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::setFilterIgnoreGroups(int
    newFilterIgnoreGroups)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#setFilterIgnoreGroups

    Parameters
    ----------

    newFilterIgnoreGroups : int
      Passed on as it is.
    """
    #  void QAbstractPhysicsNode::setFilterIgnoreGroups(int
    #      newFilterIgnoreGroups)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode21setFilterIgnoreGroupsEi',
        newFilterIgnoreGroups,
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
    'QAbstractPhysicsNode::QAbstractPhysicsNode()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#QAbstractPhysicsNode
    """
    #  QAbstractPhysicsNode::QAbstractPhysicsNode()
    self._noteCreation(QAbstractPhysicsNode, lambda: Rituals.callFrom(
        'QtQuick3DPhysics', 'ritual_ZN20QAbstractPhysicsNodeC1Ev',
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

  @overload(THIS, QList[QVector3D], QList[QVector3D], QList[QVector3D])
  @overload(NoneType, QList[QVector3D], QList[QVector3D], QList[QVector3D])
  def registerContact(
      self,
      body: Optional[QAbstractPhysicsNode],
      positions: QList[QVector3D],
      impulses: QList[QVector3D],
      normals: QList[QVector3D],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractPhysicsNode::registerContact(QAbstractPhysicsNode *body, const
    QVector<QVector3D> &positions, const QVector<QVector3D> &impulses, const
    QVector<QVector3D> &normals)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#registerContact

    Parameters
    ----------

    body : Optional[QAbstractPhysicsNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    positions : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    impulses : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    normals : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QAbstractPhysicsNode::registerContact(QAbstractPhysicsNode *body,
    #      const QVector<QVector3D> &positions, const QVector<QVector3D>
    #      &impulses, const QVector<QVector3D> &normals)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode15registerContactEPS_RK5QListI9QVec'
        'tor3DES5_S5_',
        self._addressOf(body), self._valueOf(positions),
        self._valueOf(impulses), self._valueOf(normals),
    )

  @abstract
  def createPhysXBackend(self) -> Optional[int]:
    """
    Qt's 'QAbstractPhysXNode *QAbstractPhysicsNode::createPhysXBackend()', an
    abstract method: a class built on QAbstractPhysicsNode writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#createPhysXBackend

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.
    """

  @overload(int)
  def setfilterGroup(self, newfilterGroup: int) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::setfilterGroup(int
    newfilterGroup)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#setfilterGroup

    Parameters
    ----------

    newfilterGroup : int
      Passed on as it is.
    """
    #  void QAbstractPhysicsNode::setfilterGroup(int newfilterGroup)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode14setfilterGroupEi', newfilterGroup,
    )

  @overload(QObject)
  @overload(NoneType)
  def onShapeDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::onShapeDestroyed(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#onShapeDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractPhysicsNode::onShapeDestroyed(QObject *object)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode16onShapeDestroyedEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def onShapeNeedsRebuild(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::onShapeNeedsRebuild(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#onShapeNeedsRebuild

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractPhysicsNode::onShapeNeedsRebuild(QObject *object)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode19onShapeNeedsRebuildEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(THIS, QList[QVector3D], QList[QVector3D], QList[QVector3D])
  @overload(NoneType, QList[QVector3D], QList[QVector3D], QList[QVector3D])
  def bodyContact(
      self,
      body: Optional[QAbstractPhysicsNode],
      positions: QList[QVector3D],
      impulses: QList[QVector3D],
      normals: QList[QVector3D],
  ) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::bodyContact(QAbstractPhysicsNode
    *body, const QVector<QVector3D> &positions, const QVector<QVector3D>
    &impulses, const QVector<QVector3D> &normals)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#bodyContact

    Parameters
    ----------

    body : Optional[QAbstractPhysicsNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    positions : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    impulses : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    normals : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QAbstractPhysicsNode::bodyContact(QAbstractPhysicsNode *body,
    #      const QVector<QVector3D> &positions, const QVector<QVector3D>
    #      &impulses, const QVector<QVector3D> &normals)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode11bodyContactEPS_RK5QListI9QVector3'
        'DES5_S5_',
        self._addressOf(body), self._valueOf(positions),
        self._valueOf(impulses), self._valueOf(normals),
    )

  @overload(float)
  def sendContactReportsChanged(self, sendContactReports: float) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::sendContactReportsChanged(float
    sendContactReports)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html

    Parameters
    ----------

    sendContactReports : float
      Passed on as it is.
    """
    #  void QAbstractPhysicsNode::sendContactReportsChanged(float
    #      sendContactReports)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode25sendContactReportsChangedEf',
        sendContactReports,
    )

  @overload(float)
  def receiveContactReportsChanged(
      self,
      receiveContactReports: float,
  ) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::receiveContactReportsChanged(float
    receiveContactReports)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html

    Parameters
    ----------

    receiveContactReports : float
      Passed on as it is.
    """
    #  void QAbstractPhysicsNode::receiveContactReportsChanged(float
    #      receiveContactReports)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode28receiveContactReportsChangedEf',
        receiveContactReports,
    )

  @overload(float)
  def sendTriggerReportsChanged(self, sendTriggerReports: float) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::sendTriggerReportsChanged(float
    sendTriggerReports)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html

    Parameters
    ----------

    sendTriggerReports : float
      Passed on as it is.
    """
    #  void QAbstractPhysicsNode::sendTriggerReportsChanged(float
    #      sendTriggerReports)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode25sendTriggerReportsChangedEf',
        sendTriggerReports,
    )

  @overload(float)
  def receiveTriggerReportsChanged(
      self,
      receiveTriggerReports: float,
  ) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::receiveTriggerReportsChanged(float
    receiveTriggerReports)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html

    Parameters
    ----------

    receiveTriggerReports : float
      Passed on as it is.
    """
    #  void QAbstractPhysicsNode::receiveTriggerReportsChanged(float
    #      receiveTriggerReports)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode28receiveTriggerReportsChangedEf',
        receiveTriggerReports,
    )

  @overload(THIS)
  @overload(NoneType)
  def enteredTriggerBody(self, body: Optional[QAbstractPhysicsNode]) -> None:
    """
    Calls Qt's 'void
    QAbstractPhysicsNode::enteredTriggerBody(QAbstractPhysicsNode *body)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#enteredTriggerBody

    Parameters
    ----------

    body : Optional[QAbstractPhysicsNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractPhysicsNode::enteredTriggerBody(QAbstractPhysicsNode
    #      *body)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode18enteredTriggerBodyEPS_',
        self._addressOf(body),
    )

  @overload(THIS)
  @overload(NoneType)
  def exitedTriggerBody(self, body: Optional[QAbstractPhysicsNode]) -> None:
    """
    Calls Qt's 'void
    QAbstractPhysicsNode::exitedTriggerBody(QAbstractPhysicsNode *body)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#exitedTriggerBody

    Parameters
    ----------

    body : Optional[QAbstractPhysicsNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractPhysicsNode::exitedTriggerBody(QAbstractPhysicsNode
    #      *body)
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode17exitedTriggerBodyEPS_',
        self._addressOf(body),
    )

  def filterGroupChanged(self) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::filterGroupChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html#filterGroupChanged
    """
    #  void QAbstractPhysicsNode::filterGroupChanged()
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode18filterGroupChangedEv',
    )

  def filterIgnoreGroupsChanged(self) -> None:
    """
    Calls Qt's 'void QAbstractPhysicsNode::filterIgnoreGroupsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractphysicsnode.html
    """
    #  void QAbstractPhysicsNode::filterIgnoreGroupsChanged()
    self.uglySide.call(
        'ritual_ZN20QAbstractPhysicsNode25filterIgnoreGroupsChangedEv',
    )

  @staticmethod
  def collisionShapes(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QAbstractCollisionShape>
    QAbstractPhysicsNode::collisionShapes()': gives a type Python has no way
    to take yet.
    """
    raise NotImplementedError(
        "'QAbstractPhysicsNode.collisionShapes' has no cute function yet. "
        "Qt's 'QQmlListProperty<QAbstractCollisionShape> "
        "QAbstractPhysicsNode::collisionShapes()': gives a type Python has "
        "no way to take yet.")

  @staticmethod
  def updateFromPhysicsTransform(*__, **_) -> Never:
    """
    Qt's 'void QAbstractPhysicsNode::updateFromPhysicsTransform(const
    physx::PxTransform &transform)': names 'physx::PxTransform', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QAbstractPhysicsNode.updateFromPhysicsTransform' has no cute "
        "function yet. Qt's 'void "
        "QAbstractPhysicsNode::updateFromPhysicsTransform(const "
        "physx::PxTransform &transform)': names 'physx::PxTransform', which "
        "has no cute class yet.")


#  Qt's 'QList<QAbstractPhysicsNode *>': the list of QAbstractPhysicsNode,
#  which 'QList[QAbstractPhysicsNode]' gives. It is made here, so that there
#  is one as soon as there can be a QAbstractPhysicsNode.
QList.createSpecialization(
    QAbstractPhysicsNode, 'address',
    make='ritual_list_make_QAbstractPhysicsNode_ptr',
    add='ritual_list_add_QAbstractPhysicsNode_ptr',
    size='ritual_list_size_QAbstractPhysicsNode_ptr',
    at='ritual_list_at_QAbstractPhysicsNode_ptr',
    drop='ritual_list_drop_QAbstractPhysicsNode_ptr',
)


#  Qt's 'QSet<QAbstractPhysicsNode *>': the set of QAbstractPhysicsNode,
#  which 'QSet[QAbstractPhysicsNode]' gives. It is made here, so that there
#  is one as soon as there can be a QAbstractPhysicsNode.
QSet.createSpecialization(
    QAbstractPhysicsNode, 'address',
    make='ritual_qset_make_QAbstractPhysicsNode_ptr',
    add='ritual_qset_add_QAbstractPhysicsNode_ptr',
    size='ritual_qset_size_QAbstractPhysicsNode_ptr',
    at='ritual_qset_at_QAbstractPhysicsNode_ptr',
    drop='ritual_qset_drop_QAbstractPhysicsNode_ptr',
)
