"""
QtGraphicsAnchorLayout::AnchorVertexPair binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsanchorlayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtGraphicsAnchorLayout::AnchorVertexPair to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QtGraphicsAnchorLayout

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AnchorVertexPair(QtGraphicsAnchorLayout.AnchorVertex):
  """
  The cute side of Qt's QtGraphicsAnchorLayout::AnchorVertexPair: a plain
  Python object standing in front of one C++
  QtGraphicsAnchorLayout::AnchorVertexPair.

  It is built on the cute 'QtGraphicsAnchorLayout::AnchorVertex', as Qt's
  QtGraphicsAnchorLayout::AnchorVertexPair is built on Qt's
  QtGraphicsAnchorLayout::AnchorVertex, and has everything that class has.

  C++ hands a QtGraphicsAnchorLayout::AnchorVertexPair around as a copy, so
  every C++ QtGraphicsAnchorLayout::AnchorVertexPair behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtGraphicsAnchorLayout::AnchorVertexPair that has a
  ritual and that Python can call so far, 1 name in all: 'toString'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtGraphicsAnchorLayout::AnchorVertexPair that Python can read are
  attributes, 5 in all: 'm_first', 'm_second', 'm_removedAnchor',
  'm_firstAnchors', 'm_secondAnchors'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtGraphicsAnchorLayout::AnchorVertexPair::~AnchorVertexPair()': the
    destructor: Python removes its C++
    QtGraphicsAnchorLayout::AnchorVertexPair by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QtGraphicsAnchorLayout::AnchorVertexPair is created at the first
    use, not by 'QtGraphicsAnchorLayout::AnchorVertexPair(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtGraphicsAnchorLayout::AnchorVertexPair back gives a
    copy the ritual made for Python, in a new cute
    QtGraphicsAnchorLayout::AnchorVertexPair.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtGraphicsAnchorLayout::AnchorVertexPair'

  #  A C++ QtGraphicsAnchorLayout::AnchorVertexPair Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtGraphicsAnchorLayout_AnchorVertexPair'

  #  Qt's '~QtGraphicsAnchorLayout::AnchorVertexPair()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QtGraphicsAnchorLayout::AnchorVertexPair behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN22QtGraphicsAnchorLayout16AnchorVertexPairD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtGraphicsAnchorLayout::AnchorVertexPair, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_first = Field()
  m_second = Field()
  m_removedAnchor = Field()
  m_firstAnchors = Field()
  m_secondAnchors = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_first.GET
  def _getM_first(self) -> Optional[QtGraphicsAnchorLayout.AnchorVertex]:
    """
    Reads Qt's data member 'QtGraphicsAnchorLayout::AnchorVertex *
    QtGraphicsAnchorLayout::AnchorVertexPair::m_first'.
    """
    #  reads the data member AnchorVertex *
    #      QtGraphicsAnchorLayout::AnchorVertexPair::m_first
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout16AnchorVertexPair7m_first',
    )
    return QtGraphicsAnchorLayout.AnchorVertex._cuteAt(address)

  @m_second.GET
  def _getM_second(self) -> Optional[QtGraphicsAnchorLayout.AnchorVertex]:
    """
    Reads Qt's data member 'QtGraphicsAnchorLayout::AnchorVertex *
    QtGraphicsAnchorLayout::AnchorVertexPair::m_second'.
    """
    #  reads the data member AnchorVertex *
    #      QtGraphicsAnchorLayout::AnchorVertexPair::m_second
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout16AnchorVertexPair8m_second',
    )
    return QtGraphicsAnchorLayout.AnchorVertex._cuteAt(address)

  @m_removedAnchor.GET
  def _getM_removedAnchor(
      self,
  ) -> Optional[QtGraphicsAnchorLayout.AnchorData]:
    """
    Reads Qt's data member 'QtGraphicsAnchorLayout::AnchorData *
    QtGraphicsAnchorLayout::AnchorVertexPair::m_removedAnchor'.
    """
    #  reads the data member AnchorData *
    #      QtGraphicsAnchorLayout::AnchorVertexPair::m_removedAnchor
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout16AnchorVertexPair15m_removedAn'
        'chor',
    )
    return QtGraphicsAnchorLayout.AnchorData._cuteAt(address)

  @m_firstAnchors.GET
  def _getM_firstAnchors(self) -> QList[QtGraphicsAnchorLayout.AnchorData]:
    """
    Reads Qt's data member 'QList<QtGraphicsAnchorLayout::AnchorData *>
    QtGraphicsAnchorLayout::AnchorVertexPair::m_firstAnchors' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QtGraphicsAnchorLayout::AnchorVertexPair. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<AnchorData *>
    #      QtGraphicsAnchorLayout::AnchorVertexPair::m_firstAnchors
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout16AnchorVertexPair14m_firstAnch'
        'ors',
    )
    return QList[QtGraphicsAnchorLayout.AnchorData]._cuteInside(address, self)

  @m_secondAnchors.GET
  def _getM_secondAnchors(self) -> QList[QtGraphicsAnchorLayout.AnchorData]:
    """
    Reads Qt's data member 'QList<QtGraphicsAnchorLayout::AnchorData *>
    QtGraphicsAnchorLayout::AnchorVertexPair::m_secondAnchors' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QtGraphicsAnchorLayout::AnchorVertexPair. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<AnchorData *>
    #      QtGraphicsAnchorLayout::AnchorVertexPair::m_secondAnchors
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout16AnchorVertexPair15m_secondAnc'
        'hors',
    )
    return QList[QtGraphicsAnchorLayout.AnchorData]._cuteInside(address, self)

  def toString(self) -> str:
    """
    Calls Qt's 'QString QtGraphicsAnchorLayout::AnchorVertexPair::toString()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-anchorvertexpair.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QtGraphicsAnchorLayout::AnchorVertexPair::toString() const
    ritual = (
        'ritual_ZNK22QtGraphicsAnchorLayout16AnchorVertexPair8toStringEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK22QtGraphicsAnchorLayout16AnchorVertexPair8toStrin'
          'gEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_first.SET
  def _setM_first(self, value: QtGraphicsAnchorLayout.AnchorVertex) -> None:
    """
    Writes Qt's data member 'QtGraphicsAnchorLayout::AnchorVertex *
    QtGraphicsAnchorLayout::AnchorVertexPair::m_first'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtGraphicsAnchorLayout.AnchorVertex, NoneType)):
      raise TypeException(
          'm_first', value, QtGraphicsAnchorLayout.AnchorVertex, NoneType)
    #  writes the data member AnchorVertex *
    #      QtGraphicsAnchorLayout::AnchorVertexPair::m_first
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout16AnchorVertexPair7m_first',
        self._addressOf(value),
    )

  @m_second.SET
  def _setM_second(self, value: QtGraphicsAnchorLayout.AnchorVertex) -> None:
    """
    Writes Qt's data member 'QtGraphicsAnchorLayout::AnchorVertex *
    QtGraphicsAnchorLayout::AnchorVertexPair::m_second'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtGraphicsAnchorLayout.AnchorVertex, NoneType)):
      raise TypeException(
          'm_second', value, QtGraphicsAnchorLayout.AnchorVertex, NoneType)
    #  writes the data member AnchorVertex *
    #      QtGraphicsAnchorLayout::AnchorVertexPair::m_second
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout16AnchorVertexPair8m_second',
        self._addressOf(value),
    )

  @m_removedAnchor.SET
  def _setM_removedAnchor(
      self,
      value: QtGraphicsAnchorLayout.AnchorData,
  ) -> None:
    """
    Writes Qt's data member 'QtGraphicsAnchorLayout::AnchorData *
    QtGraphicsAnchorLayout::AnchorVertexPair::m_removedAnchor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtGraphicsAnchorLayout.AnchorData, NoneType)):
      raise TypeException(
          'm_removedAnchor', value, QtGraphicsAnchorLayout.AnchorData, NoneType)
    #  writes the data member AnchorData *
    #      QtGraphicsAnchorLayout::AnchorVertexPair::m_removedAnchor
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout16AnchorVertexPair15m_removedAn'
        'chor',
        self._addressOf(value),
    )

  @m_firstAnchors.SET
  def _setM_firstAnchors(
      self,
      value: QList[QtGraphicsAnchorLayout.AnchorData],
  ) -> None:
    """
    Writes Qt's data member 'QList<QtGraphicsAnchorLayout::AnchorData *>
    QtGraphicsAnchorLayout::AnchorVertexPair::m_firstAnchors'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtGraphicsAnchorLayout.AnchorData](value)
    if not isinstance(value, QList[QtGraphicsAnchorLayout.AnchorData]):
      raise TypeException(
          'm_firstAnchors', value, QList[QtGraphicsAnchorLayout.AnchorData])
    #  writes the data member QList<AnchorData *>
    #      QtGraphicsAnchorLayout::AnchorVertexPair::m_firstAnchors
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout16AnchorVertexPair14m_firstAnch'
        'ors',
        self._valueOf(value),
    )

  @m_secondAnchors.SET
  def _setM_secondAnchors(
      self,
      value: QList[QtGraphicsAnchorLayout.AnchorData],
  ) -> None:
    """
    Writes Qt's data member 'QList<QtGraphicsAnchorLayout::AnchorData *>
    QtGraphicsAnchorLayout::AnchorVertexPair::m_secondAnchors'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtGraphicsAnchorLayout.AnchorData](value)
    if not isinstance(value, QList[QtGraphicsAnchorLayout.AnchorData]):
      raise TypeException(
          'm_secondAnchors', value, QList[QtGraphicsAnchorLayout.AnchorData])
    #  writes the data member QList<AnchorData *>
    #      QtGraphicsAnchorLayout::AnchorVertexPair::m_secondAnchors
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout16AnchorVertexPair15m_secondAnc'
        'hors',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AnchorVertexPair:
    """
    Gives a new QtGraphicsAnchorLayout::AnchorVertexPair made by Qt's copy
    constructor: a C++ QtGraphicsAnchorLayout::AnchorVertexPair of its own,
    which Python owns, holding what this one holds.
    """
    return AnchorVertexPair(self)

  def __deepcopy__(self, memo: dict) -> AnchorVertexPair:
    """As '__copy__': C++ copies a QtGraphicsAnchorLayout::AnchorVertexPair whole."""
    return AnchorVertexPair(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      QtGraphicsAnchorLayout.AnchorVertex,
      QtGraphicsAnchorLayout.AnchorVertex,
      WAIT['QtGraphicsAnchorLayout.AnchorData'],
  )
  @overload(
      QtGraphicsAnchorLayout.AnchorVertex,
      QtGraphicsAnchorLayout.AnchorVertex, NoneType,
  )
  @overload(
      QtGraphicsAnchorLayout.AnchorVertex, NoneType,
      WAIT['QtGraphicsAnchorLayout.AnchorData'],
  )
  @overload(QtGraphicsAnchorLayout.AnchorVertex, NoneType, NoneType)
  @overload(
      NoneType, QtGraphicsAnchorLayout.AnchorVertex,
      WAIT['QtGraphicsAnchorLayout.AnchorData'],
  )
  @overload(NoneType, QtGraphicsAnchorLayout.AnchorVertex, NoneType)
  @overload(NoneType, NoneType, WAIT['QtGraphicsAnchorLayout.AnchorData'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      v1: Optional[QtGraphicsAnchorLayout.AnchorVertex],
      v2: Optional[QtGraphicsAnchorLayout.AnchorVertex],
      data: Optional[QtGraphicsAnchorLayout.AnchorData],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QtGraphicsAnchorLayout::AnchorVertexPair::AnchorVertexPair(AnchorVertex
    *v1, AnchorVertex *v2, AnchorData *data)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-anchorvertexpair.html

    Parameters
    ----------

    v1 : Optional[QtGraphicsAnchorLayout.AnchorVertex]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    v2 : Optional[QtGraphicsAnchorLayout.AnchorVertex]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    data : Optional[QtGraphicsAnchorLayout.AnchorData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QtGraphicsAnchorLayout::AnchorVertexPair::AnchorVertexPair(
    #      AnchorVertex *v1, AnchorVertex *v2, AnchorData *data)
    self._noteCreation(AnchorVertexPair, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN22QtGraphicsAnchorLayout16AnchorVertexPairC1EPNS_12Anchor'
        'VertexES2_PNS_10AnchorDataE', self._addressOf(v1),
        self._addressOf(v2), self._addressOf(data)))

  @overload(THIS)
  def __init__(self, other: AnchorVertexPair) -> None:
    """
    Notes what was given, for Qt's
    'QtGraphicsAnchorLayout::AnchorVertexPair::AnchorVertexPair(const
    QtGraphicsAnchorLayout::AnchorVertexPair &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-anchorvertexpair.html

    Parameters
    ----------

    other : AnchorVertexPair
      Passed on as a value: Qt reads the C++
      QtGraphicsAnchorLayout::AnchorVertexPair, which stays Python's own.
    """
    #  QtGraphicsAnchorLayout::AnchorVertexPair::AnchorVertexPair(const
    #      QtGraphicsAnchorLayout::AnchorVertexPair &other)
    self._noteCreation(AnchorVertexPair, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN22QtGraphicsAnchorLayout16AnchorVertexPairC1ERKS0_',
        self._valueOf(other)))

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
