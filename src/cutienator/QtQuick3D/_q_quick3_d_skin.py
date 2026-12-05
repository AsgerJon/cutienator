"""
QQuick3DSkin binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dskin_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuick3DSkin to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QMatrix4x4
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
  from . import QQuick3DNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QQuick3DNode = WAIT['QQuick3DNode']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DSkin(QQuick3DObject):
  """
  The cute side of Qt's QQuick3DSkin: a plain Python object standing in front
  of one C++ QQuick3DSkin.

  It is built on the cute 'QQuick3DObject', as Qt's QQuick3DSkin is built on
  Qt's QQuick3DObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DSkin that has a ritual and that Python can
  call so far, 10 names in all: 'metaObject', 'tr', 'inverseBindPoses',
  'setInverseBindPoses', 'inverseBindPosesChanged', 'qmlAppendJoint',
  'qmlJointAt', 'qmlJointsCount', 'qmlClearJoints', 'updateSpatialNode'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DSkin that Python can read are attributes, 6 in all: 'm_joints',
  'm_boneData', 'm_inverseBindPoses', 'm_dirtyJoints', 'm_removedJoints',
  'm_updatedByNewInverseBindPoses'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DSkin::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQuick3DSkin::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DSkin::~QQuick3DSkin()': the destructor: Python never
    removes a C++ QQuick3DSkin.
  - Qt's 'QQmlListProperty<QQuick3DNode> QQuick3DSkin::joints()': gives a
    type Python has no way to take yet.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DSkin is created at the first use, not by
    'QQuick3DSkin(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DSkin.
  - Qt tells when it has removed the C++ QQuick3DSkin. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's QQuick3DSkin that has no cute function yet, 'joints',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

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
    Calls Qt's 'QString QQuick3DSkin::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dskin.html#tr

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
    #  QString QQuick3DSkin::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN12QQuick3DSkin2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QQuick3DNode)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DNode)
  @overload(NoneType, NoneType)
  def qmlAppendJoint(
      list: Optional[int],
      joint: Optional[QQuick3DNode],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSkin::qmlAppendJoint(QQmlListProperty<QQuick3DNode> *list,
    QQuick3DNode *joint)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dskin.html#qmlAppendJoint

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DNode>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    joint : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSkin::qmlAppendJoint(QQmlListProperty<QQuick3DNode>
    #      *list, QQuick3DNode *joint)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN12QQuick3DSkin14qmlAppendJointEP16QQmlListPropertyI12QQui'
        'ck3DNodeEPS1_',
        list, CuteMixin._addressOf(joint),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlJointAt(list: Optional[int], index: int) -> Optional[QQuick3DNode]:
    """
    Calls Qt's 'QQuick3DNode
    *QQuick3DSkin::qmlJointAt(QQmlListProperty<QQuick3DNode> *list, qsizetype
    index)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dskin.html#qmlJointAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DNode>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DNode *QQuick3DSkin::qmlJointAt(QQmlListProperty<QQuick3DNode>
    #      *list, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN12QQuick3DSkin10qmlJointAtEP16QQmlListPropertyI12QQuick3D'
        'NodeEx',
        list, index,
    )
    from . import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlJointsCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuick3DSkin::qmlJointsCount(QQmlListProperty<QQuick3DNode> *list)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dskin.html#qmlJointsCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DNode>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuick3DSkin::qmlJointsCount(QQmlListProperty<QQuick3DNode>
    #      *list)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN12QQuick3DSkin14qmlJointsCountEP16QQmlListPropertyI12QQui'
        'ck3DNodeE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlClearJoints(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuick3DSkin::qmlClearJoints(QQmlListProperty<QQuick3DNode> *list)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dskin.html#qmlClearJoints

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DNode>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuick3DSkin::qmlClearJoints(QQmlListProperty<QQuick3DNode>
    #      *list)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN12QQuick3DSkin14qmlClearJointsEP16QQmlListPropertyI12QQui'
        'ck3DNodeE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DSkin'
  #  The signals Qt declares in QQuick3DSkin, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('inverseBindPosesChanged',)

  #  A C++ QQuick3DSkin Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DSkin'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DSkin, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_joints = Field()
  m_boneData = Field()
  m_inverseBindPoses = Field()
  m_dirtyJoints = Field()
  m_removedJoints = Field()
  m_updatedByNewInverseBindPoses = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_joints.GET
  def _getM_joints(self) -> QList[QQuick3DNode]:
    """
    Reads Qt's data member 'QVector<QQuick3DNode *> QQuick3DSkin::m_joints'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DSkin. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector<QQuick3DNode *> QQuick3DSkin::m_joints
    address = self.uglySide.call('ritual_get_12QQuick3DSkin8m_joints')
    from . import QQuick3DNode
    return QList[QQuick3DNode]._cuteInside(address, self)

  @m_boneData.GET
  def _getM_boneData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QQuick3DSkin::m_boneData' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DSkin. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QQuick3DSkin::m_boneData
    address = self.uglySide.call('ritual_get_12QQuick3DSkin10m_boneData')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_inverseBindPoses.GET
  def _getM_inverseBindPoses(self) -> QList[QMatrix4x4]:
    """
    Reads Qt's data member 'QList<QMatrix4x4>
    QQuick3DSkin::m_inverseBindPoses' in place: what it gives stands for the
    member itself, and a change made through it changes this QQuick3DSkin. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QMatrix4x4>
    #      QQuick3DSkin::m_inverseBindPoses
    address = self.uglySide.call(
        'ritual_get_12QQuick3DSkin18m_inverseBindPoses',
    )
    from ..QtGui import QMatrix4x4
    return QList[QMatrix4x4]._cuteInside(address, self)

  @m_dirtyJoints.GET
  def _getM_dirtyJoints(self) -> QSet[QQuick3DNode]:
    """
    Reads Qt's data member 'QSet<QQuick3DNode *> QQuick3DSkin::m_dirtyJoints'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DSkin. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSet<QQuick3DNode *> QQuick3DSkin::m_dirtyJoints
    address = self.uglySide.call('ritual_get_12QQuick3DSkin13m_dirtyJoints')
    from . import QQuick3DNode
    return QSet[QQuick3DNode]._cuteInside(address, self)

  @m_removedJoints.GET
  def _getM_removedJoints(self) -> QSet[QQuick3DNode]:
    """
    Reads Qt's data member 'QSet<QQuick3DNode *>
    QQuick3DSkin::m_removedJoints' in place: what it gives stands for the
    member itself, and a change made through it changes this QQuick3DSkin. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSet<QQuick3DNode *>
    #      QQuick3DSkin::m_removedJoints
    address = self.uglySide.call(
        'ritual_get_12QQuick3DSkin15m_removedJoints',
    )
    from . import QQuick3DNode
    return QSet[QQuick3DNode]._cuteInside(address, self)

  @m_updatedByNewInverseBindPoses.GET
  def _getM_updatedByNewInverseBindPoses(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DSkin::m_updatedByNewInverseBindPoses'.
    """
    #  reads the data member int QQuick3DSkin::m_updatedByNewInverseBindPoses
    return self.uglySide.call(
        'ritual_get_12QQuick3DSkin30m_updatedByNewInverseBindPoses',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DSkin::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dskin.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DSkin::metaObject() const
    address = self.uglySide.call('ritual_ZNK12QQuick3DSkin10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def inverseBindPoses(self) -> QList[QMatrix4x4]:
    """
    Calls Qt's 'QList<QMatrix4x4> QQuick3DSkin::inverseBindPoses() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dskin.html#inverseBindPoses

    Returns
    -------

    QList[QMatrix4x4]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMatrix4x4> QQuick3DSkin::inverseBindPoses() const
    address = self.uglySide.call(
        'ritual_ZNK12QQuick3DSkin16inverseBindPosesEv',
    )
    from ..QtGui import QMatrix4x4
    return QList[QMatrix4x4]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_joints.SET
  def _setM_joints(self, value: QList[QQuick3DNode]) -> None:
    """
    Writes Qt's data member 'QVector<QQuick3DNode *> QQuick3DSkin::m_joints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuick3DNode
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DNode](value)
    if not isinstance(value, QList[QQuick3DNode]):
      raise TypeException('m_joints', value, QList[QQuick3DNode])
    #  writes the data member QVector<QQuick3DNode *> QQuick3DSkin::m_joints
    self.uglySide.call(
        'ritual_set_12QQuick3DSkin8m_joints', self._valueOf(value),
    )

  @m_boneData.SET
  def _setM_boneData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QQuick3DSkin::m_boneData'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_boneData', value, QByteArray)
    #  writes the data member QByteArray QQuick3DSkin::m_boneData
    self.uglySide.call(
        'ritual_set_12QQuick3DSkin10m_boneData', self._valueOf(value),
    )

  @m_inverseBindPoses.SET
  def _setM_inverseBindPoses(self, value: QList[QMatrix4x4]) -> None:
    """
    Writes Qt's data member 'QList<QMatrix4x4>
    QQuick3DSkin::m_inverseBindPoses'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if isinstance(value, (list, tuple)):
      value = QList[QMatrix4x4](value)
    if not isinstance(value, QList[QMatrix4x4]):
      raise TypeException('m_inverseBindPoses', value, QList[QMatrix4x4])
    #  writes the data member QList<QMatrix4x4>
    #      QQuick3DSkin::m_inverseBindPoses
    self.uglySide.call(
        'ritual_set_12QQuick3DSkin18m_inverseBindPoses',
        self._valueOf(value),
    )

  @m_dirtyJoints.SET
  def _setM_dirtyJoints(self, value: QSet[QQuick3DNode]) -> None:
    """
    Writes Qt's data member 'QSet<QQuick3DNode *>
    QQuick3DSkin::m_dirtyJoints'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DNode
    if isinstance(value, (list, tuple)):
      value = QSet[QQuick3DNode](value)
    if not isinstance(value, QSet[QQuick3DNode]):
      raise TypeException('m_dirtyJoints', value, QSet[QQuick3DNode])
    #  writes the data member QSet<QQuick3DNode *>
    #      QQuick3DSkin::m_dirtyJoints
    self.uglySide.call(
        'ritual_set_12QQuick3DSkin13m_dirtyJoints', self._valueOf(value),
    )

  @m_removedJoints.SET
  def _setM_removedJoints(self, value: QSet[QQuick3DNode]) -> None:
    """
    Writes Qt's data member 'QSet<QQuick3DNode *>
    QQuick3DSkin::m_removedJoints'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DNode
    if isinstance(value, (list, tuple)):
      value = QSet[QQuick3DNode](value)
    if not isinstance(value, QSet[QQuick3DNode]):
      raise TypeException('m_removedJoints', value, QSet[QQuick3DNode])
    #  writes the data member QSet<QQuick3DNode *>
    #      QQuick3DSkin::m_removedJoints
    self.uglySide.call(
        'ritual_set_12QQuick3DSkin15m_removedJoints', self._valueOf(value),
    )

  @m_updatedByNewInverseBindPoses.SET
  def _setM_updatedByNewInverseBindPoses(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DSkin::m_updatedByNewInverseBindPoses'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_updatedByNewInverseBindPoses', value, int)
    #  writes the data member int
    #      QQuick3DSkin::m_updatedByNewInverseBindPoses
    self.uglySide.call(
        'ritual_set_12QQuick3DSkin30m_updatedByNewInverseBindPoses', value,
    )

  @overload(QList[QMatrix4x4])
  def setInverseBindPoses(self, poses: QList[QMatrix4x4]) -> None:
    """
    Calls Qt's 'void QQuick3DSkin::setInverseBindPoses(const
    QList<QMatrix4x4> &poses)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dskin.html#setInverseBindPoses

    Parameters
    ----------

    poses : QList[QMatrix4x4]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuick3DSkin::setInverseBindPoses(const QList<QMatrix4x4> &poses)
    self.uglySide.call(
        'ritual_ZN12QQuick3DSkin19setInverseBindPosesERK5QListI10QMatrix4x4'
        'E',
        self._valueOf(poses),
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
  @overload(QQuick3DObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QQuick3DSkin::QQuick3DSkin(QQuick3DObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dskin.html#QQuick3DSkin

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DSkin::QQuick3DSkin(QQuick3DObject *parent)
    self._noteCreation(QQuick3DSkin, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN12QQuick3DSkinC1EP14QQuick3DObject',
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

  def inverseBindPosesChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DSkin::inverseBindPosesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dskin.html#inverseBindPosesChanged
    """
    #  void QQuick3DSkin::inverseBindPosesChanged()
    self.uglySide.call('ritual_ZN12QQuick3DSkin23inverseBindPosesChangedEv')

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DSkin::updateSpatialNode(QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dskin.html#updateSpatialNode

    Parameters
    ----------

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderGraphObject
    #      *QQuick3DSkin::updateSpatialNode(QSSGRenderGraphObject *node)
    ritual = (
        'ritual_ZN12QQuick3DSkin17updateSpatialNodeEP21QSSGRenderGraphObjec'
        't')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QQuick3DSkin17updateSpatialNodeEP21QSSGRenderGrap'
          'hObject')
    address = self.uglySide.call(ritual, self._addressOf(node))
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  @staticmethod
  def joints(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DNode> QQuick3DSkin::joints()': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DSkin.joints' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuick3DNode> QQuick3DSkin::joints()': gives a "
        "type Python has no way to take yet.")
