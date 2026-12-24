"""
QGraphicsLayoutItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qgraphicslayoutitem.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', 'setOwnedByLayout', 'setParentLayoutItem', written by
#  hand on 2026-12-20, and 'sizeHint', written by hand on 2026-12-22, and
#  '_findHolderAt', written by hand on 2026-12-23, and 'setParentLayoutItem',
#  '_checkParentItem', written by hand on 2026-12-23, and '_refuseCount',
#  'effectiveSizeHint', '_cuteSizeHint', written by hand on 2026-12-23, and
#  '_refuseCount', written by hand on 2026-12-23, and 'setGraphicsItem',
#  '_cuteAnew', '__layout_classes__', written by hand on 2026-12-24, and
#  '_refuseLyingIn', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QSizePolicy

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple

  from ..QtCore import QRectF, QSizeF
  from . import QGraphicsItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsItem = WAIT['QGraphicsItem']
  QRectF = WAIT['QRectF']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsLayoutItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGraphicsLayoutItem: a plain Python object standing
  in front of one C++ QGraphicsLayoutItem.

  What exists
  -----------

  Every function of Qt's QGraphicsLayoutItem that has a ritual and that
  Python can call so far, 35 names in all: 'setSizePolicy', 'sizePolicy',
  'setMinimumSize', 'minimumSize', 'setMinimumWidth', 'minimumWidth',
  'setMinimumHeight', 'minimumHeight', 'setPreferredSize', 'preferredSize',
  'setPreferredWidth', 'preferredWidth', 'setPreferredHeight',
  'preferredHeight', 'setMaximumSize', 'maximumSize', 'setMaximumWidth',
  'maximumWidth', 'setMaximumHeight', 'maximumHeight', 'setGeometry',
  'geometry', 'getContentsMargins', 'contentsRect', 'effectiveSizeHint',
  'updateGeometry', 'isEmpty', 'parentLayoutItem', 'setParentLayoutItem',
  'isLayout', 'graphicsItem', 'ownedByLayout', 'setGraphicsItem',
  'setOwnedByLayout', 'sizeHint'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphicsLayoutItem::~QGraphicsLayoutItem()': the destructor:
    Python never removes a C++ QGraphicsLayoutItem.

  What has no ritual
  ------------------

  4 of the 45 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QGraphicsLayoutItem is created at the first use, not by
    'QGraphicsLayoutItem(...)': Python never removes it, and what its
    destructor undoes would last for good. Qt reads what it was handed as
    that is at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QGraphicsLayoutItem.
  - A class of a program built on QGraphicsLayoutItem writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _refuseCount(which: Qt.SizeHint) -> None:
    """
    Refuses 'NSizeHints', which is no size hint but says how many there are:
    Qt reads the size at that place without a look, past the last one. By
    hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    ValueError
      It is that.
    """
    CuteMixin._refuseNameless(which)
    if which.value == Qt.SizeHint.NSizeHints.value:
      infoSpec = """'NSizeHints' is no size hint: it says how many there
      are, and Qt would read past the last one."""
      raise ValueError(' '.join(infoSpec.split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsLayoutItem'
  #  The item of a scene it is drawn by; see 'setGraphicsItem'.
  __drawn_by__ = None

  #  A C++ QGraphicsLayoutItem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsLayoutItem'

  #  The functions Qt calls itself that QGraphicsLayoutItem is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setGeometry': (
          ('_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'getContentsMargins': (
          ('_ZNK19QGraphicsLayoutItem18getContentsMarginsEPdS0_S0_S0_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'number given back', 'double'),
               ('address', 'number given back', 'double'),
               ('address', 'number given back', 'double'),
               ('address', 'number given back', 'double'),
           )),
      ),
      'updateGeometry': (
          ('_ZN19QGraphicsLayoutItem14updateGeometryEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'isEmpty': (
          ('_ZNK19QGraphicsLayoutItem7isEmptyEv',
           ('bool', 'number', ''),
           ()),
      ),
      'sizeHint': (
          ('_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF',
           ('address', 'value', 'QtCore:QSizeF'),
           (
               ('int', 'enum', 'QtCore:Qt.SizeHint'),
               ('address', 'value', 'QtCore:QSizeF'),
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

  def sizePolicy(self) -> QSizePolicy:
    """
    Calls Qt's 'QSizePolicy QGraphicsLayoutItem::sizePolicy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#sizePolicy

    Returns
    -------

    QSizePolicy
      A new cute QSizePolicy around the copy Qt gave back. Python owns it.
    """
    #  QSizePolicy QGraphicsLayoutItem::sizePolicy() const
    address = self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem10sizePolicyEv',
    )
    return QSizePolicy._cuteOwning(address)

  def minimumSize(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QGraphicsLayoutItem::minimumSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#minimumSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QGraphicsLayoutItem::minimumSize() const
    address = self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem11minimumSizeEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def minimumWidth(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsLayoutItem::minimumWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#minimumWidth
    """
    #  qreal QGraphicsLayoutItem::minimumWidth() const
    return self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem12minimumWidthEv',
    )

  def minimumHeight(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsLayoutItem::minimumHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#minimumHeight
    """
    #  qreal QGraphicsLayoutItem::minimumHeight() const
    return self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem13minimumHeightEv',
    )

  def preferredSize(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QGraphicsLayoutItem::preferredSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#preferredSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QGraphicsLayoutItem::preferredSize() const
    address = self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem13preferredSizeEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def preferredWidth(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsLayoutItem::preferredWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#preferredWidth
    """
    #  qreal QGraphicsLayoutItem::preferredWidth() const
    return self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem14preferredWidthEv',
    )

  def preferredHeight(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsLayoutItem::preferredHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#preferredHeight
    """
    #  qreal QGraphicsLayoutItem::preferredHeight() const
    return self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem15preferredHeightEv',
    )

  def maximumSize(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QGraphicsLayoutItem::maximumSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#maximumSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QGraphicsLayoutItem::maximumSize() const
    address = self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem11maximumSizeEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def maximumWidth(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsLayoutItem::maximumWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#maximumWidth
    """
    #  qreal QGraphicsLayoutItem::maximumWidth() const
    return self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem12maximumWidthEv',
    )

  def maximumHeight(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsLayoutItem::maximumHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#maximumHeight
    """
    #  qreal QGraphicsLayoutItem::maximumHeight() const
    return self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem13maximumHeightEv',
    )

  def geometry(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsLayoutItem::geometry() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayoutitem.html#geometry

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsLayoutItem::geometry() const
    address = self._callAs(
        'QGraphicsLayoutItem', 'ritual_ZNK19QGraphicsLayoutItem8geometryEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def contentsRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsLayoutItem::contentsRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#contentsRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsLayoutItem::contentsRect() const
    address = self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem12contentsRectEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(Qt.SizeHint)
  @overload(Qt.SizeHint, QSizeF)
  def effectiveSizeHint(
      self,
      which: Qt.SizeHint,
      constraint: Optional[QSizeF] = None,
  ) -> QSizeF:
    """
    Calls Qt's 'QSizeF QGraphicsLayoutItem::effectiveSizeHint(Qt::SizeHint
    which, const QSizeF &constraint) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#effectiveSizeHint

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    constraint : Optional[QSizeF]
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own. May be left out, as in Qt: a new 'QSizeF()' is then passed on.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'which' is 'NSizeHints', which says how many there are.
    """
    #  QSizeF QGraphicsLayoutItem::effectiveSizeHint(Qt::SizeHint which,
    #      const QSizeF &constraint) const
    self._refuseCount(which)
    if constraint is None:
      from ..QtCore import QSizeF
      constraint = QSizeF()
    address = self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem17effectiveSizeHintEN2Qt8SizeHintER'
        'K6QSizeF',
        which.value, self._valueOf(constraint),
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsLayoutItem::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayoutitem.html#isEmpty
    """
    #  bool QGraphicsLayoutItem::isEmpty() const
    ritual = 'ritual_ZNK19QGraphicsLayoutItem7isEmptyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QGraphicsLayoutItem7isEmptyEv'
    return self._callAs('QGraphicsLayoutItem', ritual)

  def parentLayoutItem(self) -> Optional[QGraphicsLayoutItem]:
    """
    Calls Qt's 'QGraphicsLayoutItem *QGraphicsLayoutItem::parentLayoutItem()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#parentLayoutItem

    Returns
    -------

    Optional[QGraphicsLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsLayoutItem *QGraphicsLayoutItem::parentLayoutItem() const
    address = self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem16parentLayoutItemEv',
    )
    return QGraphicsLayoutItem._cuteAt(address)

  def isLayout(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsLayoutItem::isLayout() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayoutitem.html#isLayout
    """
    #  bool QGraphicsLayoutItem::isLayout() const
    return self._callAs(
        'QGraphicsLayoutItem', 'ritual_ZNK19QGraphicsLayoutItem8isLayoutEv',
    )

  def graphicsItem(self) -> Optional[QGraphicsItem]:
    """
    Calls Qt's 'QGraphicsItem *QGraphicsLayoutItem::graphicsItem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#graphicsItem

    Returns
    -------

    Optional[QGraphicsItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItem *QGraphicsLayoutItem::graphicsItem() const
    address = self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem12graphicsItemEv',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  def ownedByLayout(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsLayoutItem::ownedByLayout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#ownedByLayout
    """
    #  bool QGraphicsLayoutItem::ownedByLayout() const
    return self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem13ownedByLayoutEv',
    )

  @overload(Qt.SizeHint)
  def sizeHint(self, which: Qt.SizeHint) -> QSizeF:
    """
    As the form below, with the constraint Qt fills in where it is left out,
    a new 'QSizeF()', which is none. This form is not abstract: a class built
    on QGraphicsLayoutItem writes the one Qt calls, which takes both.
    """
    from ..QtCore import QSizeF
    return self._cuteSizeHint(which, QSizeF())

  @overload(Qt.SizeHint, QSizeF)
  @AbstractCute
  def sizeHint(self, which: Qt.SizeHint, constraint: QSizeF) -> QSizeF:
    """
    Qt's 'QSizeF QGraphicsLayoutItem::sizeHint(Qt::SizeHint which, const
    QSizeF &constraint) const', an abstract method: a class built on
    QGraphicsLayoutItem writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayoutitem.html#sizeHint

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    constraint : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGraphicsLayoutItem, as 'super().sizeHint(which, constraint)': Qt has
      no 'sizeHint' of its own to run.
    """
    return self._cuteSizeHint(which, constraint)

  def _cuteSizeHint(self, which: Qt.SizeHint, constraint: QSizeF) -> QSizeF:
    """What both forms of 'sizeHint' do: they call Qt for an object of a
    class of Qt's own, and refuse one of a class of a program."""
    #  QSizeF QGraphicsLayoutItem::sizeHint(Qt::SizeHint which, const QSizeF
    #      &constraint) const
    self._refuseCount(which)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGraphicsLayoutItem has no 'sizeHint' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF',
        which.value, self._valueOf(constraint),
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSizePolicy)
  def setSizePolicy(self, policy: QSizePolicy) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setSizePolicy(const QSizePolicy
    &policy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setSizePolicy

    Parameters
    ----------

    policy : QSizePolicy
      Passed on as a value: Qt reads the C++ QSizePolicy, which stays
      Python's own.
    """
    #  void QGraphicsLayoutItem::setSizePolicy(const QSizePolicy &policy)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem13setSizePolicyERK11QSizePolicy',
        self._valueOf(policy),
    )

  @overload(QSizePolicy.Policy, QSizePolicy.Policy)
  @overload(QSizePolicy.Policy, QSizePolicy.Policy, QSizePolicy.ControlType)
  def setSizePolicy(
      self,
      hPolicy: QSizePolicy.Policy,
      vPolicy: QSizePolicy.Policy,
      controlType: QSizePolicy.ControlType = (
          QSizePolicy.ControlType.DefaultType),
  ) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setSizePolicy(QSizePolicy::Policy
    hPolicy, QSizePolicy::Policy vPolicy, QSizePolicy::ControlType
    controlType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setSizePolicy

    Parameters
    ----------

    hPolicy : QSizePolicy.Policy
      Passed on as its number.

    vPolicy : QSizePolicy.Policy
      Passed on as its number.

    controlType : QSizePolicy.ControlType
      Passed on as its number. May be left out, as in Qt: it is then
      QSizePolicy.ControlType.DefaultType.
    """
    #  void QGraphicsLayoutItem::setSizePolicy(QSizePolicy::Policy hPolicy,
    #      QSizePolicy::Policy vPolicy, QSizePolicy::ControlType controlType)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem13setSizePolicyEN11QSizePolicy6Polic'
        'yES1_NS0_11ControlTypeE',
        hPolicy.value, vPolicy.value, controlType.value,
    )

  @overload(QSizeF)
  def setMinimumSize(self, size: QSizeF) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setMinimumSize(const QSizeF
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setMinimumSize

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QGraphicsLayoutItem::setMinimumSize(const QSizeF &size)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem14setMinimumSizeERK6QSizeF',
        self._valueOf(size),
    )

  @overload(float, float)
  def setMinimumSize(self, w: float, h: float) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setMinimumSize(qreal w, qreal h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setMinimumSize

    Parameters
    ----------

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.
    """
    #  void QGraphicsLayoutItem::setMinimumSize(qreal w, qreal h)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem14setMinimumSizeEdd',
        w, h,
    )

  @overload(float)
  def setMinimumWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setMinimumWidth(qreal width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setMinimumWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QGraphicsLayoutItem::setMinimumWidth(qreal width)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem15setMinimumWidthEd',
        width,
    )

  @overload(float)
  def setMinimumHeight(self, height: float) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setMinimumHeight(qreal height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setMinimumHeight

    Parameters
    ----------

    height : float
      Passed on as it is.
    """
    #  void QGraphicsLayoutItem::setMinimumHeight(qreal height)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem16setMinimumHeightEd',
        height,
    )

  @overload(QSizeF)
  def setPreferredSize(self, size: QSizeF) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setPreferredSize(const QSizeF
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setPreferredSize

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QGraphicsLayoutItem::setPreferredSize(const QSizeF &size)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem16setPreferredSizeERK6QSizeF',
        self._valueOf(size),
    )

  @overload(float, float)
  def setPreferredSize(self, w: float, h: float) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setPreferredSize(qreal w, qreal
    h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setPreferredSize

    Parameters
    ----------

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.
    """
    #  void QGraphicsLayoutItem::setPreferredSize(qreal w, qreal h)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem16setPreferredSizeEdd',
        w, h,
    )

  @overload(float)
  def setPreferredWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setPreferredWidth(qreal width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setPreferredWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QGraphicsLayoutItem::setPreferredWidth(qreal width)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem17setPreferredWidthEd',
        width,
    )

  @overload(float)
  def setPreferredHeight(self, height: float) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setPreferredHeight(qreal height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setPreferredHeight

    Parameters
    ----------

    height : float
      Passed on as it is.
    """
    #  void QGraphicsLayoutItem::setPreferredHeight(qreal height)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem18setPreferredHeightEd',
        height,
    )

  @overload(QSizeF)
  def setMaximumSize(self, size: QSizeF) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setMaximumSize(const QSizeF
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setMaximumSize

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QGraphicsLayoutItem::setMaximumSize(const QSizeF &size)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem14setMaximumSizeERK6QSizeF',
        self._valueOf(size),
    )

  @overload(float, float)
  def setMaximumSize(self, w: float, h: float) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setMaximumSize(qreal w, qreal h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setMaximumSize

    Parameters
    ----------

    w : float
      Passed on as it is.

    h : float
      Passed on as it is.
    """
    #  void QGraphicsLayoutItem::setMaximumSize(qreal w, qreal h)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem14setMaximumSizeEdd',
        w, h,
    )

  @overload(float)
  def setMaximumWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setMaximumWidth(qreal width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setMaximumWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QGraphicsLayoutItem::setMaximumWidth(qreal width)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem15setMaximumWidthEd',
        width,
    )

  @overload(float)
  def setMaximumHeight(self, height: float) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setMaximumHeight(qreal height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setMaximumHeight

    Parameters
    ----------

    height : float
      Passed on as it is.
    """
    #  void QGraphicsLayoutItem::setMaximumHeight(qreal height)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem16setMaximumHeightEd',
        height,
    )

  @overload(QRectF)
  def setGeometry(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setGeometry(const QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setGeometry

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGraphicsLayoutItem::setGeometry(const QRectF &rect)
    ritual = 'ritual_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF'
    self._callAs('QGraphicsLayoutItem', ritual, self._valueOf(rect))

  def _refuseLyingIn(self, parent: QGraphicsLayoutItem) -> None:
    """
    Looks whether this one may lie in another: Qt goes around for ever, or
    ends the program, where a widget is put into its own layout, or a layout
    into one that lies in it. Written by hand on 2026-12-24 (the ledger's
    P289).

    Raises
    ------

    ValueError
      It may not.
    """
    if not Rituals.callFrom(
        'QtWidgets', 'ritual_cute_layout_item_is_above',
        self._addressAs('QGraphicsLayoutItem'),
        parent._addressAs('QGraphicsLayoutItem')):
      return
    infoSpec = """This %s cannot lie in the %s: it is this very one, or that
    one lies in it."""
    info = infoSpec % (type(self).__name__, type(parent).__name__)
    raise ValueError(' '.join(info.split()))

  def _checkParentItem(self, parent: Optional[QGraphicsLayoutItem]) -> None:
    """
    Raises ValueError where a widget is to lie in another: Qt asks that one
    whether it is a layout as it goes, with the widgets that are its
    children, and reads what is gone by then. Written by hand on 2026-12-23
    (the ledger's P247). And where one is to lie in itself, or in a layout
    Qt made for itself, as that of a QChart, which goes without a word
    (2026-12-24, P289).
    """
    from . import QGraphicsLayout, QGraphicsWidget
    if parent is None:
      return
    QGraphicsLayoutItem._refuseLyingIn(self, parent)
    if isinstance(parent, QGraphicsLayout) and not parent.uglySide.isOurs():
      infoSpec = """This %s is Qt's own, and says to nobody that it goes: a
      %s lies in a layout of the program."""
      info = infoSpec % (type(parent).__name__, type(self).__name__)
      raise ValueError(' '.join(info.split()))
    if isinstance(self, QGraphicsWidget) and (
        isinstance(parent, QGraphicsWidget)):
      info = """A QGraphicsWidget lies in a layout, and another one is its
        parent: 'layout.addItem' and 'setParentItem' say so"""
      raise ValueError(' '.join(info.split()))

  @overload(THIS)
  @overload(NoneType)
  def setParentLayoutItem(
      self,
      parent: Optional[QGraphicsLayoutItem],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsLayoutItem::setParentLayoutItem(QGraphicsLayoutItem *parent)'.

    Written by hand on 2026-12-20: where 'parent' is not None, Qt holds the
    C++ object from then on and removes it with its parent: Python leaves it
    to Qt ('Ugly.disown') and never removes it (the ledger's P65).

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setParentLayoutItem

    Parameters
    ----------

    parent : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    ValueError
      This is a QGraphicsWidget, and 'parent' is one, which is no layout.
    """
    #  void QGraphicsLayoutItem::setParentLayoutItem(QGraphicsLayoutItem
    #      *parent)
    self._checkParentItem(parent)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem19setParentLayoutItemEPS_',
        self._addressOf(parent, 'QGraphicsLayoutItem'),
    )
    if parent is not None:
      #  Qt's parent holds it from now on (the ledger's P65).
      self.uglySide.disown()

  @overload(QGraphicsItem)
  @overload(NoneType)
  def setGraphicsItem(self, item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setGraphicsItem(QGraphicsItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setGraphicsItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object, which stays the program's
      own, or that of its scene: this one holds the cute object. None is
      passed on as no object.

    Raises
    ------

    ValueError
      This is a QGraphicsWidget, and the item is another one: Qt takes it
      that a widget is drawn by itself. By hand on 2026-12-24 (the ledger's
      P280).
    """
    from . import QGraphicsWidget
    if isinstance(self, QGraphicsWidget) and item is not self:
      infoSpec = """A %s is its own item of the scene, and is drawn by no
      other one."""
      info = infoSpec % type(self).__name__
      raise ValueError(' '.join(info.split()))
    #  void QGraphicsLayoutItem::setGraphicsItem(QGraphicsItem *item)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem15setGraphicsItemEP13QGraphicsItem',
        self._lentAddressOf(item, 'QGraphicsItem'),
    )
    self.__drawn_by__ = None if item is self else item

  @overload(bool)
  def setOwnedByLayout(self, ownedByLayout: bool) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::setOwnedByLayout(bool
    ownedByLayout)'.

    Written by hand on 2026-12-20: where 'ownedByLayout' is true, Qt holds
    the C++ object from then on and removes it with its layout: Python leaves
    it to Qt ('Ugly.disown') and never removes it (the ledger's P65).

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#setOwnedByLayout

    Parameters
    ----------

    ownedByLayout : bool
      Passed on as it is.
    """
    #  void QGraphicsLayoutItem::setOwnedByLayout(bool ownedByLayout)
    self._callAs(
        'QGraphicsLayoutItem',
        'ritual_ZN19QGraphicsLayoutItem16setOwnedByLayoutEb',
        ownedByLayout,
    )
    if ownedByLayout:
      #  Qt's layout holds it from now on (the ledger's P65).
      self.uglySide.disown()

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
  @overload(THIS)
  @overload(NoneType)
  @overload(THIS, bool)
  @overload(NoneType, bool)
  def __init__(
      self,
      parent: Optional[QGraphicsLayoutItem] = None,
      isLayout: bool = False,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsLayoutItem::QGraphicsLayoutItem(QGraphicsLayoutItem *parent,
    bool isLayout)', which is called at the first use.

    Written by hand on 2026-12-20: where 'parent' is not None, the C++
    object is made at once, as in C++, and the parent holds it from then
    on and removes it with itself: Python leaves it to Qt ('Ugly.disown')
    and never removes it (the ledger's P65).

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#QGraphicsLayoutItem

    Parameters
    ----------

    parent : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    isLayout : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QGraphicsLayoutItem::QGraphicsLayoutItem(QGraphicsLayoutItem *parent,
    #      bool isLayout)
    self._noteCreation(QGraphicsLayoutItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QGraphicsLayoutItemC1EPS_b',
        self._addressOf(parent, 'QGraphicsLayoutItem'), isLayout,
    ))
    if parent is not None:
      #  Made at once: Qt's parent holds it from now on, and removes it
      #  with itself (the ledger's P65).
      self._getUglySide()
      self.uglySide.disown()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The classes 'ritual_cute_graphics_layout_class' numbers.
  __layout_classes__ = (
      None, 'QGraphicsLinearLayout', 'QGraphicsGridLayout',
      'QGraphicsAnchorLayout', 'QGraphicsLayout')

  @classmethod
  def _cuteAnew(cls, address: int) -> Any:
    """
    Gives a new cute object for an item C++ made or the program let go of, of
    the class the item is of: 'widget.layout()' of Qt gives every layout as a
    QGraphicsLayout, and a program wants the 'addItem' of its own. Written by
    hand on 2026-12-24 (the ledger's P282); see 'QGraphicsItem._cuteAnew'.

    Parameters
    ----------

    address : int
      Where the QGraphicsLayoutItem is.
    """
    from .. import QtWidgets
    if issubclass(cls, QtWidgets.QGraphicsItem):
      #  The address is that of the QObject, not of its QGraphicsLayoutItem.
      return super()._cuteAnew(address)
    widget = Rituals.callFrom(
        'QtWidgets', 'ritual_cute_widget_of_layout_item', address)
    if widget is not None:
      return QtWidgets.QGraphicsWidget._cuteAt(widget)
    name = cls.__layout_classes__[Rituals.callFrom(
        'QtWidgets', 'ritual_cute_graphics_layout_class', address)]
    found = cls if name is None else getattr(QtWidgets, name)
    if found is cls or not issubclass(found, cls):
      return super()._cuteAnew(address)
    return found._cuteAnew(address)

  @classmethod
  def _findHolderAt(cls, address: int) -> Optional[int]:
    """As 'CuteMixin._findHolderAt': the QGraphicsWidget the item is in, by
    the items it is inside of, one after another. Written by hand on
    2026-12-23 (the ledger's P234)."""
    inner = address  # type: Optional[int]
    while inner is not None:
      item = Rituals.callFrom(
          'QtWidgets', 'ritual_ZNK19QGraphicsLayoutItem12graphicsItemEv',
          inner)
      if item is not None:
        scene = Rituals.callFrom(
            'QtWidgets', 'ritual_ZNK13QGraphicsItem5sceneEv', item)
        return scene if scene is not None else Rituals.callFrom(
            'QtWidgets', 'ritual_ZNK13QGraphicsItem16toGraphicsObjectEv',
            item)
      inner = Rituals.callFrom(
          'QtWidgets', 'ritual_ZNK19QGraphicsLayoutItem16parentLayoutItemEv',
          inner)
    return None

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
    Calls Qt's 'void QGraphicsLayoutItem::getContentsMargins(qreal *left,
    qreal *top, qreal *right, qreal *bottom) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#getContentsMargins

    Returns
    -------

    Tuple[float, float, float, float]
      What Qt left in 'left', 'top', 'right' and 'bottom', in that order.
    """
    #  void QGraphicsLayoutItem::getContentsMargins(qreal *left, qreal *top,
    #      qreal *right, qreal *bottom) const
    left = ctypes.c_double()
    top = ctypes.c_double()
    right = ctypes.c_double()
    bottom = ctypes.c_double()
    ritual = (
        'ritual_ZNK19QGraphicsLayoutItem18getContentsMarginsEPdS0_S0_S0_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK19QGraphicsLayoutItem18getContentsMarginsEPdS0_S0_'
          'S0_')
    self._callAs(
        'QGraphicsLayoutItem', ritual,
        ctypes.addressof(left), ctypes.addressof(top),
        ctypes.addressof(right), ctypes.addressof(bottom),
    )
    return left.value, top.value, right.value, bottom.value

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutItem::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutitem.html#updateGeometry
    """
    #  void QGraphicsLayoutItem::updateGeometry()
    ritual = 'ritual_ZN19QGraphicsLayoutItem14updateGeometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QGraphicsLayoutItem14updateGeometryEv'
    self._callAs('QGraphicsLayoutItem', ritual)
