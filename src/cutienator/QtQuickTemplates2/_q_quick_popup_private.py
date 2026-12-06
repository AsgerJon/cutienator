"""
QQuickPopupPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickpopup_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickPopupPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObjectPrivate
from ..QtGui import QNativeInterface
from . import QQuickPopup

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMarginsF, QPointF
  from ..QtGui import QEventPoint, QHoverEvent, QMouseEvent, QPalette
  from ..QtGui import QTouchEvent
  from ..QtQml import QQmlComponent
  from ..QtQuick import QQuickItem, QQuickWindow
  from . import QQuickPopupAnchors, QQuickPopupPositioner
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventPoint = WAIT['QEventPoint']
  QHoverEvent = WAIT['QHoverEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QPalette = WAIT['QPalette']
  QPointF = WAIT['QPointF']
  QQmlComponent = WAIT['QQmlComponent']
  QQuickItem = WAIT['QQuickItem']
  QQuickWindow = WAIT['QQuickWindow']
  QTouchEvent = WAIT['QTouchEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPopupPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickPopupPrivate: a plain Python object standing in
  front of one C++ QQuickPopupPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuickPopupPrivate is
  built on Qt's QObjectPrivate, and has everything that class has. Qt's
  QQuickPopupPrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickPopupPrivate> as well, which is not
  reflected. Qt's QQuickPopupPrivate is built on Qt's
  QQuickPaletteProviderPrivateBase<QQuickPopup, QQuickPopupPrivate> as well,
  which is not reflected.

  What exists
  -----------

  Every function of Qt's QQuickPopupPrivate that has a ritual and that Python
  can call so far, 49 names in all: 'q_func', 'get', 'init', 'closeOrReject',
  'tryClose', 'contains', 'acceptTouch', 'blockInput', 'handlePress',
  'handleMove', 'handleRelease', 'handleReleaseWithoutGrab', 'handleUngrab',
  'handleMouseEvent', 'handleHoverEvent', 'handleTouchEvent', 'windowInsets',
  'windowInsetsTopLeft', 'setEffectivePosFromWindowPos', 'reposition',
  'usePopupWindow', 'adjustPopupItemParentAndWindow', 'createOverlay',
  'createDimmer', 'destroyDimmer', 'toggleOverlay', 'updateContentPalettes',
  'resolvedPopupType', 'showDimmer', 'hideDimmer', 'resizeDimmer',
  'prepareEnterTransition', 'prepareExitTransition',
  'finalizeEnterTransition', 'finalizeExitTransition', 'opened',
  'popupWindowFlags', 'setPopupWindowFlags', 'getMargins', 'setTopMargin',
  'setLeftMargin', 'setRightMargin', 'setBottomMargin', 'getAnchors',
  'getPositioner', 'setWindow', 'itemDestroyed', 'defaultPalette',
  'updateChildrenPalettes'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickPopupPrivate that Python can
  read are attributes, 61 in all: 'focus', 'modal', 'dim', 'hasDim',
  'visible', 'complete', 'positioning', 'hasWidth', 'hasHeight',
  'hasTopMargin', 'hasLeftMargin', 'hasRightMargin', 'hasBottomMargin',
  'hasZ', 'allowVerticalFlip', 'allowHorizontalFlip', 'allowVerticalMove',
  'allowHorizontalMove', 'allowVerticalResize', 'allowHorizontalResize',
  'hadActiveFocusBeforeExitTransition', 'interactive', 'hasClosePolicy',
  'outsidePressed', 'outsideParentPressed', 'inDestructor',
  'relaxEdgeConstraint', 'popupWindowDirty', 'lastActiveFocusItem',
  'touchId', 'x', 'y', 'effectivePos', 'margins', 'topMargin', 'leftMargin',
  'rightMargin', 'bottomMargin', 'pressPoint', 'transitionState',
  'closePolicy', 'parentItem', 'dimmer', 'window', 'enter', 'exit',
  'popupItem', 'popupWindow', 'positioner', 'enterActions', 'exitActions',
  'anchors', 'explicitDimmerOpacity', 'prevOpacity', 'prevScale', 'title',
  'popupType', 'popupWndModality', 'windowFlags', 'extendedWindowType',
  'wmWindowType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickPopup *QQuickPopupPrivate::q_func() const': takes in
    Python what 'QQuickPopup *QQuickPopupPrivate::q_func()' takes.
  - Qt's 'QQmlListProperty<QObject> QQuickPopupPrivate::contentData()': gives
    a type Python has no way to take yet.
  - Qt's 'QQmlListProperty<QQuickItem>
    QQuickPopupPrivate::contentChildren()': gives a type Python has no way to
    take yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickPopupPrivate::lastActiveFocusItem': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickWindow>
    QQuickPopupPrivate::window': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QQuickPopupPrivate is created at the first use, not by
    'QQuickPopupPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPopupPrivate.
  - Each name of Qt's QQuickPopupPrivate that has no cute function yet,
    'contentChildren', 'contentData', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickPopupPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class TransitionState(CuteNum):
    """
    The enum 'QQuickPopupPrivate::TransitionState' of Qt, with the 3 names Qt
    gives in it.
    """

    NoTransition = Kee[int](0)
    EnterTransition = Kee[int](1)
    ExitTransition = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickPopup)
  @overload(NoneType)
  def get(popup: Optional[QQuickPopup]) -> Optional[QQuickPopupPrivate]:
    """
    Calls Qt's 'QQuickPopupPrivate *QQuickPopupPrivate::get(QQuickPopup
    *popup)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#get

    Parameters
    ----------

    popup : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickPopupPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPopupPrivate *QQuickPopupPrivate::get(QQuickPopup *popup)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN18QQuickPopupPrivate3getEP11QQuickPopup',
        CuteMixin._addressOf(popup),
    )
    return QQuickPopupPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPopupPrivate'

  #  A C++ QQuickPopupPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPopupPrivate'

  #  The functions Qt calls itself that QQuickPopupPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'acceptTouch': (
          ('_ZN18QQuickPopupPrivate11acceptTouchERK11QEventPoint',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtGui:QEventPoint'),
           )),
      ),
      'blockInput': (
          ('_ZNK18QQuickPopupPrivate10blockInputEP10QQuickItemRK7QPointF',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtCore:QPointF'),
           )),
      ),
      'handlePress': (
          ('_ZN18QQuickPopupPrivate11handlePressEP10QQuickItemRK7QPointFm',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtCore:QPointF'),
               ('unsigned long', 'number', ''),
           )),
      ),
      'handleMove': (
          ('_ZN18QQuickPopupPrivate10handleMoveEP10QQuickItemRK7QPointFm',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtCore:QPointF'),
               ('unsigned long', 'number', ''),
           )),
      ),
      'handleRelease': (
          ('_ZN18QQuickPopupPrivate13handleReleaseEP10QQuickItemRK7QPointFm',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtCore:QPointF'),
               ('unsigned long', 'number', ''),
           )),
      ),
      'handleReleaseWithoutGrab': (
          ('_ZN18QQuickPopupPrivate24handleReleaseWithoutGrabERK11QEventPoi'
           'nt',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtGui:QEventPoint'),
           )),
      ),
      'handleUngrab': (
          ('_ZN18QQuickPopupPrivate12handleUngrabEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'resolvedPopupType': (
          ('_ZNK18QQuickPopupPrivate17resolvedPopupTypeEv',
           ('int', 'enum', 'QtQuickTemplates2:QQuickPopup.PopupType'),
           ()),
      ),
      'showDimmer': (
          ('_ZN18QQuickPopupPrivate10showDimmerEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'hideDimmer': (
          ('_ZN18QQuickPopupPrivate10hideDimmerEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'resizeDimmer': (
          ('_ZN18QQuickPopupPrivate12resizeDimmerEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'prepareEnterTransition': (
          ('_ZN18QQuickPopupPrivate22prepareEnterTransitionEv',
           ('bool', 'number', ''),
           ()),
      ),
      'prepareExitTransition': (
          ('_ZN18QQuickPopupPrivate21prepareExitTransitionEv',
           ('bool', 'number', ''),
           ()),
      ),
      'finalizeEnterTransition': (
          ('_ZN18QQuickPopupPrivate23finalizeEnterTransitionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'finalizeExitTransition': (
          ('_ZN18QQuickPopupPrivate22finalizeExitTransitionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'opened': (
          ('_ZN18QQuickPopupPrivate6openedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'getPositioner': (
          ('_ZN18QQuickPopupPrivate13getPositionerEv',
           ('address', 'address', 'QtQuickTemplates2:QQuickPopupPositioner'),
           ()),
      ),
      'itemDestroyed': (
          ('_ZN18QQuickPopupPrivate13itemDestroyedEP10QQuickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'defaultPalette': (
          ('_ZNK18QQuickPopupPrivate14defaultPaletteEv',
           ('address', 'value', 'QtGui:QPalette'),
           ()),
      ),
      'updateChildrenPalettes': (
          ('_ZN18QQuickPopupPrivate22updateChildrenPalettesERK8QPalette',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QPalette'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPopupPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  focus = Field()
  modal = Field()
  dim = Field()
  hasDim = Field()
  visible = Field()
  complete = Field()
  positioning = Field()
  hasWidth = Field()
  hasHeight = Field()
  hasTopMargin = Field()
  hasLeftMargin = Field()
  hasRightMargin = Field()
  hasBottomMargin = Field()
  hasZ = Field()
  allowVerticalFlip = Field()
  allowHorizontalFlip = Field()
  allowVerticalMove = Field()
  allowHorizontalMove = Field()
  allowVerticalResize = Field()
  allowHorizontalResize = Field()
  hadActiveFocusBeforeExitTransition = Field()
  interactive = Field()
  hasClosePolicy = Field()
  outsidePressed = Field()
  outsideParentPressed = Field()
  inDestructor = Field()
  relaxEdgeConstraint = Field()
  popupWindowDirty = Field()
  lastActiveFocusItem = Field()
  touchId = Field()
  x = Field()
  y = Field()
  effectivePos = Field()
  margins = Field()
  topMargin = Field()
  leftMargin = Field()
  rightMargin = Field()
  bottomMargin = Field()
  pressPoint = Field()
  transitionState = Field()
  closePolicy = Field()
  parentItem = Field()
  dimmer = Field()
  window = Field()
  enter = Field()
  exit = Field()
  popupItem = Field()
  popupWindow = Field()
  positioner = Field()
  enterActions = Field()
  exitActions = Field()
  anchors = Field()
  explicitDimmerOpacity = Field()
  prevOpacity = Field()
  prevScale = Field()
  title = Field()
  popupType = Field()
  popupWndModality = Field()
  windowFlags = Field()
  extendedWindowType = Field()
  wmWindowType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @focus.GET
  def _getFocus(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::focus'.
    """
    #  reads the data member bool QQuickPopupPrivate::focus
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate5focus')

  @modal.GET
  def _getModal(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::modal'.
    """
    #  reads the data member bool QQuickPopupPrivate::modal
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate5modal')

  @dim.GET
  def _getDim(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::dim'.
    """
    #  reads the data member bool QQuickPopupPrivate::dim
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate3dim')

  @hasDim.GET
  def _getHasDim(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::hasDim'.
    """
    #  reads the data member bool QQuickPopupPrivate::hasDim
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate6hasDim')

  @visible.GET
  def _getVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::visible'.
    """
    #  reads the data member bool QQuickPopupPrivate::visible
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate7visible')

  @complete.GET
  def _getComplete(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::complete'.
    """
    #  reads the data member bool QQuickPopupPrivate::complete
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate8complete')

  @positioning.GET
  def _getPositioning(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::positioning'.
    """
    #  reads the data member bool QQuickPopupPrivate::positioning
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate11positioning')

  @hasWidth.GET
  def _getHasWidth(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::hasWidth'.
    """
    #  reads the data member bool QQuickPopupPrivate::hasWidth
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate8hasWidth')

  @hasHeight.GET
  def _getHasHeight(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::hasHeight'.
    """
    #  reads the data member bool QQuickPopupPrivate::hasHeight
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate9hasHeight')

  @hasTopMargin.GET
  def _getHasTopMargin(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::hasTopMargin'.
    """
    #  reads the data member bool QQuickPopupPrivate::hasTopMargin
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate12hasTopMargin',
    )

  @hasLeftMargin.GET
  def _getHasLeftMargin(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::hasLeftMargin'.
    """
    #  reads the data member bool QQuickPopupPrivate::hasLeftMargin
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate13hasLeftMargin',
    )

  @hasRightMargin.GET
  def _getHasRightMargin(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::hasRightMargin'.
    """
    #  reads the data member bool QQuickPopupPrivate::hasRightMargin
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate14hasRightMargin',
    )

  @hasBottomMargin.GET
  def _getHasBottomMargin(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::hasBottomMargin'.
    """
    #  reads the data member bool QQuickPopupPrivate::hasBottomMargin
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate15hasBottomMargin',
    )

  @hasZ.GET
  def _getHasZ(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::hasZ'.
    """
    #  reads the data member bool QQuickPopupPrivate::hasZ
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate4hasZ')

  @allowVerticalFlip.GET
  def _getAllowVerticalFlip(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::allowVerticalFlip'.
    """
    #  reads the data member bool QQuickPopupPrivate::allowVerticalFlip
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate17allowVerticalFlip',
    )

  @allowHorizontalFlip.GET
  def _getAllowHorizontalFlip(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::allowHorizontalFlip'.
    """
    #  reads the data member bool QQuickPopupPrivate::allowHorizontalFlip
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate19allowHorizontalFlip',
    )

  @allowVerticalMove.GET
  def _getAllowVerticalMove(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::allowVerticalMove'.
    """
    #  reads the data member bool QQuickPopupPrivate::allowVerticalMove
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate17allowVerticalMove',
    )

  @allowHorizontalMove.GET
  def _getAllowHorizontalMove(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::allowHorizontalMove'.
    """
    #  reads the data member bool QQuickPopupPrivate::allowHorizontalMove
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate19allowHorizontalMove',
    )

  @allowVerticalResize.GET
  def _getAllowVerticalResize(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::allowVerticalResize'.
    """
    #  reads the data member bool QQuickPopupPrivate::allowVerticalResize
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate19allowVerticalResize',
    )

  @allowHorizontalResize.GET
  def _getAllowHorizontalResize(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::allowHorizontalResize'.
    """
    #  reads the data member bool QQuickPopupPrivate::allowHorizontalResize
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate21allowHorizontalResize',
    )

  @hadActiveFocusBeforeExitTransition.GET
  def _getHadActiveFocusBeforeExitTransition(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickPopupPrivate::hadActiveFocusBeforeExitTransition'.
    """
    #  reads the data member bool
    #      QQuickPopupPrivate::hadActiveFocusBeforeExitTransition
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate34hadActiveFocusBeforeExitTransitio'
        'n',
    )

  @interactive.GET
  def _getInteractive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::interactive'.
    """
    #  reads the data member bool QQuickPopupPrivate::interactive
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate11interactive')

  @hasClosePolicy.GET
  def _getHasClosePolicy(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::hasClosePolicy'.
    """
    #  reads the data member bool QQuickPopupPrivate::hasClosePolicy
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate14hasClosePolicy',
    )

  @outsidePressed.GET
  def _getOutsidePressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::outsidePressed'.
    """
    #  reads the data member bool QQuickPopupPrivate::outsidePressed
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate14outsidePressed',
    )

  @outsideParentPressed.GET
  def _getOutsideParentPressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::outsideParentPressed'.
    """
    #  reads the data member bool QQuickPopupPrivate::outsideParentPressed
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate20outsideParentPressed',
    )

  @inDestructor.GET
  def _getInDestructor(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::inDestructor'.
    """
    #  reads the data member bool QQuickPopupPrivate::inDestructor
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate12inDestructor',
    )

  @relaxEdgeConstraint.GET
  def _getRelaxEdgeConstraint(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::relaxEdgeConstraint'.
    """
    #  reads the data member bool QQuickPopupPrivate::relaxEdgeConstraint
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate19relaxEdgeConstraint',
    )

  @popupWindowDirty.GET
  def _getPopupWindowDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickPopupPrivate::popupWindowDirty'.
    """
    #  reads the data member bool QQuickPopupPrivate::popupWindowDirty
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate16popupWindowDirty',
    )

  @lastActiveFocusItem.GET
  def _getLastActiveFocusItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickPopupPrivate::lastActiveFocusItem'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickPopupPrivate::lastActiveFocusItem
    address = self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate19lastActiveFocusItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @touchId.GET
  def _getTouchId(self) -> int:
    """
    Reads Qt's data member 'int QQuickPopupPrivate::touchId'.
    """
    #  reads the data member int QQuickPopupPrivate::touchId
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate7touchId')

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPrivate::x'.
    """
    #  reads the data member qreal QQuickPopupPrivate::x
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPrivate::y'.
    """
    #  reads the data member qreal QQuickPopupPrivate::y
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate1y')

  @effectivePos.GET
  def _getEffectivePos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPopupPrivate::effectivePos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPopupPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QQuickPopupPrivate::effectivePos
    address = self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate12effectivePos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @margins.GET
  def _getMargins(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPrivate::margins'.
    """
    #  reads the data member qreal QQuickPopupPrivate::margins
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate7margins')

  @topMargin.GET
  def _getTopMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPrivate::topMargin'.
    """
    #  reads the data member qreal QQuickPopupPrivate::topMargin
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate9topMargin')

  @leftMargin.GET
  def _getLeftMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPrivate::leftMargin'.
    """
    #  reads the data member qreal QQuickPopupPrivate::leftMargin
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate10leftMargin')

  @rightMargin.GET
  def _getRightMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPrivate::rightMargin'.
    """
    #  reads the data member qreal QQuickPopupPrivate::rightMargin
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate11rightMargin')

  @bottomMargin.GET
  def _getBottomMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPrivate::bottomMargin'.
    """
    #  reads the data member qreal QQuickPopupPrivate::bottomMargin
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate12bottomMargin',
    )

  @pressPoint.GET
  def _getPressPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPopupPrivate::pressPoint' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickPopupPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QQuickPopupPrivate::pressPoint
    address = self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate10pressPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @transitionState.GET
  def _getTransitionState(self) -> TransitionState:
    """
    Reads Qt's data member 'QQuickPopupPrivate::TransitionState
    QQuickPopupPrivate::transitionState'.
    """
    #  reads the data member TransitionState
    #      QQuickPopupPrivate::transitionState
    return QQuickPopupPrivate.TransitionState(self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate15transitionState',
    ))

  @closePolicy.GET
  def _getClosePolicy(self) -> QQuickPopup.ClosePolicy:
    """
    Reads Qt's data member 'QQuickPopup::ClosePolicy
    QQuickPopupPrivate::closePolicy'.
    """
    #  reads the data member QQuickPopup::ClosePolicy
    #      QQuickPopupPrivate::closePolicy
    return QQuickPopup.ClosePolicy(self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate11closePolicy',
    ))

  @parentItem.GET
  def _getParentItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickPopupPrivate::parentItem'.
    """
    #  reads the data member QQuickItem * QQuickPopupPrivate::parentItem
    address = self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate10parentItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @dimmer.GET
  def _getDimmer(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickPopupPrivate::dimmer'.
    """
    #  reads the data member QQuickItem * QQuickPopupPrivate::dimmer
    address = self.uglySide.call('ritual_get_18QQuickPopupPrivate6dimmer')
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @window.GET
  def _getWindow(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QPointer<QQuickWindow>
    QQuickPopupPrivate::window'.
    """
    #  reads the data member QPointer<QQuickWindow>
    #      QQuickPopupPrivate::window
    address = self.uglySide.call('ritual_get_18QQuickPopupPrivate6window')
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @enter.GET
  def _getEnter(self) -> Optional[QQuickTransition]:
    """
    Reads Qt's data member 'QQuickTransition * QQuickPopupPrivate::enter'.
    """
    #  reads the data member QQuickTransition * QQuickPopupPrivate::enter
    address = self.uglySide.call('ritual_get_18QQuickPopupPrivate5enter')
    from ..QtQuick import QQuickTransition
    return QQuickTransition._cuteAt(address)

  @exit.GET
  def _getExit(self) -> Optional[QQuickTransition]:
    """
    Reads Qt's data member 'QQuickTransition * QQuickPopupPrivate::exit'.
    """
    #  reads the data member QQuickTransition * QQuickPopupPrivate::exit
    address = self.uglySide.call('ritual_get_18QQuickPopupPrivate4exit')
    from ..QtQuick import QQuickTransition
    return QQuickTransition._cuteAt(address)

  @popupItem.GET
  def _getPopupItem(self) -> Optional[QQuickPopupItem]:
    """
    Reads Qt's data member 'QQuickPopupItem * QQuickPopupPrivate::popupItem'.
    """
    #  reads the data member QQuickPopupItem * QQuickPopupPrivate::popupItem
    address = self.uglySide.call('ritual_get_18QQuickPopupPrivate9popupItem')
    from . import QQuickPopupItem
    return QQuickPopupItem._cuteAt(address)

  @popupWindow.GET
  def _getPopupWindow(self) -> Optional[QQuickPopupWindow]:
    """
    Reads Qt's data member 'QQuickPopupWindow *
    QQuickPopupPrivate::popupWindow'.
    """
    #  reads the data member QQuickPopupWindow *
    #      QQuickPopupPrivate::popupWindow
    address = self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate11popupWindow',
    )
    from . import QQuickPopupWindow
    return QQuickPopupWindow._cuteAt(address)

  @positioner.GET
  def _getPositioner(self) -> Optional[QQuickPopupPositioner]:
    """
    Reads Qt's data member 'QQuickPopupPositioner *
    QQuickPopupPrivate::positioner'.
    """
    #  reads the data member QQuickPopupPositioner *
    #      QQuickPopupPrivate::positioner
    address = self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate10positioner',
    )
    from . import QQuickPopupPositioner
    return QQuickPopupPositioner._cuteAt(address)

  @enterActions.GET
  def _getEnterActions(self) -> QList[QQuickStateAction]:
    """
    Reads Qt's data member 'QList<QQuickStateAction>
    QQuickPopupPrivate::enterActions' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickPopupPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickStateAction>
    #      QQuickPopupPrivate::enterActions
    address = self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate12enterActions',
    )
    from ..QtQuick import QQuickStateAction
    return QList[QQuickStateAction]._cuteInside(address, self)

  @exitActions.GET
  def _getExitActions(self) -> QList[QQuickStateAction]:
    """
    Reads Qt's data member 'QList<QQuickStateAction>
    QQuickPopupPrivate::exitActions' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickPopupPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickStateAction>
    #      QQuickPopupPrivate::exitActions
    address = self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate11exitActions',
    )
    from ..QtQuick import QQuickStateAction
    return QList[QQuickStateAction]._cuteInside(address, self)

  @anchors.GET
  def _getAnchors(self) -> Optional[QQuickPopupAnchors]:
    """
    Reads Qt's data member 'QQuickPopupAnchors *
    QQuickPopupPrivate::anchors'.
    """
    #  reads the data member QQuickPopupAnchors * QQuickPopupPrivate::anchors
    address = self.uglySide.call('ritual_get_18QQuickPopupPrivate7anchors')
    from . import QQuickPopupAnchors
    return QQuickPopupAnchors._cuteAt(address)

  @explicitDimmerOpacity.GET
  def _getExplicitDimmerOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPrivate::explicitDimmerOpacity'.
    """
    #  reads the data member qreal QQuickPopupPrivate::explicitDimmerOpacity
    return self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate21explicitDimmerOpacity',
    )

  @prevOpacity.GET
  def _getPrevOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPrivate::prevOpacity'.
    """
    #  reads the data member qreal QQuickPopupPrivate::prevOpacity
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate11prevOpacity')

  @prevScale.GET
  def _getPrevScale(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPopupPrivate::prevScale'.
    """
    #  reads the data member qreal QQuickPopupPrivate::prevScale
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate9prevScale')

  @title.GET
  def _getTitle(self) -> str:
    """
    Reads Qt's data member 'QString QQuickPopupPrivate::title'.
    """
    #  reads the data member QString QQuickPopupPrivate::title
    return self.uglySide.call('ritual_get_18QQuickPopupPrivate5title')

  @popupType.GET
  def _getPopupType(self) -> QQuickPopup.PopupType:
    """
    Reads Qt's data member 'QQuickPopup::PopupType
    QQuickPopupPrivate::popupType'.
    """
    #  reads the data member QQuickPopup::PopupType
    #      QQuickPopupPrivate::popupType
    return QQuickPopup.PopupType(self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate9popupType',
    ))

  @popupWndModality.GET
  def _getPopupWndModality(self) -> Qt.WindowModality:
    """
    Reads Qt's data member 'Qt::WindowModality
    QQuickPopupPrivate::popupWndModality'.
    """
    #  reads the data member Qt::WindowModality
    #      QQuickPopupPrivate::popupWndModality
    return Qt.WindowModality(self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate16popupWndModality',
    ))

  @windowFlags.GET
  def _getWindowFlags(self) -> Qt.WindowFlags:
    """
    Reads Qt's data member 'Qt::WindowFlags QQuickPopupPrivate::windowFlags'.
    """
    #  reads the data member Qt::WindowFlags QQuickPopupPrivate::windowFlags
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_get_18QQuickPopupPrivate11windowFlags',
    ))

  @extendedWindowType.GET
  def _getExtendedWindowType(
      self,
  ) -> QNativeInterface.Private.QWaylandWindow.WindowType:
    """
    Reads Qt's data member
    'QNativeInterface::Private::QWaylandWindow::WindowType
    QQuickPopupPrivate::extendedWindowType'.
    """
    #  reads the data member
    #      QNativeInterface::Private::QWaylandWindow::WindowType
    #      QQuickPopupPrivate::extendedWindowType
    return QNativeInterface.Private.QWaylandWindow.WindowType(
        self.uglySide.call(
            'ritual_get_18QQuickPopupPrivate18extendedWindowType',
        ))

  @wmWindowType.GET
  def _getWmWindowType(
      self,
  ) -> QNativeInterface.Private.QXcbWindow.WindowTypes:
    """
    Reads Qt's data member
    'QNativeInterface::Private::QXcbWindow::WindowTypes
    QQuickPopupPrivate::wmWindowType'.
    """
    #  reads the data member
    #      QNativeInterface::Private::QXcbWindow::WindowTypes
    #      QQuickPopupPrivate::wmWindowType
    return QNativeInterface.Private.QXcbWindow.WindowTypes(
        self.uglySide.call('ritual_get_18QQuickPopupPrivate12wmWindowType'))

  @overload(QPointF)
  def contains(self, scenePos: QPointF) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::contains(const QPointF &scenePos)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#contains

    Parameters
    ----------

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QQuickPopupPrivate::contains(const QPointF &scenePos) const
    return self.uglySide.call(
        'ritual_ZNK18QQuickPopupPrivate8containsERK7QPointF',
        self._valueOf(scenePos, 'QPointF'),
    )

  @overload(QQuickItem, QPointF)
  @overload(NoneType, QPointF)
  def blockInput(self, item: Optional[QQuickItem], point: QPointF) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::blockInput(QQuickItem *item, const
    QPointF &point) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#blockInput

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QQuickPopupPrivate::blockInput(QQuickItem *item, const QPointF
    #      &point) const
    ritual = (
        'ritual_ZNK18QQuickPopupPrivate10blockInputEP10QQuickItemRK7QPointF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18QQuickPopupPrivate10blockInputEP10QQuickItemRK7Q'
          'PointF')
    return self.uglySide.call(
        ritual, self._addressOf(item), self._valueOf(point, 'QPointF'),
    )

  def windowInsets(self) -> QMarginsF:
    """
    Calls Qt's 'QMarginsF QQuickPopupPrivate::windowInsets() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#windowInsets

    Returns
    -------

    QMarginsF
      A new cute QMarginsF around the copy Qt gave back. Python owns it.
    """
    #  QMarginsF QQuickPopupPrivate::windowInsets() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickPopupPrivate12windowInsetsEv',
    )
    from ..QtCore import QMarginsF
    return QMarginsF._cuteOwning(address)

  def windowInsetsTopLeft(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickPopupPrivate::windowInsetsTopLeft() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#windowInsetsTopLeft

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickPopupPrivate::windowInsetsTopLeft() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickPopupPrivate19windowInsetsTopLeftEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def usePopupWindow(self) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::usePopupWindow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#usePopupWindow
    """
    #  bool QQuickPopupPrivate::usePopupWindow() const
    return self.uglySide.call(
        'ritual_ZNK18QQuickPopupPrivate14usePopupWindowEv',
    )

  @overload(QQmlComponent, QQuickPopup, QQuickItem)
  @overload(QQmlComponent, QQuickPopup, NoneType)
  @overload(QQmlComponent, NoneType, QQuickItem)
  @overload(QQmlComponent, NoneType, NoneType)
  @overload(NoneType, QQuickPopup, QQuickItem)
  @overload(NoneType, QQuickPopup, NoneType)
  @overload(NoneType, NoneType, QQuickItem)
  @overload(NoneType, NoneType, NoneType)
  def createDimmer(
      self,
      component: Optional[QQmlComponent],
      popup: Optional[QQuickPopup],
      parent: Optional[QQuickItem],
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickPopupPrivate::createDimmer(QQmlComponent
    *component, QQuickPopup *popup, QQuickItem *parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#createDimmer

    Parameters
    ----------

    component : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    popup : Optional[QQuickPopup]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickPopupPrivate::createDimmer(QQmlComponent *component,
    #      QQuickPopup *popup, QQuickItem *parent) const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickPopupPrivate12createDimmerEP13QQmlComponentP11QQ'
        'uickPopupP10QQuickItem',
        self._addressOf(component), self._addressOf(popup),
        self._addressOf(parent),
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def resolvedPopupType(self) -> QQuickPopup.PopupType:
    """
    Calls Qt's 'QQuickPopup::PopupType
    QQuickPopupPrivate::resolvedPopupType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#resolvedPopupType

    Returns
    -------

    QQuickPopup.PopupType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickPopup.PopupType(number)' gives.
    """
    #  QQuickPopup::PopupType QQuickPopupPrivate::resolvedPopupType() const
    ritual = 'ritual_ZNK18QQuickPopupPrivate17resolvedPopupTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QQuickPopupPrivate17resolvedPopupTypeEv'
    return QQuickPopup.PopupType(self.uglySide.call(ritual))

  def popupWindowFlags(self) -> Qt.WindowFlags:
    """
    Calls Qt's 'Qt::WindowFlags QQuickPopupPrivate::popupWindowFlags()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#popupWindowFlags

    Returns
    -------

    Qt.WindowFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::WindowFlags QQuickPopupPrivate::popupWindowFlags() const
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_ZNK18QQuickPopupPrivate16popupWindowFlagsEv',
    ))

  def getMargins(self) -> QMarginsF:
    """
    Calls Qt's 'QMarginsF QQuickPopupPrivate::getMargins() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#getMargins

    Returns
    -------

    QMarginsF
      A new cute QMarginsF around the copy Qt gave back. Python owns it.
    """
    #  QMarginsF QQuickPopupPrivate::getMargins() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickPopupPrivate10getMarginsEv',
    )
    from ..QtCore import QMarginsF
    return QMarginsF._cuteOwning(address)

  def defaultPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QQuickPopupPrivate::defaultPalette() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#defaultPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQuickPopupPrivate::defaultPalette() const
    ritual = 'ritual_ZNK18QQuickPopupPrivate14defaultPaletteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QQuickPopupPrivate14defaultPaletteEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @focus.SET
  def _setFocus(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::focus'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('focus', value, bool)
    #  writes the data member bool QQuickPopupPrivate::focus
    self.uglySide.call('ritual_set_18QQuickPopupPrivate5focus', value)

  @modal.SET
  def _setModal(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::modal'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('modal', value, bool)
    #  writes the data member bool QQuickPopupPrivate::modal
    self.uglySide.call('ritual_set_18QQuickPopupPrivate5modal', value)

  @dim.SET
  def _setDim(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::dim'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dim', value, bool)
    #  writes the data member bool QQuickPopupPrivate::dim
    self.uglySide.call('ritual_set_18QQuickPopupPrivate3dim', value)

  @hasDim.SET
  def _setHasDim(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::hasDim'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasDim', value, bool)
    #  writes the data member bool QQuickPopupPrivate::hasDim
    self.uglySide.call('ritual_set_18QQuickPopupPrivate6hasDim', value)

  @visible.SET
  def _setVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::visible'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('visible', value, bool)
    #  writes the data member bool QQuickPopupPrivate::visible
    self.uglySide.call('ritual_set_18QQuickPopupPrivate7visible', value)

  @complete.SET
  def _setComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::complete'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('complete', value, bool)
    #  writes the data member bool QQuickPopupPrivate::complete
    self.uglySide.call('ritual_set_18QQuickPopupPrivate8complete', value)

  @positioning.SET
  def _setPositioning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::positioning'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('positioning', value, bool)
    #  writes the data member bool QQuickPopupPrivate::positioning
    self.uglySide.call('ritual_set_18QQuickPopupPrivate11positioning', value)

  @hasWidth.SET
  def _setHasWidth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::hasWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasWidth', value, bool)
    #  writes the data member bool QQuickPopupPrivate::hasWidth
    self.uglySide.call('ritual_set_18QQuickPopupPrivate8hasWidth', value)

  @hasHeight.SET
  def _setHasHeight(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::hasHeight'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasHeight', value, bool)
    #  writes the data member bool QQuickPopupPrivate::hasHeight
    self.uglySide.call('ritual_set_18QQuickPopupPrivate9hasHeight', value)

  @hasTopMargin.SET
  def _setHasTopMargin(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::hasTopMargin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasTopMargin', value, bool)
    #  writes the data member bool QQuickPopupPrivate::hasTopMargin
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate12hasTopMargin', value,
    )

  @hasLeftMargin.SET
  def _setHasLeftMargin(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::hasLeftMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasLeftMargin', value, bool)
    #  writes the data member bool QQuickPopupPrivate::hasLeftMargin
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate13hasLeftMargin', value,
    )

  @hasRightMargin.SET
  def _setHasRightMargin(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::hasRightMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasRightMargin', value, bool)
    #  writes the data member bool QQuickPopupPrivate::hasRightMargin
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate14hasRightMargin', value,
    )

  @hasBottomMargin.SET
  def _setHasBottomMargin(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::hasBottomMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasBottomMargin', value, bool)
    #  writes the data member bool QQuickPopupPrivate::hasBottomMargin
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate15hasBottomMargin', value,
    )

  @hasZ.SET
  def _setHasZ(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::hasZ'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasZ', value, bool)
    #  writes the data member bool QQuickPopupPrivate::hasZ
    self.uglySide.call('ritual_set_18QQuickPopupPrivate4hasZ', value)

  @allowVerticalFlip.SET
  def _setAllowVerticalFlip(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::allowVerticalFlip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowVerticalFlip', value, bool)
    #  writes the data member bool QQuickPopupPrivate::allowVerticalFlip
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate17allowVerticalFlip', value,
    )

  @allowHorizontalFlip.SET
  def _setAllowHorizontalFlip(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::allowHorizontalFlip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowHorizontalFlip', value, bool)
    #  writes the data member bool QQuickPopupPrivate::allowHorizontalFlip
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate19allowHorizontalFlip', value,
    )

  @allowVerticalMove.SET
  def _setAllowVerticalMove(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::allowVerticalMove'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowVerticalMove', value, bool)
    #  writes the data member bool QQuickPopupPrivate::allowVerticalMove
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate17allowVerticalMove', value,
    )

  @allowHorizontalMove.SET
  def _setAllowHorizontalMove(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::allowHorizontalMove'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowHorizontalMove', value, bool)
    #  writes the data member bool QQuickPopupPrivate::allowHorizontalMove
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate19allowHorizontalMove', value,
    )

  @allowVerticalResize.SET
  def _setAllowVerticalResize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::allowVerticalResize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowVerticalResize', value, bool)
    #  writes the data member bool QQuickPopupPrivate::allowVerticalResize
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate19allowVerticalResize', value,
    )

  @allowHorizontalResize.SET
  def _setAllowHorizontalResize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::allowHorizontalResize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowHorizontalResize', value, bool)
    #  writes the data member bool QQuickPopupPrivate::allowHorizontalResize
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate21allowHorizontalResize', value,
    )

  @hadActiveFocusBeforeExitTransition.SET
  def _setHadActiveFocusBeforeExitTransition(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickPopupPrivate::hadActiveFocusBeforeExitTransition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hadActiveFocusBeforeExitTransition', value, bool)
    #  writes the data member bool
    #      QQuickPopupPrivate::hadActiveFocusBeforeExitTransition
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate34hadActiveFocusBeforeExitTransitio'
        'n',
        value,
    )

  @interactive.SET
  def _setInteractive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::interactive'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('interactive', value, bool)
    #  writes the data member bool QQuickPopupPrivate::interactive
    self.uglySide.call('ritual_set_18QQuickPopupPrivate11interactive', value)

  @hasClosePolicy.SET
  def _setHasClosePolicy(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::hasClosePolicy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasClosePolicy', value, bool)
    #  writes the data member bool QQuickPopupPrivate::hasClosePolicy
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate14hasClosePolicy', value,
    )

  @outsidePressed.SET
  def _setOutsidePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::outsidePressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('outsidePressed', value, bool)
    #  writes the data member bool QQuickPopupPrivate::outsidePressed
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate14outsidePressed', value,
    )

  @outsideParentPressed.SET
  def _setOutsideParentPressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::outsideParentPressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('outsideParentPressed', value, bool)
    #  writes the data member bool QQuickPopupPrivate::outsideParentPressed
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate20outsideParentPressed', value,
    )

  @inDestructor.SET
  def _setInDestructor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::inDestructor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inDestructor', value, bool)
    #  writes the data member bool QQuickPopupPrivate::inDestructor
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate12inDestructor', value,
    )

  @relaxEdgeConstraint.SET
  def _setRelaxEdgeConstraint(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::relaxEdgeConstraint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('relaxEdgeConstraint', value, bool)
    #  writes the data member bool QQuickPopupPrivate::relaxEdgeConstraint
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate19relaxEdgeConstraint', value,
    )

  @popupWindowDirty.SET
  def _setPopupWindowDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickPopupPrivate::popupWindowDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('popupWindowDirty', value, bool)
    #  writes the data member bool QQuickPopupPrivate::popupWindowDirty
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate16popupWindowDirty', value,
    )

  @touchId.SET
  def _setTouchId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPopupPrivate::touchId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('touchId', value, int)
    #  writes the data member int QQuickPopupPrivate::touchId
    self.uglySide.call('ritual_set_18QQuickPopupPrivate7touchId', value)

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPopupPrivate::x'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QQuickPopupPrivate::x
    self.uglySide.call('ritual_set_18QQuickPopupPrivate1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPopupPrivate::y'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qreal QQuickPopupPrivate::y
    self.uglySide.call('ritual_set_18QQuickPopupPrivate1y', value)

  @effectivePos.SET
  def _setEffectivePos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickPopupPrivate::effectivePos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('effectivePos', value, QPointF)
    #  writes the data member QPointF QQuickPopupPrivate::effectivePos
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate12effectivePos',
        self._valueOf(value, 'QPointF'),
    )

  @margins.SET
  def _setMargins(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPopupPrivate::margins'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('margins', value, int, float)
    #  writes the data member qreal QQuickPopupPrivate::margins
    self.uglySide.call('ritual_set_18QQuickPopupPrivate7margins', value)

  @topMargin.SET
  def _setTopMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPopupPrivate::topMargin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('topMargin', value, int, float)
    #  writes the data member qreal QQuickPopupPrivate::topMargin
    self.uglySide.call('ritual_set_18QQuickPopupPrivate9topMargin', value)

  @leftMargin.SET
  def _setLeftMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPopupPrivate::leftMargin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('leftMargin', value, int, float)
    #  writes the data member qreal QQuickPopupPrivate::leftMargin
    self.uglySide.call('ritual_set_18QQuickPopupPrivate10leftMargin', value)

  @rightMargin.SET
  def _setRightMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPopupPrivate::rightMargin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('rightMargin', value, int, float)
    #  writes the data member qreal QQuickPopupPrivate::rightMargin
    self.uglySide.call('ritual_set_18QQuickPopupPrivate11rightMargin', value)

  @bottomMargin.SET
  def _setBottomMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPopupPrivate::bottomMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('bottomMargin', value, int, float)
    #  writes the data member qreal QQuickPopupPrivate::bottomMargin
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate12bottomMargin', value,
    )

  @pressPoint.SET
  def _setPressPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickPopupPrivate::pressPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pressPoint', value, QPointF)
    #  writes the data member QPointF QQuickPopupPrivate::pressPoint
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate10pressPoint',
        self._valueOf(value, 'QPointF'),
    )

  @transitionState.SET
  def _setTransitionState(self, value: TransitionState) -> None:
    """
    Writes Qt's data member 'QQuickPopupPrivate::TransitionState
    QQuickPopupPrivate::transitionState'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPopupPrivate.TransitionState):
      raise TypeException(
          'transitionState', value, QQuickPopupPrivate.TransitionState)
    #  writes the data member TransitionState
    #      QQuickPopupPrivate::transitionState
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate15transitionState', value.value,
    )

  @closePolicy.SET
  def _setClosePolicy(self, value: QQuickPopup.ClosePolicy) -> None:
    """
    Writes Qt's data member 'QQuickPopup::ClosePolicy
    QQuickPopupPrivate::closePolicy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPopup.ClosePolicy):
      raise TypeException('closePolicy', value, QQuickPopup.ClosePolicy)
    #  writes the data member QQuickPopup::ClosePolicy
    #      QQuickPopupPrivate::closePolicy
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate11closePolicy', value.value,
    )

  @parentItem.SET
  def _setParentItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickPopupPrivate::parentItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('parentItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickPopupPrivate::parentItem
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate10parentItem',
        self._addressOf(value),
    )

  @dimmer.SET
  def _setDimmer(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickPopupPrivate::dimmer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('dimmer', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickPopupPrivate::dimmer
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate6dimmer', self._addressOf(value),
    )

  @enter.SET
  def _setEnter(self, value: QQuickTransition) -> None:
    """
    Writes Qt's data member 'QQuickTransition * QQuickPopupPrivate::enter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickTransition
    if not isinstance(value, (QQuickTransition, NoneType)):
      raise TypeException('enter', value, QQuickTransition, NoneType)
    #  writes the data member QQuickTransition * QQuickPopupPrivate::enter
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate5enter', self._addressOf(value),
    )

  @exit.SET
  def _setExit(self, value: QQuickTransition) -> None:
    """
    Writes Qt's data member 'QQuickTransition * QQuickPopupPrivate::exit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickTransition
    if not isinstance(value, (QQuickTransition, NoneType)):
      raise TypeException('exit', value, QQuickTransition, NoneType)
    #  writes the data member QQuickTransition * QQuickPopupPrivate::exit
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate4exit', self._addressOf(value),
    )

  @popupItem.SET
  def _setPopupItem(self, value: QQuickPopupItem) -> None:
    """
    Writes Qt's data member 'QQuickPopupItem *
    QQuickPopupPrivate::popupItem'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickPopupItem
    if not isinstance(value, (QQuickPopupItem, NoneType)):
      raise TypeException('popupItem', value, QQuickPopupItem, NoneType)
    #  writes the data member QQuickPopupItem * QQuickPopupPrivate::popupItem
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate9popupItem', self._addressOf(value),
    )

  @popupWindow.SET
  def _setPopupWindow(self, value: QQuickPopupWindow) -> None:
    """
    Writes Qt's data member 'QQuickPopupWindow *
    QQuickPopupPrivate::popupWindow'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickPopupWindow
    if not isinstance(value, (QQuickPopupWindow, NoneType)):
      raise TypeException('popupWindow', value, QQuickPopupWindow, NoneType)
    #  writes the data member QQuickPopupWindow *
    #      QQuickPopupPrivate::popupWindow
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate11popupWindow',
        self._addressOf(value),
    )

  @positioner.SET
  def _setPositioner(self, value: QQuickPopupPositioner) -> None:
    """
    Writes Qt's data member 'QQuickPopupPositioner *
    QQuickPopupPrivate::positioner'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickPopupPositioner
    if not isinstance(value, (QQuickPopupPositioner, NoneType)):
      raise TypeException(
          'positioner', value, QQuickPopupPositioner, NoneType)
    #  writes the data member QQuickPopupPositioner *
    #      QQuickPopupPrivate::positioner
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate10positioner',
        self._addressOf(value),
    )

  @enterActions.SET
  def _setEnterActions(self, value: QList[QQuickStateAction]) -> None:
    """
    Writes Qt's data member 'QList<QQuickStateAction>
    QQuickPopupPrivate::enterActions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QQuickStateAction
    if isinstance(value, (list, tuple)):
      value = QList[QQuickStateAction](value)
    if not isinstance(value, QList[QQuickStateAction]):
      raise TypeException('enterActions', value, QList[QQuickStateAction])
    #  writes the data member QList<QQuickStateAction>
    #      QQuickPopupPrivate::enterActions
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate12enterActions',
        self._valueOf(value),
    )

  @exitActions.SET
  def _setExitActions(self, value: QList[QQuickStateAction]) -> None:
    """
    Writes Qt's data member 'QList<QQuickStateAction>
    QQuickPopupPrivate::exitActions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QQuickStateAction
    if isinstance(value, (list, tuple)):
      value = QList[QQuickStateAction](value)
    if not isinstance(value, QList[QQuickStateAction]):
      raise TypeException('exitActions', value, QList[QQuickStateAction])
    #  writes the data member QList<QQuickStateAction>
    #      QQuickPopupPrivate::exitActions
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate11exitActions', self._valueOf(value),
    )

  @anchors.SET
  def _setAnchors(self, value: QQuickPopupAnchors) -> None:
    """
    Writes Qt's data member 'QQuickPopupAnchors *
    QQuickPopupPrivate::anchors'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickPopupAnchors
    if not isinstance(value, (QQuickPopupAnchors, NoneType)):
      raise TypeException('anchors', value, QQuickPopupAnchors, NoneType)
    #  writes the data member QQuickPopupAnchors *
    #      QQuickPopupPrivate::anchors
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate7anchors', self._addressOf(value),
    )

  @explicitDimmerOpacity.SET
  def _setExplicitDimmerOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickPopupPrivate::explicitDimmerOpacity'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('explicitDimmerOpacity', value, int, float)
    #  writes the data member qreal QQuickPopupPrivate::explicitDimmerOpacity
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate21explicitDimmerOpacity', value,
    )

  @prevOpacity.SET
  def _setPrevOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPopupPrivate::prevOpacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('prevOpacity', value, int, float)
    #  writes the data member qreal QQuickPopupPrivate::prevOpacity
    self.uglySide.call('ritual_set_18QQuickPopupPrivate11prevOpacity', value)

  @prevScale.SET
  def _setPrevScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPopupPrivate::prevScale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('prevScale', value, int, float)
    #  writes the data member qreal QQuickPopupPrivate::prevScale
    self.uglySide.call('ritual_set_18QQuickPopupPrivate9prevScale', value)

  @title.SET
  def _setTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickPopupPrivate::title'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('title', value, str)
    #  writes the data member QString QQuickPopupPrivate::title
    self.uglySide.call('ritual_set_18QQuickPopupPrivate5title', value)

  @popupType.SET
  def _setPopupType(self, value: QQuickPopup.PopupType) -> None:
    """
    Writes Qt's data member 'QQuickPopup::PopupType
    QQuickPopupPrivate::popupType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPopup.PopupType):
      raise TypeException('popupType', value, QQuickPopup.PopupType)
    #  writes the data member QQuickPopup::PopupType
    #      QQuickPopupPrivate::popupType
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate9popupType', value.value,
    )

  @popupWndModality.SET
  def _setPopupWndModality(self, value: Qt.WindowModality) -> None:
    """
    Writes Qt's data member 'Qt::WindowModality
    QQuickPopupPrivate::popupWndModality'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowModality):
      raise TypeException('popupWndModality', value, Qt.WindowModality)
    #  writes the data member Qt::WindowModality
    #      QQuickPopupPrivate::popupWndModality
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate16popupWndModality', value.value,
    )

  @windowFlags.SET
  def _setWindowFlags(self, value: Qt.WindowFlags) -> None:
    """
    Writes Qt's data member 'Qt::WindowFlags
    QQuickPopupPrivate::windowFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowFlags):
      raise TypeException('windowFlags', value, Qt.WindowFlags)
    #  writes the data member Qt::WindowFlags QQuickPopupPrivate::windowFlags
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate11windowFlags', value.value,
    )

  @extendedWindowType.SET
  def _setExtendedWindowType(
      self,
      value: QNativeInterface.Private.QWaylandWindow.WindowType,
  ) -> None:
    """
    Writes Qt's data member
    'QNativeInterface::Private::QWaylandWindow::WindowType
    QQuickPopupPrivate::extendedWindowType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNativeInterface.Private.QWaylandWindow.WindowType):
      raise TypeException(
          'extendedWindowType', value, QNativeInterface.Private.QWaylandWindow.WindowType)
    #  writes the data member
    #      QNativeInterface::Private::QWaylandWindow::WindowType
    #      QQuickPopupPrivate::extendedWindowType
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate18extendedWindowType', value.value,
    )

  @wmWindowType.SET
  def _setWmWindowType(
      self,
      value: QNativeInterface.Private.QXcbWindow.WindowTypes,
  ) -> None:
    """
    Writes Qt's data member
    'QNativeInterface::Private::QXcbWindow::WindowTypes
    QQuickPopupPrivate::wmWindowType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QNativeInterface.Private.QXcbWindow.WindowTypes):
      raise TypeException(
          'wmWindowType', value, QNativeInterface.Private.QXcbWindow.WindowTypes)
    #  writes the data member
    #      QNativeInterface::Private::QXcbWindow::WindowTypes
    #      QQuickPopupPrivate::wmWindowType
    self.uglySide.call(
        'ritual_set_18QQuickPopupPrivate12wmWindowType', value.value,
    )

  @overload(QPointF)
  def setEffectivePosFromWindowPos(self, windowPos: QPointF) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::setEffectivePosFromWindowPos(const
    QPointF &windowPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html

    Parameters
    ----------

    windowPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QQuickPopupPrivate::setEffectivePosFromWindowPos(const QPointF
    #      &windowPos)
    self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate28setEffectivePosFromWindowPosERK7QPo'
        'intF',
        self._valueOf(windowPos, 'QPointF'),
    )

  @overload(Qt.WindowFlags)
  def setPopupWindowFlags(self, flags: Qt.WindowFlags) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::setPopupWindowFlags(Qt::WindowFlags
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#setPopupWindowFlags

    Parameters
    ----------

    flags : Qt.WindowFlags
      Passed on as its number.
    """
    #  void QQuickPopupPrivate::setPopupWindowFlags(Qt::WindowFlags flags)
    self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate19setPopupWindowFlagsE6QFlagsIN2Qt10W'
        'indowTypeEE',
        flags.value,
    )

  @overload(float)
  @overload(float, bool)
  def setTopMargin(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::setTopMargin(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#setTopMargin

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickPopupPrivate::setTopMargin(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate12setTopMarginEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setLeftMargin(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::setLeftMargin(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#setLeftMargin

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickPopupPrivate::setLeftMargin(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate13setLeftMarginEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setRightMargin(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::setRightMargin(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#setRightMargin

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickPopupPrivate::setRightMargin(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate14setRightMarginEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setBottomMargin(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::setBottomMargin(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#setBottomMargin

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickPopupPrivate::setBottomMargin(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate15setBottomMarginEdb', value, reset,
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def setWindow(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::setWindow(QQuickWindow *window)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#setWindow

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPopupPrivate::setWindow(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate9setWindowEP12QQuickWindow',
        self._addressOf(window),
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
    'QQuickPopupPrivate::QQuickPopupPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#QQuickPopupPrivate
    """
    #  QQuickPopupPrivate::QQuickPopupPrivate()
    self._noteCreation(QQuickPopupPrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN18QQuickPopupPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickPopup]:
    """
    Calls Qt's 'QQuickPopup *QQuickPopupPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#q_func

    Returns
    -------

    Optional[QQuickPopup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPopup *QQuickPopupPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QQuickPopupPrivate6q_funcEv')
    return QQuickPopup._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#init
    """
    #  void QQuickPopupPrivate::init()
    self.uglySide.call('ritual_ZN18QQuickPopupPrivate4initEv')

  def closeOrReject(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::closeOrReject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#closeOrReject
    """
    #  void QQuickPopupPrivate::closeOrReject()
    self.uglySide.call('ritual_ZN18QQuickPopupPrivate13closeOrRejectEv')

  @overload(QPointF, QQuickPopup.ClosePolicy)
  def tryClose(self, pos: QPointF, flags: QQuickPopup.ClosePolicy) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::tryClose(const QPointF &pos,
    QQuickPopup::ClosePolicy flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#tryClose

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    flags : QQuickPopup.ClosePolicy
      Passed on as its number.
    """
    #  bool QQuickPopupPrivate::tryClose(const QPointF &pos,
    #      QQuickPopup::ClosePolicy flags)
    return self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate8tryCloseERK7QPointF6QFlagsIN11QQuick'
        'Popup15ClosePolicyFlagEE',
        self._valueOf(pos, 'QPointF'), flags.value,
    )

  @overload(QEventPoint)
  def acceptTouch(self, point: QEventPoint) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::acceptTouch(const
    QTouchEvent::TouchPoint &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#acceptTouch

    Parameters
    ----------

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  bool QQuickPopupPrivate::acceptTouch(const QTouchEvent::TouchPoint
    #      &point)
    ritual = 'ritual_ZN18QQuickPopupPrivate11acceptTouchERK11QEventPoint'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQuickPopupPrivate11acceptTouchERK11QEventPoint')
    return self.uglySide.call(ritual, self._valueOf(point))

  @overload(QQuickItem, QPointF, int)
  @overload(NoneType, QPointF, int)
  def handlePress(
      self,
      item: Optional[QQuickItem],
      point: QPointF,
      timestamp: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::handlePress(QQuickItem *item, const
    QPointF &point, ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#handlePress

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickPopupPrivate::handlePress(QQuickItem *item, const QPointF
    #      &point, ulong timestamp)
    ritual = (
        'ritual_ZN18QQuickPopupPrivate11handlePressEP10QQuickItemRK7QPointF'
        'm')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQuickPopupPrivate11handlePressEP10QQuickItemRK7Q'
          'PointFm')
    return self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(point, 'QPointF'), timestamp,
    )

  @overload(QQuickItem, QPointF, int)
  @overload(NoneType, QPointF, int)
  def handleMove(
      self,
      item: Optional[QQuickItem],
      point: QPointF,
      timestamp: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::handleMove(QQuickItem *item, const
    QPointF &point, ulong timestamp)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#handleMove

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickPopupPrivate::handleMove(QQuickItem *item, const QPointF
    #      &point, ulong timestamp)
    ritual = (
        'ritual_ZN18QQuickPopupPrivate10handleMoveEP10QQuickItemRK7QPointFm')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQuickPopupPrivate10handleMoveEP10QQuickItemRK7QP'
          'ointFm')
    return self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(point, 'QPointF'), timestamp,
    )

  @overload(QQuickItem, QPointF, int)
  @overload(NoneType, QPointF, int)
  def handleRelease(
      self,
      item: Optional[QQuickItem],
      point: QPointF,
      timestamp: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::handleRelease(QQuickItem *item,
    const QPointF &point, ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#handleRelease

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickPopupPrivate::handleRelease(QQuickItem *item, const QPointF
    #      &point, ulong timestamp)
    ritual = (
        'ritual_ZN18QQuickPopupPrivate13handleReleaseEP10QQuickItemRK7QPoin'
        'tFm')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQuickPopupPrivate13handleReleaseEP10QQuickItemRK'
          '7QPointFm')
    return self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(point, 'QPointF'), timestamp,
    )

  @overload(QEventPoint)
  def handleReleaseWithoutGrab(self, eventPoint: QEventPoint) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::handleReleaseWithoutGrab(const
    QEventPoint &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#handleReleaseWithoutGrab

    Parameters
    ----------

    eventPoint : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  bool QQuickPopupPrivate::handleReleaseWithoutGrab(const QEventPoint
    #      &a0)
    ritual = (
        'ritual_ZN18QQuickPopupPrivate24handleReleaseWithoutGrabERK11QEvent'
        'Point')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQuickPopupPrivate24handleReleaseWithoutGrabERK11'
          'QEventPoint')
    return self.uglySide.call(ritual, self._valueOf(eventPoint))

  def handleUngrab(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::handleUngrab()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#handleUngrab
    """
    #  void QQuickPopupPrivate::handleUngrab()
    ritual = 'ritual_ZN18QQuickPopupPrivate12handleUngrabEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickPopupPrivate12handleUngrabEv'
    self.uglySide.call(ritual)

  @overload(QQuickItem, QMouseEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QMouseEvent)
  @overload(NoneType, NoneType)
  def handleMouseEvent(
      self,
      item: Optional[QQuickItem],
      event: Optional[QMouseEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::handleMouseEvent(QQuickItem *item,
    QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#handleMouseEvent

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickPopupPrivate::handleMouseEvent(QQuickItem *item,
    #      QMouseEvent *event)
    return self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate16handleMouseEventEP10QQuickItemP11QM'
        'ouseEvent',
        self._addressOf(item), self._addressOf(event),
    )

  @overload(QQuickItem, QHoverEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QHoverEvent)
  @overload(NoneType, NoneType)
  def handleHoverEvent(
      self,
      item: Optional[QQuickItem],
      event: Optional[QHoverEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::handleHoverEvent(QQuickItem *item,
    QHoverEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#handleHoverEvent

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickPopupPrivate::handleHoverEvent(QQuickItem *item,
    #      QHoverEvent *event)
    return self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate16handleHoverEventEP10QQuickItemP11QH'
        'overEvent',
        self._addressOf(item), self._addressOf(event),
    )

  @overload(QQuickItem, QTouchEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QTouchEvent)
  @overload(NoneType, NoneType)
  def handleTouchEvent(
      self,
      item: Optional[QQuickItem],
      event: Optional[QTouchEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::handleTouchEvent(QQuickItem *item,
    QTouchEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#handleTouchEvent

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickPopupPrivate::handleTouchEvent(QQuickItem *item,
    #      QTouchEvent *event)
    return self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate16handleTouchEventEP10QQuickItemP11QT'
        'ouchEvent',
        self._addressOf(item), self._addressOf(event),
    )

  def reposition(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::reposition()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#reposition
    """
    #  void QQuickPopupPrivate::reposition()
    self.uglySide.call('ritual_ZN18QQuickPopupPrivate10repositionEv')

  def adjustPopupItemParentAndWindow(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::adjustPopupItemParentAndWindow()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html
    """
    #  void QQuickPopupPrivate::adjustPopupItemParentAndWindow()
    self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate30adjustPopupItemParentAndWindowEv',
    )

  def createOverlay(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::createOverlay()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#createOverlay
    """
    #  void QQuickPopupPrivate::createOverlay()
    self.uglySide.call('ritual_ZN18QQuickPopupPrivate13createOverlayEv')

  def destroyDimmer(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::destroyDimmer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#destroyDimmer
    """
    #  void QQuickPopupPrivate::destroyDimmer()
    self.uglySide.call('ritual_ZN18QQuickPopupPrivate13destroyDimmerEv')

  def toggleOverlay(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::toggleOverlay()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#toggleOverlay
    """
    #  void QQuickPopupPrivate::toggleOverlay()
    self.uglySide.call('ritual_ZN18QQuickPopupPrivate13toggleOverlayEv')

  @overload(QPalette)
  def updateContentPalettes(self, parentPalette: QPalette) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::updateContentPalettes(const QPalette
    &parentPalette)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#updateContentPalettes

    Parameters
    ----------

    parentPalette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QQuickPopupPrivate::updateContentPalettes(const QPalette
    #      &parentPalette)
    self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate21updateContentPalettesERK8QPalette',
        self._valueOf(parentPalette),
    )

  def showDimmer(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::showDimmer()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#showDimmer
    """
    #  void QQuickPopupPrivate::showDimmer()
    ritual = 'ritual_ZN18QQuickPopupPrivate10showDimmerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickPopupPrivate10showDimmerEv'
    self.uglySide.call(ritual)

  def hideDimmer(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::hideDimmer()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#hideDimmer
    """
    #  void QQuickPopupPrivate::hideDimmer()
    ritual = 'ritual_ZN18QQuickPopupPrivate10hideDimmerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickPopupPrivate10hideDimmerEv'
    self.uglySide.call(ritual)

  def resizeDimmer(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::resizeDimmer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#resizeDimmer
    """
    #  void QQuickPopupPrivate::resizeDimmer()
    ritual = 'ritual_ZN18QQuickPopupPrivate12resizeDimmerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickPopupPrivate12resizeDimmerEv'
    self.uglySide.call(ritual)

  def prepareEnterTransition(self) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::prepareEnterTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#prepareEnterTransition
    """
    #  bool QQuickPopupPrivate::prepareEnterTransition()
    ritual = 'ritual_ZN18QQuickPopupPrivate22prepareEnterTransitionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickPopupPrivate22prepareEnterTransitionEv'
    return self.uglySide.call(ritual)

  def prepareExitTransition(self) -> bool:
    """
    Calls Qt's 'bool QQuickPopupPrivate::prepareExitTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#prepareExitTransition
    """
    #  bool QQuickPopupPrivate::prepareExitTransition()
    ritual = 'ritual_ZN18QQuickPopupPrivate21prepareExitTransitionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickPopupPrivate21prepareExitTransitionEv'
    return self.uglySide.call(ritual)

  def finalizeEnterTransition(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::finalizeEnterTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#finalizeEnterTransition
    """
    #  void QQuickPopupPrivate::finalizeEnterTransition()
    ritual = 'ritual_ZN18QQuickPopupPrivate23finalizeEnterTransitionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickPopupPrivate23finalizeEnterTransitionEv'
    self.uglySide.call(ritual)

  def finalizeExitTransition(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::finalizeExitTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#finalizeExitTransition
    """
    #  void QQuickPopupPrivate::finalizeExitTransition()
    ritual = 'ritual_ZN18QQuickPopupPrivate22finalizeExitTransitionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickPopupPrivate22finalizeExitTransitionEv'
    self.uglySide.call(ritual)

  def opened(self) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::opened()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#opened
    """
    #  void QQuickPopupPrivate::opened()
    ritual = 'ritual_ZN18QQuickPopupPrivate6openedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickPopupPrivate6openedEv'
    self.uglySide.call(ritual)

  def getAnchors(self) -> Optional[QQuickPopupAnchors]:
    """
    Calls Qt's 'QQuickPopupAnchors *QQuickPopupPrivate::getAnchors()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpopupprivate.html#getAnchors

    Returns
    -------

    Optional[QQuickPopupAnchors]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPopupAnchors *QQuickPopupPrivate::getAnchors()
    address = self.uglySide.call(
        'ritual_ZN18QQuickPopupPrivate10getAnchorsEv',
    )
    from . import QQuickPopupAnchors
    return QQuickPopupAnchors._cuteAt(address)

  def getPositioner(self) -> Optional[QQuickPopupPositioner]:
    """
    Calls Qt's 'QQuickPopupPositioner *QQuickPopupPrivate::getPositioner()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#getPositioner

    Returns
    -------

    Optional[QQuickPopupPositioner]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPopupPositioner *QQuickPopupPrivate::getPositioner()
    ritual = 'ritual_ZN18QQuickPopupPrivate13getPositionerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQuickPopupPrivate13getPositionerEv'
    address = self.uglySide.call(ritual)
    from . import QQuickPopupPositioner
    return QQuickPopupPositioner._cuteAt(address)

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::itemDestroyed(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickPopupPrivate::itemDestroyed(QQuickItem *item)
    ritual = 'ritual_ZN18QQuickPopupPrivate13itemDestroyedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQuickPopupPrivate13itemDestroyedEP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QPalette)
  def updateChildrenPalettes(self, parentPalette: QPalette) -> None:
    """
    Calls Qt's 'void QQuickPopupPrivate::updateChildrenPalettes(const
    QPalette &parentPalette)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpopupprivate.html#updateChildrenPalettes

    Parameters
    ----------

    parentPalette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QQuickPopupPrivate::updateChildrenPalettes(const QPalette
    #      &parentPalette)
    ritual = (
        'ritual_ZN18QQuickPopupPrivate22updateChildrenPalettesERK8QPalette')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQuickPopupPrivate22updateChildrenPalettesERK8QPa'
          'lette')
    self.uglySide.call(ritual, self._valueOf(parentPalette))

  @staticmethod
  def contentChildren(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickItem>
    QQuickPopupPrivate::contentChildren()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQuickPopupPrivate.contentChildren' has no cute function yet. "
        "Qt's 'QQmlListProperty<QQuickItem> "
        "QQuickPopupPrivate::contentChildren()': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def contentData(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject> QQuickPopupPrivate::contentData()': gives
    a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickPopupPrivate.contentData' has no cute function yet. Qt's "
        "'QQmlListProperty<QObject> QQuickPopupPrivate::contentData()': "
        "gives a type Python has no way to take yet.")
