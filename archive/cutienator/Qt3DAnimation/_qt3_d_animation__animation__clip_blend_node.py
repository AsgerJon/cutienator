"""
Qt3DAnimation::Animation::ClipBlendNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/clipblendnode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::ClipBlendNode to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ClipBlendNode(Qt3DAnimation.Animation.BackendNode):
  """
  The cute side of Qt's Qt3DAnimation::Animation::ClipBlendNode: a plain
  Python object standing in front of one C++
  Qt3DAnimation::Animation::ClipBlendNode.

  It is built on the cute 'Qt3DAnimation::Animation::BackendNode', as Qt's
  Qt3DAnimation::Animation::ClipBlendNode is built on Qt's
  Qt3DAnimation::Animation::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::ClipBlendNode that has a
  ritual and that Python can call so far, 8 names in all:
  'setClipBlendNodeManager', 'clipBlendNodeManager', 'blend',
  'setClipResults', 'clipResults', 'allDependencyIds',
  'currentDependencyIds', 'duration'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's Qt3DAnimation::Animation::ClipBlendNode that Python can read are
  attributes, 3 in all: 'm_manager', 'm_blendType', 'm_animatorIds'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::ClipBlendNode::~ClipBlendNode()': the
    destructor: Python never removes a C++
    Qt3DAnimation::Animation::ClipBlendNode.
  - Qt's 'ClipResults Qt3DAnimation::Animation::ClipBlendNode::doBlend(const
    QList<ClipResults> &blendData) const': names
    'QList<Qt3DAnimation::Animation::ClipResults>', which has no cute class
    yet.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the Cute++ class does not fill in every function it leaves
  open; 1 Qt's library has no name for it, and its code in Qt's source does
  not compile apart from its file.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::ClipBlendNode is created at the first
    use, not by 'Qt3DAnimation::Animation::ClipBlendNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::Animation::ClipBlendNode.
  - Each name of Qt's Qt3DAnimation::Animation::ClipBlendNode that has no
    cute function yet, '__init__', 'blendType', 'doBlend', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside Qt3DAnimation::Animation::ClipBlendNode, each
  #  a class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class BlendType(CuteNum):
    """
    The enum 'Qt3DAnimation::Animation::ClipBlendNode::BlendType' of Qt, with
    the 4 names Qt gives in it.
    """

    NoneBlendType = Kee[int](0)
    LerpBlendType = Kee[int](1)
    AdditiveBlendType = Kee[int](2)
    ValueType = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::ClipBlendNode'

  #  A C++ Qt3DAnimation::Animation::ClipBlendNode Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_Animation_ClipBlendNode'

  #  The functions Qt calls itself that
  #  Qt3DAnimation::Animation::ClipBlendNode is the first to declare and that
  #  cannot be handed to Python yet, each as Qt declares it. A class of a
  #  program that writes one of them anew is refused, since Qt would never
  #  call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'allDependencyIds': (
          'QList<Qt3DCore::QNodeId> '
          'Qt3DAnimation::Animation::ClipBlendNode::allDependencyIds() '
          'const',
      ),
      'currentDependencyIds': (
          'QList<Qt3DCore::QNodeId> '
          'Qt3DAnimation::Animation::ClipBlendNode::currentDependencyIds() '
          'const',
      ),
      'doBlend': (
          'ClipResults '
          'Qt3DAnimation::Animation::ClipBlendNode::doBlend(const '
          'QList<ClipResults> &) const',
      ),
  }

  #  The functions Qt calls itself that
  #  Qt3DAnimation::Animation::ClipBlendNode is the first to declare. A class
  #  of a program built on it can write one anew, and Qt then calls that. For
  #  each name: the key C++ knows the function by, what it gives, and what it
  #  takes.
  __virtual_functions__ = {
      'duration': (
          ('_ZNK13Qt3DAnimation9Animation13ClipBlendNode8durationEv',
           ('double', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::ClipBlendNode, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_manager = Field()
  m_blendType = Field()
  m_animatorIds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(
      self,
  ) -> Optional[Qt3DAnimation.Animation.ClipBlendNodeManager]:
    """
    Reads Qt's data member 'Qt3DAnimation::Animation::ClipBlendNodeManager *
    Qt3DAnimation::Animation::ClipBlendNode::m_manager'.
    """
    #  reads the data member ClipBlendNodeManager *
    #      Qt3DAnimation::Animation::ClipBlendNode::m_manager
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13ClipBlendNode9m_manager',
    )
    return Qt3DAnimation.Animation.ClipBlendNodeManager._cuteAt(address)

  @m_blendType.GET
  def _getM_blendType(self) -> BlendType:
    """
    Reads Qt's data member
    'Qt3DAnimation::Animation::ClipBlendNode::BlendType
    Qt3DAnimation::Animation::ClipBlendNode::m_blendType'.
    """
    #  reads the data member BlendType
    #      Qt3DAnimation::Animation::ClipBlendNode::m_blendType
    return ClipBlendNode.BlendType(self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13ClipBlendNode11m_blendType',
    ))

  @m_animatorIds.GET
  def _getM_animatorIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DAnimation::Animation::ClipBlendNode::m_animatorIds' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::ClipBlendNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DAnimation::Animation::ClipBlendNode::m_animatorIds
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation13ClipBlendNode13m_animatorIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  def clipBlendNodeManager(
      self,
  ) -> Optional[Qt3DAnimation.Animation.ClipBlendNodeManager]:
    """
    Calls Qt's 'ClipBlendNodeManager
    *Qt3DAnimation::Animation::ClipBlendNode::clipBlendNodeManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendnode.html

    Returns
    -------

    Optional[Qt3DAnimation.Animation.ClipBlendNodeManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ClipBlendNodeManager
    #      *Qt3DAnimation::Animation::ClipBlendNode::clipBlendNodeManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13ClipBlendNode20clipBlendNodeM'
        'anagerEv',
    )
    return Qt3DAnimation.Animation.ClipBlendNodeManager._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def clipResults(self, animatorId: Qt3DCore.QNodeId) -> QList['float']:
    """
    Calls Qt's 'ClipResults
    Qt3DAnimation::Animation::ClipBlendNode::clipResults(Qt3DCore::QNodeId
    animatorId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendnode.html

    Parameters
    ----------

    animatorId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    QList['float']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  ClipResults
    #      Qt3DAnimation::Animation::ClipBlendNode::clipResults(Qt3DCore::
    #      QNodeId animatorId) const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13ClipBlendNode11clipResultsEN8'
        'Qt3DCore7QNodeIdE',
        self._valueOf(animatorId),
    )
    return QList['float']._cuteOwning(address)

  def allDependencyIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DAnimation::Animation::ClipBlendNode::allDependencyIds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendnode.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DAnimation::Animation::ClipBlendNode::allDependencyIds() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13ClipBlendNode16allDependencyI'
        'dsEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def currentDependencyIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DAnimation::Animation::ClipBlendNode::currentDependencyIds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendnode.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DAnimation::Animation::ClipBlendNode::currentDependencyIds()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation13ClipBlendNode20currentDepende'
        'ncyIdsEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  @abstract
  def duration(self) -> float:
    """
    Qt's 'double Qt3DAnimation::Animation::ClipBlendNode::duration() const',
    an abstract method: a class built on ClipBlendNode writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendnode.html
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(
      self,
      value: Qt3DAnimation.Animation.ClipBlendNodeManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::Animation::ClipBlendNodeManager *
    Qt3DAnimation::Animation::ClipBlendNode::m_manager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.Animation.ClipBlendNodeManager, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DAnimation.Animation.ClipBlendNodeManager, NoneType)
    #  writes the data member ClipBlendNodeManager *
    #      Qt3DAnimation::Animation::ClipBlendNode::m_manager
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13ClipBlendNode9m_manager',
        self._addressOf(value),
    )

  @m_blendType.SET
  def _setM_blendType(self, value: BlendType) -> None:
    """
    Writes Qt's data member
    'Qt3DAnimation::Animation::ClipBlendNode::BlendType
    Qt3DAnimation::Animation::ClipBlendNode::m_blendType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, ClipBlendNode.BlendType):
      raise TypeException('m_blendType', value, ClipBlendNode.BlendType)
    #  writes the data member BlendType
    #      Qt3DAnimation::Animation::ClipBlendNode::m_blendType
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13ClipBlendNode11m_blendType',
        value.value,
    )

  @m_animatorIds.SET
  def _setM_animatorIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DAnimation::Animation::ClipBlendNode::m_animatorIds'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_animatorIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DAnimation::Animation::ClipBlendNode::m_animatorIds
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation13ClipBlendNode13m_animatorIds',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DAnimation.Animation.ClipBlendNodeManager'])
  @overload(NoneType)
  def setClipBlendNodeManager(
      self,
      manager: Optional[Qt3DAnimation.Animation.ClipBlendNodeManager],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ClipBlendNode::setClipBlendNodeManager(
    ClipBlendNodeManager *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendnode.html

    Parameters
    ----------

    manager : Optional[Qt3DAnimation.Animation.ClipBlendNodeManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DAnimation::Animation::ClipBlendNode::setClipBlendNodeManager(
    #      ClipBlendNodeManager *manager)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13ClipBlendNode23setClipBlendNod'
        'eManagerEPNS0_20ClipBlendNodeManagerE',
        self._addressOf(manager),
    )

  @overload(WAIT['Qt3DCore.QNodeId'], QList['float'])
  def setClipResults(
      self,
      animatorId: Qt3DCore.QNodeId,
      clipResults: QList['float'],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ClipBlendNode::setClipResults(Qt3DCore::QNodeId
    animatorId, const ClipResults &clipResults)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendnode.html

    Parameters
    ----------

    animatorId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    clipResults : QList['float']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DAnimation::Animation::ClipBlendNode::setClipResults(
    #      Qt3DCore::QNodeId animatorId, const ClipResults &clipResults)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13ClipBlendNode14setClipResultsE'
        'N8Qt3DCore7QNodeIdERK5QListIfE',
        self._valueOf(animatorId), self._valueOf(clipResults),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'Qt3DAnimation::Animation::ClipBlendNode::ClipBlendNode(BlendType
    blendType)': the class is abstract, so C++ cannot make one, and the
    Cute++ class does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.ClipBlendNode.__init__' has no cute "
        "function yet. Qt's "
        "'Qt3DAnimation::Animation::ClipBlendNode::ClipBlendNode(BlendType "
        "blendType)': the class is abstract, so C++ cannot make one, and "
        "the Cute++ class does not fill in every function it leaves open.")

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

  @overload(WAIT['Qt3DCore.QNodeId'])
  def blend(self, animatorId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::ClipBlendNode::blend(Qt3DCore::QNodeId
    animatorId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendnode.html#blend

    Parameters
    ----------

    animatorId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DAnimation::Animation::ClipBlendNode::blend(Qt3DCore::QNodeId
    #      animatorId)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation13ClipBlendNode5blendEN8Qt3DCore'
        '7QNodeIdE',
        self._valueOf(animatorId),
    )

  @staticmethod
  def blendType(*__, **_) -> Never:
    """
    Qt's 'BlendType Qt3DAnimation::Animation::ClipBlendNode::blendType()
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'ClipBlendNode'; did you mean 'Animation::ClipBlendNode'?.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.ClipBlendNode.blendType' has no cute "
        "function yet. Qt's 'BlendType "
        "Qt3DAnimation::Animation::ClipBlendNode::blendType() const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ClipBlendNode'; did you mean 'Animation::ClipBlendNode'?.")

  @staticmethod
  def doBlend(*__, **_) -> Never:
    """
    Qt's 'ClipResults Qt3DAnimation::Animation::ClipBlendNode::doBlend(const
    QList<ClipResults> &blendData) const': names
    'QList<Qt3DAnimation::Animation::ClipResults>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.ClipBlendNode.doBlend' has no cute "
        "function yet. Qt's 'ClipResults "
        "Qt3DAnimation::Animation::ClipBlendNode::doBlend(const "
        "QList<ClipResults> &blendData) const': names "
        "'QList<Qt3DAnimation::Animation::ClipResults>', which has no cute "
        "class yet.")
