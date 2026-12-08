"""
QSvgOffsetStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgOffsetStyle to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QtSvg, QSvgStyleProperty

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPainter, QPainterPath
  from . import QSvgExtraStates, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPainterPath = WAIT['QPainterPath']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgOffsetStyle(QSvgStyleProperty):
  """
  The cute side of Qt's QSvgOffsetStyle: a plain Python object standing in
  front of one C++ QSvgOffsetStyle.

  It is built on the cute 'QSvgStyleProperty', as Qt's QSvgOffsetStyle is
  built on Qt's QSvgStyleProperty, and has everything that class has.

  C++ hands a QSvgOffsetStyle around as a copy, so every C++ QSvgOffsetStyle
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgOffsetStyle that has a ritual and that Python
  can call so far, 11 names in all: 'apply', 'revert', 'type', 'setPath',
  'path', 'setRotateAngle', 'rotateAngle', 'setRotateType', 'rotateType',
  'setDistance', 'distance'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSvgOffsetStyle that Python can read
  are attributes, 4 in all: 'm_path', 'm_distance', 'm_rotateAngle',
  'm_rotateType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgOffsetStyle::~QSvgOffsetStyle()': the destructor: Python
    removes its C++ QSvgOffsetStyle by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSvgOffsetStyle is created at the first use, not by
    'QSvgOffsetStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgOffsetStyle back gives a copy the ritual made for
    Python, in a new cute QSvgOffsetStyle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgOffsetStyle'

  #  A C++ QSvgOffsetStyle Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgOffsetStyle'

  #  Qt's '~QSvgOffsetStyle()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgOffsetStyle behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QSvgOffsetStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgOffsetStyle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_path = Field()
  m_distance = Field()
  m_rotateAngle = Field()
  m_rotateType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_path.GET
  def _getM_path(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QSvgOffsetStyle::m_path' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgOffsetStyle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPainterPath QSvgOffsetStyle::m_path
    address = self.uglySide.call('ritual_get_15QSvgOffsetStyle6m_path')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @m_distance.GET
  def _getM_distance(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgOffsetStyle::m_distance'.
    """
    #  reads the data member qreal QSvgOffsetStyle::m_distance
    return self.uglySide.call('ritual_get_15QSvgOffsetStyle10m_distance')

  @m_rotateAngle.GET
  def _getM_rotateAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgOffsetStyle::m_rotateAngle'.
    """
    #  reads the data member qreal QSvgOffsetStyle::m_rotateAngle
    return self.uglySide.call('ritual_get_15QSvgOffsetStyle13m_rotateAngle')

  @m_rotateType.GET
  def _getM_rotateType(self) -> QtSvg.OffsetRotateType:
    """
    Reads Qt's data member 'QtSvg::OffsetRotateType
    QSvgOffsetStyle::m_rotateType'.
    """
    #  reads the data member QtSvg::OffsetRotateType
    #      QSvgOffsetStyle::m_rotateType
    return QtSvg.OffsetRotateType(self.uglySide.call(
        'ritual_get_15QSvgOffsetStyle12m_rotateType',
    ))

  def type(self) -> QSvgStyleProperty.Type:
    """
    Calls Qt's 'Type QSvgOffsetStyle::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgoffsetstyle.html#type

    Returns
    -------

    QSvgStyleProperty.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgStyleProperty.Type(number)' gives.
    """
    #  Type QSvgOffsetStyle::type() const
    ritual = 'ritual_ZNK15QSvgOffsetStyle4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QSvgOffsetStyle4typeEv'
    return QSvgStyleProperty.Type(self.uglySide.call(ritual))

  def path(self) -> QPainterPath:
    """
    Calls Qt's 'const QPainterPath &QSvgOffsetStyle::path() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgoffsetstyle.html#path

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  const QPainterPath &QSvgOffsetStyle::path() const
    address = self.uglySide.call('ritual_ZNK15QSvgOffsetStyle4pathEv')
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  def rotateAngle(self) -> float:
    """
    Calls Qt's 'qreal QSvgOffsetStyle::rotateAngle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgoffsetstyle.html#rotateAngle
    """
    #  qreal QSvgOffsetStyle::rotateAngle() const
    return self.uglySide.call('ritual_ZNK15QSvgOffsetStyle11rotateAngleEv')

  def rotateType(self) -> QtSvg.OffsetRotateType:
    """
    Calls Qt's 'QtSvg::OffsetRotateType QSvgOffsetStyle::rotateType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgoffsetstyle.html#rotateType

    Returns
    -------

    QtSvg.OffsetRotateType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtSvg.OffsetRotateType(number)' gives.
    """
    #  QtSvg::OffsetRotateType QSvgOffsetStyle::rotateType() const
    return QtSvg.OffsetRotateType(self.uglySide.call(
        'ritual_ZNK15QSvgOffsetStyle10rotateTypeEv',
    ))

  def distance(self) -> float:
    """
    Calls Qt's 'qreal QSvgOffsetStyle::distance() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgoffsetstyle.html#distance
    """
    #  qreal QSvgOffsetStyle::distance() const
    return self.uglySide.call('ritual_ZNK15QSvgOffsetStyle8distanceEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_path.SET
  def _setM_path(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QSvgOffsetStyle::m_path'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('m_path', value, QPainterPath)
    #  writes the data member QPainterPath QSvgOffsetStyle::m_path
    self.uglySide.call(
        'ritual_set_15QSvgOffsetStyle6m_path', self._valueOf(value),
    )

  @m_distance.SET
  def _setM_distance(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgOffsetStyle::m_distance'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distance', value, int, float)
    #  writes the data member qreal QSvgOffsetStyle::m_distance
    self.uglySide.call('ritual_set_15QSvgOffsetStyle10m_distance', value)

  @m_rotateAngle.SET
  def _setM_rotateAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgOffsetStyle::m_rotateAngle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rotateAngle', value, int, float)
    #  writes the data member qreal QSvgOffsetStyle::m_rotateAngle
    self.uglySide.call('ritual_set_15QSvgOffsetStyle13m_rotateAngle', value)

  @m_rotateType.SET
  def _setM_rotateType(self, value: QtSvg.OffsetRotateType) -> None:
    """
    Writes Qt's data member 'QtSvg::OffsetRotateType
    QSvgOffsetStyle::m_rotateType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtSvg.OffsetRotateType):
      raise TypeException('m_rotateType', value, QtSvg.OffsetRotateType)
    #  writes the data member QtSvg::OffsetRotateType
    #      QSvgOffsetStyle::m_rotateType
    self.uglySide.call(
        'ritual_set_15QSvgOffsetStyle12m_rotateType', value.value,
    )

  @overload(QPainterPath)
  def setPath(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QSvgOffsetStyle::setPath(const QPainterPath &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgoffsetstyle.html#setPath

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QSvgOffsetStyle::setPath(const QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN15QSvgOffsetStyle7setPathERK12QPainterPath',
        self._valueOf(path),
    )

  @overload(float)
  def setRotateAngle(self, angle: float) -> None:
    """
    Calls Qt's 'void QSvgOffsetStyle::setRotateAngle(qreal angle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgoffsetstyle.html#setRotateAngle

    Parameters
    ----------

    angle : float
      Passed on as it is.
    """
    #  void QSvgOffsetStyle::setRotateAngle(qreal angle)
    self.uglySide.call('ritual_ZN15QSvgOffsetStyle14setRotateAngleEd', angle)

  @overload(QtSvg.OffsetRotateType)
  def setRotateType(self, type: QtSvg.OffsetRotateType) -> None:
    """
    Calls Qt's 'void QSvgOffsetStyle::setRotateType(QtSvg::OffsetRotateType
    type)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgoffsetstyle.html#setRotateType

    Parameters
    ----------

    type : QtSvg.OffsetRotateType
      Passed on as its number.
    """
    #  void QSvgOffsetStyle::setRotateType(QtSvg::OffsetRotateType type)
    self.uglySide.call(
        'ritual_ZN15QSvgOffsetStyle13setRotateTypeEN5QtSvg16OffsetRotateTyp'
        'eE',
        type.value,
    )

  @overload(float)
  def setDistance(self, distance: float) -> None:
    """
    Calls Qt's 'void QSvgOffsetStyle::setDistance(qreal distance)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgoffsetstyle.html#setDistance

    Parameters
    ----------

    distance : float
      Passed on as it is.
    """
    #  void QSvgOffsetStyle::setDistance(qreal distance)
    self.uglySide.call('ritual_ZN15QSvgOffsetStyle11setDistanceEd', distance)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgOffsetStyle:
    """
    Gives a new QSvgOffsetStyle made by Qt's copy constructor: a C++
    QSvgOffsetStyle of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgOffsetStyle(self)

  def __deepcopy__(self, memo: dict) -> QSvgOffsetStyle:
    """As '__copy__': C++ copies a QSvgOffsetStyle whole."""
    return QSvgOffsetStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgOffsetStyle::QSvgOffsetStyle()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgoffsetstyle.html#QSvgOffsetStyle
    """
    #  QSvgOffsetStyle::QSvgOffsetStyle()
    self._noteCreation(QSvgOffsetStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN15QSvgOffsetStyleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSvgOffsetStyle) -> None:
    """
    Notes what was given, for Qt's 'QSvgOffsetStyle::QSvgOffsetStyle(const
    QSvgOffsetStyle &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgoffsetstyle.html#QSvgOffsetStyle

    Parameters
    ----------

    other : QSvgOffsetStyle
      Passed on as a value: Qt reads the C++ QSvgOffsetStyle, which stays
      Python's own.
    """
    #  QSvgOffsetStyle::QSvgOffsetStyle(const QSvgOffsetStyle &other)
    self._noteCreation(QSvgOffsetStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN15QSvgOffsetStyleC1ERKS_', self._valueOf(other),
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
    Calls Qt's 'void QSvgOffsetStyle::apply(QPainter *p, const QSvgNode
    *node, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgoffsetstyle.html#apply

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
    #  void QSvgOffsetStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    ritual = (
        'ritual_ZN15QSvgOffsetStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtra'
        'States')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QSvgOffsetStyle5applyEP8QPainterPK8QSvgNodeR15QSv'
          'gExtraStates')
    self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgOffsetStyle::revert(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgoffsetstyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgOffsetStyle::revert(QPainter *p, QSvgExtraStates &states)
    ritual = 'ritual_ZN15QSvgOffsetStyle6revertEP8QPainterR15QSvgExtraStates'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QSvgOffsetStyle6revertEP8QPainterR15QSvgExtraStat'
          'es')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
