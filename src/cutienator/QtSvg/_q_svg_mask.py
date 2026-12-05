"""
QSvgMask binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgMask to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QtSvg, QSvgNode, QSvgStructureNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from ..QtGui import QImage, QPainter
  from . import QSvgExtraStates, QSvgRectF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QRectF = WAIT['QRectF']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgRectF = WAIT['QSvgRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgMask(QSvgStructureNode):
  """
  The cute side of Qt's QSvgMask: a plain Python object standing in front of
  one C++ QSvgMask.

  It is built on the cute 'QSvgStructureNode', as Qt's QSvgMask is built on
  Qt's QSvgStructureNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgMask that has a ritual and that Python can call
  so far, 6 names in all: 'drawCommand', 'shouldDrawNode', 'type',
  'createMask', 'rect', 'contentUnits'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QSvgMask that Python can read are
  attributes, 2 in all: 'm_rect', 'm_contentUnits'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgMask::~QSvgMask()': the destructor: Python never removes a C++
    QSvgMask.

  What to expect
  --------------

  - The C++ QSvgMask is created at the first use, not by 'QSvgMask(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgMask.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgMask'

  #  A C++ QSvgMask Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgMask'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgMask, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_rect = Field()
  m_contentUnits = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.GET
  def _getM_rect(self) -> QSvgRectF:
    """
    Reads Qt's data member 'QSvgRectF QSvgMask::m_rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgMask. It keeps this object alive while it is held.
    """
    #  reads the data member QSvgRectF QSvgMask::m_rect
    address = self.uglySide.call('ritual_get_8QSvgMask6m_rect')
    from . import QSvgRectF
    return QSvgRectF._cuteInside(address, self)

  @m_contentUnits.GET
  def _getM_contentUnits(self) -> QtSvg.UnitTypes:
    """
    Reads Qt's data member 'QtSvg::UnitTypes QSvgMask::m_contentUnits'.
    """
    #  reads the data member QtSvg::UnitTypes QSvgMask::m_contentUnits
    return QtSvg.UnitTypes(self.uglySide.call(
        'ritual_get_8QSvgMask14m_contentUnits',
    ))

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def shouldDrawNode(
      self,
      a0: Optional[QPainter],
      a1: QSvgExtraStates,
  ) -> bool:
    """
    Calls Qt's 'bool QSvgMask::shouldDrawNode(QPainter *a0, QSvgExtraStates
    &a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmask.html#shouldDrawNode

    Parameters
    ----------

    a0 : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSvgMask::shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const
    ritual = (
        'ritual_ZNK8QSvgMask14shouldDrawNodeEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8QSvgMask14shouldDrawNodeEP8QPainterR15QSvgExtraSt'
          'ates')
    return self.uglySide.call(
        ritual, self._addressOf(a0), self._addressOf(a1),
    )

  def type(self) -> QSvgNode.Type:
    """
    Calls Qt's 'Type QSvgMask::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmask.html#type

    Returns
    -------

    QSvgNode.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSvgNode.Type(number)'
      gives.
    """
    #  Type QSvgMask::type() const
    ritual = 'ritual_ZNK8QSvgMask4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK8QSvgMask4typeEv'
    return QSvgNode.Type(self.uglySide.call(ritual))

  @overload(QPainter, QSvgExtraStates, QSvgNode, QRectF)
  @overload(QPainter, QSvgExtraStates, QSvgNode, NoneType)
  @overload(QPainter, QSvgExtraStates, NoneType, QRectF)
  @overload(QPainter, QSvgExtraStates, NoneType, NoneType)
  @overload(NoneType, QSvgExtraStates, QSvgNode, QRectF)
  @overload(NoneType, QSvgExtraStates, QSvgNode, NoneType)
  @overload(NoneType, QSvgExtraStates, NoneType, QRectF)
  @overload(NoneType, QSvgExtraStates, NoneType, NoneType)
  def createMask(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
      targetNode: Optional[QSvgNode],
      globalRect: Optional[QRectF],
  ) -> QImage:
    """
    Calls Qt's 'QImage QSvgMask::createMask(QPainter *p, QSvgExtraStates
    &states, QSvgNode *targetNode, QRectF *globalRect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmask.html#createMask

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    targetNode : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    globalRect : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSvgMask::createMask(QPainter *p, QSvgExtraStates &states,
    #      QSvgNode *targetNode, QRectF *globalRect) const
    address = self.uglySide.call(
        'ritual_ZNK8QSvgMask10createMaskEP8QPainterR15QSvgExtraStatesP8QSvg'
        'NodeP6QRectF',
        self._addressOf(p), self._addressOf(states),
        self._addressOf(targetNode), self._addressOf(globalRect),
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates, QRectF, QRectF)
  @overload(QPainter, QSvgExtraStates, QRectF, NoneType)
  @overload(NoneType, QSvgExtraStates, QRectF, QRectF)
  @overload(NoneType, QSvgExtraStates, QRectF, NoneType)
  def createMask(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
      localRect: QRectF,
      globalRect: Optional[QRectF],
  ) -> QImage:
    """
    Calls Qt's 'QImage QSvgMask::createMask(QPainter *p, QSvgExtraStates
    &states, const QRectF &localRect, QRectF *globalRect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmask.html#createMask

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    localRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    globalRect : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSvgMask::createMask(QPainter *p, QSvgExtraStates &states,
    #      const QRectF &localRect, QRectF *globalRect) const
    address = self.uglySide.call(
        'ritual_ZNK8QSvgMask10createMaskEP8QPainterR15QSvgExtraStatesRK6QRe'
        'ctFPS4_',
        self._addressOf(p), self._addressOf(states),
        self._valueOf(localRect), self._addressOf(globalRect),
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def rect(self) -> QSvgRectF:
    """
    Calls Qt's 'QSvgRectF QSvgMask::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmask.html#rect

    Returns
    -------

    QSvgRectF
      A new cute QSvgRectF around the copy Qt gave back. Python owns it.
    """
    #  QSvgRectF QSvgMask::rect() const
    address = self.uglySide.call('ritual_ZNK8QSvgMask4rectEv')
    from . import QSvgRectF
    return QSvgRectF._cuteOwning(address)

  def contentUnits(self) -> QtSvg.UnitTypes:
    """
    Calls Qt's 'QtSvg::UnitTypes QSvgMask::contentUnits() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmask.html#contentUnits

    Returns
    -------

    QtSvg.UnitTypes
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QtSvg.UnitTypes(number)'
      gives.
    """
    #  QtSvg::UnitTypes QSvgMask::contentUnits() const
    return QtSvg.UnitTypes(self.uglySide.call(
        'ritual_ZNK8QSvgMask12contentUnitsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.SET
  def _setM_rect(self, value: QSvgRectF) -> None:
    """
    Writes Qt's data member 'QSvgRectF QSvgMask::m_rect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSvgRectF
    if not isinstance(value, QSvgRectF):
      raise TypeException('m_rect', value, QSvgRectF)
    #  writes the data member QSvgRectF QSvgMask::m_rect
    self.uglySide.call('ritual_set_8QSvgMask6m_rect', self._valueOf(value))

  @m_contentUnits.SET
  def _setM_contentUnits(self, value: QtSvg.UnitTypes) -> None:
    """
    Writes Qt's data member 'QtSvg::UnitTypes QSvgMask::m_contentUnits'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtSvg.UnitTypes):
      raise TypeException('m_contentUnits', value, QtSvg.UnitTypes)
    #  writes the data member QtSvg::UnitTypes QSvgMask::m_contentUnits
    self.uglySide.call('ritual_set_8QSvgMask14m_contentUnits', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSvgNode, QSvgRectF, QtSvg.UnitTypes)
  @overload(NoneType, QSvgRectF, QtSvg.UnitTypes)
  def __init__(
      self,
      parent: Optional[QSvgNode],
      bounds: QSvgRectF,
      contentsUnits: QtSvg.UnitTypes,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSvgMask::QSvgMask(QSvgNode *parent,
    QSvgRectF bounds, QtSvg::UnitTypes contentsUnits)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmask.html#QSvgMask

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bounds : QSvgRectF
      Passed on as a value: Qt reads the C++ QSvgRectF, which stays Python's
      own.

    contentsUnits : QtSvg.UnitTypes
      Passed on as its number.
    """
    #  QSvgMask::QSvgMask(QSvgNode *parent, QSvgRectF bounds,
    #      QtSvg::UnitTypes contentsUnits)
    self._noteCreation(QSvgMask, lambda: Rituals.callFrom(
        'QtSvg',
        'ritual_ZN8QSvgMaskC1EP8QSvgNode9QSvgRectFN5QtSvg9UnitTypesE',
        self._addressOf(parent), self._valueOf(bounds), contentsUnits.value,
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

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def drawCommand(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgMask::drawCommand(QPainter *a0, QSvgExtraStates
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgmask.html#drawCommand

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgMask::drawCommand(QPainter *a0, QSvgExtraStates &a1)
    ritual = 'ritual_ZN8QSvgMask11drawCommandEP8QPainterR15QSvgExtraStates'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN8QSvgMask11drawCommandEP8QPainterR15QSvgExtraStates')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
