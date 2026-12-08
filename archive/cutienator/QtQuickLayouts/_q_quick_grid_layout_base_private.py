"""
QQuickGridLayoutBasePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquicklinearlayout_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickGridLayoutBasePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QQuickLayoutPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickGridLayoutBase

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickGridLayoutBasePrivate(QQuickLayoutPrivate):
  """
  The cute side of Qt's QQuickGridLayoutBasePrivate: a plain Python object
  standing in front of one C++ QQuickGridLayoutBasePrivate.

  It is built on the cute 'QQuickLayoutPrivate', as Qt's
  QQuickGridLayoutBasePrivate is built on Qt's QQuickLayoutPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickGridLayoutBasePrivate that has a ritual and
  that Python can call so far, 2 names in all: 'q_func', 'mirrorChange'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickGridLayoutBasePrivate that Python can read are attributes, 7 in all:
  'engine', 'orientation', 'm_recurRearrangeCounter', 'm_rearranging',
  'm_invalidateAfterRearrange', 'm_layoutDirection', 'styleInfo'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickGridLayoutBase *QQuickGridLayoutBasePrivate::q_func()
    const': takes in Python what 'QQuickGridLayoutBase
    *QQuickGridLayoutBasePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickGridLayoutBasePrivate is created at the first use, not by
    'QQuickGridLayoutBasePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickGridLayoutBasePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGridLayoutBasePrivate'

  #  A C++ QQuickGridLayoutBasePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickGridLayoutBasePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGridLayoutBasePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  engine = Field()
  orientation = Field()
  m_recurRearrangeCounter = Field()
  m_rearranging = Field()
  m_invalidateAfterRearrange = Field()
  m_layoutDirection = Field()
  styleInfo = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> QQuickGridLayoutEngine:
    """
    Reads Qt's data member 'QQuickGridLayoutEngine
    QQuickGridLayoutBasePrivate::engine' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickGridLayoutBasePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickGridLayoutEngine
    #      QQuickGridLayoutBasePrivate::engine
    address = self.uglySide.call(
        'ritual_get_27QQuickGridLayoutBasePrivate6engine',
    )
    from . import QQuickGridLayoutEngine
    return QQuickGridLayoutEngine._cuteInside(address, self)

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QQuickGridLayoutBasePrivate::orientation'.
    """
    #  reads the data member Qt::Orientation
    #      QQuickGridLayoutBasePrivate::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_27QQuickGridLayoutBasePrivate11orientation',
    ))

  @m_recurRearrangeCounter.GET
  def _getM_recurRearrangeCounter(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickGridLayoutBasePrivate::m_recurRearrangeCounter'.
    """
    #  reads the data member unsigned int
    #      QQuickGridLayoutBasePrivate::m_recurRearrangeCounter
    return self.uglySide.call(
        'ritual_get_27QQuickGridLayoutBasePrivate23m_recurRearrangeCounter',
    )

  @m_rearranging.GET
  def _getM_rearranging(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QQuickGridLayoutBasePrivate::m_rearranging'.
    """
    #  reads the data member unsigned int
    #      QQuickGridLayoutBasePrivate::m_rearranging
    return self.uglySide.call(
        'ritual_get_27QQuickGridLayoutBasePrivate13m_rearranging',
    )

  @m_invalidateAfterRearrange.GET
  def _getM_invalidateAfterRearrange(self) -> QList[QQuickItem]:
    """
    Reads Qt's data member 'QList<QQuickItem *>
    QQuickGridLayoutBasePrivate::m_invalidateAfterRearrange' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickGridLayoutBasePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QQuickItem *>
    #      QQuickGridLayoutBasePrivate::m_invalidateAfterRearrange
    address = self.uglySide.call(
        'ritual_get_27QQuickGridLayoutBasePrivate26m_invalidateAfterRearran'
        'ge',
    )
    from ..QtQuick import QQuickItem
    return QList[QQuickItem]._cuteInside(address, self)

  @m_layoutDirection.GET
  def _getM_layoutDirection(self) -> Qt.LayoutDirection:
    """
    Reads Qt's data member 'Qt::LayoutDirection
    QQuickGridLayoutBasePrivate::m_layoutDirection'.
    """
    #  reads the data member Qt::LayoutDirection
    #      QQuickGridLayoutBasePrivate::m_layoutDirection
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_get_27QQuickGridLayoutBasePrivate17m_layoutDirection',
    ))

  @styleInfo.GET
  def _getStyleInfo(self) -> Optional[QQuickLayoutStyleInfo]:
    """
    Reads Qt's data member 'QQuickLayoutStyleInfo *
    QQuickGridLayoutBasePrivate::styleInfo'.
    """
    #  reads the data member QQuickLayoutStyleInfo *
    #      QQuickGridLayoutBasePrivate::styleInfo
    address = self.uglySide.call(
        'ritual_get_27QQuickGridLayoutBasePrivate9styleInfo',
    )
    from . import QQuickLayoutStyleInfo
    return QQuickLayoutStyleInfo._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QQuickGridLayoutEngine) -> None:
    """
    Writes Qt's data member 'QQuickGridLayoutEngine
    QQuickGridLayoutBasePrivate::engine'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickGridLayoutEngine
    if not isinstance(value, QQuickGridLayoutEngine):
      raise TypeException('engine', value, QQuickGridLayoutEngine)
    #  writes the data member QQuickGridLayoutEngine
    #      QQuickGridLayoutBasePrivate::engine
    self.uglySide.call(
        'ritual_set_27QQuickGridLayoutBasePrivate6engine',
        self._valueOf(value),
    )

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QQuickGridLayoutBasePrivate::orientation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QQuickGridLayoutBasePrivate::orientation
    self.uglySide.call(
        'ritual_set_27QQuickGridLayoutBasePrivate11orientation', value.value,
    )

  @m_recurRearrangeCounter.SET
  def _setM_recurRearrangeCounter(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickGridLayoutBasePrivate::m_recurRearrangeCounter'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_recurRearrangeCounter', value, int)
    #  writes the data member unsigned int
    #      QQuickGridLayoutBasePrivate::m_recurRearrangeCounter
    self.uglySide.call(
        'ritual_set_27QQuickGridLayoutBasePrivate23m_recurRearrangeCounter',
        value,
    )

  @m_rearranging.SET
  def _setM_rearranging(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QQuickGridLayoutBasePrivate::m_rearranging'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rearranging', value, int)
    #  writes the data member unsigned int
    #      QQuickGridLayoutBasePrivate::m_rearranging
    self.uglySide.call(
        'ritual_set_27QQuickGridLayoutBasePrivate13m_rearranging', value,
    )

  @m_invalidateAfterRearrange.SET
  def _setM_invalidateAfterRearrange(self, value: QList[QQuickItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickItem *>
    QQuickGridLayoutBasePrivate::m_invalidateAfterRearrange'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if isinstance(value, (list, tuple)):
      value = QList[QQuickItem](value)
    if not isinstance(value, QList[QQuickItem]):
      raise TypeException(
          'm_invalidateAfterRearrange', value, QList[QQuickItem])
    #  writes the data member QList<QQuickItem *>
    #      QQuickGridLayoutBasePrivate::m_invalidateAfterRearrange
    self.uglySide.call(
        'ritual_set_27QQuickGridLayoutBasePrivate26m_invalidateAfterRearran'
        'ge',
        self._valueOf(value),
    )

  @m_layoutDirection.SET
  def _setM_layoutDirection(self, value: Qt.LayoutDirection) -> None:
    """
    Writes Qt's data member 'Qt::LayoutDirection
    QQuickGridLayoutBasePrivate::m_layoutDirection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.LayoutDirection):
      raise TypeException('m_layoutDirection', value, Qt.LayoutDirection)
    #  writes the data member Qt::LayoutDirection
    #      QQuickGridLayoutBasePrivate::m_layoutDirection
    self.uglySide.call(
        'ritual_set_27QQuickGridLayoutBasePrivate17m_layoutDirection',
        value.value,
    )

  @styleInfo.SET
  def _setStyleInfo(self, value: QQuickLayoutStyleInfo) -> None:
    """
    Writes Qt's data member 'QQuickLayoutStyleInfo *
    QQuickGridLayoutBasePrivate::styleInfo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickLayoutStyleInfo
    if not isinstance(value, (QQuickLayoutStyleInfo, NoneType)):
      raise TypeException(
          'styleInfo', value, QQuickLayoutStyleInfo, NoneType)
    #  writes the data member QQuickLayoutStyleInfo *
    #      QQuickGridLayoutBasePrivate::styleInfo
    self.uglySide.call(
        'ritual_set_27QQuickGridLayoutBasePrivate9styleInfo',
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
    'QQuickGridLayoutBasePrivate::QQuickGridLayoutBasePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgridlayoutbaseprivate.html
    """
    #  QQuickGridLayoutBasePrivate::QQuickGridLayoutBasePrivate()
    self._noteCreation(QQuickGridLayoutBasePrivate, lambda: Rituals.callFrom(
        'QtQuickLayouts', 'ritual_ZN27QQuickGridLayoutBasePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickGridLayoutBase]:
    """
    Calls Qt's 'QQuickGridLayoutBase *QQuickGridLayoutBasePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgridlayoutbaseprivate.html#q_func

    Returns
    -------

    Optional[QQuickGridLayoutBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickGridLayoutBase *QQuickGridLayoutBasePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQuickGridLayoutBasePrivate6q_funcEv',
    )
    from . import QQuickGridLayoutBase
    return QQuickGridLayoutBase._cuteAt(address)

  def mirrorChange(self) -> None:
    """
    Calls Qt's 'void QQuickGridLayoutBasePrivate::mirrorChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgridlayoutbaseprivate.html#mirrorChange
    """
    #  void QQuickGridLayoutBasePrivate::mirrorChange()
    ritual = 'ritual_ZN27QQuickGridLayoutBasePrivate12mirrorChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QQuickGridLayoutBasePrivate12mirrorChangeEv'
    self.uglySide.call(ritual)
