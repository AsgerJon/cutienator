"""
QTabBarPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtabbar_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTabBarPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QAbstractAnimation, QHash, QList, QVariantAnimation
from . import QTabBar, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPoint, QRect, QSize, QVariant
  from ..QtGui import QIcon
  from . import QStyleOptionTab, QStyleOptionTabBarBase
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QSize = WAIT['QSize']
  QStyleOptionTab = WAIT['QStyleOptionTab']
  QStyleOptionTabBarBase = WAIT['QStyleOptionTabBarBase']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTabBarPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QTabBarPrivate: a plain Python object standing in
  front of one C++ QTabBarPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QTabBarPrivate is built
  on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTabBarPrivate that has a ritual and that Python can
  call so far, 30 names in all: 'q_func', 'calculateFirstLastVisible',
  'selectNewCurrentIndexFrom', 'calculateNewPosition', 'slide', 'init', 'at',
  'indexAtPos', 'isAnimated', 'validIndex', 'setCurrentNextEnabledIndex',
  'scrollTabs', 'closeTab', 'moveTab', 'moveTabFinished', 'refresh',
  'layoutTabs', 'layoutWidgets', 'layoutTab', 'updateMacBorderMetrics',
  'setupMovableTab', 'autoHideTabs', 'scrollRect', 'normalizedScrollRect',
  'hoveredTabIndex', 'initBasicStyleOption', 'makeVisible', 'lastVisibleTab',
  'initStyleBaseOption', 'killSwitchTabTimer'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QTabBarPrivate that Python
  can read are attributes, 33 in all: 'hoverRect', 'dragStartPosition',
  'mousePosition', 'accumulatedAngleDelta', 'iconSize', 'rightB', 'leftB',
  'movingTab', 'hoverIndex', 'switchTabCurrentIndex', 'elideMode',
  'selectionBehaviorOnRemove', 'shape', 'mouseButtons', 'currentIndex',
  'pressedIndex', 'firstVisible', 'lastVisible', 'scrollOffset',
  'layoutDirty', 'drawBase', 'elideModeSetByUser', 'useScrollButtons',
  'useScrollButtonsSetByUser', 'expanding', 'closeButtonOnTabs', 'movable',
  'dragInProgress', 'documentMode', 'autoHide', 'changeCurrentOnDrag',
  'tabList', 'textSizes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTabBar *QTabBarPrivate::q_func() const': takes in Python
    what 'QTabBar *QTabBarPrivate::q_func()' takes.
  - Qt's 'QTabBarPrivate::~QTabBarPrivate()': the destructor: Python never
    removes a C++ QTabBarPrivate.
  - Qt's 'const Tab *QTabBarPrivate::at(int index) const': takes in Python
    what 'Tab *QTabBarPrivate::at(int index)' takes.

  What has no ritual
  ------------------

  1 of the 35 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QTabBarPrivate is created at the first use, not by
    'QTabBarPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTabBarPrivate.
  - Each name of Qt's QTabBarPrivate that has no cute function yet,
    'isTabInMacUnifiedToolbarArea', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QTabBarPrivate, each a class in here as in
  #  C++.

  class Tab(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTabBarPrivate::Tab: a plain Python object standing
    in front of one C++ QTabBarPrivate::Tab.

    What exists
    -----------

    Every function of Qt's QTabBarPrivate::Tab that has a ritual and that
    Python can call so far, 1 name in all: 'startAnimation'. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QTabBarPrivate::Tab that Python can read are attributes, 18 in all:
    'text', 'toolTip', 'whatsThis', 'accessibleName', 'icon', 'rect',
    'minRect', 'maxRect', 'textColor', 'data', 'leftWidget', 'rightWidget',
    'shortcutId', 'lastTab', 'dragOffset', 'enabled', 'visible',
    'measuringMinimum'; see the section 'NAMESPACE'.

    What has no ritual
    ------------------

    4 of the 6 functions Qt declares: 4 forbidden.

    What to expect
    --------------

    - The C++ QTabBarPrivate::Tab is created at the first use, not by
      'QTabBarPrivate::Tab(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QTabBarPrivate::Tab.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QIcon = WAIT['QIcon']
      QTabBarPrivate = WAIT['QTabBarPrivate']

    #  The classes Qt writes inside QTabBarPrivate::Tab, each a class in here
    #  as in C++.

    class TabBarAnimation(QVariantAnimation):
      """
      The cute side of Qt's QTabBarPrivate::Tab::TabBarAnimation: a plain
      Python object standing in front of one C++
      QTabBarPrivate::Tab::TabBarAnimation.

      It is built on the cute 'QVariantAnimation', as Qt's
      QTabBarPrivate::Tab::TabBarAnimation is built on Qt's
      QVariantAnimation, and has everything that class has.

      What exists
      -----------

      Every function of Qt's QTabBarPrivate::Tab::TabBarAnimation that has a
      ritual and that Python can call so far, 2 names in all:
      'updateCurrentValue', 'updateState'. None can be made from Python: one
      comes out of a function of another class that gives one back. The data
      members of Qt's QTabBarPrivate::Tab::TabBarAnimation that Python can
      read are attributes, 1 in all: 'priv'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QTabBarPrivate::Tab::TabBarAnimation::TabBarAnimation(Tab *t,
        QTabBarPrivate *_priv)': names a class it is written two deep inside.
      - Qt's 'reads the data member Tab *
        QTabBarPrivate::Tab::TabBarAnimation::tab': gives a class it is
        written two deep inside.

      What to expect
      --------------

      - The C++ QTabBarPrivate::Tab::TabBarAnimation is created at the first
        use, not by 'QTabBarPrivate::Tab::TabBarAnimation(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - Python never removes the C++ QTabBarPrivate::Tab::TabBarAnimation.
      - Qt tells when it has removed the C++
        QTabBarPrivate::Tab::TabBarAnimation. Every call on the cute object,
        and every use of it as an argument, then raises 'RuntimeError', and
        nothing reaches C++.
      - Each name of Qt's QTabBarPrivate::Tab::TabBarAnimation that has no
        cute function yet, '__init__', holds a function that raises
        'NotImplementedError', and its docstring says why.
      """

      #  The cute classes this class names and is not built on. Each waits
      #  until it is made; see 'WAIT'. A type checker reads the imports at
      #  the top of the file instead.
      if not TYPE_CHECKING:
        QVariant = WAIT['QVariant']

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QTabBarPrivate::Tab::TabBarAnimation'

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QTabBarPrivate::Tab::TabBarAnimation, each
      #  read and written by rituals of its own. A member that is a value of
      #  a class is read in place: what reading it gives stands for the
      #  member itself, so a change made through it changes this object, as
      #  in C++. One that cannot be changed has no function writing it, and
      #  writing it is refused.
      priv = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @priv.GET
      def _getPriv(self) -> Optional[QTabBarPrivate]:
        """
        Reads Qt's data member 'QTabBarPrivate *
        QTabBarPrivate::Tab::TabBarAnimation::priv'.
        """
        #  reads the data member QTabBarPrivate *
        #      QTabBarPrivate::Tab::TabBarAnimation::priv
        address = self.uglySide.call(
            'ritual_get_14QTabBarPrivate3Tab15TabBarAnimation4priv',
        )
        return QTabBarPrivate._cuteAt(address)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @priv.SET
      def _setPriv(self, value: QTabBarPrivate) -> None:
        """
        Writes Qt's data member 'QTabBarPrivate *
        QTabBarPrivate::Tab::TabBarAnimation::priv'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        if not isinstance(value, (QTabBarPrivate, NoneType)):
          raise TypeException('priv', value, QTabBarPrivate, NoneType)
        #  writes the data member QTabBarPrivate *
        #      QTabBarPrivate::Tab::TabBarAnimation::priv
        self.uglySide.call(
            'ritual_set_14QTabBarPrivate3Tab15TabBarAnimation4priv',
            self._addressOf(value),
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @staticmethod
      def __init__(*__, **_) -> Never:
        """
        Qt's 'QTabBarPrivate::Tab::TabBarAnimation::TabBarAnimation(Tab *t,
        QTabBarPrivate *_priv)': names a class it is written two deep inside.
        """
        raise NotImplementedError(
            "'QTabBarPrivate.Tab.TabBarAnimation.__init__' has no cute "
            "function yet. Qt's "
            "'QTabBarPrivate::Tab::TabBarAnimation::TabBarAnimation(Tab *t, "
            "QTabBarPrivate *_priv)': names a class it is written two deep "
            "inside.")

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload(QVariant)
      def updateCurrentValue(self, current: QVariant) -> None:
        """
        Calls Qt's 'void
        QTabBarPrivate::Tab::TabBarAnimation::updateCurrentValue(const
        QVariant &current)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qtabbarprivate-tab-tabbaranimation.html

        Parameters
        ----------

        current : QVariant
          Passed on as a value: Qt reads the C++ QVariant, which stays
          Python's own.
        """
        #  void
        #      QTabBarPrivate::Tab::TabBarAnimation::updateCurrentValue(const
        #      QVariant &current)
        ritual = (
            'ritual_ZN14QTabBarPrivate3Tab15TabBarAnimation18updateCurrentV'
            'alueERK8QVariant')
        if self.uglySide.isOurs():
          ritual = (
              'ritual_own_ZN14QTabBarPrivate3Tab15TabBarAnimation18updateCu'
              'rrentValueERK8QVariant')
        self.uglySide.call(ritual, self._valueOf(current))

      @overload(QAbstractAnimation.State, QAbstractAnimation.State)
      def updateState(
          self,
          newState: QAbstractAnimation.State,
          State: QAbstractAnimation.State,
      ) -> None:
        """
        Calls Qt's 'void
        QTabBarPrivate::Tab::TabBarAnimation::updateState(State newState,
        State a1)'.

        Qt's own words:
        https://doc.qt.io/qt-6/qtabbarprivate-tab-tabbaranimation.html

        Parameters
        ----------

        newState : QAbstractAnimation.State
          Passed on as its number.

        State : QAbstractAnimation.State
          Passed on as its number.
        """
        #  void QTabBarPrivate::Tab::TabBarAnimation::updateState(State
        #      newState, State a1)
        ritual = (
            'ritual_ZN14QTabBarPrivate3Tab15TabBarAnimation11updateStateEN1'
            '8QAbstractAnimation5StateES3_')
        if self.uglySide.isOurs():
          ritual = (
              'ritual_own_ZN14QTabBarPrivate3Tab15TabBarAnimation11updateSt'
              'ateEN18QAbstractAnimation5StateES3_')
        self.uglySide.call(ritual, newState.value, State.value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTabBarPrivate::Tab'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTabBarPrivate::Tab, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    text = Field()
    toolTip = Field()
    whatsThis = Field()
    accessibleName = Field()
    icon = Field()
    rect = Field()
    minRect = Field()
    maxRect = Field()
    textColor = Field()
    data = Field()
    leftWidget = Field()
    rightWidget = Field()
    shortcutId = Field()
    lastTab = Field()
    dragOffset = Field()
    enabled = Field()
    visible = Field()
    measuringMinimum = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @text.GET
    def _getText(self) -> str:
      """
      Reads Qt's data member 'QString QTabBarPrivate::Tab::text'.
      """
      #  reads the data member QString QTabBarPrivate::Tab::text
      return self.uglySide.call('ritual_get_14QTabBarPrivate3Tab4text')

    @toolTip.GET
    def _getToolTip(self) -> str:
      """
      Reads Qt's data member 'QString QTabBarPrivate::Tab::toolTip'.
      """
      #  reads the data member QString QTabBarPrivate::Tab::toolTip
      return self.uglySide.call('ritual_get_14QTabBarPrivate3Tab7toolTip')

    @whatsThis.GET
    def _getWhatsThis(self) -> str:
      """
      Reads Qt's data member 'QString QTabBarPrivate::Tab::whatsThis'.
      """
      #  reads the data member QString QTabBarPrivate::Tab::whatsThis
      return self.uglySide.call('ritual_get_14QTabBarPrivate3Tab9whatsThis')

    @accessibleName.GET
    def _getAccessibleName(self) -> str:
      """
      Reads Qt's data member 'QString QTabBarPrivate::Tab::accessibleName'.
      """
      #  reads the data member QString QTabBarPrivate::Tab::accessibleName
      return self.uglySide.call(
          'ritual_get_14QTabBarPrivate3Tab14accessibleName',
      )

    @icon.GET
    def _getIcon(self) -> QIcon:
      """
      Reads Qt's data member 'QIcon QTabBarPrivate::Tab::icon' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QTabBarPrivate::Tab. It keeps this object alive while it
      is held.
      """
      #  reads the data member QIcon QTabBarPrivate::Tab::icon
      address = self.uglySide.call('ritual_get_14QTabBarPrivate3Tab4icon')
      from ..QtGui import QIcon
      return QIcon._cuteInside(address, self)

    @rect.GET
    def _getRect(self) -> QRect:
      """
      Reads Qt's data member 'QRect QTabBarPrivate::Tab::rect' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QTabBarPrivate::Tab. It keeps this object alive while it
      is held.
      """
      #  reads the data member QRect QTabBarPrivate::Tab::rect
      address = self.uglySide.call('ritual_get_14QTabBarPrivate3Tab4rect')
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @minRect.GET
    def _getMinRect(self) -> QRect:
      """
      Reads Qt's data member 'QRect QTabBarPrivate::Tab::minRect' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QTabBarPrivate::Tab. It keeps this object alive while
      it is held.
      """
      #  reads the data member QRect QTabBarPrivate::Tab::minRect
      address = self.uglySide.call('ritual_get_14QTabBarPrivate3Tab7minRect')
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @maxRect.GET
    def _getMaxRect(self) -> QRect:
      """
      Reads Qt's data member 'QRect QTabBarPrivate::Tab::maxRect' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QTabBarPrivate::Tab. It keeps this object alive while
      it is held.
      """
      #  reads the data member QRect QTabBarPrivate::Tab::maxRect
      address = self.uglySide.call('ritual_get_14QTabBarPrivate3Tab7maxRect')
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @textColor.GET
    def _getTextColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor QTabBarPrivate::Tab::textColor' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QTabBarPrivate::Tab. It keeps this object alive
      while it is held.
      """
      #  reads the data member QColor QTabBarPrivate::Tab::textColor
      address = self.uglySide.call(
          'ritual_get_14QTabBarPrivate3Tab9textColor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @data.GET
    def _getData(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant QTabBarPrivate::Tab::data' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QTabBarPrivate::Tab. It keeps this object alive while
      it is held.
      """
      #  reads the data member QVariant QTabBarPrivate::Tab::data
      address = self.uglySide.call('ritual_get_14QTabBarPrivate3Tab4data')
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    @leftWidget.GET
    def _getLeftWidget(self) -> Optional[QWidget]:
      """
      Reads Qt's data member 'QWidget * QTabBarPrivate::Tab::leftWidget'.
      """
      #  reads the data member QWidget * QTabBarPrivate::Tab::leftWidget
      address = self.uglySide.call(
          'ritual_get_14QTabBarPrivate3Tab10leftWidget',
      )
      from . import QWidget
      return QWidget._cuteAt(address)

    @rightWidget.GET
    def _getRightWidget(self) -> Optional[QWidget]:
      """
      Reads Qt's data member 'QWidget * QTabBarPrivate::Tab::rightWidget'.
      """
      #  reads the data member QWidget * QTabBarPrivate::Tab::rightWidget
      address = self.uglySide.call(
          'ritual_get_14QTabBarPrivate3Tab11rightWidget',
      )
      from . import QWidget
      return QWidget._cuteAt(address)

    @shortcutId.GET
    def _getShortcutId(self) -> int:
      """
      Reads Qt's data member 'int QTabBarPrivate::Tab::shortcutId'.
      """
      #  reads the data member int QTabBarPrivate::Tab::shortcutId
      return self.uglySide.call(
          'ritual_get_14QTabBarPrivate3Tab10shortcutId',
      )

    @lastTab.GET
    def _getLastTab(self) -> int:
      """
      Reads Qt's data member 'int QTabBarPrivate::Tab::lastTab'.
      """
      #  reads the data member int QTabBarPrivate::Tab::lastTab
      return self.uglySide.call('ritual_get_14QTabBarPrivate3Tab7lastTab')

    @dragOffset.GET
    def _getDragOffset(self) -> int:
      """
      Reads Qt's data member 'int QTabBarPrivate::Tab::dragOffset'.
      """
      #  reads the data member int QTabBarPrivate::Tab::dragOffset
      return self.uglySide.call(
          'ritual_get_14QTabBarPrivate3Tab10dragOffset',
      )

    @enabled.GET
    def _getEnabled(self) -> int:
      """
      Reads Qt's data member 'uint QTabBarPrivate::Tab::enabled'.
      """
      #  reads the data member uint QTabBarPrivate::Tab::enabled
      return self.uglySide.call('ritual_get_14QTabBarPrivate3Tab7enabled')

    @visible.GET
    def _getVisible(self) -> int:
      """
      Reads Qt's data member 'uint QTabBarPrivate::Tab::visible'.
      """
      #  reads the data member uint QTabBarPrivate::Tab::visible
      return self.uglySide.call('ritual_get_14QTabBarPrivate3Tab7visible')

    @measuringMinimum.GET
    def _getMeasuringMinimum(self) -> int:
      """
      Reads Qt's data member 'uint QTabBarPrivate::Tab::measuringMinimum'.
      """
      #  reads the data member uint QTabBarPrivate::Tab::measuringMinimum
      return self.uglySide.call(
          'ritual_get_14QTabBarPrivate3Tab16measuringMinimum',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @text.SET
    def _setText(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QTabBarPrivate::Tab::text'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('text', value, str)
      #  writes the data member QString QTabBarPrivate::Tab::text
      self.uglySide.call('ritual_set_14QTabBarPrivate3Tab4text', value)

    @toolTip.SET
    def _setToolTip(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QTabBarPrivate::Tab::toolTip'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('toolTip', value, str)
      #  writes the data member QString QTabBarPrivate::Tab::toolTip
      self.uglySide.call('ritual_set_14QTabBarPrivate3Tab7toolTip', value)

    @whatsThis.SET
    def _setWhatsThis(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QTabBarPrivate::Tab::whatsThis'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('whatsThis', value, str)
      #  writes the data member QString QTabBarPrivate::Tab::whatsThis
      self.uglySide.call('ritual_set_14QTabBarPrivate3Tab9whatsThis', value)

    @accessibleName.SET
    def _setAccessibleName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QTabBarPrivate::Tab::accessibleName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('accessibleName', value, str)
      #  writes the data member QString QTabBarPrivate::Tab::accessibleName
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab14accessibleName', value,
      )

    @icon.SET
    def _setIcon(self, value: QIcon) -> None:
      """
      Writes Qt's data member 'QIcon QTabBarPrivate::Tab::icon'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QIcon
      if not isinstance(value, QIcon):
        raise TypeException('icon', value, QIcon)
      #  writes the data member QIcon QTabBarPrivate::Tab::icon
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab4icon', self._valueOf(value),
      )

    @rect.SET
    def _setRect(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect QTabBarPrivate::Tab::rect'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('rect', value, QRect)
      #  writes the data member QRect QTabBarPrivate::Tab::rect
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab4rect', self._valueOf(value),
      )

    @minRect.SET
    def _setMinRect(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect QTabBarPrivate::Tab::minRect'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('minRect', value, QRect)
      #  writes the data member QRect QTabBarPrivate::Tab::minRect
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab7minRect', self._valueOf(value),
      )

    @maxRect.SET
    def _setMaxRect(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect QTabBarPrivate::Tab::maxRect'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('maxRect', value, QRect)
      #  writes the data member QRect QTabBarPrivate::Tab::maxRect
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab7maxRect', self._valueOf(value),
      )

    @textColor.SET
    def _setTextColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor QTabBarPrivate::Tab::textColor'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('textColor', value, QColor)
      #  writes the data member QColor QTabBarPrivate::Tab::textColor
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab9textColor', self._valueOf(value),
      )

    @data.SET
    def _setData(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant QTabBarPrivate::Tab::data'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('data', value, QVariant)
      #  writes the data member QVariant QTabBarPrivate::Tab::data
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab4data', self._valueOf(value),
      )

    @leftWidget.SET
    def _setLeftWidget(self, value: QWidget) -> None:
      """
      Writes Qt's data member 'QWidget * QTabBarPrivate::Tab::leftWidget'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QWidget
      if not isinstance(value, (QWidget, NoneType)):
        raise TypeException('leftWidget', value, QWidget, NoneType)
      #  writes the data member QWidget * QTabBarPrivate::Tab::leftWidget
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab10leftWidget',
          self._addressOf(value),
      )

    @rightWidget.SET
    def _setRightWidget(self, value: QWidget) -> None:
      """
      Writes Qt's data member 'QWidget * QTabBarPrivate::Tab::rightWidget'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QWidget
      if not isinstance(value, (QWidget, NoneType)):
        raise TypeException('rightWidget', value, QWidget, NoneType)
      #  writes the data member QWidget * QTabBarPrivate::Tab::rightWidget
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab11rightWidget',
          self._addressOf(value),
      )

    @shortcutId.SET
    def _setShortcutId(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTabBarPrivate::Tab::shortcutId'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('shortcutId', value, int)
      #  writes the data member int QTabBarPrivate::Tab::shortcutId
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab10shortcutId', value,
      )

    @lastTab.SET
    def _setLastTab(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTabBarPrivate::Tab::lastTab'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('lastTab', value, int)
      #  writes the data member int QTabBarPrivate::Tab::lastTab
      self.uglySide.call('ritual_set_14QTabBarPrivate3Tab7lastTab', value)

    @dragOffset.SET
    def _setDragOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTabBarPrivate::Tab::dragOffset'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('dragOffset', value, int)
      #  writes the data member int QTabBarPrivate::Tab::dragOffset
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab10dragOffset', value,
      )

    @enabled.SET
    def _setEnabled(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QTabBarPrivate::Tab::enabled'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('enabled', value, int)
      #  writes the data member uint QTabBarPrivate::Tab::enabled
      self.uglySide.call('ritual_set_14QTabBarPrivate3Tab7enabled', value)

    @visible.SET
    def _setVisible(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QTabBarPrivate::Tab::visible'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('visible', value, int)
      #  writes the data member uint QTabBarPrivate::Tab::visible
      self.uglySide.call('ritual_set_14QTabBarPrivate3Tab7visible', value)

    @measuringMinimum.SET
    def _setMeasuringMinimum(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QTabBarPrivate::Tab::measuringMinimum'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('measuringMinimum', value, int)
      #  writes the data member uint QTabBarPrivate::Tab::measuringMinimum
      self.uglySide.call(
          'ritual_set_14QTabBarPrivate3Tab16measuringMinimum', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QIcon, str)
    def __init__(self, ico: QIcon, txt: str) -> None:
      """
      Notes what was given, for Qt's 'QTabBarPrivate::Tab::Tab(const QIcon
      &ico, const QString &txt)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate-tab.html#Tab

      Parameters
      ----------

      ico : QIcon
        Passed on as a value: Qt reads the C++ QIcon, which stays Python's
        own.

      txt : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QTabBarPrivate::Tab::Tab(const QIcon &ico, const QString &txt)
      self._noteCreation(QTabBarPrivate.Tab, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN14QTabBarPrivate3TabC1ERK5QIconRK7QString',
          self._valueOf(ico), txt,
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QTabBarPrivate, int)
    @overload(NoneType, int)
    def startAnimation(
        self,
        priv: Optional[QTabBarPrivate],
        duration: int,
    ) -> None:
      """
      Calls Qt's 'void QTabBarPrivate::Tab::startAnimation(QTabBarPrivate
      *priv, int duration)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtabbarprivate-tab.html#startAnimation

      Parameters
      ----------

      priv : Optional[QTabBarPrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      duration : int
        Passed on as it is.
      """
      #  void QTabBarPrivate::Tab::startAnimation(QTabBarPrivate *priv, int
      #      duration)
      self.uglySide.call(
          'ritual_ZN14QTabBarPrivate3Tab14startAnimationEPS_i',
          self._addressOf(priv), duration,
      )

  #  Qt's 'QList<QTabBarPrivate::Tab *>': the list of QTabBarPrivate::Tab,
  #  which 'QList[Tab]' gives. It is made here, so that there is one as soon
  #  as there can be a QTabBarPrivate::Tab.
  QList.createSpecialization(
      Tab, 'address',
      make='ritual_list_make_QTabBarPrivate__Tab_ptr',
      add='ritual_list_add_QTabBarPrivate__Tab_ptr',
      size='ritual_list_size_QTabBarPrivate__Tab_ptr',
      at='ritual_list_at_QTabBarPrivate__Tab_ptr',
      drop='ritual_list_drop_QTabBarPrivate__Tab_ptr',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QStyleOptionTabBarBase, QTabBar, QSize)
  @overload(QStyleOptionTabBarBase, NoneType, QSize)
  @overload(NoneType, QTabBar, QSize)
  @overload(NoneType, NoneType, QSize)
  def initStyleBaseOption(
      optTabBase: Optional[QStyleOptionTabBarBase],
      tabbar: Optional[QTabBar],
      size: QSize,
  ) -> None:
    """
    Calls Qt's 'void
    QTabBarPrivate::initStyleBaseOption(QStyleOptionTabBarBase *optTabBase,
    QTabBar *tabbar, QSize size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#initStyleBaseOption

    Parameters
    ----------

    optTabBase : Optional[QStyleOptionTabBarBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    tabbar : Optional[QTabBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QTabBarPrivate::initStyleBaseOption(QStyleOptionTabBarBase
    #      *optTabBase, QTabBar *tabbar, QSize size)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN14QTabBarPrivate19initStyleBaseOptionEP22QStyleOptionTabB'
        'arBaseP7QTabBar5QSize',
        CuteMixin._addressOf(optTabBase), CuteMixin._addressOf(tabbar),
        CuteMixin._valueOf(size),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTabBarPrivate'

  #  A C++ QTabBarPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTabBarPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTabBarPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  hoverRect = Field()
  dragStartPosition = Field()
  mousePosition = Field()
  accumulatedAngleDelta = Field()
  iconSize = Field()
  rightB = Field()
  leftB = Field()
  movingTab = Field()
  hoverIndex = Field()
  switchTabCurrentIndex = Field()
  elideMode = Field()
  selectionBehaviorOnRemove = Field()
  shape = Field()
  mouseButtons = Field()
  currentIndex = Field()
  pressedIndex = Field()
  firstVisible = Field()
  lastVisible = Field()
  scrollOffset = Field()
  layoutDirty = Field()
  drawBase = Field()
  elideModeSetByUser = Field()
  useScrollButtons = Field()
  useScrollButtonsSetByUser = Field()
  expanding = Field()
  closeButtonOnTabs = Field()
  movable = Field()
  dragInProgress = Field()
  documentMode = Field()
  autoHide = Field()
  changeCurrentOnDrag = Field()
  tabList = Field()
  textSizes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hoverRect.GET
  def _getHoverRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QTabBarPrivate::hoverRect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QTabBarPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QTabBarPrivate::hoverRect
    address = self.uglySide.call('ritual_get_14QTabBarPrivate9hoverRect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @dragStartPosition.GET
  def _getDragStartPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QTabBarPrivate::dragStartPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTabBarPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPoint QTabBarPrivate::dragStartPosition
    address = self.uglySide.call(
        'ritual_get_14QTabBarPrivate17dragStartPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @mousePosition.GET
  def _getMousePosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QTabBarPrivate::mousePosition' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QTabBarPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QTabBarPrivate::mousePosition
    address = self.uglySide.call(
        'ritual_get_14QTabBarPrivate13mousePosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @accumulatedAngleDelta.GET
  def _getAccumulatedAngleDelta(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QTabBarPrivate::accumulatedAngleDelta' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTabBarPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPoint QTabBarPrivate::accumulatedAngleDelta
    address = self.uglySide.call(
        'ritual_get_14QTabBarPrivate21accumulatedAngleDelta',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @iconSize.GET
  def _getIconSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QTabBarPrivate::iconSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTabBarPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QTabBarPrivate::iconSize
    address = self.uglySide.call('ritual_get_14QTabBarPrivate8iconSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @rightB.GET
  def _getRightB(self) -> Optional[QToolButton]:
    """
    Reads Qt's data member 'QToolButton * QTabBarPrivate::rightB'.
    """
    #  reads the data member QToolButton * QTabBarPrivate::rightB
    address = self.uglySide.call('ritual_get_14QTabBarPrivate6rightB')
    from . import QToolButton
    return QToolButton._cuteAt(address)

  @leftB.GET
  def _getLeftB(self) -> Optional[QToolButton]:
    """
    Reads Qt's data member 'QToolButton * QTabBarPrivate::leftB'.
    """
    #  reads the data member QToolButton * QTabBarPrivate::leftB
    address = self.uglySide.call('ritual_get_14QTabBarPrivate5leftB')
    from . import QToolButton
    return QToolButton._cuteAt(address)

  @movingTab.GET
  def _getMovingTab(self) -> Optional[QMovableTabWidget]:
    """
    Reads Qt's data member 'QMovableTabWidget * QTabBarPrivate::movingTab'.
    """
    #  reads the data member QMovableTabWidget * QTabBarPrivate::movingTab
    address = self.uglySide.call('ritual_get_14QTabBarPrivate9movingTab')
    from . import QMovableTabWidget
    return QMovableTabWidget._cuteAt(address)

  @hoverIndex.GET
  def _getHoverIndex(self) -> int:
    """
    Reads Qt's data member 'int QTabBarPrivate::hoverIndex'.
    """
    #  reads the data member int QTabBarPrivate::hoverIndex
    return self.uglySide.call('ritual_get_14QTabBarPrivate10hoverIndex')

  @switchTabCurrentIndex.GET
  def _getSwitchTabCurrentIndex(self) -> int:
    """
    Reads Qt's data member 'int QTabBarPrivate::switchTabCurrentIndex'.
    """
    #  reads the data member int QTabBarPrivate::switchTabCurrentIndex
    return self.uglySide.call(
        'ritual_get_14QTabBarPrivate21switchTabCurrentIndex',
    )

  @elideMode.GET
  def _getElideMode(self) -> Qt.TextElideMode:
    """
    Reads Qt's data member 'Qt::TextElideMode QTabBarPrivate::elideMode'.
    """
    #  reads the data member Qt::TextElideMode QTabBarPrivate::elideMode
    return Qt.TextElideMode(self.uglySide.call(
        'ritual_get_14QTabBarPrivate9elideMode',
    ))

  @selectionBehaviorOnRemove.GET
  def _getSelectionBehaviorOnRemove(self) -> QTabBar.SelectionBehavior:
    """
    Reads Qt's data member 'QTabBar::SelectionBehavior
    QTabBarPrivate::selectionBehaviorOnRemove'.
    """
    #  reads the data member QTabBar::SelectionBehavior
    #      QTabBarPrivate::selectionBehaviorOnRemove
    return QTabBar.SelectionBehavior(self.uglySide.call(
        'ritual_get_14QTabBarPrivate25selectionBehaviorOnRemove',
    ))

  @shape.GET
  def _getShape(self) -> QTabBar.Shape:
    """
    Reads Qt's data member 'QTabBar::Shape QTabBarPrivate::shape'.
    """
    #  reads the data member QTabBar::Shape QTabBarPrivate::shape
    return QTabBar.Shape(self.uglySide.call(
        'ritual_get_14QTabBarPrivate5shape',
    ))

  @mouseButtons.GET
  def _getMouseButtons(self) -> Qt.MouseButtons:
    """
    Reads Qt's data member 'Qt::MouseButtons QTabBarPrivate::mouseButtons'.
    """
    #  reads the data member Qt::MouseButtons QTabBarPrivate::mouseButtons
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_get_14QTabBarPrivate12mouseButtons',
    ))

  @currentIndex.GET
  def _getCurrentIndex(self) -> int:
    """
    Reads Qt's data member 'int QTabBarPrivate::currentIndex'.
    """
    #  reads the data member int QTabBarPrivate::currentIndex
    return self.uglySide.call('ritual_get_14QTabBarPrivate12currentIndex')

  @pressedIndex.GET
  def _getPressedIndex(self) -> int:
    """
    Reads Qt's data member 'int QTabBarPrivate::pressedIndex'.
    """
    #  reads the data member int QTabBarPrivate::pressedIndex
    return self.uglySide.call('ritual_get_14QTabBarPrivate12pressedIndex')

  @firstVisible.GET
  def _getFirstVisible(self) -> int:
    """
    Reads Qt's data member 'int QTabBarPrivate::firstVisible'.
    """
    #  reads the data member int QTabBarPrivate::firstVisible
    return self.uglySide.call('ritual_get_14QTabBarPrivate12firstVisible')

  @lastVisible.GET
  def _getLastVisible(self) -> int:
    """
    Reads Qt's data member 'int QTabBarPrivate::lastVisible'.
    """
    #  reads the data member int QTabBarPrivate::lastVisible
    return self.uglySide.call('ritual_get_14QTabBarPrivate11lastVisible')

  @scrollOffset.GET
  def _getScrollOffset(self) -> int:
    """
    Reads Qt's data member 'int QTabBarPrivate::scrollOffset'.
    """
    #  reads the data member int QTabBarPrivate::scrollOffset
    return self.uglySide.call('ritual_get_14QTabBarPrivate12scrollOffset')

  @layoutDirty.GET
  def _getLayoutDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::layoutDirty'.
    """
    #  reads the data member bool QTabBarPrivate::layoutDirty
    return self.uglySide.call('ritual_get_14QTabBarPrivate11layoutDirty')

  @drawBase.GET
  def _getDrawBase(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::drawBase'.
    """
    #  reads the data member bool QTabBarPrivate::drawBase
    return self.uglySide.call('ritual_get_14QTabBarPrivate8drawBase')

  @elideModeSetByUser.GET
  def _getElideModeSetByUser(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::elideModeSetByUser'.
    """
    #  reads the data member bool QTabBarPrivate::elideModeSetByUser
    return self.uglySide.call(
        'ritual_get_14QTabBarPrivate18elideModeSetByUser',
    )

  @useScrollButtons.GET
  def _getUseScrollButtons(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::useScrollButtons'.
    """
    #  reads the data member bool QTabBarPrivate::useScrollButtons
    return self.uglySide.call(
        'ritual_get_14QTabBarPrivate16useScrollButtons',
    )

  @useScrollButtonsSetByUser.GET
  def _getUseScrollButtonsSetByUser(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::useScrollButtonsSetByUser'.
    """
    #  reads the data member bool QTabBarPrivate::useScrollButtonsSetByUser
    return self.uglySide.call(
        'ritual_get_14QTabBarPrivate25useScrollButtonsSetByUser',
    )

  @expanding.GET
  def _getExpanding(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::expanding'.
    """
    #  reads the data member bool QTabBarPrivate::expanding
    return self.uglySide.call('ritual_get_14QTabBarPrivate9expanding')

  @closeButtonOnTabs.GET
  def _getCloseButtonOnTabs(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::closeButtonOnTabs'.
    """
    #  reads the data member bool QTabBarPrivate::closeButtonOnTabs
    return self.uglySide.call(
        'ritual_get_14QTabBarPrivate17closeButtonOnTabs',
    )

  @movable.GET
  def _getMovable(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::movable'.
    """
    #  reads the data member bool QTabBarPrivate::movable
    return self.uglySide.call('ritual_get_14QTabBarPrivate7movable')

  @dragInProgress.GET
  def _getDragInProgress(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::dragInProgress'.
    """
    #  reads the data member bool QTabBarPrivate::dragInProgress
    return self.uglySide.call('ritual_get_14QTabBarPrivate14dragInProgress')

  @documentMode.GET
  def _getDocumentMode(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::documentMode'.
    """
    #  reads the data member bool QTabBarPrivate::documentMode
    return self.uglySide.call('ritual_get_14QTabBarPrivate12documentMode')

  @autoHide.GET
  def _getAutoHide(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::autoHide'.
    """
    #  reads the data member bool QTabBarPrivate::autoHide
    return self.uglySide.call('ritual_get_14QTabBarPrivate8autoHide')

  @changeCurrentOnDrag.GET
  def _getChangeCurrentOnDrag(self) -> bool:
    """
    Reads Qt's data member 'bool QTabBarPrivate::changeCurrentOnDrag'.
    """
    #  reads the data member bool QTabBarPrivate::changeCurrentOnDrag
    return self.uglySide.call(
        'ritual_get_14QTabBarPrivate19changeCurrentOnDrag',
    )

  @tabList.GET
  def _getTabList(self) -> QList[Tab]:
    """
    Reads Qt's data member 'QList<QTabBarPrivate::Tab *>
    QTabBarPrivate::tabList' in place: what it gives stands for the member
    itself, and a change made through it changes this QTabBarPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<Tab *> QTabBarPrivate::tabList
    address = self.uglySide.call('ritual_get_14QTabBarPrivate7tabList')
    return QList[QTabBarPrivate.Tab]._cuteInside(address, self)

  @textSizes.GET
  def _getTextSizes(self) -> QHash[str, QSize]:
    """
    Reads Qt's data member 'QHash<QString, QSize> QTabBarPrivate::textSizes'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QTabBarPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QHash<QString, QSize> QTabBarPrivate::textSizes
    address = self.uglySide.call('ritual_get_14QTabBarPrivate9textSizes')
    from ..QtCore import QSize
    return QHash[str, QSize]._cuteInside(address, self)

  @overload(int, int, int)
  def calculateNewPosition(self, from_: int, to: int, index: int) -> int:
    """
    Calls Qt's 'int QTabBarPrivate::calculateNewPosition(int from, int to,
    int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#calculateNewPosition

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  int QTabBarPrivate::calculateNewPosition(int from, int to, int index)
    #      const
    return self.uglySide.call(
        'ritual_ZNK14QTabBarPrivate20calculateNewPositionEiii',
        from_, to, index,
    )

  @overload(QPoint)
  def indexAtPos(self, p: QPoint) -> int:
    """
    Calls Qt's 'int QTabBarPrivate::indexAtPos(const QPoint &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#indexAtPos

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  int QTabBarPrivate::indexAtPos(const QPoint &p) const
    return self.uglySide.call(
        'ritual_ZNK14QTabBarPrivate10indexAtPosERK6QPoint', self._valueOf(p),
    )

  def isAnimated(self) -> bool:
    """
    Calls Qt's 'bool QTabBarPrivate::isAnimated() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#isAnimated
    """
    #  bool QTabBarPrivate::isAnimated() const
    return self.uglySide.call('ritual_ZNK14QTabBarPrivate10isAnimatedEv')

  @overload(int)
  def validIndex(self, index: int) -> bool:
    """
    Calls Qt's 'bool QTabBarPrivate::validIndex(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#validIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QTabBarPrivate::validIndex(int index) const
    return self.uglySide.call(
        'ritual_ZNK14QTabBarPrivate10validIndexEi', index,
    )

  @overload()
  @overload(int)
  def scrollRect(self, index: int = -1) -> QRect:
    """
    Calls Qt's 'QRect QTabBarPrivate::scrollRect(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#scrollRect

    Parameters
    ----------

    index : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QTabBarPrivate::scrollRect(int index) const
    address = self.uglySide.call(
        'ritual_ZNK14QTabBarPrivate10scrollRectEi', index,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload()
  @overload(int)
  def normalizedScrollRect(self, index: int = -1) -> QRect:
    """
    Calls Qt's 'QRect QTabBarPrivate::normalizedScrollRect(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#normalizedScrollRect

    Parameters
    ----------

    index : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QTabBarPrivate::normalizedScrollRect(int index) const
    address = self.uglySide.call(
        'ritual_ZNK14QTabBarPrivate20normalizedScrollRectEi', index,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def hoveredTabIndex(self) -> int:
    """
    Calls Qt's 'int QTabBarPrivate::hoveredTabIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#hoveredTabIndex
    """
    #  int QTabBarPrivate::hoveredTabIndex() const
    return self.uglySide.call(
        'ritual_ZNK14QTabBarPrivate15hoveredTabIndexEv',
    )

  def lastVisibleTab(self) -> Optional[Tab]:
    """
    Calls Qt's 'const Tab *QTabBarPrivate::lastVisibleTab() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#lastVisibleTab

    Returns
    -------

    Optional[Tab]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Tab *QTabBarPrivate::lastVisibleTab() const
    address = self.uglySide.call(
        'ritual_ZNK14QTabBarPrivate14lastVisibleTabEv',
    )
    return QTabBarPrivate.Tab._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hoverRect.SET
  def _setHoverRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QTabBarPrivate::hoverRect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('hoverRect', value, QRect)
    #  writes the data member QRect QTabBarPrivate::hoverRect
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate9hoverRect', self._valueOf(value),
    )

  @dragStartPosition.SET
  def _setDragStartPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QTabBarPrivate::dragStartPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('dragStartPosition', value, QPoint)
    #  writes the data member QPoint QTabBarPrivate::dragStartPosition
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate17dragStartPosition',
        self._valueOf(value),
    )

  @mousePosition.SET
  def _setMousePosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QTabBarPrivate::mousePosition'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('mousePosition', value, QPoint)
    #  writes the data member QPoint QTabBarPrivate::mousePosition
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate13mousePosition', self._valueOf(value),
    )

  @accumulatedAngleDelta.SET
  def _setAccumulatedAngleDelta(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QTabBarPrivate::accumulatedAngleDelta'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('accumulatedAngleDelta', value, QPoint)
    #  writes the data member QPoint QTabBarPrivate::accumulatedAngleDelta
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate21accumulatedAngleDelta',
        self._valueOf(value),
    )

  @iconSize.SET
  def _setIconSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QTabBarPrivate::iconSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('iconSize', value, QSize)
    #  writes the data member QSize QTabBarPrivate::iconSize
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate8iconSize', self._valueOf(value),
    )

  @rightB.SET
  def _setRightB(self, value: QToolButton) -> None:
    """
    Writes Qt's data member 'QToolButton * QTabBarPrivate::rightB'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QToolButton
    if not isinstance(value, (QToolButton, NoneType)):
      raise TypeException('rightB', value, QToolButton, NoneType)
    #  writes the data member QToolButton * QTabBarPrivate::rightB
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate6rightB', self._addressOf(value),
    )

  @leftB.SET
  def _setLeftB(self, value: QToolButton) -> None:
    """
    Writes Qt's data member 'QToolButton * QTabBarPrivate::leftB'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QToolButton
    if not isinstance(value, (QToolButton, NoneType)):
      raise TypeException('leftB', value, QToolButton, NoneType)
    #  writes the data member QToolButton * QTabBarPrivate::leftB
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate5leftB', self._addressOf(value),
    )

  @movingTab.SET
  def _setMovingTab(self, value: QMovableTabWidget) -> None:
    """
    Writes Qt's data member 'QMovableTabWidget * QTabBarPrivate::movingTab'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QMovableTabWidget
    if not isinstance(value, (QMovableTabWidget, NoneType)):
      raise TypeException('movingTab', value, QMovableTabWidget, NoneType)
    #  writes the data member QMovableTabWidget * QTabBarPrivate::movingTab
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate9movingTab', self._addressOf(value),
    )

  @hoverIndex.SET
  def _setHoverIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTabBarPrivate::hoverIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hoverIndex', value, int)
    #  writes the data member int QTabBarPrivate::hoverIndex
    self.uglySide.call('ritual_set_14QTabBarPrivate10hoverIndex', value)

  @switchTabCurrentIndex.SET
  def _setSwitchTabCurrentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTabBarPrivate::switchTabCurrentIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('switchTabCurrentIndex', value, int)
    #  writes the data member int QTabBarPrivate::switchTabCurrentIndex
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate21switchTabCurrentIndex', value,
    )

  @elideMode.SET
  def _setElideMode(self, value: Qt.TextElideMode) -> None:
    """
    Writes Qt's data member 'Qt::TextElideMode QTabBarPrivate::elideMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextElideMode):
      raise TypeException('elideMode', value, Qt.TextElideMode)
    #  writes the data member Qt::TextElideMode QTabBarPrivate::elideMode
    self.uglySide.call('ritual_set_14QTabBarPrivate9elideMode', value.value)

  @selectionBehaviorOnRemove.SET
  def _setSelectionBehaviorOnRemove(
      self,
      value: QTabBar.SelectionBehavior,
  ) -> None:
    """
    Writes Qt's data member 'QTabBar::SelectionBehavior
    QTabBarPrivate::selectionBehaviorOnRemove'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTabBar.SelectionBehavior):
      raise TypeException(
          'selectionBehaviorOnRemove', value, QTabBar.SelectionBehavior)
    #  writes the data member QTabBar::SelectionBehavior
    #      QTabBarPrivate::selectionBehaviorOnRemove
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate25selectionBehaviorOnRemove',
        value.value,
    )

  @shape.SET
  def _setShape(self, value: QTabBar.Shape) -> None:
    """
    Writes Qt's data member 'QTabBar::Shape QTabBarPrivate::shape'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTabBar.Shape):
      raise TypeException('shape', value, QTabBar.Shape)
    #  writes the data member QTabBar::Shape QTabBarPrivate::shape
    self.uglySide.call('ritual_set_14QTabBarPrivate5shape', value.value)

  @mouseButtons.SET
  def _setMouseButtons(self, value: Qt.MouseButtons) -> None:
    """
    Writes Qt's data member 'Qt::MouseButtons QTabBarPrivate::mouseButtons'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButtons):
      raise TypeException('mouseButtons', value, Qt.MouseButtons)
    #  writes the data member Qt::MouseButtons QTabBarPrivate::mouseButtons
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate12mouseButtons', value.value,
    )

  @currentIndex.SET
  def _setCurrentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTabBarPrivate::currentIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentIndex', value, int)
    #  writes the data member int QTabBarPrivate::currentIndex
    self.uglySide.call('ritual_set_14QTabBarPrivate12currentIndex', value)

  @pressedIndex.SET
  def _setPressedIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTabBarPrivate::pressedIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressedIndex', value, int)
    #  writes the data member int QTabBarPrivate::pressedIndex
    self.uglySide.call('ritual_set_14QTabBarPrivate12pressedIndex', value)

  @firstVisible.SET
  def _setFirstVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTabBarPrivate::firstVisible'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstVisible', value, int)
    #  writes the data member int QTabBarPrivate::firstVisible
    self.uglySide.call('ritual_set_14QTabBarPrivate12firstVisible', value)

  @lastVisible.SET
  def _setLastVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTabBarPrivate::lastVisible'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastVisible', value, int)
    #  writes the data member int QTabBarPrivate::lastVisible
    self.uglySide.call('ritual_set_14QTabBarPrivate11lastVisible', value)

  @scrollOffset.SET
  def _setScrollOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTabBarPrivate::scrollOffset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('scrollOffset', value, int)
    #  writes the data member int QTabBarPrivate::scrollOffset
    self.uglySide.call('ritual_set_14QTabBarPrivate12scrollOffset', value)

  @layoutDirty.SET
  def _setLayoutDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::layoutDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('layoutDirty', value, bool)
    #  writes the data member bool QTabBarPrivate::layoutDirty
    self.uglySide.call('ritual_set_14QTabBarPrivate11layoutDirty', value)

  @drawBase.SET
  def _setDrawBase(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::drawBase'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('drawBase', value, bool)
    #  writes the data member bool QTabBarPrivate::drawBase
    self.uglySide.call('ritual_set_14QTabBarPrivate8drawBase', value)

  @elideModeSetByUser.SET
  def _setElideModeSetByUser(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::elideModeSetByUser'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('elideModeSetByUser', value, bool)
    #  writes the data member bool QTabBarPrivate::elideModeSetByUser
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate18elideModeSetByUser', value,
    )

  @useScrollButtons.SET
  def _setUseScrollButtons(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::useScrollButtons'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useScrollButtons', value, bool)
    #  writes the data member bool QTabBarPrivate::useScrollButtons
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate16useScrollButtons', value,
    )

  @useScrollButtonsSetByUser.SET
  def _setUseScrollButtonsSetByUser(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::useScrollButtonsSetByUser'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useScrollButtonsSetByUser', value, bool)
    #  writes the data member bool QTabBarPrivate::useScrollButtonsSetByUser
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate25useScrollButtonsSetByUser', value,
    )

  @expanding.SET
  def _setExpanding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::expanding'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('expanding', value, bool)
    #  writes the data member bool QTabBarPrivate::expanding
    self.uglySide.call('ritual_set_14QTabBarPrivate9expanding', value)

  @closeButtonOnTabs.SET
  def _setCloseButtonOnTabs(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::closeButtonOnTabs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('closeButtonOnTabs', value, bool)
    #  writes the data member bool QTabBarPrivate::closeButtonOnTabs
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate17closeButtonOnTabs', value,
    )

  @movable.SET
  def _setMovable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::movable'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('movable', value, bool)
    #  writes the data member bool QTabBarPrivate::movable
    self.uglySide.call('ritual_set_14QTabBarPrivate7movable', value)

  @dragInProgress.SET
  def _setDragInProgress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::dragInProgress'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dragInProgress', value, bool)
    #  writes the data member bool QTabBarPrivate::dragInProgress
    self.uglySide.call('ritual_set_14QTabBarPrivate14dragInProgress', value)

  @documentMode.SET
  def _setDocumentMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::documentMode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('documentMode', value, bool)
    #  writes the data member bool QTabBarPrivate::documentMode
    self.uglySide.call('ritual_set_14QTabBarPrivate12documentMode', value)

  @autoHide.SET
  def _setAutoHide(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::autoHide'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoHide', value, bool)
    #  writes the data member bool QTabBarPrivate::autoHide
    self.uglySide.call('ritual_set_14QTabBarPrivate8autoHide', value)

  @changeCurrentOnDrag.SET
  def _setChangeCurrentOnDrag(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTabBarPrivate::changeCurrentOnDrag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('changeCurrentOnDrag', value, bool)
    #  writes the data member bool QTabBarPrivate::changeCurrentOnDrag
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate19changeCurrentOnDrag', value,
    )

  @tabList.SET
  def _setTabList(self, value: QList[Tab]) -> None:
    """
    Writes Qt's data member 'QList<QTabBarPrivate::Tab *>
    QTabBarPrivate::tabList'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QTabBarPrivate.Tab](value)
    if not isinstance(value, QList[QTabBarPrivate.Tab]):
      raise TypeException('tabList', value, QList[QTabBarPrivate.Tab])
    #  writes the data member QList<Tab *> QTabBarPrivate::tabList
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate7tabList', self._valueOf(value),
    )

  @textSizes.SET
  def _setTextSizes(self, value: QHash[str, QSize]) -> None:
    """
    Writes Qt's data member 'QHash<QString, QSize>
    QTabBarPrivate::textSizes'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtCore import QSize
    if isinstance(value, (list, tuple)):
      value = QHash[str, QSize](value)
    if not isinstance(value, QHash[str, QSize]):
      raise TypeException('textSizes', value, QHash[str, QSize])
    #  writes the data member QHash<QString, QSize> QTabBarPrivate::textSizes
    self.uglySide.call(
        'ritual_set_14QTabBarPrivate9textSizes', self._valueOf(value),
    )

  @overload(int)
  def setCurrentNextEnabledIndex(self, offset: int) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::setCurrentNextEnabledIndex(int offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#setCurrentNextEnabledIndex

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QTabBarPrivate::setCurrentNextEnabledIndex(int offset)
    self.uglySide.call(
        'ritual_ZN14QTabBarPrivate26setCurrentNextEnabledIndexEi', offset,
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
    Notes what was given, for Qt's 'QTabBarPrivate::QTabBarPrivate()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#QTabBarPrivate
    """
    #  QTabBarPrivate::QTabBarPrivate()
    self._noteCreation(QTabBarPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN14QTabBarPrivateC1Ev',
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

  def q_func(self) -> Optional[QTabBar]:
    """
    Calls Qt's 'QTabBar *QTabBarPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#q_func

    Returns
    -------

    Optional[QTabBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTabBar *QTabBarPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QTabBarPrivate6q_funcEv')
    return QTabBar._cuteAt(address)

  @overload(int, bool, bool)
  def calculateFirstLastVisible(
      self,
      index: int,
      visible: bool,
      remove: bool,
  ) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::calculateFirstLastVisible(int index,
    bool visible, bool remove)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#calculateFirstLastVisible

    Parameters
    ----------

    index : int
      Passed on as it is.

    visible : bool
      Passed on as it is.

    remove : bool
      Passed on as it is.
    """
    #  void QTabBarPrivate::calculateFirstLastVisible(int index, bool
    #      visible, bool remove)
    self.uglySide.call(
        'ritual_ZN14QTabBarPrivate25calculateFirstLastVisibleEibb',
        index, visible, remove,
    )

  @overload(int)
  def selectNewCurrentIndexFrom(self, currentIndex: int) -> int:
    """
    Calls Qt's 'int QTabBarPrivate::selectNewCurrentIndexFrom(int
    currentIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#selectNewCurrentIndexFrom

    Parameters
    ----------

    currentIndex : int
      Passed on as it is.
    """
    #  int QTabBarPrivate::selectNewCurrentIndexFrom(int currentIndex)
    return self.uglySide.call(
        'ritual_ZN14QTabBarPrivate25selectNewCurrentIndexFromEi',
        currentIndex,
    )

  @overload(int, int)
  def slide(self, from_: int, to: int) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::slide(int from, int to)'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#slide

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.
    """
    #  void QTabBarPrivate::slide(int from, int to)
    self.uglySide.call('ritual_ZN14QTabBarPrivate5slideEii', from_, to)

  def init(self) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#init
    """
    #  void QTabBarPrivate::init()
    self.uglySide.call('ritual_ZN14QTabBarPrivate4initEv')

  @overload(int)
  def at(self, index: int) -> Optional[Tab]:
    """
    Calls Qt's 'Tab *QTabBarPrivate::at(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#at

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[Tab]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Tab *QTabBarPrivate::at(int index)
    address = self.uglySide.call('ritual_ZN14QTabBarPrivate2atEi', index)
    return QTabBarPrivate.Tab._cuteAt(address)

  def scrollTabs(self) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::scrollTabs()'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#scrollTabs
    """
    #  void QTabBarPrivate::scrollTabs()
    self.uglySide.call('ritual_ZN14QTabBarPrivate10scrollTabsEv')

  def closeTab(self) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::closeTab()'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#closeTab
    """
    #  void QTabBarPrivate::closeTab()
    self.uglySide.call('ritual_ZN14QTabBarPrivate8closeTabEv')

  @overload(int, int)
  def moveTab(self, index: int, offset: int) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::moveTab(int index, int offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#moveTab

    Parameters
    ----------

    index : int
      Passed on as it is.

    offset : int
      Passed on as it is.
    """
    #  void QTabBarPrivate::moveTab(int index, int offset)
    self.uglySide.call('ritual_ZN14QTabBarPrivate7moveTabEii', index, offset)

  @overload(int)
  def moveTabFinished(self, index: int) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::moveTabFinished(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#moveTabFinished

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QTabBarPrivate::moveTabFinished(int index)
    self.uglySide.call('ritual_ZN14QTabBarPrivate15moveTabFinishedEi', index)

  def refresh(self) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::refresh()'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#refresh
    """
    #  void QTabBarPrivate::refresh()
    self.uglySide.call('ritual_ZN14QTabBarPrivate7refreshEv')

  def layoutTabs(self) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::layoutTabs()'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#layoutTabs
    """
    #  void QTabBarPrivate::layoutTabs()
    self.uglySide.call('ritual_ZN14QTabBarPrivate10layoutTabsEv')

  @overload()
  @overload(int)
  def layoutWidgets(self, start: int = 0) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::layoutWidgets(int start)'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#layoutWidgets

    Parameters
    ----------

    start : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QTabBarPrivate::layoutWidgets(int start)
    self.uglySide.call('ritual_ZN14QTabBarPrivate13layoutWidgetsEi', start)

  @overload(int)
  def layoutTab(self, index: int) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::layoutTab(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#layoutTab

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QTabBarPrivate::layoutTab(int index)
    self.uglySide.call('ritual_ZN14QTabBarPrivate9layoutTabEi', index)

  def updateMacBorderMetrics(self) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::updateMacBorderMetrics()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#updateMacBorderMetrics
    """
    #  void QTabBarPrivate::updateMacBorderMetrics()
    self.uglySide.call('ritual_ZN14QTabBarPrivate22updateMacBorderMetricsEv')

  def setupMovableTab(self) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::setupMovableTab()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#setupMovableTab
    """
    #  void QTabBarPrivate::setupMovableTab()
    self.uglySide.call('ritual_ZN14QTabBarPrivate15setupMovableTabEv')

  def autoHideTabs(self) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::autoHideTabs()'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#autoHideTabs
    """
    #  void QTabBarPrivate::autoHideTabs()
    self.uglySide.call('ritual_ZN14QTabBarPrivate12autoHideTabsEv')

  @overload(QStyleOptionTab, int)
  @overload(NoneType, int)
  def initBasicStyleOption(
      self,
      option: Optional[QStyleOptionTab],
      tabIndex: int,
  ) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::initBasicStyleOption(QStyleOptionTab
    *option, int tabIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#initBasicStyleOption

    Parameters
    ----------

    option : Optional[QStyleOptionTab]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    tabIndex : int
      Passed on as it is.
    """
    #  void QTabBarPrivate::initBasicStyleOption(QStyleOptionTab *option, int
    #      tabIndex) const
    self.uglySide.call(
        'ritual_ZNK14QTabBarPrivate20initBasicStyleOptionEP15QStyleOptionTa'
        'bi',
        self._addressOf(option), tabIndex,
    )

  @overload(int)
  def makeVisible(self, index: int) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::makeVisible(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtabbarprivate.html#makeVisible

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QTabBarPrivate::makeVisible(int index)
    self.uglySide.call('ritual_ZN14QTabBarPrivate11makeVisibleEi', index)

  def killSwitchTabTimer(self) -> None:
    """
    Calls Qt's 'void QTabBarPrivate::killSwitchTabTimer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtabbarprivate.html#killSwitchTabTimer
    """
    #  void QTabBarPrivate::killSwitchTabTimer()
    self.uglySide.call('ritual_ZN14QTabBarPrivate18killSwitchTabTimerEv')

  @staticmethod
  def isTabInMacUnifiedToolbarArea(*__, **_) -> Never:
    """
    Qt's 'bool QTabBarPrivate::isTabInMacUnifiedToolbarArea() const': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QTabBarPrivate.isTabInMacUnifiedToolbarArea' has no cute function "
        "yet. Qt's 'bool QTabBarPrivate::isTabInMacUnifiedToolbarArea() "
        "const': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
