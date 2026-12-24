"""
QGraphicsLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qgraphicslayout.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-20, and 'addChildLayoutItem',
#  written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, WAIT
from ..occult import Rituals
from . import QGraphicsLayoutItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsLayout(QGraphicsLayoutItem):
  """
  The cute side of Qt's QGraphicsLayout: a plain Python object standing in
  front of one C++ QGraphicsLayout.

  It is built on the cute 'QGraphicsLayoutItem', as Qt's QGraphicsLayout is
  built on Qt's QGraphicsLayoutItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsLayout that has a ritual and that Python
  can call so far, 13 names in all: 'setContentsMargins',
  'getContentsMargins', 'activate', 'isActivated', 'invalidate',
  'updateGeometry', 'widgetEvent', 'count', 'itemAt', 'removeAt',
  'setInstantInvalidatePropagation', 'instantInvalidatePropagation',
  'addChildLayoutItem'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphicsLayout::~QGraphicsLayout()': the destructor: Python never
    removes a C++ QGraphicsLayout.

  What has no ritual
  ------------------

  5 of the 20 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QGraphicsLayout is created at the first use, not by
    'QGraphicsLayout(...)': Python never removes it, and what its destructor
    undoes would last for good. Qt reads what it was handed as that is at the
    first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QGraphicsLayout.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(bool)
  def setInstantInvalidatePropagation(enable: bool) -> None:
    """
    Calls Qt's 'void QGraphicsLayout::setInstantInvalidatePropagation(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayout.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QGraphicsLayout::setInstantInvalidatePropagation(bool enable)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN15QGraphicsLayout31setInstantInvalidatePropagationEb',
        enable,
    )

  @staticmethod
  def instantInvalidatePropagation() -> bool:
    """
    Calls Qt's 'bool QGraphicsLayout::instantInvalidatePropagation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayout.html#instantInvalidatePropagation
    """
    #  bool QGraphicsLayout::instantInvalidatePropagation()
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN15QGraphicsLayout28instantInvalidatePropagationEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsLayout'

  #  What C++ makes a QGraphicsLayout of, unasked, where a QGraphicsLayout is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QGraphicsLayout is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QGraphicsLayoutItem',)

  #  A C++ QGraphicsLayout Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsLayout'

  #  The functions Qt calls itself that QGraphicsLayout is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'invalidate': (
          ('_ZN15QGraphicsLayout10invalidateEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'widgetEvent': (
          ('_ZN15QGraphicsLayout11widgetEventEP6QEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QEvent'),
           )),
      ),
      'count': (
          ('_ZNK15QGraphicsLayout5countEv',
           ('int', 'number', ''),
           ()),
      ),
      'itemAt': (
          ('_ZNK15QGraphicsLayout6itemAtEi',
           ('address', 'address', 'QtWidgets:QGraphicsLayoutItem'),
           (
               ('int', 'number', ''),
           )),
      ),
      'removeAt': (
          ('_ZN15QGraphicsLayout8removeAtEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isActivated(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsLayout::isActivated() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayout.html#isActivated
    """
    #  bool QGraphicsLayout::isActivated() const
    return self.uglySide.call('ritual_ZNK15QGraphicsLayout11isActivatedEv')

  @AbstractCute
  def count(self) -> int:
    """
    Qt's 'int QGraphicsLayout::count() const', an abstract method: a class
    built on QGraphicsLayout writes it, and Qt calls what it wrote. No object
    is made of a class that leaves it unwritten; see 'AbstractCute'. Called
    on an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayout.html#count

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QGraphicsLayout,
      as 'super().count()': Qt has no 'count' of its own to run.
    """
    #  int QGraphicsLayout::count() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGraphicsLayout has no 'count' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK15QGraphicsLayout5countEv')

  @overload(int)
  @AbstractCute
  def itemAt(self, i: int) -> Optional[QGraphicsLayoutItem]:
    """
    Qt's 'QGraphicsLayoutItem *QGraphicsLayout::itemAt(int i) const', an
    abstract method: a class built on QGraphicsLayout writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayout.html#itemAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QGraphicsLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QGraphicsLayout,
      as 'super().itemAt(i)': Qt has no 'itemAt' of its own to run.
    """
    #  QGraphicsLayoutItem *QGraphicsLayout::itemAt(int i) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGraphicsLayout has no 'itemAt' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK15QGraphicsLayout6itemAtEi', i)
    return QGraphicsLayoutItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float, float, float, float)
  def setContentsMargins(
      self,
      left: float,
      top: float,
      right: float,
      bottom: float,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsLayout::setContentsMargins(qreal left, qreal
    top, qreal right, qreal bottom)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayout.html#setContentsMargins

    Parameters
    ----------

    left : float
      Passed on as it is.

    top : float
      Passed on as it is.

    right : float
      Passed on as it is.

    bottom : float
      Passed on as it is.
    """
    #  void QGraphicsLayout::setContentsMargins(qreal left, qreal top, qreal
    #      right, qreal bottom)
    self.uglySide.call(
        'ritual_ZN15QGraphicsLayout18setContentsMarginsEdddd',
        left, top, right, bottom,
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
  @overload(QGraphicsLayoutItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QGraphicsLayoutItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsLayout::QGraphicsLayout(QGraphicsLayoutItem *parent)', which is
    called at the first use.

    Written by hand on 2026-12-20: where 'parent' is not None, the C++
    object is made at once, as in C++, and the parent holds it from then
    on and removes it with itself: Python leaves it to Qt ('Ugly.disown')
    and never removes it (the ledger's P65).

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayout.html#QGraphicsLayout

    Parameters
    ----------

    parent : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QGraphicsLayout::QGraphicsLayout(QGraphicsLayoutItem *parent)
    self._noteCreation(QGraphicsLayout, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QGraphicsLayoutC1EP19QGraphicsLayoutItem',
        self._addressOf(parent, 'QGraphicsLayoutItem'),
    ))
    if parent is not None:
      #  Made at once: Qt's parent holds it from now on, and removes it
      #  with itself (the ledger's P65).
      self._getUglySide()
      self.uglySide.disown()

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

  def getContentsMargins(self) -> Tuple[float, float, float, float]:
    """
    Calls Qt's 'void QGraphicsLayout::getContentsMargins(qreal *left, qreal
    *top, qreal *right, qreal *bottom) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayout.html#getContentsMargins

    Returns
    -------

    Tuple[float, float, float, float]
      What Qt left in 'left', 'top', 'right' and 'bottom', in that order.
    """
    #  void QGraphicsLayout::getContentsMargins(qreal *left, qreal *top,
    #      qreal *right, qreal *bottom) const
    left = ctypes.c_double()
    top = ctypes.c_double()
    right = ctypes.c_double()
    bottom = ctypes.c_double()
    ritual = 'ritual_ZNK15QGraphicsLayout18getContentsMarginsEPdS0_S0_S0_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QGraphicsLayout18getContentsMarginsEPdS0_S0_S0_')
    self.uglySide.call(
        ritual,
        ctypes.addressof(left), ctypes.addressof(top),
        ctypes.addressof(right), ctypes.addressof(bottom),
    )
    return left.value, top.value, right.value, bottom.value

  def activate(self) -> None:
    """
    Calls Qt's 'void QGraphicsLayout::activate()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayout.html#activate
    """
    #  void QGraphicsLayout::activate()
    self.uglySide.call('ritual_ZN15QGraphicsLayout8activateEv')

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QGraphicsLayout::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayout.html#invalidate
    """
    #  void QGraphicsLayout::invalidate()
    ritual = 'ritual_ZN15QGraphicsLayout10invalidateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QGraphicsLayout10invalidateEv'
    self.uglySide.call(ritual)

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QGraphicsLayout::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayout.html#updateGeometry
    """
    #  void QGraphicsLayout::updateGeometry()
    ritual = 'ritual_ZN15QGraphicsLayout14updateGeometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QGraphicsLayout14updateGeometryEv'
    self.uglySide.call(ritual)

  @overload(QEvent)
  def widgetEvent(self, e: QEvent) -> None:
    """
    Calls Qt's 'void QGraphicsLayout::widgetEvent(QEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayout.html#widgetEvent

    Parameters
    ----------

    e : QEvent
      Passed on as the address of its C++ object.
    """
    #  void QGraphicsLayout::widgetEvent(QEvent *e)
    ritual = 'ritual_ZN15QGraphicsLayout11widgetEventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QGraphicsLayout11widgetEventEP6QEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(int)
  @AbstractCute
  def removeAt(self, index: int) -> None:
    """
    Qt's 'void QGraphicsLayout::removeAt(int index)', an abstract method: a
    class built on QGraphicsLayout writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayout.html#removeAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QGraphicsLayout,
      as 'super().removeAt(index)': Qt has no 'removeAt' of its own to run.
    """
    #  void QGraphicsLayout::removeAt(int index)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGraphicsLayout has no 'removeAt' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN15QGraphicsLayout8removeAtEi', index)

  @overload(QGraphicsLayoutItem)
  def addChildLayoutItem(
      self,
      layoutItem: QGraphicsLayoutItem,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsLayout::addChildLayoutItem(QGraphicsLayoutItem
    *layoutItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayout.html#addChildLayoutItem

    Parameters
    ----------

    layoutItem : QGraphicsLayoutItem
      Passed on as the address of its C++ object.
    """
    QGraphicsLayoutItem._refuseLyingIn(layoutItem, self)
    #  void QGraphicsLayout::addChildLayoutItem(QGraphicsLayoutItem
    #      *layoutItem)
    self.uglySide.call(
        'ritual_ZN15QGraphicsLayout18addChildLayoutItemEP19QGraphicsLayoutI'
        'tem',
        self._addressOf(layoutItem, 'QGraphicsLayoutItem'),
    )
