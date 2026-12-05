"""
QAbstractScrollAreaPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qabstractscrollarea_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAbstractScrollAreaPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QAbstractScrollArea, QFramePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QEvent, QPoint
  from . import QScrollBar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QPoint = WAIT['QPoint']
  QScrollBar = WAIT['QScrollBar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractScrollAreaPrivate(QFramePrivate):
  """
  The cute side of Qt's QAbstractScrollAreaPrivate: a plain Python object
  standing in front of one C++ QAbstractScrollAreaPrivate.

  It is built on the cute 'QFramePrivate', as Qt's QAbstractScrollAreaPrivate
  is built on Qt's QFramePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractScrollAreaPrivate that has a ritual and
  that Python can call so far, 11 names in all: 'q_func', 'replaceScrollBar',
  'layoutChildren', 'layoutChildren_helper', 'scrollBarPolicyChanged',
  'canStartScrollingAt', 'setScrollBarTransient', '_q_showOrHideScrollBars',
  'contentsOffset', 'viewportEvent', 'defaultSingleStep'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractScrollAreaPrivate that Python can read are attributes, 18 in all:
  'hbar', 'vbar', 'vbarpolicy', 'hbarpolicy', 'shownOnce', 'inResize',
  'sizeHint', 'sizeAdjustPolicy', 'viewport', 'cornerWidget',
  'cornerPaintingRect', 'left', 'top', 'right', 'bottom', 'xoffset',
  'yoffset', 'overshoot'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractScrollArea *QAbstractScrollAreaPrivate::q_func()
    const': takes in Python what 'QAbstractScrollArea
    *QAbstractScrollAreaPrivate::q_func()' takes.
  - Qt's 'QAbstractScrollAreaPrivate::~QAbstractScrollAreaPrivate()': the
    destructor: Python never removes a C++ QAbstractScrollAreaPrivate.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 3 leans on 'QScrollBarPrivate; 1 leans
  on 'vtable for QAbstractScrollAreaFilter', which Qt's source does not mark
  for use from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QAbstractScrollAreaPrivate is created at the first use, not by
    'QAbstractScrollAreaPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractScrollAreaPrivate.
  - Each name of Qt's QAbstractScrollAreaPrivate that has no cute function
    yet, '_q_hslide', '_q_vslide', 'flashScrollBars', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractScrollAreaPrivate'

  #  A C++ QAbstractScrollAreaPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractScrollAreaPrivate'

  #  The functions Qt calls itself that QAbstractScrollAreaPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'scrollBarPolicyChanged': (
          ('_ZN26QAbstractScrollAreaPrivate22scrollBarPolicyChangedEN2Qt11O'
           'rientationENS0_15ScrollBarPolicyE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtCore:Qt.Orientation'),
               ('int', 'enum', 'QtCore:Qt.ScrollBarPolicy'),
           )),
      ),
      'canStartScrollingAt': (
          ('_ZNK26QAbstractScrollAreaPrivate19canStartScrollingAtERK6QPoint',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QPoint'),
           )),
      ),
      'contentsOffset': (
          ('_ZNK26QAbstractScrollAreaPrivate14contentsOffsetEv',
           ('address', 'value', 'QtCore:QPoint'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractScrollAreaPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  hbar = Field()
  vbar = Field()
  vbarpolicy = Field()
  hbarpolicy = Field()
  shownOnce = Field()
  inResize = Field()
  sizeHint = Field()
  sizeAdjustPolicy = Field()
  viewport = Field()
  cornerWidget = Field()
  cornerPaintingRect = Field()
  left = Field()
  top = Field()
  right = Field()
  bottom = Field()
  xoffset = Field()
  yoffset = Field()
  overshoot = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hbar.GET
  def _getHbar(self) -> Optional[QScrollBar]:
    """
    Reads Qt's data member 'QScrollBar * QAbstractScrollAreaPrivate::hbar'.
    """
    #  reads the data member QScrollBar * QAbstractScrollAreaPrivate::hbar
    address = self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate4hbar',
    )
    from . import QScrollBar
    return QScrollBar._cuteAt(address)

  @vbar.GET
  def _getVbar(self) -> Optional[QScrollBar]:
    """
    Reads Qt's data member 'QScrollBar * QAbstractScrollAreaPrivate::vbar'.
    """
    #  reads the data member QScrollBar * QAbstractScrollAreaPrivate::vbar
    address = self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate4vbar',
    )
    from . import QScrollBar
    return QScrollBar._cuteAt(address)

  @vbarpolicy.GET
  def _getVbarpolicy(self) -> Qt.ScrollBarPolicy:
    """
    Reads Qt's data member 'Qt::ScrollBarPolicy
    QAbstractScrollAreaPrivate::vbarpolicy'.
    """
    #  reads the data member Qt::ScrollBarPolicy
    #      QAbstractScrollAreaPrivate::vbarpolicy
    return Qt.ScrollBarPolicy(self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate10vbarpolicy',
    ))

  @hbarpolicy.GET
  def _getHbarpolicy(self) -> Qt.ScrollBarPolicy:
    """
    Reads Qt's data member 'Qt::ScrollBarPolicy
    QAbstractScrollAreaPrivate::hbarpolicy'.
    """
    #  reads the data member Qt::ScrollBarPolicy
    #      QAbstractScrollAreaPrivate::hbarpolicy
    return Qt.ScrollBarPolicy(self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate10hbarpolicy',
    ))

  @shownOnce.GET
  def _getShownOnce(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractScrollAreaPrivate::shownOnce'.
    """
    #  reads the data member bool QAbstractScrollAreaPrivate::shownOnce
    return self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate9shownOnce',
    )

  @inResize.GET
  def _getInResize(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractScrollAreaPrivate::inResize'.
    """
    #  reads the data member bool QAbstractScrollAreaPrivate::inResize
    return self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate8inResize',
    )

  @sizeHint.GET
  def _getSizeHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize QAbstractScrollAreaPrivate::sizeHint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractScrollAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QAbstractScrollAreaPrivate::sizeHint
    address = self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate8sizeHint',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @sizeAdjustPolicy.GET
  def _getSizeAdjustPolicy(self) -> QAbstractScrollArea.SizeAdjustPolicy:
    """
    Reads Qt's data member 'QAbstractScrollArea::SizeAdjustPolicy
    QAbstractScrollAreaPrivate::sizeAdjustPolicy'.
    """
    #  reads the data member QAbstractScrollArea::SizeAdjustPolicy
    #      QAbstractScrollAreaPrivate::sizeAdjustPolicy
    return QAbstractScrollArea.SizeAdjustPolicy(self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate16sizeAdjustPolicy',
    ))

  @viewport.GET
  def _getViewport(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QAbstractScrollAreaPrivate::viewport'.
    """
    #  reads the data member QWidget * QAbstractScrollAreaPrivate::viewport
    address = self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate8viewport',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @cornerWidget.GET
  def _getCornerWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget *
    QAbstractScrollAreaPrivate::cornerWidget'.
    """
    #  reads the data member QWidget *
    #      QAbstractScrollAreaPrivate::cornerWidget
    address = self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate12cornerWidget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @cornerPaintingRect.GET
  def _getCornerPaintingRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QAbstractScrollAreaPrivate::cornerPaintingRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractScrollAreaPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRect
    #      QAbstractScrollAreaPrivate::cornerPaintingRect
    address = self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate18cornerPaintingRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @left.GET
  def _getLeft(self) -> int:
    """
    Reads Qt's data member 'int QAbstractScrollAreaPrivate::left'.
    """
    #  reads the data member int QAbstractScrollAreaPrivate::left
    return self.uglySide.call('ritual_get_26QAbstractScrollAreaPrivate4left')

  @top.GET
  def _getTop(self) -> int:
    """
    Reads Qt's data member 'int QAbstractScrollAreaPrivate::top'.
    """
    #  reads the data member int QAbstractScrollAreaPrivate::top
    return self.uglySide.call('ritual_get_26QAbstractScrollAreaPrivate3top')

  @right.GET
  def _getRight(self) -> int:
    """
    Reads Qt's data member 'int QAbstractScrollAreaPrivate::right'.
    """
    #  reads the data member int QAbstractScrollAreaPrivate::right
    return self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate5right',
    )

  @bottom.GET
  def _getBottom(self) -> int:
    """
    Reads Qt's data member 'int QAbstractScrollAreaPrivate::bottom'.
    """
    #  reads the data member int QAbstractScrollAreaPrivate::bottom
    return self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate6bottom',
    )

  @xoffset.GET
  def _getXoffset(self) -> int:
    """
    Reads Qt's data member 'int QAbstractScrollAreaPrivate::xoffset'.
    """
    #  reads the data member int QAbstractScrollAreaPrivate::xoffset
    return self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate7xoffset',
    )

  @yoffset.GET
  def _getYoffset(self) -> int:
    """
    Reads Qt's data member 'int QAbstractScrollAreaPrivate::yoffset'.
    """
    #  reads the data member int QAbstractScrollAreaPrivate::yoffset
    return self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate7yoffset',
    )

  @overshoot.GET
  def _getOvershoot(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QAbstractScrollAreaPrivate::overshoot' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractScrollAreaPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPoint QAbstractScrollAreaPrivate::overshoot
    address = self.uglySide.call(
        'ritual_get_26QAbstractScrollAreaPrivate9overshoot',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @overload(QPoint)
  def canStartScrollingAt(self, startPos: QPoint) -> bool:
    """
    Calls Qt's 'bool QAbstractScrollAreaPrivate::canStartScrollingAt(const
    QPoint &startPos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html

    Parameters
    ----------

    startPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool QAbstractScrollAreaPrivate::canStartScrollingAt(const QPoint
    #      &startPos) const
    ritual = (
        'ritual_ZNK26QAbstractScrollAreaPrivate19canStartScrollingAtERK6QPo'
        'int')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QAbstractScrollAreaPrivate19canStartScrollingAtE'
          'RK6QPoint')
    return self.uglySide.call(ritual, self._valueOf(startPos))

  def contentsOffset(self) -> QPoint:
    """
    Calls Qt's 'QPoint QAbstractScrollAreaPrivate::contentsOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html#contentsOffset

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QAbstractScrollAreaPrivate::contentsOffset() const
    ritual = 'ritual_ZNK26QAbstractScrollAreaPrivate14contentsOffsetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK26QAbstractScrollAreaPrivate14contentsOffsetEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def defaultSingleStep(self) -> int:
    """
    Calls Qt's 'int QAbstractScrollAreaPrivate::defaultSingleStep() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html#defaultSingleStep
    """
    #  int QAbstractScrollAreaPrivate::defaultSingleStep() const
    return self.uglySide.call(
        'ritual_ZNK26QAbstractScrollAreaPrivate17defaultSingleStepEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hbar.SET
  def _setHbar(self, value: QScrollBar) -> None:
    """
    Writes Qt's data member 'QScrollBar * QAbstractScrollAreaPrivate::hbar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QScrollBar
    if not isinstance(value, (QScrollBar, NoneType)):
      raise TypeException('hbar', value, QScrollBar, NoneType)
    #  writes the data member QScrollBar * QAbstractScrollAreaPrivate::hbar
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate4hbar',
        self._addressOf(value),
    )

  @vbar.SET
  def _setVbar(self, value: QScrollBar) -> None:
    """
    Writes Qt's data member 'QScrollBar * QAbstractScrollAreaPrivate::vbar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QScrollBar
    if not isinstance(value, (QScrollBar, NoneType)):
      raise TypeException('vbar', value, QScrollBar, NoneType)
    #  writes the data member QScrollBar * QAbstractScrollAreaPrivate::vbar
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate4vbar',
        self._addressOf(value),
    )

  @vbarpolicy.SET
  def _setVbarpolicy(self, value: Qt.ScrollBarPolicy) -> None:
    """
    Writes Qt's data member 'Qt::ScrollBarPolicy
    QAbstractScrollAreaPrivate::vbarpolicy'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ScrollBarPolicy):
      raise TypeException('vbarpolicy', value, Qt.ScrollBarPolicy)
    #  writes the data member Qt::ScrollBarPolicy
    #      QAbstractScrollAreaPrivate::vbarpolicy
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate10vbarpolicy', value.value,
    )

  @hbarpolicy.SET
  def _setHbarpolicy(self, value: Qt.ScrollBarPolicy) -> None:
    """
    Writes Qt's data member 'Qt::ScrollBarPolicy
    QAbstractScrollAreaPrivate::hbarpolicy'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ScrollBarPolicy):
      raise TypeException('hbarpolicy', value, Qt.ScrollBarPolicy)
    #  writes the data member Qt::ScrollBarPolicy
    #      QAbstractScrollAreaPrivate::hbarpolicy
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate10hbarpolicy', value.value,
    )

  @shownOnce.SET
  def _setShownOnce(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractScrollAreaPrivate::shownOnce'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shownOnce', value, bool)
    #  writes the data member bool QAbstractScrollAreaPrivate::shownOnce
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate9shownOnce', value,
    )

  @inResize.SET
  def _setInResize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractScrollAreaPrivate::inResize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inResize', value, bool)
    #  writes the data member bool QAbstractScrollAreaPrivate::inResize
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate8inResize', value,
    )

  @sizeHint.SET
  def _setSizeHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QAbstractScrollAreaPrivate::sizeHint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('sizeHint', value, QSize)
    #  writes the data member QSize QAbstractScrollAreaPrivate::sizeHint
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate8sizeHint',
        self._valueOf(value),
    )

  @sizeAdjustPolicy.SET
  def _setSizeAdjustPolicy(
      self,
      value: QAbstractScrollArea.SizeAdjustPolicy,
  ) -> None:
    """
    Writes Qt's data member 'QAbstractScrollArea::SizeAdjustPolicy
    QAbstractScrollAreaPrivate::sizeAdjustPolicy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractScrollArea.SizeAdjustPolicy):
      raise TypeException(
          'sizeAdjustPolicy', value, QAbstractScrollArea.SizeAdjustPolicy)
    #  writes the data member QAbstractScrollArea::SizeAdjustPolicy
    #      QAbstractScrollAreaPrivate::sizeAdjustPolicy
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate16sizeAdjustPolicy',
        value.value,
    )

  @viewport.SET
  def _setViewport(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QAbstractScrollAreaPrivate::viewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('viewport', value, QWidget, NoneType)
    #  writes the data member QWidget * QAbstractScrollAreaPrivate::viewport
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate8viewport',
        self._addressOf(value),
    )

  @cornerWidget.SET
  def _setCornerWidget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget *
    QAbstractScrollAreaPrivate::cornerWidget'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('cornerWidget', value, QWidget, NoneType)
    #  writes the data member QWidget *
    #      QAbstractScrollAreaPrivate::cornerWidget
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate12cornerWidget',
        self._addressOf(value),
    )

  @cornerPaintingRect.SET
  def _setCornerPaintingRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QAbstractScrollAreaPrivate::cornerPaintingRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('cornerPaintingRect', value, QRect)
    #  writes the data member QRect
    #      QAbstractScrollAreaPrivate::cornerPaintingRect
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate18cornerPaintingRect',
        self._valueOf(value),
    )

  @left.SET
  def _setLeft(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractScrollAreaPrivate::left'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('left', value, int)
    #  writes the data member int QAbstractScrollAreaPrivate::left
    self.uglySide.call('ritual_set_26QAbstractScrollAreaPrivate4left', value)

  @top.SET
  def _setTop(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractScrollAreaPrivate::top'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('top', value, int)
    #  writes the data member int QAbstractScrollAreaPrivate::top
    self.uglySide.call('ritual_set_26QAbstractScrollAreaPrivate3top', value)

  @right.SET
  def _setRight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractScrollAreaPrivate::right'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('right', value, int)
    #  writes the data member int QAbstractScrollAreaPrivate::right
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate5right', value,
    )

  @bottom.SET
  def _setBottom(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractScrollAreaPrivate::bottom'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bottom', value, int)
    #  writes the data member int QAbstractScrollAreaPrivate::bottom
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate6bottom', value,
    )

  @xoffset.SET
  def _setXoffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractScrollAreaPrivate::xoffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('xoffset', value, int)
    #  writes the data member int QAbstractScrollAreaPrivate::xoffset
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate7xoffset', value,
    )

  @yoffset.SET
  def _setYoffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractScrollAreaPrivate::yoffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('yoffset', value, int)
    #  writes the data member int QAbstractScrollAreaPrivate::yoffset
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate7yoffset', value,
    )

  @overshoot.SET
  def _setOvershoot(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QAbstractScrollAreaPrivate::overshoot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('overshoot', value, QPoint)
    #  writes the data member QPoint QAbstractScrollAreaPrivate::overshoot
    self.uglySide.call(
        'ritual_set_26QAbstractScrollAreaPrivate9overshoot',
        self._valueOf(value),
    )

  @overload(QScrollBar, bool)
  @overload(NoneType, bool)
  def setScrollBarTransient(
      self,
      scrollBar: Optional[QScrollBar],
      transient: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractScrollAreaPrivate::setScrollBarTransient(QScrollBar *scrollBar,
    bool transient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html

    Parameters
    ----------

    scrollBar : Optional[QScrollBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    transient : bool
      Passed on as it is.
    """
    #  void QAbstractScrollAreaPrivate::setScrollBarTransient(QScrollBar
    #      *scrollBar, bool transient)
    self.uglySide.call(
        'ritual_ZN26QAbstractScrollAreaPrivate21setScrollBarTransientEP10QS'
        'crollBarb',
        self._addressOf(scrollBar), transient,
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
    'QAbstractScrollAreaPrivate::QAbstractScrollAreaPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html
    """
    #  QAbstractScrollAreaPrivate::QAbstractScrollAreaPrivate()
    self._noteCreation(QAbstractScrollAreaPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN26QAbstractScrollAreaPrivateC1Ev',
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

  def q_func(self) -> Optional[QAbstractScrollArea]:
    """
    Calls Qt's 'QAbstractScrollArea *QAbstractScrollAreaPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html#q_func

    Returns
    -------

    Optional[QAbstractScrollArea]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractScrollArea *QAbstractScrollAreaPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QAbstractScrollAreaPrivate6q_funcEv',
    )
    return QAbstractScrollArea._cuteAt(address)

  @overload(QScrollBar, Qt.Orientation)
  @overload(NoneType, Qt.Orientation)
  def replaceScrollBar(
      self,
      scrollBar: Optional[QScrollBar],
      orientation: Qt.Orientation,
  ) -> None:
    """
    Calls Qt's 'void QAbstractScrollAreaPrivate::replaceScrollBar(QScrollBar
    *scrollBar, Qt::Orientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html#replaceScrollBar

    Parameters
    ----------

    scrollBar : Optional[QScrollBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QAbstractScrollAreaPrivate::replaceScrollBar(QScrollBar
    #      *scrollBar, Qt::Orientation orientation)
    self.uglySide.call(
        'ritual_ZN26QAbstractScrollAreaPrivate16replaceScrollBarEP10QScroll'
        'BarN2Qt11OrientationE',
        self._addressOf(scrollBar), orientation.value,
    )

  def layoutChildren(self) -> None:
    """
    Calls Qt's 'void QAbstractScrollAreaPrivate::layoutChildren()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html#layoutChildren
    """
    #  void QAbstractScrollAreaPrivate::layoutChildren()
    self.uglySide.call(
        'ritual_ZN26QAbstractScrollAreaPrivate14layoutChildrenEv',
    )

  def layoutChildren_helper(self) -> Tuple[bool, bool]:
    """
    Calls Qt's 'void QAbstractScrollAreaPrivate::layoutChildren_helper(bool
    *needHorizontalScrollbar, bool *needVerticalScrollbar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html

    Returns
    -------

    Tuple[bool, bool]
      What Qt left in 'needHorizontalScrollbar' and 'needVerticalScrollbar',
      in that order.
    """
    #  void QAbstractScrollAreaPrivate::layoutChildren_helper(bool
    #      *needHorizontalScrollbar, bool *needVerticalScrollbar)
    needHorizontalScrollbar = ctypes.c_bool()
    needVerticalScrollbar = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN26QAbstractScrollAreaPrivate21layoutChildren_helperEPbS0_',
        ctypes.addressof(needHorizontalScrollbar),
        ctypes.addressof(needVerticalScrollbar),
    )
    return needHorizontalScrollbar.value, needVerticalScrollbar.value

  @overload(Qt.Orientation, Qt.ScrollBarPolicy)
  def scrollBarPolicyChanged(
      self,
      orientation: Qt.Orientation,
      policy: Qt.ScrollBarPolicy,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractScrollAreaPrivate::scrollBarPolicyChanged(Qt::Orientation a0,
    Qt::ScrollBarPolicy a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    policy : Qt.ScrollBarPolicy
      Passed on as its number.
    """
    #  void
    #      QAbstractScrollAreaPrivate::scrollBarPolicyChanged(Qt::Orientation
    #      a0, Qt::ScrollBarPolicy a1)
    ritual = (
        'ritual_ZN26QAbstractScrollAreaPrivate22scrollBarPolicyChangedEN2Qt'
        '11OrientationENS0_15ScrollBarPolicyE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QAbstractScrollAreaPrivate22scrollBarPolicyChange'
          'dEN2Qt11OrientationENS0_15ScrollBarPolicyE')
    self.uglySide.call(ritual, orientation.value, policy.value)

  def _q_showOrHideScrollBars(self) -> None:
    """
    Calls Qt's 'void QAbstractScrollAreaPrivate::_q_showOrHideScrollBars()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html
    """
    #  void QAbstractScrollAreaPrivate::_q_showOrHideScrollBars()
    self.uglySide.call(
        'ritual_ZN26QAbstractScrollAreaPrivate23_q_showOrHideScrollBarsEv',
    )

  @overload(QEvent)
  @overload(NoneType)
  def viewportEvent(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QAbstractScrollAreaPrivate::viewportEvent(QEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareaprivate.html#viewportEvent

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractScrollAreaPrivate::viewportEvent(QEvent *event)
    return self.uglySide.call(
        'ritual_ZN26QAbstractScrollAreaPrivate13viewportEventEP6QEvent',
        self._addressOf(event),
    )

  @staticmethod
  def _q_hslide(*__, **_) -> Never:
    """
    Qt's 'void QAbstractScrollAreaPrivate::_q_hslide(int a0)': leans on
    'QScrollBarPrivate::flash()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractScrollAreaPrivate._q_hslide' has no cute function yet. "
        "Qt's 'void QAbstractScrollAreaPrivate::_q_hslide(int a0)': leans "
        "on 'QScrollBarPrivate::flash()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def _q_vslide(*__, **_) -> Never:
    """
    Qt's 'void QAbstractScrollAreaPrivate::_q_vslide(int a0)': leans on
    'QScrollBarPrivate::flash()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractScrollAreaPrivate._q_vslide' has no cute function yet. "
        "Qt's 'void QAbstractScrollAreaPrivate::_q_vslide(int a0)': leans "
        "on 'QScrollBarPrivate::flash()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def flashScrollBars(*__, **_) -> Never:
    """
    Qt's 'void QAbstractScrollAreaPrivate::flashScrollBars()': leans on
    'QScrollBarPrivate::flash()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractScrollAreaPrivate.flashScrollBars' has no cute function "
        "yet. Qt's 'void QAbstractScrollAreaPrivate::flashScrollBars()': "
        "leans on 'QScrollBarPrivate::flash()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
