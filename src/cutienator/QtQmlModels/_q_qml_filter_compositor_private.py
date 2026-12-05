"""
QQmlFilterCompositorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlfiltercompositor_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlFilterCompositorPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QQmlFilterBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlFilterCompositor

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlFilterCompositorPrivate(QQmlFilterBasePrivate):
  """
  The cute side of Qt's QQmlFilterCompositorPrivate: a plain Python object
  standing in front of one C++ QQmlFilterCompositorPrivate.

  It is built on the cute 'QQmlFilterBasePrivate', as Qt's
  QQmlFilterCompositorPrivate is built on Qt's QQmlFilterBasePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlFilterCompositorPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'q_func', 'init'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlFilterCompositorPrivate that Python can read are attributes, 3 in all:
  'm_filters', 'm_effectiveFilters', 'm_sfpmModel'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlFilterCompositor *QQmlFilterCompositorPrivate::q_func()
    const': takes in Python what 'QQmlFilterCompositor
    *QQmlFilterCompositorPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQmlFilterCompositorPrivate is created at the first use, not by
    'QQmlFilterCompositorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlFilterCompositorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlFilterCompositorPrivate'

  #  A C++ QQmlFilterCompositorPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlFilterCompositorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlFilterCompositorPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_filters = Field()
  m_effectiveFilters = Field()
  m_sfpmModel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filters.GET
  def _getM_filters(self) -> QList[QQmlFilterBase]:
    """
    Reads Qt's data member 'QList<QQmlFilterBase *>
    QQmlFilterCompositorPrivate::m_filters' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlFilterCompositorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlFilterBase *>
    #      QQmlFilterCompositorPrivate::m_filters
    address = self.uglySide.call(
        'ritual_get_27QQmlFilterCompositorPrivate9m_filters',
    )
    from . import QQmlFilterBase
    return QList[QQmlFilterBase]._cuteInside(address, self)

  @m_effectiveFilters.GET
  def _getM_effectiveFilters(self) -> QList[QQmlFilterBase]:
    """
    Reads Qt's data member 'QList<QQmlFilterBase *>
    QQmlFilterCompositorPrivate::m_effectiveFilters' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlFilterCompositorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlFilterBase *>
    #      QQmlFilterCompositorPrivate::m_effectiveFilters
    address = self.uglySide.call(
        'ritual_get_27QQmlFilterCompositorPrivate18m_effectiveFilters',
    )
    from . import QQmlFilterBase
    return QList[QQmlFilterBase]._cuteInside(address, self)

  @m_sfpmModel.GET
  def _getM_sfpmModel(self) -> Optional[QQmlSortFilterProxyModel]:
    """
    Reads Qt's data member 'QQmlSortFilterProxyModel *
    QQmlFilterCompositorPrivate::m_sfpmModel'.
    """
    #  reads the data member QQmlSortFilterProxyModel *
    #      QQmlFilterCompositorPrivate::m_sfpmModel
    address = self.uglySide.call(
        'ritual_get_27QQmlFilterCompositorPrivate11m_sfpmModel',
    )
    from . import QQmlSortFilterProxyModel
    return QQmlSortFilterProxyModel._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filters.SET
  def _setM_filters(self, value: QList[QQmlFilterBase]) -> None:
    """
    Writes Qt's data member 'QList<QQmlFilterBase *>
    QQmlFilterCompositorPrivate::m_filters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlFilterBase
    if isinstance(value, (list, tuple)):
      value = QList[QQmlFilterBase](value)
    if not isinstance(value, QList[QQmlFilterBase]):
      raise TypeException('m_filters', value, QList[QQmlFilterBase])
    #  writes the data member QList<QQmlFilterBase *>
    #      QQmlFilterCompositorPrivate::m_filters
    self.uglySide.call(
        'ritual_set_27QQmlFilterCompositorPrivate9m_filters',
        self._valueOf(value),
    )

  @m_effectiveFilters.SET
  def _setM_effectiveFilters(self, value: QList[QQmlFilterBase]) -> None:
    """
    Writes Qt's data member 'QList<QQmlFilterBase *>
    QQmlFilterCompositorPrivate::m_effectiveFilters'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlFilterBase
    if isinstance(value, (list, tuple)):
      value = QList[QQmlFilterBase](value)
    if not isinstance(value, QList[QQmlFilterBase]):
      raise TypeException('m_effectiveFilters', value, QList[QQmlFilterBase])
    #  writes the data member QList<QQmlFilterBase *>
    #      QQmlFilterCompositorPrivate::m_effectiveFilters
    self.uglySide.call(
        'ritual_set_27QQmlFilterCompositorPrivate18m_effectiveFilters',
        self._valueOf(value),
    )

  @m_sfpmModel.SET
  def _setM_sfpmModel(self, value: QQmlSortFilterProxyModel) -> None:
    """
    Writes Qt's data member 'QQmlSortFilterProxyModel *
    QQmlFilterCompositorPrivate::m_sfpmModel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlSortFilterProxyModel
    if not isinstance(value, (QQmlSortFilterProxyModel, NoneType)):
      raise TypeException(
          'm_sfpmModel', value, QQmlSortFilterProxyModel, NoneType)
    #  writes the data member QQmlSortFilterProxyModel *
    #      QQmlFilterCompositorPrivate::m_sfpmModel
    self.uglySide.call(
        'ritual_set_27QQmlFilterCompositorPrivate11m_sfpmModel',
        self._addressOf(value),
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
    'QQmlFilterCompositorPrivate::QQmlFilterCompositorPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlfiltercompositorprivate.html
    """
    #  QQmlFilterCompositorPrivate::QQmlFilterCompositorPrivate()
    self._noteCreation(QQmlFilterCompositorPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN27QQmlFilterCompositorPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlFilterCompositor]:
    """
    Calls Qt's 'QQmlFilterCompositor *QQmlFilterCompositorPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlfiltercompositorprivate.html#q_func

    Returns
    -------

    Optional[QQmlFilterCompositor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlFilterCompositor *QQmlFilterCompositorPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQmlFilterCompositorPrivate6q_funcEv',
    )
    from . import QQmlFilterCompositor
    return QQmlFilterCompositor._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQmlFilterCompositorPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlfiltercompositorprivate.html#init
    """
    #  void QQmlFilterCompositorPrivate::init()
    self.uglySide.call('ritual_ZN27QQmlFilterCompositorPrivate4initEv')
