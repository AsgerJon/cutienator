"""
QSvgAnimatedStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgAnimatedStyle to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPainter
  from . import QSvgAbstractAnimation, QSvgExtraStates, QSvgNode
  from . import QSvgStyleState
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QSvgAbstractAnimation = WAIT['QSvgAbstractAnimation']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']
  QSvgStyleState = WAIT['QSvgStyleState']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgAnimatedStyle(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgAnimatedStyle: a plain Python object standing in
  front of one C++ QSvgAnimatedStyle.

  C++ hands a QSvgAnimatedStyle around as a copy, so every C++
  QSvgAnimatedStyle behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgAnimatedStyle that has a ritual and that Python
  can call so far, 5 names in all: 'apply', 'revert', 'savePaintingState',
  'fetchStyleState', 'applyStyle'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSvgAnimatedStyle that Python can read
  are attributes, 3 in all: 'm_worldTransform', 'm_transformToNode',
  'm_static'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgAnimatedStyle::~QSvgAnimatedStyle()': the destructor: Python
    removes its C++ QSvgAnimatedStyle by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSvgAnimatedStyle is created at the first use, not by
    'QSvgAnimatedStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgAnimatedStyle back gives a copy the ritual made
    for Python, in a new cute QSvgAnimatedStyle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgAnimatedStyle'

  #  Qt's '~QSvgAnimatedStyle()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgAnimatedStyle behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSvgAnimatedStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgAnimatedStyle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_worldTransform = Field()
  m_transformToNode = Field()
  m_static = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_worldTransform.GET
  def _getM_worldTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QSvgAnimatedStyle::m_worldTransform'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSvgAnimatedStyle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTransform QSvgAnimatedStyle::m_worldTransform
    address = self.uglySide.call(
        'ritual_get_17QSvgAnimatedStyle16m_worldTransform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @m_transformToNode.GET
  def _getM_transformToNode(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QSvgAnimatedStyle::m_transformToNode'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSvgAnimatedStyle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTransform QSvgAnimatedStyle::m_transformToNode
    address = self.uglySide.call(
        'ritual_get_17QSvgAnimatedStyle17m_transformToNode',
    )
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @m_static.GET
  def _getM_static(self) -> QSvgStyleState:
    """
    Reads Qt's data member 'QSvgStyleState QSvgAnimatedStyle::m_static' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgAnimatedStyle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSvgStyleState QSvgAnimatedStyle::m_static
    address = self.uglySide.call('ritual_get_17QSvgAnimatedStyle8m_static')
    from . import QSvgStyleState
    return QSvgStyleState._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_worldTransform.SET
  def _setM_worldTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QSvgAnimatedStyle::m_worldTransform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('m_worldTransform', value, QTransform)
    #  writes the data member QTransform QSvgAnimatedStyle::m_worldTransform
    self.uglySide.call(
        'ritual_set_17QSvgAnimatedStyle16m_worldTransform',
        self._valueOf(value),
    )

  @m_transformToNode.SET
  def _setM_transformToNode(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform
    QSvgAnimatedStyle::m_transformToNode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('m_transformToNode', value, QTransform)
    #  writes the data member QTransform QSvgAnimatedStyle::m_transformToNode
    self.uglySide.call(
        'ritual_set_17QSvgAnimatedStyle17m_transformToNode',
        self._valueOf(value),
    )

  @m_static.SET
  def _setM_static(self, value: QSvgStyleState) -> None:
    """
    Writes Qt's data member 'QSvgStyleState QSvgAnimatedStyle::m_static'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgStyleState
    if not isinstance(value, QSvgStyleState):
      raise TypeException('m_static', value, QSvgStyleState)
    #  writes the data member QSvgStyleState QSvgAnimatedStyle::m_static
    self.uglySide.call(
        'ritual_set_17QSvgAnimatedStyle8m_static', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgAnimatedStyle:
    """
    Gives a new QSvgAnimatedStyle made by Qt's copy constructor: a C++
    QSvgAnimatedStyle of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgAnimatedStyle(self)

  def __deepcopy__(self, memo: dict) -> QSvgAnimatedStyle:
    """As '__copy__': C++ copies a QSvgAnimatedStyle whole."""
    return QSvgAnimatedStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgAnimatedStyle::QSvgAnimatedStyle()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedstyle.html#QSvgAnimatedStyle
    """
    #  QSvgAnimatedStyle::QSvgAnimatedStyle()
    self._noteCreation(QSvgAnimatedStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN17QSvgAnimatedStyleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSvgAnimatedStyle) -> None:
    """
    Notes what was given, for Qt's
    'QSvgAnimatedStyle::QSvgAnimatedStyle(const QSvgAnimatedStyle &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedstyle.html#QSvgAnimatedStyle

    Parameters
    ----------

    other : QSvgAnimatedStyle
      Passed on as a value: Qt reads the C++ QSvgAnimatedStyle, which stays
      Python's own.
    """
    #  QSvgAnimatedStyle::QSvgAnimatedStyle(const QSvgAnimatedStyle &other)
    self._noteCreation(QSvgAnimatedStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN17QSvgAnimatedStyleC1ERKS_', self._valueOf(other),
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

  @overload(QPainter, QSvgNode, QSvgExtraStates)
  @overload(QPainter, NoneType, QSvgExtraStates)
  @overload(NoneType, QSvgNode, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  def apply(
      self,
      p: Optional[QPainter],
      node: Optional[QSvgNode],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgAnimatedStyle::apply(QPainter *p, const QSvgNode
    *node, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvganimatedstyle.html#apply

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgAnimatedStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    self.uglySide.call(
        'ritual_ZN17QSvgAnimatedStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExt'
        'raStates',
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgAnimatedStyle::revert(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvganimatedstyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgAnimatedStyle::revert(QPainter *p, QSvgExtraStates &states)
    self.uglySide.call(
        'ritual_ZN17QSvgAnimatedStyle6revertEP8QPainterR15QSvgExtraStates',
        self._addressOf(p), self._addressOf(states),
    )

  @overload(QPainter, QSvgNode, QSvgExtraStates)
  @overload(QPainter, NoneType, QSvgExtraStates)
  @overload(NoneType, QSvgNode, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  def savePaintingState(
      self,
      p: Optional[QPainter],
      node: Optional[QSvgNode],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgAnimatedStyle::savePaintingState(const QPainter *p,
    const QSvgNode *node, QSvgExtraStates &states)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedstyle.html#savePaintingState

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgAnimatedStyle::savePaintingState(const QPainter *p, const
    #      QSvgNode *node, QSvgExtraStates &states)
    self.uglySide.call(
        'ritual_ZN17QSvgAnimatedStyle17savePaintingStateEPK8QPainterPK8QSvg'
        'NodeR15QSvgExtraStates',
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QSvgAbstractAnimation, QSvgStyleState)
  @overload(NoneType, QSvgStyleState)
  def fetchStyleState(
      self,
      animation: Optional[QSvgAbstractAnimation],
      currentStyle: QSvgStyleState,
  ) -> None:
    """
    Calls Qt's 'void QSvgAnimatedStyle::fetchStyleState(const
    QSvgAbstractAnimation *animation, QSvgStyleState &currentStyle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedstyle.html#fetchStyleState

    Parameters
    ----------

    animation : Optional[QSvgAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    currentStyle : QSvgStyleState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgAnimatedStyle::fetchStyleState(const QSvgAbstractAnimation
    #      *animation, QSvgStyleState &currentStyle)
    self.uglySide.call(
        'ritual_ZN17QSvgAnimatedStyle15fetchStyleStateEPK21QSvgAbstractAnim'
        'ationR14QSvgStyleState',
        self._addressOf(animation, 'QSvgAbstractAnimation'),
        self._addressOf(currentStyle),
    )

  @overload(QPainter, QSvgExtraStates, QSvgStyleState)
  @overload(NoneType, QSvgExtraStates, QSvgStyleState)
  def applyStyle(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
      currentStyle: QSvgStyleState,
  ) -> None:
    """
    Calls Qt's 'void QSvgAnimatedStyle::applyStyle(QPainter *p,
    QSvgExtraStates &states, const QSvgStyleState &currentStyle)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvganimatedstyle.html#applyStyle

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    currentStyle : QSvgStyleState
      Passed on as a value: Qt reads the C++ QSvgStyleState, which stays
      Python's own.
    """
    #  void QSvgAnimatedStyle::applyStyle(QPainter *p, QSvgExtraStates
    #      &states, const QSvgStyleState &currentStyle)
    self.uglySide.call(
        'ritual_ZN17QSvgAnimatedStyle10applyStyleEP8QPainterR15QSvgExtraSta'
        'tesRK14QSvgStyleState',
        self._addressOf(p), self._addressOf(states),
        self._valueOf(currentStyle),
    )
