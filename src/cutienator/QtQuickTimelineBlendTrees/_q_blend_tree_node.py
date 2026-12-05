"""
QBlendTreeNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTimelineBlendTrees/6.12.0/QtQuickTimelineBlendTrees/private/qblendtreenode_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QBlendTreeNode to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QHash, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QVariant

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBlendTreeNode(QObject):
  """
  The cute side of Qt's QBlendTreeNode: a plain Python object standing in
  front of one C++ QBlendTreeNode.

  It is built on the cute 'QObject', as Qt's QBlendTreeNode is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBlendTreeNode that has a ritual and that Python can
  call so far, 8 names in all: 'metaObject', 'tr', 'frameData',
  'outputEnabled', 'setOutputEnabled', 'frameDataChanged',
  'outputEnabledChanged', 'handleFrameDataChanged'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QBlendTreeNode
  that Python can read are attributes, 2 in all: 'm_frameData',
  'm_outputEnabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QBlendTreeNode::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QBlendTreeNode::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QBlendTreeNode::qt_qmlMarker_uncreatable()': one of Qt's own
    inner workings.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QBlendTreeNode is created at the first use, not by
    'QBlendTreeNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBlendTreeNode.
  - Qt tells when it has removed the C++ QBlendTreeNode. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QBlendTreeNode, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QBlendTreeNode::QmlIsUncreatable' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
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
    Calls Qt's 'QString QBlendTreeNode::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qblendtreenode.html#tr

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
    #  QString QBlendTreeNode::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickTimelineBlendTrees', 'ritual_ZN14QBlendTreeNode2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBlendTreeNode'
  #  The signals Qt declares in QBlendTreeNode, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('frameDataChanged', 'outputEnabledChanged')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBlendTreeNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_frameData = Field()
  m_outputEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_frameData.GET
  def _getM_frameData(self) -> QHash[QQmlProperty, QVariant]:
    """
    Reads Qt's data member 'QHash<QQmlProperty, QVariant>
    QBlendTreeNode::m_frameData' in place: what it gives stands for the
    member itself, and a change made through it changes this QBlendTreeNode.
    It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QQmlProperty, QVariant>
    #      QBlendTreeNode::m_frameData
    address = self.uglySide.call('ritual_get_14QBlendTreeNode11m_frameData')
    from ..QtCore import QVariant
    return QHash[QQmlProperty, QVariant]._cuteInside(address, self)

  @m_outputEnabled.GET
  def _getM_outputEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QBlendTreeNode::m_outputEnabled'.
    """
    #  reads the data member bool QBlendTreeNode::m_outputEnabled
    return self.uglySide.call('ritual_get_14QBlendTreeNode15m_outputEnabled')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QBlendTreeNode::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qblendtreenode.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QBlendTreeNode::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QBlendTreeNode10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def outputEnabled(self) -> bool:
    """
    Calls Qt's 'bool QBlendTreeNode::outputEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qblendtreenode.html#outputEnabled
    """
    #  bool QBlendTreeNode::outputEnabled() const
    return self.uglySide.call('ritual_ZNK14QBlendTreeNode13outputEnabledEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_frameData.SET
  def _setM_frameData(self, value: QHash[QQmlProperty, QVariant]) -> None:
    """
    Writes Qt's data member 'QHash<QQmlProperty, QVariant>
    QBlendTreeNode::m_frameData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QHash[QQmlProperty, QVariant](value)
    if not isinstance(value, QHash[QQmlProperty, QVariant]):
      raise TypeException(
          'm_frameData', value, QHash[QQmlProperty, QVariant])
    #  writes the data member QHash<QQmlProperty, QVariant>
    #      QBlendTreeNode::m_frameData
    self.uglySide.call(
        'ritual_set_14QBlendTreeNode11m_frameData', self._valueOf(value),
    )

  @m_outputEnabled.SET
  def _setM_outputEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QBlendTreeNode::m_outputEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_outputEnabled', value, bool)
    #  writes the data member bool QBlendTreeNode::m_outputEnabled
    self.uglySide.call('ritual_set_14QBlendTreeNode15m_outputEnabled', value)

  @overload(bool)
  def setOutputEnabled(self, isOutputEnabled: bool) -> None:
    """
    Calls Qt's 'void QBlendTreeNode::setOutputEnabled(bool isOutputEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qblendtreenode.html#setOutputEnabled

    Parameters
    ----------

    isOutputEnabled : bool
      Passed on as it is.
    """
    #  void QBlendTreeNode::setOutputEnabled(bool isOutputEnabled)
    self.uglySide.call(
        'ritual_ZN14QBlendTreeNode16setOutputEnabledEb', isOutputEnabled,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QBlendTreeNode::QBlendTreeNode(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qblendtreenode.html#QBlendTreeNode

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QBlendTreeNode::QBlendTreeNode(QObject *parent)
    self._noteCreation(QBlendTreeNode, lambda: Rituals.callFrom(
        'QtQuickTimelineBlendTrees', 'ritual_ZN14QBlendTreeNodeC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def frameData(self) -> QHash[QQmlProperty, QVariant]:
    """
    Calls Qt's 'const QHash<QQmlProperty, QVariant>
    &QBlendTreeNode::frameData()'.

    Qt's own words: https://doc.qt.io/qt-6/qblendtreenode.html#frameData

    Returns
    -------

    QHash[QQmlProperty, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QHash<QQmlProperty, QVariant> &QBlendTreeNode::frameData()
    address = self.uglySide.call('ritual_ZN14QBlendTreeNode9frameDataEv')
    from ..QtCore import QVariant
    return QHash[QQmlProperty, QVariant]._cuteOwning(address)

  def frameDataChanged(self) -> None:
    """
    Calls Qt's 'void QBlendTreeNode::frameDataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qblendtreenode.html#frameDataChanged
    """
    #  void QBlendTreeNode::frameDataChanged()
    self.uglySide.call('ritual_ZN14QBlendTreeNode16frameDataChangedEv')

  def outputEnabledChanged(self) -> None:
    """
    Calls Qt's 'void QBlendTreeNode::outputEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qblendtreenode.html#outputEnabledChanged
    """
    #  void QBlendTreeNode::outputEnabledChanged()
    self.uglySide.call('ritual_ZN14QBlendTreeNode20outputEnabledChangedEv')

  def handleFrameDataChanged(self) -> None:
    """
    Calls Qt's 'void QBlendTreeNode::handleFrameDataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qblendtreenode.html#handleFrameDataChanged
    """
    #  void QBlendTreeNode::handleFrameDataChanged()
    self.uglySide.call('ritual_ZN14QBlendTreeNode22handleFrameDataChangedEv')
