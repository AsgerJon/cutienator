"""
QSGBatchRenderer::BatchRootInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::BatchRootInfo to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BatchRootInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::BatchRootInfo: a plain Python
  object standing in front of one C++ QSGBatchRenderer::BatchRootInfo.

  C++ hands a QSGBatchRenderer::BatchRootInfo around as a copy, so every C++
  QSGBatchRenderer::BatchRootInfo behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSGBatchRenderer::BatchRootInfo yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::BatchRootInfo that Python can read are attributes, 5 in
  all: 'subRoots', 'parentRoot', 'lastOrder', 'firstOrder',
  'availableOrders'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::BatchRootInfo::~BatchRootInfo()': the destructor:
    Python removes its C++ QSGBatchRenderer::BatchRootInfo by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::BatchRootInfo is created at the first use, not
    by 'QSGBatchRenderer::BatchRootInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::BatchRootInfo back gives a copy the
    ritual made for Python, in a new cute QSGBatchRenderer::BatchRootInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::BatchRootInfo'

  #  Qt's '~QSGBatchRenderer::BatchRootInfo()'. Naming it makes this a value
  #  class: Python owns every C++ QSGBatchRenderer::BatchRootInfo behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer13BatchRootInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::BatchRootInfo, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  subRoots = Field()
  parentRoot = Field()
  lastOrder = Field()
  firstOrder = Field()
  availableOrders = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subRoots.GET
  def _getSubRoots(self) -> QSet[QSGBatchRenderer.Node]:
    """
    Reads Qt's data member 'QSet<QSGBatchRenderer::Node *>
    QSGBatchRenderer::BatchRootInfo::subRoots' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSGBatchRenderer::BatchRootInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<Node *>
    #      QSGBatchRenderer::BatchRootInfo::subRoots
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13BatchRootInfo8subRoots',
    )
    return QSet[QSGBatchRenderer.Node]._cuteInside(address, self)

  @parentRoot.GET
  def _getParentRoot(self) -> Optional[QSGBatchRenderer.Node]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::BatchRootInfo::parentRoot'.
    """
    #  reads the data member Node *
    #      QSGBatchRenderer::BatchRootInfo::parentRoot
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13BatchRootInfo10parentRoot',
    )
    return QSGBatchRenderer.Node._cuteAt(address)

  @lastOrder.GET
  def _getLastOrder(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::BatchRootInfo::lastOrder'.
    """
    #  reads the data member int QSGBatchRenderer::BatchRootInfo::lastOrder
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13BatchRootInfo9lastOrder',
    )

  @firstOrder.GET
  def _getFirstOrder(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::BatchRootInfo::firstOrder'.
    """
    #  reads the data member int QSGBatchRenderer::BatchRootInfo::firstOrder
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13BatchRootInfo10firstOrder',
    )

  @availableOrders.GET
  def _getAvailableOrders(self) -> int:
    """
    Reads Qt's data member 'int
    QSGBatchRenderer::BatchRootInfo::availableOrders'.
    """
    #  reads the data member int
    #      QSGBatchRenderer::BatchRootInfo::availableOrders
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13BatchRootInfo15availableOrders',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subRoots.SET
  def _setSubRoots(self, value: QSet[QSGBatchRenderer.Node]) -> None:
    """
    Writes Qt's data member 'QSet<QSGBatchRenderer::Node *>
    QSGBatchRenderer::BatchRootInfo::subRoots'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QSGBatchRenderer.Node](value)
    if not isinstance(value, QSet[QSGBatchRenderer.Node]):
      raise TypeException('subRoots', value, QSet[QSGBatchRenderer.Node])
    #  writes the data member QSet<Node *>
    #      QSGBatchRenderer::BatchRootInfo::subRoots
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13BatchRootInfo8subRoots',
        self._valueOf(value),
    )

  @parentRoot.SET
  def _setParentRoot(self, value: QSGBatchRenderer.Node) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::BatchRootInfo::parentRoot'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGBatchRenderer.Node, NoneType)):
      raise TypeException(
          'parentRoot', value, QSGBatchRenderer.Node, NoneType)
    #  writes the data member Node *
    #      QSGBatchRenderer::BatchRootInfo::parentRoot
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13BatchRootInfo10parentRoot',
        self._addressOf(value),
    )

  @lastOrder.SET
  def _setLastOrder(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::BatchRootInfo::lastOrder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastOrder', value, int)
    #  writes the data member int QSGBatchRenderer::BatchRootInfo::lastOrder
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13BatchRootInfo9lastOrder', value,
    )

  @firstOrder.SET
  def _setFirstOrder(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::BatchRootInfo::firstOrder'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstOrder', value, int)
    #  writes the data member int QSGBatchRenderer::BatchRootInfo::firstOrder
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13BatchRootInfo10firstOrder', value,
    )

  @availableOrders.SET
  def _setAvailableOrders(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::BatchRootInfo::availableOrders'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('availableOrders', value, int)
    #  writes the data member int
    #      QSGBatchRenderer::BatchRootInfo::availableOrders
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13BatchRootInfo15availableOrders',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BatchRootInfo:
    """
    Gives a new QSGBatchRenderer::BatchRootInfo made by Qt's copy
    constructor: a C++ QSGBatchRenderer::BatchRootInfo of its own, which
    Python owns, holding what this one holds.
    """
    return BatchRootInfo(self)

  def __deepcopy__(self, memo: dict) -> BatchRootInfo:
    """As '__copy__': C++ copies a QSGBatchRenderer::BatchRootInfo whole."""
    return BatchRootInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::BatchRootInfo::BatchRootInfo()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-batchrootinfo.html#BatchRootInfo
    """
    #  QSGBatchRenderer::BatchRootInfo::BatchRootInfo()
    self._noteCreation(BatchRootInfo, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer13BatchRootInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BatchRootInfo) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::BatchRootInfo::BatchRootInfo(const
    QSGBatchRenderer::BatchRootInfo &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-batchrootinfo.html#BatchRootInfo

    Parameters
    ----------

    other : BatchRootInfo
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::BatchRootInfo,
      which stays Python's own.
    """
    #  QSGBatchRenderer::BatchRootInfo::BatchRootInfo(const
    #      QSGBatchRenderer::BatchRootInfo &other)
    self._noteCreation(BatchRootInfo, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer13BatchRootInfoC1ERKS0_',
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
