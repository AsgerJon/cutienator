"""
QQuickAnchorsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanchors_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickAnchorsPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QQuickAnchors

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QPointF, QRectF, QSizeF
  from . import QQuickAnchorLine, QQuickGeometryChange, QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QQuickAnchorLine = WAIT['QQuickAnchorLine']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QRectF = WAIT['QRectF']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickAnchorsPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickAnchorsPrivate: a plain Python object standing
  in front of one C++ QQuickAnchorsPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuickAnchorsPrivate is
  built on Qt's QObjectPrivate, and has everything that class has. Qt's
  QQuickAnchorsPrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickAnchorsPrivate> as well, which is not
  reflected.

  What exists
  -----------

  Every function of Qt's QQuickAnchorsPrivate that has a ritual and that
  Python can call so far, 27 names in all: 'q_func', 'clearItem',
  'calculateDependency', 'addDepend', 'remDepend', 'isItemComplete',
  'setItemHeight', 'setItemWidth', 'setItemX', 'setItemY', 'setItemPos',
  'setItemSize', 'update', 'updateOnComplete', 'updateMe',
  'itemGeometryChanged', 'anchorPrivate', 'checkHValid', 'checkVValid',
  'checkHAnchorValid', 'checkVAnchorValid', 'calcStretch',
  'updateHorizontalAnchors', 'updateVerticalAnchors', 'fillChanged',
  'centerInChanged', 'get'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickAnchorsPrivate that Python can
  read are attributes, 38 in all: 'leftMargin', 'rightMargin', 'topMargin',
  'bottomMargin', 'margins', 'vCenterOffset', 'hCenterOffset',
  'baselineOffset', 'item', 'fill', 'centerIn', 'leftAnchorItem',
  'rightAnchorItem', 'topAnchorItem', 'bottomAnchorItem',
  'vCenterAnchorItem', 'hCenterAnchorItem', 'baselineAnchorItem',
  'leftAnchorLine', 'leftMarginExplicit', 'rightAnchorLine',
  'rightMarginExplicit', 'topAnchorLine', 'topMarginExplicit',
  'bottomAnchorLine', 'bottomMarginExplicit', 'vCenterAnchorLine',
  'updatingMe', 'hCenterAnchorLine', 'inDestructor', 'baselineAnchorLine',
  'centerAligned', 'usedAnchors', 'componentComplete', 'updatingFill',
  'updatingCenterIn', 'updatingHorizontalAnchor', 'updatingVerticalAnchor';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickAnchors *QQuickAnchorsPrivate::q_func() const': takes
    in Python what 'QQuickAnchors *QQuickAnchorsPrivate::q_func()' takes.

  What has no ritual
  ------------------

  1 of the 30 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQuickAnchorsPrivate is created at the first use, not by
    'QQuickAnchorsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickAnchorsPrivate.
  - Each name of Qt's QQuickAnchorsPrivate that has no cute function yet,
    'isMirrored', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickAnchors)
  @overload(NoneType)
  def get(o: Optional[QQuickAnchors]) -> Optional[QQuickAnchorsPrivate]:
    """
    Calls Qt's 'QQuickAnchorsPrivate *QQuickAnchorsPrivate::get(QQuickAnchors
    *o)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickanchorsprivate.html#get

    Parameters
    ----------

    o : Optional[QQuickAnchors]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickAnchorsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAnchorsPrivate *QQuickAnchorsPrivate::get(QQuickAnchors *o)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickAnchorsPrivate3getEP13QQuickAnchors',
        CuteMixin._addressOf(o),
    )
    return QQuickAnchorsPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickAnchorsPrivate'

  #  What C++ makes a QQuickAnchorsPrivate of, unasked, where a
  #  QQuickAnchorsPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickAnchorsPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuickItem',)

  #  A C++ QQuickAnchorsPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickAnchorsPrivate'

  #  The functions Qt calls itself that QQuickAnchorsPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'itemGeometryChanged': (
          ('_ZN20QQuickAnchorsPrivate19itemGeometryChangedEP10QQuickItem20Q'
           'QuickGeometryChangeRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtQuick:QQuickGeometryChange'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'anchorPrivate': (
          ('_ZN20QQuickAnchorsPrivate13anchorPrivateEv',
           ('address', 'address', 'QtQuick:QQuickAnchorsPrivate'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAnchorsPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  leftMargin = Field()
  rightMargin = Field()
  topMargin = Field()
  bottomMargin = Field()
  margins = Field()
  vCenterOffset = Field()
  hCenterOffset = Field()
  baselineOffset = Field()
  item = Field()
  fill = Field()
  centerIn = Field()
  leftAnchorItem = Field()
  rightAnchorItem = Field()
  topAnchorItem = Field()
  bottomAnchorItem = Field()
  vCenterAnchorItem = Field()
  hCenterAnchorItem = Field()
  baselineAnchorItem = Field()
  leftAnchorLine = Field()
  leftMarginExplicit = Field()
  rightAnchorLine = Field()
  rightMarginExplicit = Field()
  topAnchorLine = Field()
  topMarginExplicit = Field()
  bottomAnchorLine = Field()
  bottomMarginExplicit = Field()
  vCenterAnchorLine = Field()
  updatingMe = Field()
  hCenterAnchorLine = Field()
  inDestructor = Field()
  baselineAnchorLine = Field()
  centerAligned = Field()
  usedAnchors = Field()
  componentComplete = Field()
  updatingFill = Field()
  updatingCenterIn = Field()
  updatingHorizontalAnchor = Field()
  updatingVerticalAnchor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @leftMargin.GET
  def _getLeftMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnchorsPrivate::leftMargin'.
    """
    #  reads the data member qreal QQuickAnchorsPrivate::leftMargin
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate10leftMargin',
    )

  @rightMargin.GET
  def _getRightMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnchorsPrivate::rightMargin'.
    """
    #  reads the data member qreal QQuickAnchorsPrivate::rightMargin
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate11rightMargin',
    )

  @topMargin.GET
  def _getTopMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnchorsPrivate::topMargin'.
    """
    #  reads the data member qreal QQuickAnchorsPrivate::topMargin
    return self.uglySide.call('ritual_get_20QQuickAnchorsPrivate9topMargin')

  @bottomMargin.GET
  def _getBottomMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnchorsPrivate::bottomMargin'.
    """
    #  reads the data member qreal QQuickAnchorsPrivate::bottomMargin
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate12bottomMargin',
    )

  @margins.GET
  def _getMargins(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnchorsPrivate::margins'.
    """
    #  reads the data member qreal QQuickAnchorsPrivate::margins
    return self.uglySide.call('ritual_get_20QQuickAnchorsPrivate7margins')

  @vCenterOffset.GET
  def _getVCenterOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnchorsPrivate::vCenterOffset'.
    """
    #  reads the data member qreal QQuickAnchorsPrivate::vCenterOffset
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate13vCenterOffset',
    )

  @hCenterOffset.GET
  def _getHCenterOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnchorsPrivate::hCenterOffset'.
    """
    #  reads the data member qreal QQuickAnchorsPrivate::hCenterOffset
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate13hCenterOffset',
    )

  @baselineOffset.GET
  def _getBaselineOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnchorsPrivate::baselineOffset'.
    """
    #  reads the data member qreal QQuickAnchorsPrivate::baselineOffset
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate14baselineOffset',
    )

  @item.GET
  def _getItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickAnchorsPrivate::item'.
    """
    #  reads the data member QQuickItem * QQuickAnchorsPrivate::item
    address = self.uglySide.call('ritual_get_20QQuickAnchorsPrivate4item')
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @fill.GET
  def _getFill(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickAnchorsPrivate::fill'.
    """
    #  reads the data member QQuickItem * QQuickAnchorsPrivate::fill
    address = self.uglySide.call('ritual_get_20QQuickAnchorsPrivate4fill')
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @centerIn.GET
  def _getCenterIn(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickAnchorsPrivate::centerIn'.
    """
    #  reads the data member QQuickItem * QQuickAnchorsPrivate::centerIn
    address = self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate8centerIn',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @leftAnchorItem.GET
  def _getLeftAnchorItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::leftAnchorItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickAnchorsPrivate::leftAnchorItem
    address = self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate14leftAnchorItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @rightAnchorItem.GET
  def _getRightAnchorItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::rightAnchorItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickAnchorsPrivate::rightAnchorItem
    address = self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate15rightAnchorItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @topAnchorItem.GET
  def _getTopAnchorItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::topAnchorItem'.
    """
    #  reads the data member QQuickItem * QQuickAnchorsPrivate::topAnchorItem
    address = self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate13topAnchorItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @bottomAnchorItem.GET
  def _getBottomAnchorItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::bottomAnchorItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickAnchorsPrivate::bottomAnchorItem
    address = self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate16bottomAnchorItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @vCenterAnchorItem.GET
  def _getVCenterAnchorItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::vCenterAnchorItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickAnchorsPrivate::vCenterAnchorItem
    address = self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate17vCenterAnchorItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @hCenterAnchorItem.GET
  def _getHCenterAnchorItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::hCenterAnchorItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickAnchorsPrivate::hCenterAnchorItem
    address = self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate17hCenterAnchorItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @baselineAnchorItem.GET
  def _getBaselineAnchorItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::baselineAnchorItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickAnchorsPrivate::baselineAnchorItem
    address = self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate18baselineAnchorItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @leftAnchorLine.GET
  def _getLeftAnchorLine(self) -> QQuickAnchors.Anchor:
    """
    Reads Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::leftAnchorLine'.
    """
    #  reads the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::leftAnchorLine
    return QQuickAnchors.Anchor(self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate14leftAnchorLine',
    ))

  @leftMarginExplicit.GET
  def _getLeftMarginExplicit(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnchorsPrivate::leftMarginExplicit'.
    """
    #  reads the data member uint QQuickAnchorsPrivate::leftMarginExplicit
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate18leftMarginExplicit',
    )

  @rightAnchorLine.GET
  def _getRightAnchorLine(self) -> QQuickAnchors.Anchor:
    """
    Reads Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::rightAnchorLine'.
    """
    #  reads the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::rightAnchorLine
    return QQuickAnchors.Anchor(self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate15rightAnchorLine',
    ))

  @rightMarginExplicit.GET
  def _getRightMarginExplicit(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnchorsPrivate::rightMarginExplicit'.
    """
    #  reads the data member uint QQuickAnchorsPrivate::rightMarginExplicit
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate19rightMarginExplicit',
    )

  @topAnchorLine.GET
  def _getTopAnchorLine(self) -> QQuickAnchors.Anchor:
    """
    Reads Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::topAnchorLine'.
    """
    #  reads the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::topAnchorLine
    return QQuickAnchors.Anchor(self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate13topAnchorLine',
    ))

  @topMarginExplicit.GET
  def _getTopMarginExplicit(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnchorsPrivate::topMarginExplicit'.
    """
    #  reads the data member uint QQuickAnchorsPrivate::topMarginExplicit
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate17topMarginExplicit',
    )

  @bottomAnchorLine.GET
  def _getBottomAnchorLine(self) -> QQuickAnchors.Anchor:
    """
    Reads Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::bottomAnchorLine'.
    """
    #  reads the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::bottomAnchorLine
    return QQuickAnchors.Anchor(self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate16bottomAnchorLine',
    ))

  @bottomMarginExplicit.GET
  def _getBottomMarginExplicit(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnchorsPrivate::bottomMarginExplicit'.
    """
    #  reads the data member uint QQuickAnchorsPrivate::bottomMarginExplicit
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate20bottomMarginExplicit',
    )

  @vCenterAnchorLine.GET
  def _getVCenterAnchorLine(self) -> QQuickAnchors.Anchor:
    """
    Reads Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::vCenterAnchorLine'.
    """
    #  reads the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::vCenterAnchorLine
    return QQuickAnchors.Anchor(self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate17vCenterAnchorLine',
    ))

  @updatingMe.GET
  def _getUpdatingMe(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnchorsPrivate::updatingMe'.
    """
    #  reads the data member uint QQuickAnchorsPrivate::updatingMe
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate10updatingMe',
    )

  @hCenterAnchorLine.GET
  def _getHCenterAnchorLine(self) -> QQuickAnchors.Anchor:
    """
    Reads Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::hCenterAnchorLine'.
    """
    #  reads the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::hCenterAnchorLine
    return QQuickAnchors.Anchor(self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate17hCenterAnchorLine',
    ))

  @inDestructor.GET
  def _getInDestructor(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnchorsPrivate::inDestructor'.
    """
    #  reads the data member uint QQuickAnchorsPrivate::inDestructor
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate12inDestructor',
    )

  @baselineAnchorLine.GET
  def _getBaselineAnchorLine(self) -> QQuickAnchors.Anchor:
    """
    Reads Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::baselineAnchorLine'.
    """
    #  reads the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::baselineAnchorLine
    return QQuickAnchors.Anchor(self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate18baselineAnchorLine',
    ))

  @centerAligned.GET
  def _getCenterAligned(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnchorsPrivate::centerAligned'.
    """
    #  reads the data member uint QQuickAnchorsPrivate::centerAligned
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate13centerAligned',
    )

  @usedAnchors.GET
  def _getUsedAnchors(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnchorsPrivate::usedAnchors'.
    """
    #  reads the data member uint QQuickAnchorsPrivate::usedAnchors
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate11usedAnchors',
    )

  @componentComplete.GET
  def _getComponentComplete(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnchorsPrivate::componentComplete'.
    """
    #  reads the data member uint QQuickAnchorsPrivate::componentComplete
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate17componentComplete',
    )

  @updatingFill.GET
  def _getUpdatingFill(self) -> int:
    """
    Reads Qt's data member 'qint8 QQuickAnchorsPrivate::updatingFill'.
    """
    #  reads the data member qint8 QQuickAnchorsPrivate::updatingFill
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate12updatingFill',
    )

  @updatingCenterIn.GET
  def _getUpdatingCenterIn(self) -> int:
    """
    Reads Qt's data member 'qint8 QQuickAnchorsPrivate::updatingCenterIn'.
    """
    #  reads the data member qint8 QQuickAnchorsPrivate::updatingCenterIn
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate16updatingCenterIn',
    )

  @updatingHorizontalAnchor.GET
  def _getUpdatingHorizontalAnchor(self) -> int:
    """
    Reads Qt's data member 'qint8
    QQuickAnchorsPrivate::updatingHorizontalAnchor'.
    """
    #  reads the data member qint8
    #      QQuickAnchorsPrivate::updatingHorizontalAnchor
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate24updatingHorizontalAnchor',
    )

  @updatingVerticalAnchor.GET
  def _getUpdatingVerticalAnchor(self) -> int:
    """
    Reads Qt's data member 'qint8
    QQuickAnchorsPrivate::updatingVerticalAnchor'.
    """
    #  reads the data member qint8
    #      QQuickAnchorsPrivate::updatingVerticalAnchor
    return self.uglySide.call(
        'ritual_get_20QQuickAnchorsPrivate22updatingVerticalAnchor',
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def calculateDependency(
      self,
      controlItem: Optional[QQuickItem],
  ) -> QQuickGeometryChange:
    """
    Calls Qt's 'QQuickGeometryChange
    QQuickAnchorsPrivate::calculateDependency(QQuickItem *a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#calculateDependency

    Parameters
    ----------

    controlItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickGeometryChange
      A new cute QQuickGeometryChange around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickGeometryChange
    #      QQuickAnchorsPrivate::calculateDependency(QQuickItem *a0) const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickAnchorsPrivate19calculateDependencyEP10QQuickIte'
        'm',
        self._addressOf(controlItem),
    )
    from . import QQuickGeometryChange
    return QQuickGeometryChange._cuteOwning(address)

  def isItemComplete(self) -> bool:
    """
    Calls Qt's 'bool QQuickAnchorsPrivate::isItemComplete() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#isItemComplete
    """
    #  bool QQuickAnchorsPrivate::isItemComplete() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickAnchorsPrivate14isItemCompleteEv',
    )

  def checkHValid(self) -> bool:
    """
    Calls Qt's 'bool QQuickAnchorsPrivate::checkHValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#checkHValid
    """
    #  bool QQuickAnchorsPrivate::checkHValid() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickAnchorsPrivate11checkHValidEv',
    )

  def checkVValid(self) -> bool:
    """
    Calls Qt's 'bool QQuickAnchorsPrivate::checkVValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#checkVValid
    """
    #  bool QQuickAnchorsPrivate::checkVValid() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickAnchorsPrivate11checkVValidEv',
    )

  @overload(QQuickAnchorLine)
  def checkHAnchorValid(self, anchor: QQuickAnchorLine) -> bool:
    """
    Calls Qt's 'bool QQuickAnchorsPrivate::checkHAnchorValid(QQuickAnchorLine
    anchor) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#checkHAnchorValid

    Parameters
    ----------

    anchor : QQuickAnchorLine
      Passed on as a value: Qt reads the C++ QQuickAnchorLine, which stays
      Python's own.
    """
    #  bool QQuickAnchorsPrivate::checkHAnchorValid(QQuickAnchorLine anchor)
    #      const
    return self.uglySide.call(
        'ritual_ZNK20QQuickAnchorsPrivate17checkHAnchorValidE16QQuickAnchor'
        'Line',
        self._valueOf(anchor),
    )

  @overload(QQuickAnchorLine)
  def checkVAnchorValid(self, anchor: QQuickAnchorLine) -> bool:
    """
    Calls Qt's 'bool QQuickAnchorsPrivate::checkVAnchorValid(QQuickAnchorLine
    anchor) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#checkVAnchorValid

    Parameters
    ----------

    anchor : QQuickAnchorLine
      Passed on as a value: Qt reads the C++ QQuickAnchorLine, which stays
      Python's own.
    """
    #  bool QQuickAnchorsPrivate::checkVAnchorValid(QQuickAnchorLine anchor)
    #      const
    return self.uglySide.call(
        'ritual_ZNK20QQuickAnchorsPrivate17checkVAnchorValidE16QQuickAnchor'
        'Line',
        self._valueOf(anchor),
    )

  @overload(
      QQuickItem, QQuickAnchors.Anchor, QQuickItem, QQuickAnchors.Anchor,
      float, float, QQuickAnchors.Anchor, float,
  )
  @overload(
      QQuickItem, QQuickAnchors.Anchor, NoneType, QQuickAnchors.Anchor,
      float, float, QQuickAnchors.Anchor, float,
  )
  @overload(
      NoneType, QQuickAnchors.Anchor, QQuickItem, QQuickAnchors.Anchor,
      float, float, QQuickAnchors.Anchor, float,
  )
  @overload(
      NoneType, QQuickAnchors.Anchor, NoneType, QQuickAnchors.Anchor, float,
      float, QQuickAnchors.Anchor, float,
  )
  def calcStretch(
      self,
      edge1Item: Optional[QQuickItem],
      edge1Line: QQuickAnchors.Anchor,
      edge2Item: Optional[QQuickItem],
      edge2Line: QQuickAnchors.Anchor,
      offset1: float,
      offset2: float,
      line: QQuickAnchors.Anchor,
      stretch: float,
  ) -> Tuple[bool, float]:
    """
    Calls Qt's 'bool QQuickAnchorsPrivate::calcStretch(QQuickItem *edge1Item,
    QQuickAnchors::Anchor edge1Line, QQuickItem *edge2Item,
    QQuickAnchors::Anchor edge2Line, qreal offset1, qreal offset2,
    QQuickAnchors::Anchor line, qreal &stretch) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#calcStretch

    Parameters
    ----------

    edge1Item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    edge1Line : QQuickAnchors.Anchor
      Passed on as its number.

    edge2Item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    edge2Line : QQuickAnchors.Anchor
      Passed on as its number.

    offset1 : float
      Passed on as it is.

    offset2 : float
      Passed on as it is.

    line : QQuickAnchors.Anchor
      Passed on as its number.

    stretch : float
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[bool, float]
      What Qt gave back. Then what Qt left in 'stretch'.
    """
    #  bool QQuickAnchorsPrivate::calcStretch(QQuickItem *edge1Item,
    #      QQuickAnchors::Anchor edge1Line, QQuickItem *edge2Item,
    #      QQuickAnchors::Anchor edge2Line, qreal offset1, qreal offset2,
    #      QQuickAnchors::Anchor line, qreal &stretch) const
    stretch = ctypes.c_double(stretch)
    given = self.uglySide.call(
        'ritual_ZNK20QQuickAnchorsPrivate11calcStretchEP10QQuickItemN13QQui'
        'ckAnchors6AnchorES1_S3_ddS3_Rd',
        self._addressOf(edge1Item), edge1Line.value,
        self._addressOf(edge2Item), edge2Line.value, offset1, offset2,
        line.value, ctypes.addressof(stretch),
    )
    return given, stretch.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @leftMargin.SET
  def _setLeftMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnchorsPrivate::leftMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('leftMargin', value, int, float)
    #  writes the data member qreal QQuickAnchorsPrivate::leftMargin
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate10leftMargin', value,
    )

  @rightMargin.SET
  def _setRightMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnchorsPrivate::rightMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rightMargin', value, int, float)
    #  writes the data member qreal QQuickAnchorsPrivate::rightMargin
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate11rightMargin', value,
    )

  @topMargin.SET
  def _setTopMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnchorsPrivate::topMargin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('topMargin', value, int, float)
    #  writes the data member qreal QQuickAnchorsPrivate::topMargin
    self.uglySide.call('ritual_set_20QQuickAnchorsPrivate9topMargin', value)

  @bottomMargin.SET
  def _setBottomMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnchorsPrivate::bottomMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('bottomMargin', value, int, float)
    #  writes the data member qreal QQuickAnchorsPrivate::bottomMargin
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate12bottomMargin', value,
    )

  @margins.SET
  def _setMargins(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnchorsPrivate::margins'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('margins', value, int, float)
    #  writes the data member qreal QQuickAnchorsPrivate::margins
    self.uglySide.call('ritual_set_20QQuickAnchorsPrivate7margins', value)

  @vCenterOffset.SET
  def _setVCenterOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnchorsPrivate::vCenterOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vCenterOffset', value, int, float)
    #  writes the data member qreal QQuickAnchorsPrivate::vCenterOffset
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate13vCenterOffset', value,
    )

  @hCenterOffset.SET
  def _setHCenterOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnchorsPrivate::hCenterOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('hCenterOffset', value, int, float)
    #  writes the data member qreal QQuickAnchorsPrivate::hCenterOffset
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate13hCenterOffset', value,
    )

  @baselineOffset.SET
  def _setBaselineOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnchorsPrivate::baselineOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('baselineOffset', value, int, float)
    #  writes the data member qreal QQuickAnchorsPrivate::baselineOffset
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate14baselineOffset', value,
    )

  @item.SET
  def _setItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickAnchorsPrivate::item'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('item', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickAnchorsPrivate::item
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate4item', self._addressOf(value),
    )

  @fill.SET
  def _setFill(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickAnchorsPrivate::fill'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('fill', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickAnchorsPrivate::fill
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate4fill', self._addressOf(value),
    )

  @centerIn.SET
  def _setCenterIn(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickAnchorsPrivate::centerIn'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('centerIn', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickAnchorsPrivate::centerIn
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate8centerIn', self._addressOf(value),
    )

  @leftAnchorItem.SET
  def _setLeftAnchorItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::leftAnchorItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('leftAnchorItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickAnchorsPrivate::leftAnchorItem
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate14leftAnchorItem',
        self._addressOf(value),
    )

  @rightAnchorItem.SET
  def _setRightAnchorItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::rightAnchorItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('rightAnchorItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickAnchorsPrivate::rightAnchorItem
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate15rightAnchorItem',
        self._addressOf(value),
    )

  @topAnchorItem.SET
  def _setTopAnchorItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::topAnchorItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('topAnchorItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickAnchorsPrivate::topAnchorItem
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate13topAnchorItem',
        self._addressOf(value),
    )

  @bottomAnchorItem.SET
  def _setBottomAnchorItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::bottomAnchorItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('bottomAnchorItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickAnchorsPrivate::bottomAnchorItem
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate16bottomAnchorItem',
        self._addressOf(value),
    )

  @vCenterAnchorItem.SET
  def _setVCenterAnchorItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::vCenterAnchorItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('vCenterAnchorItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickAnchorsPrivate::vCenterAnchorItem
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate17vCenterAnchorItem',
        self._addressOf(value),
    )

  @hCenterAnchorItem.SET
  def _setHCenterAnchorItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::hCenterAnchorItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('hCenterAnchorItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickAnchorsPrivate::hCenterAnchorItem
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate17hCenterAnchorItem',
        self._addressOf(value),
    )

  @baselineAnchorItem.SET
  def _setBaselineAnchorItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickAnchorsPrivate::baselineAnchorItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('baselineAnchorItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickAnchorsPrivate::baselineAnchorItem
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate18baselineAnchorItem',
        self._addressOf(value),
    )

  @leftAnchorLine.SET
  def _setLeftAnchorLine(self, value: QQuickAnchors.Anchor) -> None:
    """
    Writes Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::leftAnchorLine'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnchors.Anchor):
      raise TypeException('leftAnchorLine', value, QQuickAnchors.Anchor)
    #  writes the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::leftAnchorLine
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate14leftAnchorLine', value.value,
    )

  @leftMarginExplicit.SET
  def _setLeftMarginExplicit(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickAnchorsPrivate::leftMarginExplicit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('leftMarginExplicit', value, int)
    #  writes the data member uint QQuickAnchorsPrivate::leftMarginExplicit
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate18leftMarginExplicit', value,
    )

  @rightAnchorLine.SET
  def _setRightAnchorLine(self, value: QQuickAnchors.Anchor) -> None:
    """
    Writes Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::rightAnchorLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnchors.Anchor):
      raise TypeException('rightAnchorLine', value, QQuickAnchors.Anchor)
    #  writes the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::rightAnchorLine
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate15rightAnchorLine', value.value,
    )

  @rightMarginExplicit.SET
  def _setRightMarginExplicit(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickAnchorsPrivate::rightMarginExplicit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rightMarginExplicit', value, int)
    #  writes the data member uint QQuickAnchorsPrivate::rightMarginExplicit
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate19rightMarginExplicit', value,
    )

  @topAnchorLine.SET
  def _setTopAnchorLine(self, value: QQuickAnchors.Anchor) -> None:
    """
    Writes Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::topAnchorLine'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnchors.Anchor):
      raise TypeException('topAnchorLine', value, QQuickAnchors.Anchor)
    #  writes the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::topAnchorLine
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate13topAnchorLine', value.value,
    )

  @topMarginExplicit.SET
  def _setTopMarginExplicit(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickAnchorsPrivate::topMarginExplicit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('topMarginExplicit', value, int)
    #  writes the data member uint QQuickAnchorsPrivate::topMarginExplicit
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate17topMarginExplicit', value,
    )

  @bottomAnchorLine.SET
  def _setBottomAnchorLine(self, value: QQuickAnchors.Anchor) -> None:
    """
    Writes Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::bottomAnchorLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnchors.Anchor):
      raise TypeException('bottomAnchorLine', value, QQuickAnchors.Anchor)
    #  writes the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::bottomAnchorLine
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate16bottomAnchorLine', value.value,
    )

  @bottomMarginExplicit.SET
  def _setBottomMarginExplicit(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QQuickAnchorsPrivate::bottomMarginExplicit'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bottomMarginExplicit', value, int)
    #  writes the data member uint QQuickAnchorsPrivate::bottomMarginExplicit
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate20bottomMarginExplicit', value,
    )

  @vCenterAnchorLine.SET
  def _setVCenterAnchorLine(self, value: QQuickAnchors.Anchor) -> None:
    """
    Writes Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::vCenterAnchorLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnchors.Anchor):
      raise TypeException('vCenterAnchorLine', value, QQuickAnchors.Anchor)
    #  writes the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::vCenterAnchorLine
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate17vCenterAnchorLine', value.value,
    )

  @updatingMe.SET
  def _setUpdatingMe(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickAnchorsPrivate::updatingMe'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updatingMe', value, int)
    #  writes the data member uint QQuickAnchorsPrivate::updatingMe
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate10updatingMe', value,
    )

  @hCenterAnchorLine.SET
  def _setHCenterAnchorLine(self, value: QQuickAnchors.Anchor) -> None:
    """
    Writes Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::hCenterAnchorLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnchors.Anchor):
      raise TypeException('hCenterAnchorLine', value, QQuickAnchors.Anchor)
    #  writes the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::hCenterAnchorLine
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate17hCenterAnchorLine', value.value,
    )

  @inDestructor.SET
  def _setInDestructor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickAnchorsPrivate::inDestructor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inDestructor', value, int)
    #  writes the data member uint QQuickAnchorsPrivate::inDestructor
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate12inDestructor', value,
    )

  @baselineAnchorLine.SET
  def _setBaselineAnchorLine(self, value: QQuickAnchors.Anchor) -> None:
    """
    Writes Qt's data member 'QQuickAnchors::Anchor
    QQuickAnchorsPrivate::baselineAnchorLine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnchors.Anchor):
      raise TypeException('baselineAnchorLine', value, QQuickAnchors.Anchor)
    #  writes the data member QQuickAnchors::Anchor
    #      QQuickAnchorsPrivate::baselineAnchorLine
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate18baselineAnchorLine', value.value,
    )

  @centerAligned.SET
  def _setCenterAligned(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickAnchorsPrivate::centerAligned'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('centerAligned', value, int)
    #  writes the data member uint QQuickAnchorsPrivate::centerAligned
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate13centerAligned', value,
    )

  @usedAnchors.SET
  def _setUsedAnchors(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickAnchorsPrivate::usedAnchors'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('usedAnchors', value, int)
    #  writes the data member uint QQuickAnchorsPrivate::usedAnchors
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate11usedAnchors', value,
    )

  @componentComplete.SET
  def _setComponentComplete(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickAnchorsPrivate::componentComplete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('componentComplete', value, int)
    #  writes the data member uint QQuickAnchorsPrivate::componentComplete
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate17componentComplete', value,
    )

  @updatingFill.SET
  def _setUpdatingFill(self, value: int) -> None:
    """
    Writes Qt's data member 'qint8 QQuickAnchorsPrivate::updatingFill'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updatingFill', value, int)
    #  writes the data member qint8 QQuickAnchorsPrivate::updatingFill
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate12updatingFill', value,
    )

  @updatingCenterIn.SET
  def _setUpdatingCenterIn(self, value: int) -> None:
    """
    Writes Qt's data member 'qint8 QQuickAnchorsPrivate::updatingCenterIn'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updatingCenterIn', value, int)
    #  writes the data member qint8 QQuickAnchorsPrivate::updatingCenterIn
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate16updatingCenterIn', value,
    )

  @updatingHorizontalAnchor.SET
  def _setUpdatingHorizontalAnchor(self, value: int) -> None:
    """
    Writes Qt's data member 'qint8
    QQuickAnchorsPrivate::updatingHorizontalAnchor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updatingHorizontalAnchor', value, int)
    #  writes the data member qint8
    #      QQuickAnchorsPrivate::updatingHorizontalAnchor
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate24updatingHorizontalAnchor', value,
    )

  @updatingVerticalAnchor.SET
  def _setUpdatingVerticalAnchor(self, value: int) -> None:
    """
    Writes Qt's data member 'qint8
    QQuickAnchorsPrivate::updatingVerticalAnchor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updatingVerticalAnchor', value, int)
    #  writes the data member qint8
    #      QQuickAnchorsPrivate::updatingVerticalAnchor
    self.uglySide.call(
        'ritual_set_20QQuickAnchorsPrivate22updatingVerticalAnchor', value,
    )

  @overload(float)
  def setItemHeight(self, v: float) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::setItemHeight(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#setItemHeight

    Parameters
    ----------

    v : float
      Passed on as it is.
    """
    #  void QQuickAnchorsPrivate::setItemHeight(qreal a0)
    self.uglySide.call('ritual_ZN20QQuickAnchorsPrivate13setItemHeightEd', v)

  @overload(float)
  def setItemWidth(self, v: float) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::setItemWidth(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#setItemWidth

    Parameters
    ----------

    v : float
      Passed on as it is.
    """
    #  void QQuickAnchorsPrivate::setItemWidth(qreal a0)
    self.uglySide.call('ritual_ZN20QQuickAnchorsPrivate12setItemWidthEd', v)

  @overload(float)
  def setItemX(self, v: float) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::setItemX(qreal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickanchorsprivate.html#setItemX

    Parameters
    ----------

    v : float
      Passed on as it is.
    """
    #  void QQuickAnchorsPrivate::setItemX(qreal a0)
    self.uglySide.call('ritual_ZN20QQuickAnchorsPrivate8setItemXEd', v)

  @overload(float)
  def setItemY(self, v: float) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::setItemY(qreal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickanchorsprivate.html#setItemY

    Parameters
    ----------

    v : float
      Passed on as it is.
    """
    #  void QQuickAnchorsPrivate::setItemY(qreal a0)
    self.uglySide.call('ritual_ZN20QQuickAnchorsPrivate8setItemYEd', v)

  @overload(QPointF)
  def setItemPos(self, v: QPointF) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::setItemPos(const QPointF &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#setItemPos

    Parameters
    ----------

    v : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QQuickAnchorsPrivate::setItemPos(const QPointF &a0)
    self.uglySide.call(
        'ritual_ZN20QQuickAnchorsPrivate10setItemPosERK7QPointF',
        self._valueOf(v, 'QPointF'),
    )

  @overload(QSizeF)
  def setItemSize(self, v: QSizeF) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::setItemSize(const QSizeF &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#setItemSize

    Parameters
    ----------

    v : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QQuickAnchorsPrivate::setItemSize(const QSizeF &a0)
    self.uglySide.call(
        'ritual_ZN20QQuickAnchorsPrivate11setItemSizeERK6QSizeF',
        self._valueOf(v),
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

  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, i: Optional[QQuickItem]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickAnchorsPrivate::QQuickAnchorsPrivate(QQuickItem *i)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#QQuickAnchorsPrivate

    Parameters
    ----------

    i : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickAnchorsPrivate::QQuickAnchorsPrivate(QQuickItem *i)
    self._noteCreation(QQuickAnchorsPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickAnchorsPrivateC1EP10QQuickItem',
        self._addressOf(i),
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

  def q_func(self) -> Optional[QQuickAnchors]:
    """
    Calls Qt's 'QQuickAnchors *QQuickAnchorsPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickanchorsprivate.html#q_func

    Returns
    -------

    Optional[QQuickAnchors]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAnchors *QQuickAnchorsPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QQuickAnchorsPrivate6q_funcEv')
    return QQuickAnchors._cuteAt(address)

  @overload(QQuickItem)
  @overload(NoneType)
  def clearItem(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::clearItem(QQuickItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#clearItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAnchorsPrivate::clearItem(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN20QQuickAnchorsPrivate9clearItemEP10QQuickItem',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def addDepend(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::addDepend(QQuickItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#addDepend

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAnchorsPrivate::addDepend(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN20QQuickAnchorsPrivate9addDependEP10QQuickItem',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def remDepend(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::remDepend(QQuickItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#remDepend

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAnchorsPrivate::remDepend(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN20QQuickAnchorsPrivate9remDependEP10QQuickItem',
        self._addressOf(item),
    )

  def update(self) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickanchorsprivate.html#update
    """
    #  void QQuickAnchorsPrivate::update()
    self.uglySide.call('ritual_ZN20QQuickAnchorsPrivate6updateEv')

  def updateOnComplete(self) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::updateOnComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#updateOnComplete
    """
    #  void QQuickAnchorsPrivate::updateOnComplete()
    self.uglySide.call('ritual_ZN20QQuickAnchorsPrivate16updateOnCompleteEv')

  def updateMe(self) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::updateMe()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickanchorsprivate.html#updateMe
    """
    #  void QQuickAnchorsPrivate::updateMe()
    self.uglySide.call('ritual_ZN20QQuickAnchorsPrivate8updateMeEv')

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      a0: Optional[QQuickItem],
      change: QQuickGeometryChange,
      a2: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::itemGeometryChanged(QQuickItem
    *a0, QQuickGeometryChange a1, const QRectF &a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#itemGeometryChanged

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    a2 : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickAnchorsPrivate::itemGeometryChanged(QQuickItem *a0,
    #      QQuickGeometryChange a1, const QRectF &a2)
    ritual = (
        'ritual_ZN20QQuickAnchorsPrivate19itemGeometryChangedEP10QQuickItem'
        '20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickAnchorsPrivate19itemGeometryChangedEP10QQui'
          'ckItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(a0), self._valueOf(change), self._valueOf(a2),
    )

  def anchorPrivate(self) -> Optional[QQuickAnchorsPrivate]:
    """
    Calls Qt's 'QQuickAnchorsPrivate *QQuickAnchorsPrivate::anchorPrivate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#anchorPrivate

    Returns
    -------

    Optional[QQuickAnchorsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAnchorsPrivate *QQuickAnchorsPrivate::anchorPrivate()
    ritual = 'ritual_ZN20QQuickAnchorsPrivate13anchorPrivateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuickAnchorsPrivate13anchorPrivateEv'
    address = self.uglySide.call(ritual)
    return QQuickAnchorsPrivate._cuteAt(address)

  def updateHorizontalAnchors(self) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::updateHorizontalAnchors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#updateHorizontalAnchors
    """
    #  void QQuickAnchorsPrivate::updateHorizontalAnchors()
    self.uglySide.call(
        'ritual_ZN20QQuickAnchorsPrivate23updateHorizontalAnchorsEv',
    )

  def updateVerticalAnchors(self) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::updateVerticalAnchors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#updateVerticalAnchors
    """
    #  void QQuickAnchorsPrivate::updateVerticalAnchors()
    self.uglySide.call(
        'ritual_ZN20QQuickAnchorsPrivate21updateVerticalAnchorsEv',
    )

  def fillChanged(self) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::fillChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#fillChanged
    """
    #  void QQuickAnchorsPrivate::fillChanged()
    self.uglySide.call('ritual_ZN20QQuickAnchorsPrivate11fillChangedEv')

  def centerInChanged(self) -> None:
    """
    Calls Qt's 'void QQuickAnchorsPrivate::centerInChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchorsprivate.html#centerInChanged
    """
    #  void QQuickAnchorsPrivate::centerInChanged()
    self.uglySide.call('ritual_ZN20QQuickAnchorsPrivate15centerInChangedEv')

  @staticmethod
  def isMirrored(*__, **_) -> Never:
    """
    Qt's 'bool QQuickAnchorsPrivate::isMirrored() const': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQuickAnchorsPrivate.isMirrored' has no cute function yet. Qt's "
        "'bool QQuickAnchorsPrivate::isMirrored() const': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")
