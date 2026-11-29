"""
QtGraphicsAnchorLayout::ParallelAnchorData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsanchorlayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QtGraphicsAnchorLayout::ParallelAnchorData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList
from . import QtGraphicsAnchorLayout

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ParallelAnchorData(QtGraphicsAnchorLayout.AnchorData):
  """
  The cute side of Qt's QtGraphicsAnchorLayout::ParallelAnchorData: a plain
  Python object standing in front of one C++
  QtGraphicsAnchorLayout::ParallelAnchorData.

  It is built on the cute 'QtGraphicsAnchorLayout::AnchorData', as Qt's
  QtGraphicsAnchorLayout::ParallelAnchorData is built on Qt's
  QtGraphicsAnchorLayout::AnchorData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtGraphicsAnchorLayout::ParallelAnchorData that has
  a ritual and that Python can call so far, 2 names in all:
  'updateChildrenSizes', 'secondForward'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QtGraphicsAnchorLayout::ParallelAnchorData that Python can
  read are attributes, 4 in all: 'firstEdge', 'secondEdge',
  'm_firstConstraints', 'm_secondConstraints'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 leans on
  'QtGraphicsAnchorLayout.

  What to expect
  --------------

  - The C++ QtGraphicsAnchorLayout::ParallelAnchorData is created at the
    first use, not by 'QtGraphicsAnchorLayout::ParallelAnchorData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtGraphicsAnchorLayout::ParallelAnchorData.
  - Each name of Qt's QtGraphicsAnchorLayout::ParallelAnchorData that has no
    cute function yet, '__init__', 'calculateSizeHints', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtGraphicsAnchorLayout::ParallelAnchorData'

  #  A C++ QtGraphicsAnchorLayout::ParallelAnchorData Python makes is of a
  #  C++ class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtGraphicsAnchorLayout_ParallelAnchorData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtGraphicsAnchorLayout::ParallelAnchorData,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  firstEdge = Field()
  secondEdge = Field()
  m_firstConstraints = Field()
  m_secondConstraints = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @firstEdge.GET
  def _getFirstEdge(self) -> Optional[QtGraphicsAnchorLayout.AnchorData]:
    """
    Reads Qt's data member 'QtGraphicsAnchorLayout::AnchorData *
    QtGraphicsAnchorLayout::ParallelAnchorData::firstEdge'.
    """
    #  reads the data member AnchorData *
    #      QtGraphicsAnchorLayout::ParallelAnchorData::firstEdge
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout18ParallelAnchorData9firstEdge',
    )
    return QtGraphicsAnchorLayout.AnchorData._cuteAt(address)

  @secondEdge.GET
  def _getSecondEdge(self) -> Optional[QtGraphicsAnchorLayout.AnchorData]:
    """
    Reads Qt's data member 'QtGraphicsAnchorLayout::AnchorData *
    QtGraphicsAnchorLayout::ParallelAnchorData::secondEdge'.
    """
    #  reads the data member AnchorData *
    #      QtGraphicsAnchorLayout::ParallelAnchorData::secondEdge
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout18ParallelAnchorData10secondEdg'
        'e',
    )
    return QtGraphicsAnchorLayout.AnchorData._cuteAt(address)

  @m_firstConstraints.GET
  def _getM_firstConstraints(self) -> QList[QSimplexConstraint]:
    """
    Reads Qt's data member 'QList<QSimplexConstraint *>
    QtGraphicsAnchorLayout::ParallelAnchorData::m_firstConstraints' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QtGraphicsAnchorLayout::ParallelAnchorData. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<QSimplexConstraint *>
    #      QtGraphicsAnchorLayout::ParallelAnchorData::m_firstConstraints
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout18ParallelAnchorData18m_firstCo'
        'nstraints',
    )
    from . import QSimplexConstraint
    return QList[QSimplexConstraint]._cuteInside(address, self)

  @m_secondConstraints.GET
  def _getM_secondConstraints(self) -> QList[QSimplexConstraint]:
    """
    Reads Qt's data member 'QList<QSimplexConstraint *>
    QtGraphicsAnchorLayout::ParallelAnchorData::m_secondConstraints' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QtGraphicsAnchorLayout::ParallelAnchorData. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QSimplexConstraint *>
    #      QtGraphicsAnchorLayout::ParallelAnchorData::m_secondConstraints
    address = self.uglySide.call(
        'ritual_get_22QtGraphicsAnchorLayout18ParallelAnchorData19m_secondC'
        'onstraints',
    )
    from . import QSimplexConstraint
    return QList[QSimplexConstraint]._cuteInside(address, self)

  def secondForward(self) -> bool:
    """
    Calls Qt's 'bool
    QtGraphicsAnchorLayout::ParallelAnchorData::secondForward() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-parallelanchordata.html
    """
    #  bool QtGraphicsAnchorLayout::ParallelAnchorData::secondForward() const
    return self.uglySide.call(
        'ritual_ZNK22QtGraphicsAnchorLayout18ParallelAnchorData13secondForw'
        'ardEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @firstEdge.SET
  def _setFirstEdge(self, value: QtGraphicsAnchorLayout.AnchorData) -> None:
    """
    Writes Qt's data member 'QtGraphicsAnchorLayout::AnchorData *
    QtGraphicsAnchorLayout::ParallelAnchorData::firstEdge'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtGraphicsAnchorLayout.AnchorData, NoneType)):
      raise TypeException(
          'firstEdge', value, QtGraphicsAnchorLayout.AnchorData, NoneType)
    #  writes the data member AnchorData *
    #      QtGraphicsAnchorLayout::ParallelAnchorData::firstEdge
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout18ParallelAnchorData9firstEdge',
        self._addressOf(value),
    )

  @secondEdge.SET
  def _setSecondEdge(self, value: QtGraphicsAnchorLayout.AnchorData) -> None:
    """
    Writes Qt's data member 'QtGraphicsAnchorLayout::AnchorData *
    QtGraphicsAnchorLayout::ParallelAnchorData::secondEdge'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtGraphicsAnchorLayout.AnchorData, NoneType)):
      raise TypeException(
          'secondEdge', value, QtGraphicsAnchorLayout.AnchorData, NoneType)
    #  writes the data member AnchorData *
    #      QtGraphicsAnchorLayout::ParallelAnchorData::secondEdge
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout18ParallelAnchorData10secondEdg'
        'e',
        self._addressOf(value),
    )

  @m_firstConstraints.SET
  def _setM_firstConstraints(self, value: QList[QSimplexConstraint]) -> None:
    """
    Writes Qt's data member 'QList<QSimplexConstraint *>
    QtGraphicsAnchorLayout::ParallelAnchorData::m_firstConstraints'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSimplexConstraint
    if isinstance(value, (list, tuple)):
      value = QList[QSimplexConstraint](value)
    if not isinstance(value, QList[QSimplexConstraint]):
      raise TypeException(
          'm_firstConstraints', value, QList[QSimplexConstraint])
    #  writes the data member QList<QSimplexConstraint *>
    #      QtGraphicsAnchorLayout::ParallelAnchorData::m_firstConstraints
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout18ParallelAnchorData18m_firstCo'
        'nstraints',
        self._valueOf(value),
    )

  @m_secondConstraints.SET
  def _setM_secondConstraints(
      self,
      value: QList[QSimplexConstraint],
  ) -> None:
    """
    Writes Qt's data member 'QList<QSimplexConstraint *>
    QtGraphicsAnchorLayout::ParallelAnchorData::m_secondConstraints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSimplexConstraint
    if isinstance(value, (list, tuple)):
      value = QList[QSimplexConstraint](value)
    if not isinstance(value, QList[QSimplexConstraint]):
      raise TypeException(
          'm_secondConstraints', value, QList[QSimplexConstraint])
    #  writes the data member QList<QSimplexConstraint *>
    #      QtGraphicsAnchorLayout::ParallelAnchorData::m_secondConstraints
    self.uglySide.call(
        'ritual_set_22QtGraphicsAnchorLayout18ParallelAnchorData19m_secondC'
        'onstraints',
        self._valueOf(value),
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
    Qt's 'QtGraphicsAnchorLayout::ParallelAnchorData::ParallelAnchorData(
    AnchorData *first, AnchorData *second)': leans on
    'QtGraphicsAnchorLayout::AnchorData::~AnchorData()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QtGraphicsAnchorLayout.ParallelAnchorData.__init__' has no cute "
        "function yet. Qt's "
        "'QtGraphicsAnchorLayout::ParallelAnchorData::ParallelAnchorData(Anc"
        "horData *first, AnchorData *second)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::~AnchorData()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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

  def updateChildrenSizes(self) -> None:
    """
    Calls Qt's 'void
    QtGraphicsAnchorLayout::ParallelAnchorData::updateChildrenSizes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphicsanchorlayout-parallelanchordata.html
    """
    #  void QtGraphicsAnchorLayout::ParallelAnchorData::updateChildrenSizes()
    self.uglySide.call(
        'ritual_ZN22QtGraphicsAnchorLayout18ParallelAnchorData19updateChild'
        'renSizesEv',
    )

  @staticmethod
  def calculateSizeHints(*__, **_) -> Never:
    """
    Qt's 'bool
    QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QtGraphicsAnchorLayout.ParallelAnchorData.calculateSizeHints' has "
        "no cute function yet. Qt's 'bool "
        "QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")
