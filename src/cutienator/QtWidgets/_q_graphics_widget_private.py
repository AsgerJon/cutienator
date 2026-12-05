"""
QGraphicsWidgetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicswidget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsWidgetPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QGraphicsItemPrivate, QStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QFont, QPalette
  from . import QGraphicsItem, QGraphicsLayout, QGraphicsScene
  from . import QGraphicsSceneHoverEvent, QGraphicsSceneMouseEvent
  from . import QGraphicsWidget, QStyleOptionTitleBar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QGraphicsItem = WAIT['QGraphicsItem']
  QGraphicsLayout = WAIT['QGraphicsLayout']
  QGraphicsScene = WAIT['QGraphicsScene']
  QGraphicsSceneHoverEvent = WAIT['QGraphicsSceneHoverEvent']
  QGraphicsSceneMouseEvent = WAIT['QGraphicsSceneMouseEvent']
  QGraphicsWidget = WAIT['QGraphicsWidget']
  QPalette = WAIT['QPalette']
  QStyleOptionTitleBar = WAIT['QStyleOptionTitleBar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsWidgetPrivate(QGraphicsItemPrivate):
  """
  The cute side of Qt's QGraphicsWidgetPrivate: a plain Python object
  standing in front of one C++ QGraphicsWidgetPrivate.

  It is built on the cute 'QGraphicsItemPrivate', as Qt's
  QGraphicsWidgetPrivate is built on Qt's QGraphicsItemPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsWidgetPrivate that has a ritual and that
  Python can call so far, 36 names in all: 'q_func', 'init',
  'titleBarHeight', 'ensureMargins', 'fixFocusChainBeforeReparenting',
  'setLayout_helper', 'setLayoutDirection_helper', 'resolveLayoutDirection',
  'setPalette_helper', 'resolvePalette', 'updatePalette',
  'naturalWidgetPalette', 'setFont_helper', 'resolveFont', 'updateFont',
  'naturalWidgetFont', 'initStyleOptionTitleBar', 'adjustWindowFlags',
  'windowFrameMouseReleaseEvent', 'windowFrameMousePressEvent',
  'windowFrameMouseMoveEvent', 'windowFrameHoverMoveEvent',
  'windowFrameHoverLeaveEvent', 'hasDecoration', 'width', 'setWidth',
  'resetWidth', 'height', 'setHeight', 'resetHeight',
  'setGeometryFromSetPos', 'attributeToBitIndex', 'setAttribute',
  'testAttribute', 'ensureWindowData', 'ensureWindowFrameMargins'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphicsWidgetPrivate that Python can read are attributes, 16 in all:
  'layout', 'palette', 'inheritedPaletteResolveMask', 'font',
  'inheritedFontResolveMask', 'attributes', 'inSetGeometry', 'polished',
  'inSetPos', 'autoFillBackground', 'focusPolicy', 'focusNext', 'focusPrev',
  'windowFlags', 'setWindowFrameMargins', 'actions'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsWidget *QGraphicsWidgetPrivate::q_func() const':
    takes in Python what 'QGraphicsWidget *QGraphicsWidgetPrivate::q_func()'
    takes.
  - Qt's 'QGraphicsWidgetPrivate::~QGraphicsWidgetPrivate()': the destructor:
    Python never removes a C++ QGraphicsWidgetPrivate.

  What to expect
  --------------

  - The C++ QGraphicsWidgetPrivate is created at the first use, not by
    'QGraphicsWidgetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsWidgetPrivate.
  """

  #  The classes Qt writes inside QGraphicsWidgetPrivate, each a class in
  #  here as in C++.

  class WindowData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGraphicsWidgetPrivate::WindowData: a plain Python
    object standing in front of one C++ QGraphicsWidgetPrivate::WindowData.

    C++ hands a QGraphicsWidgetPrivate::WindowData around as a copy, so every
    C++ QGraphicsWidgetPrivate::WindowData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QGraphicsWidgetPrivate::WindowData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QGraphicsWidgetPrivate::WindowData that Python can read are attributes, 7
    in all: 'windowTitle', 'hoveredSubControl', 'grabbedSection',
    'buttonMouseOver', 'buttonSunken', 'startGeometry', 'buttonRect'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGraphicsWidgetPrivate::WindowData::~WindowData()': the
      destructor: Python removes its C++ QGraphicsWidgetPrivate::WindowData
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QGraphicsWidgetPrivate::WindowData is created at the first use,
      not by 'QGraphicsWidgetPrivate::WindowData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGraphicsWidgetPrivate::WindowData back gives a
      copy the ritual made for Python, in a new cute
      QGraphicsWidgetPrivate::WindowData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGraphicsWidgetPrivate::WindowData'

    #  Qt's '~QGraphicsWidgetPrivate::WindowData()'. Naming it makes this a
    #  value class: Python owns every C++ QGraphicsWidgetPrivate::WindowData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QGraphicsWidgetPrivate10WindowDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGraphicsWidgetPrivate::WindowData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    windowTitle = Field()
    hoveredSubControl = Field()
    grabbedSection = Field()
    buttonMouseOver = Field()
    buttonSunken = Field()
    startGeometry = Field()
    buttonRect = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @windowTitle.GET
    def _getWindowTitle(self) -> str:
      """
      Reads Qt's data member 'QString
      QGraphicsWidgetPrivate::WindowData::windowTitle'.
      """
      #  reads the data member QString
      #      QGraphicsWidgetPrivate::WindowData::windowTitle
      return self.uglySide.call(
          'ritual_get_22QGraphicsWidgetPrivate10WindowData11windowTitle',
      )

    @hoveredSubControl.GET
    def _getHoveredSubControl(self) -> QStyle.SubControl:
      """
      Reads Qt's data member 'QStyle::SubControl
      QGraphicsWidgetPrivate::WindowData::hoveredSubControl'.
      """
      #  reads the data member QStyle::SubControl
      #      QGraphicsWidgetPrivate::WindowData::hoveredSubControl
      return QStyle.SubControl(self.uglySide.call(
          'ritual_get_22QGraphicsWidgetPrivate10WindowData17hoveredSubContr'
          'ol',
      ))

    @grabbedSection.GET
    def _getGrabbedSection(self) -> Qt.WindowFrameSection:
      """
      Reads Qt's data member 'Qt::WindowFrameSection
      QGraphicsWidgetPrivate::WindowData::grabbedSection'.
      """
      #  reads the data member Qt::WindowFrameSection
      #      QGraphicsWidgetPrivate::WindowData::grabbedSection
      return Qt.WindowFrameSection(self.uglySide.call(
          'ritual_get_22QGraphicsWidgetPrivate10WindowData14grabbedSection',
      ))

    @buttonMouseOver.GET
    def _getButtonMouseOver(self) -> int:
      """
      Reads Qt's data member 'uint
      QGraphicsWidgetPrivate::WindowData::buttonMouseOver'.
      """
      #  reads the data member uint
      #      QGraphicsWidgetPrivate::WindowData::buttonMouseOver
      return self.uglySide.call(
          'ritual_get_22QGraphicsWidgetPrivate10WindowData15buttonMouseOver',
      )

    @buttonSunken.GET
    def _getButtonSunken(self) -> int:
      """
      Reads Qt's data member 'uint
      QGraphicsWidgetPrivate::WindowData::buttonSunken'.
      """
      #  reads the data member uint
      #      QGraphicsWidgetPrivate::WindowData::buttonSunken
      return self.uglySide.call(
          'ritual_get_22QGraphicsWidgetPrivate10WindowData12buttonSunken',
      )

    @startGeometry.GET
    def _getStartGeometry(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      QGraphicsWidgetPrivate::WindowData::startGeometry' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QGraphicsWidgetPrivate::WindowData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QRectF
      #      QGraphicsWidgetPrivate::WindowData::startGeometry
      address = self.uglySide.call(
          'ritual_get_22QGraphicsWidgetPrivate10WindowData13startGeometry',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @buttonRect.GET
    def _getButtonRect(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QGraphicsWidgetPrivate::WindowData::buttonRect' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGraphicsWidgetPrivate::WindowData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QRect
      #      QGraphicsWidgetPrivate::WindowData::buttonRect
      address = self.uglySide.call(
          'ritual_get_22QGraphicsWidgetPrivate10WindowData10buttonRect',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @windowTitle.SET
    def _setWindowTitle(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QGraphicsWidgetPrivate::WindowData::windowTitle'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('windowTitle', value, str)
      #  writes the data member QString
      #      QGraphicsWidgetPrivate::WindowData::windowTitle
      self.uglySide.call(
          'ritual_set_22QGraphicsWidgetPrivate10WindowData11windowTitle',
          value,
      )

    @hoveredSubControl.SET
    def _setHoveredSubControl(self, value: QStyle.SubControl) -> None:
      """
      Writes Qt's data member 'QStyle::SubControl
      QGraphicsWidgetPrivate::WindowData::hoveredSubControl'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QStyle.SubControl):
        raise TypeException('hoveredSubControl', value, QStyle.SubControl)
      #  writes the data member QStyle::SubControl
      #      QGraphicsWidgetPrivate::WindowData::hoveredSubControl
      self.uglySide.call(
          'ritual_set_22QGraphicsWidgetPrivate10WindowData17hoveredSubContr'
          'ol',
          value.value,
      )

    @grabbedSection.SET
    def _setGrabbedSection(self, value: Qt.WindowFrameSection) -> None:
      """
      Writes Qt's data member 'Qt::WindowFrameSection
      QGraphicsWidgetPrivate::WindowData::grabbedSection'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.WindowFrameSection):
        raise TypeException('grabbedSection', value, Qt.WindowFrameSection)
      #  writes the data member Qt::WindowFrameSection
      #      QGraphicsWidgetPrivate::WindowData::grabbedSection
      self.uglySide.call(
          'ritual_set_22QGraphicsWidgetPrivate10WindowData14grabbedSection',
          value.value,
      )

    @buttonMouseOver.SET
    def _setButtonMouseOver(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QGraphicsWidgetPrivate::WindowData::buttonMouseOver'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('buttonMouseOver', value, int)
      #  writes the data member uint
      #      QGraphicsWidgetPrivate::WindowData::buttonMouseOver
      self.uglySide.call(
          'ritual_set_22QGraphicsWidgetPrivate10WindowData15buttonMouseOver',
          value,
      )

    @buttonSunken.SET
    def _setButtonSunken(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QGraphicsWidgetPrivate::WindowData::buttonSunken'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('buttonSunken', value, int)
      #  writes the data member uint
      #      QGraphicsWidgetPrivate::WindowData::buttonSunken
      self.uglySide.call(
          'ritual_set_22QGraphicsWidgetPrivate10WindowData12buttonSunken',
          value,
      )

    @startGeometry.SET
    def _setStartGeometry(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      QGraphicsWidgetPrivate::WindowData::startGeometry'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('startGeometry', value, QRectF)
      #  writes the data member QRectF
      #      QGraphicsWidgetPrivate::WindowData::startGeometry
      self.uglySide.call(
          'ritual_set_22QGraphicsWidgetPrivate10WindowData13startGeometry',
          self._valueOf(value),
      )

    @buttonRect.SET
    def _setButtonRect(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QGraphicsWidgetPrivate::WindowData::buttonRect'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('buttonRect', value, QRect)
      #  writes the data member QRect
      #      QGraphicsWidgetPrivate::WindowData::buttonRect
      self.uglySide.call(
          'ritual_set_22QGraphicsWidgetPrivate10WindowData10buttonRect',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> WindowData:
      """
      Gives a new QGraphicsWidgetPrivate::WindowData made by Qt's copy
      constructor: a C++ QGraphicsWidgetPrivate::WindowData of its own, which
      Python owns, holding what this one holds.
      """
      return QGraphicsWidgetPrivate.WindowData(self)

    def __deepcopy__(self, memo: dict) -> WindowData:
      """As '__copy__': C++ copies a QGraphicsWidgetPrivate::WindowData whole."""
      return QGraphicsWidgetPrivate.WindowData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsWidgetPrivate::WindowData::WindowData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicswidgetprivate-windowdata.html
      """
      #  QGraphicsWidgetPrivate::WindowData::WindowData()
      self._noteCreation(
          QGraphicsWidgetPrivate.WindowData, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN22QGraphicsWidgetPrivate10WindowDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGraphicsWidgetPrivate.WindowData) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsWidgetPrivate::WindowData::WindowData(const
      QGraphicsWidgetPrivate::WindowData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicswidgetprivate-windowdata.html

      Parameters
      ----------

      other : QGraphicsWidgetPrivate.WindowData
        Passed on as a value: Qt reads the C++
        QGraphicsWidgetPrivate::WindowData, which stays Python's own.
      """
      #  QGraphicsWidgetPrivate::WindowData::WindowData(const
      #      QGraphicsWidgetPrivate::WindowData &other)
      self._noteCreation(
          QGraphicsWidgetPrivate.WindowData, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN22QGraphicsWidgetPrivate10WindowDataC1ERKS0_',
              self._valueOf(other),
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsWidgetPrivate'

  #  A C++ QGraphicsWidgetPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsWidgetPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsWidgetPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  layout = Field()
  palette = Field()
  inheritedPaletteResolveMask = Field()
  font = Field()
  inheritedFontResolveMask = Field()
  attributes = Field()
  inSetGeometry = Field()
  polished = Field()
  inSetPos = Field()
  autoFillBackground = Field()
  focusPolicy = Field()
  focusNext = Field()
  focusPrev = Field()
  windowFlags = Field()
  setWindowFrameMargins = Field()
  actions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layout.GET
  def _getLayout(self) -> Optional[QGraphicsLayout]:
    """
    Reads Qt's data member 'QGraphicsLayout *
    QGraphicsWidgetPrivate::layout'.
    """
    #  reads the data member QGraphicsLayout * QGraphicsWidgetPrivate::layout
    address = self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate6layout',
    )
    from . import QGraphicsLayout
    return QGraphicsLayout._cuteAt(address)

  @palette.GET
  def _getPalette(self) -> QPalette:
    """
    Reads Qt's data member 'QPalette QGraphicsWidgetPrivate::palette' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsWidgetPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPalette QGraphicsWidgetPrivate::palette
    address = self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate7palette',
    )
    from ..QtGui import QPalette
    return QPalette._cuteInside(address, self)

  @inheritedPaletteResolveMask.GET
  def _getInheritedPaletteResolveMask(self) -> int:
    """
    Reads Qt's data member 'uint
    QGraphicsWidgetPrivate::inheritedPaletteResolveMask'.
    """
    #  reads the data member uint
    #      QGraphicsWidgetPrivate::inheritedPaletteResolveMask
    return self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate27inheritedPaletteResolveMask',
    )

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QGraphicsWidgetPrivate::font' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGraphicsWidgetPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QFont QGraphicsWidgetPrivate::font
    address = self.uglySide.call('ritual_get_22QGraphicsWidgetPrivate4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @inheritedFontResolveMask.GET
  def _getInheritedFontResolveMask(self) -> int:
    """
    Reads Qt's data member 'uint
    QGraphicsWidgetPrivate::inheritedFontResolveMask'.
    """
    #  reads the data member uint
    #      QGraphicsWidgetPrivate::inheritedFontResolveMask
    return self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate24inheritedFontResolveMask',
    )

  @attributes.GET
  def _getAttributes(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsWidgetPrivate::attributes'.
    """
    #  reads the data member quint32 QGraphicsWidgetPrivate::attributes
    return self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate10attributes',
    )

  @inSetGeometry.GET
  def _getInSetGeometry(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsWidgetPrivate::inSetGeometry'.
    """
    #  reads the data member quint32 QGraphicsWidgetPrivate::inSetGeometry
    return self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate13inSetGeometry',
    )

  @polished.GET
  def _getPolished(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsWidgetPrivate::polished'.
    """
    #  reads the data member quint32 QGraphicsWidgetPrivate::polished
    return self.uglySide.call('ritual_get_22QGraphicsWidgetPrivate8polished')

  @inSetPos.GET
  def _getInSetPos(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsWidgetPrivate::inSetPos'.
    """
    #  reads the data member quint32 QGraphicsWidgetPrivate::inSetPos
    return self.uglySide.call('ritual_get_22QGraphicsWidgetPrivate8inSetPos')

  @autoFillBackground.GET
  def _getAutoFillBackground(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsWidgetPrivate::autoFillBackground'.
    """
    #  reads the data member quint32
    #      QGraphicsWidgetPrivate::autoFillBackground
    return self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate18autoFillBackground',
    )

  @focusPolicy.GET
  def _getFocusPolicy(self) -> Qt.FocusPolicy:
    """
    Reads Qt's data member 'Qt::FocusPolicy
    QGraphicsWidgetPrivate::focusPolicy'.
    """
    #  reads the data member Qt::FocusPolicy
    #      QGraphicsWidgetPrivate::focusPolicy
    return Qt.FocusPolicy(self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate11focusPolicy',
    ))

  @focusNext.GET
  def _getFocusNext(self) -> Optional[QGraphicsWidget]:
    """
    Reads Qt's data member 'QGraphicsWidget *
    QGraphicsWidgetPrivate::focusNext'.
    """
    #  reads the data member QGraphicsWidget *
    #      QGraphicsWidgetPrivate::focusNext
    address = self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate9focusNext',
    )
    from . import QGraphicsWidget
    return QGraphicsWidget._cuteAt(address)

  @focusPrev.GET
  def _getFocusPrev(self) -> Optional[QGraphicsWidget]:
    """
    Reads Qt's data member 'QGraphicsWidget *
    QGraphicsWidgetPrivate::focusPrev'.
    """
    #  reads the data member QGraphicsWidget *
    #      QGraphicsWidgetPrivate::focusPrev
    address = self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate9focusPrev',
    )
    from . import QGraphicsWidget
    return QGraphicsWidget._cuteAt(address)

  @windowFlags.GET
  def _getWindowFlags(self) -> Qt.WindowFlags:
    """
    Reads Qt's data member 'Qt::WindowFlags
    QGraphicsWidgetPrivate::windowFlags'.
    """
    #  reads the data member Qt::WindowFlags
    #      QGraphicsWidgetPrivate::windowFlags
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate11windowFlags',
    ))

  @setWindowFrameMargins.GET
  def _getSetWindowFrameMargins(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphicsWidgetPrivate::setWindowFrameMargins'.
    """
    #  reads the data member bool
    #      QGraphicsWidgetPrivate::setWindowFrameMargins
    return self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate21setWindowFrameMargins',
    )

  @actions.GET
  def _getActions(self) -> QList[QAction]:
    """
    Reads Qt's data member 'QList<QAction *> QGraphicsWidgetPrivate::actions'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsWidgetPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QAction *> QGraphicsWidgetPrivate::actions
    address = self.uglySide.call(
        'ritual_get_22QGraphicsWidgetPrivate7actions',
    )
    from ..QtGui import QAction
    return QList[QAction]._cuteInside(address, self)

  @overload(QStyleOptionTitleBar)
  def titleBarHeight(self, options: QStyleOptionTitleBar) -> float:
    """
    Calls Qt's 'qreal QGraphicsWidgetPrivate::titleBarHeight(const
    QStyleOptionTitleBar &options) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#titleBarHeight

    Parameters
    ----------

    options : QStyleOptionTitleBar
      Passed on as a value: Qt reads the C++ QStyleOptionTitleBar, which
      stays Python's own.
    """
    #  qreal QGraphicsWidgetPrivate::titleBarHeight(const
    #      QStyleOptionTitleBar &options) const
    return self.uglySide.call(
        'ritual_ZNK22QGraphicsWidgetPrivate14titleBarHeightERK20QStyleOptio'
        'nTitleBar',
        self._valueOf(options),
    )

  def naturalWidgetPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QGraphicsWidgetPrivate::naturalWidgetPalette()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#naturalWidgetPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QGraphicsWidgetPrivate::naturalWidgetPalette() const
    address = self.uglySide.call(
        'ritual_ZNK22QGraphicsWidgetPrivate20naturalWidgetPaletteEv',
    )
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  def naturalWidgetFont(self) -> QFont:
    """
    Calls Qt's 'QFont QGraphicsWidgetPrivate::naturalWidgetFont() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#naturalWidgetFont

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QGraphicsWidgetPrivate::naturalWidgetFont() const
    address = self.uglySide.call(
        'ritual_ZNK22QGraphicsWidgetPrivate17naturalWidgetFontEv',
    )
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def hasDecoration(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsWidgetPrivate::hasDecoration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#hasDecoration
    """
    #  bool QGraphicsWidgetPrivate::hasDecoration() const
    return self.uglySide.call(
        'ritual_ZNK22QGraphicsWidgetPrivate13hasDecorationEv',
    )

  def width(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsWidgetPrivate::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#width
    """
    #  qreal QGraphicsWidgetPrivate::width() const
    ritual = 'ritual_ZNK22QGraphicsWidgetPrivate5widthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QGraphicsWidgetPrivate5widthEv'
    return self.uglySide.call(ritual)

  def height(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsWidgetPrivate::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#height
    """
    #  qreal QGraphicsWidgetPrivate::height() const
    ritual = 'ritual_ZNK22QGraphicsWidgetPrivate6heightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QGraphicsWidgetPrivate6heightEv'
    return self.uglySide.call(ritual)

  @overload(Qt.WidgetAttribute)
  def attributeToBitIndex(self, att: Qt.WidgetAttribute) -> int:
    """
    Calls Qt's 'int
    QGraphicsWidgetPrivate::attributeToBitIndex(Qt::WidgetAttribute att)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#attributeToBitIndex

    Parameters
    ----------

    att : Qt.WidgetAttribute
      Passed on as its number.
    """
    #  int QGraphicsWidgetPrivate::attributeToBitIndex(Qt::WidgetAttribute
    #      att) const
    return self.uglySide.call(
        'ritual_ZNK22QGraphicsWidgetPrivate19attributeToBitIndexEN2Qt15Widg'
        'etAttributeE',
        att.value,
    )

  @overload(Qt.WidgetAttribute)
  def testAttribute(self, att: Qt.WidgetAttribute) -> bool:
    """
    Calls Qt's 'bool
    QGraphicsWidgetPrivate::testAttribute(Qt::WidgetAttribute att) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#testAttribute

    Parameters
    ----------

    att : Qt.WidgetAttribute
      Passed on as its number.
    """
    #  bool QGraphicsWidgetPrivate::testAttribute(Qt::WidgetAttribute att)
    #      const
    return self.uglySide.call(
        'ritual_ZNK22QGraphicsWidgetPrivate13testAttributeEN2Qt15WidgetAttr'
        'ibuteE',
        att.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layout.SET
  def _setLayout(self, value: QGraphicsLayout) -> None:
    """
    Writes Qt's data member 'QGraphicsLayout *
    QGraphicsWidgetPrivate::layout'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsLayout
    if not isinstance(value, (QGraphicsLayout, NoneType)):
      raise TypeException('layout', value, QGraphicsLayout, NoneType)
    #  writes the data member QGraphicsLayout *
    #      QGraphicsWidgetPrivate::layout
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate6layout', self._addressOf(value),
    )

  @palette.SET
  def _setPalette(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette QGraphicsWidgetPrivate::palette'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPalette
    if not isinstance(value, QPalette):
      raise TypeException('palette', value, QPalette)
    #  writes the data member QPalette QGraphicsWidgetPrivate::palette
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate7palette', self._valueOf(value),
    )

  @inheritedPaletteResolveMask.SET
  def _setInheritedPaletteResolveMask(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QGraphicsWidgetPrivate::inheritedPaletteResolveMask'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inheritedPaletteResolveMask', value, int)
    #  writes the data member uint
    #      QGraphicsWidgetPrivate::inheritedPaletteResolveMask
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate27inheritedPaletteResolveMask',
        value,
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QGraphicsWidgetPrivate::font'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QGraphicsWidgetPrivate::font
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate4font', self._valueOf(value),
    )

  @inheritedFontResolveMask.SET
  def _setInheritedFontResolveMask(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QGraphicsWidgetPrivate::inheritedFontResolveMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inheritedFontResolveMask', value, int)
    #  writes the data member uint
    #      QGraphicsWidgetPrivate::inheritedFontResolveMask
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate24inheritedFontResolveMask',
        value,
    )

  @attributes.SET
  def _setAttributes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsWidgetPrivate::attributes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('attributes', value, int)
    #  writes the data member quint32 QGraphicsWidgetPrivate::attributes
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate10attributes', value,
    )

  @inSetGeometry.SET
  def _setInSetGeometry(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsWidgetPrivate::inSetGeometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inSetGeometry', value, int)
    #  writes the data member quint32 QGraphicsWidgetPrivate::inSetGeometry
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate13inSetGeometry', value,
    )

  @polished.SET
  def _setPolished(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsWidgetPrivate::polished'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('polished', value, int)
    #  writes the data member quint32 QGraphicsWidgetPrivate::polished
    self.uglySide.call('ritual_set_22QGraphicsWidgetPrivate8polished', value)

  @inSetPos.SET
  def _setInSetPos(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsWidgetPrivate::inSetPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inSetPos', value, int)
    #  writes the data member quint32 QGraphicsWidgetPrivate::inSetPos
    self.uglySide.call('ritual_set_22QGraphicsWidgetPrivate8inSetPos', value)

  @autoFillBackground.SET
  def _setAutoFillBackground(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsWidgetPrivate::autoFillBackground'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoFillBackground', value, int)
    #  writes the data member quint32
    #      QGraphicsWidgetPrivate::autoFillBackground
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate18autoFillBackground', value,
    )

  @focusPolicy.SET
  def _setFocusPolicy(self, value: Qt.FocusPolicy) -> None:
    """
    Writes Qt's data member 'Qt::FocusPolicy
    QGraphicsWidgetPrivate::focusPolicy'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.FocusPolicy):
      raise TypeException('focusPolicy', value, Qt.FocusPolicy)
    #  writes the data member Qt::FocusPolicy
    #      QGraphicsWidgetPrivate::focusPolicy
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate11focusPolicy', value.value,
    )

  @focusNext.SET
  def _setFocusNext(self, value: QGraphicsWidget) -> None:
    """
    Writes Qt's data member 'QGraphicsWidget *
    QGraphicsWidgetPrivate::focusNext'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsWidget
    if not isinstance(value, (QGraphicsWidget, NoneType)):
      raise TypeException('focusNext', value, QGraphicsWidget, NoneType)
    #  writes the data member QGraphicsWidget *
    #      QGraphicsWidgetPrivate::focusNext
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate9focusNext',
        self._addressOf(value),
    )

  @focusPrev.SET
  def _setFocusPrev(self, value: QGraphicsWidget) -> None:
    """
    Writes Qt's data member 'QGraphicsWidget *
    QGraphicsWidgetPrivate::focusPrev'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsWidget
    if not isinstance(value, (QGraphicsWidget, NoneType)):
      raise TypeException('focusPrev', value, QGraphicsWidget, NoneType)
    #  writes the data member QGraphicsWidget *
    #      QGraphicsWidgetPrivate::focusPrev
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate9focusPrev',
        self._addressOf(value),
    )

  @windowFlags.SET
  def _setWindowFlags(self, value: Qt.WindowFlags) -> None:
    """
    Writes Qt's data member 'Qt::WindowFlags
    QGraphicsWidgetPrivate::windowFlags'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowFlags):
      raise TypeException('windowFlags', value, Qt.WindowFlags)
    #  writes the data member Qt::WindowFlags
    #      QGraphicsWidgetPrivate::windowFlags
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate11windowFlags', value.value,
    )

  @setWindowFrameMargins.SET
  def _setSetWindowFrameMargins(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphicsWidgetPrivate::setWindowFrameMargins'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('setWindowFrameMargins', value, bool)
    #  writes the data member bool
    #      QGraphicsWidgetPrivate::setWindowFrameMargins
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate21setWindowFrameMargins', value,
    )

  @actions.SET
  def _setActions(self, value: QList[QAction]) -> None:
    """
    Writes Qt's data member 'QList<QAction *>
    QGraphicsWidgetPrivate::actions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if isinstance(value, (list, tuple)):
      value = QList[QAction](value)
    if not isinstance(value, QList[QAction]):
      raise TypeException('actions', value, QList[QAction])
    #  writes the data member QList<QAction *>
    #      QGraphicsWidgetPrivate::actions
    self.uglySide.call(
        'ritual_set_22QGraphicsWidgetPrivate7actions', self._valueOf(value),
    )

  @overload(QGraphicsLayout)
  @overload(NoneType)
  def setLayout_helper(self, l: Optional[QGraphicsLayout]) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::setLayout_helper(QGraphicsLayout
    *l)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#setLayout_helper

    Parameters
    ----------

    l : Optional[QGraphicsLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsWidgetPrivate::setLayout_helper(QGraphicsLayout *l)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate16setLayout_helperEP15QGraphicsLa'
        'yout',
        self._addressOf(l),
    )

  @overload(Qt.LayoutDirection)
  def setLayoutDirection_helper(self, direction: Qt.LayoutDirection) -> None:
    """
    Calls Qt's 'void
    QGraphicsWidgetPrivate::setLayoutDirection_helper(Qt::LayoutDirection
    direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html

    Parameters
    ----------

    direction : Qt.LayoutDirection
      Passed on as its number.
    """
    #  void QGraphicsWidgetPrivate::setLayoutDirection_helper(Qt::
    #      LayoutDirection direction)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate25setLayoutDirection_helperEN2Qt1'
        '5LayoutDirectionE',
        direction.value,
    )

  @overload(QPalette)
  def setPalette_helper(self, palette: QPalette) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::setPalette_helper(const QPalette
    &palette)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#setPalette_helper

    Parameters
    ----------

    palette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QGraphicsWidgetPrivate::setPalette_helper(const QPalette
    #      &palette)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate17setPalette_helperERK8QPalette',
        self._valueOf(palette),
    )

  @overload(QFont)
  def setFont_helper(self, font: QFont) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::setFont_helper(const QFont
    &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#setFont_helper

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QGraphicsWidgetPrivate::setFont_helper(const QFont &font)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate14setFont_helperERK5QFont',
        self._valueOf(font),
    )

  @overload(float)
  def setWidth(self, w: float) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::setWidth(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#setWidth

    Parameters
    ----------

    w : float
      Passed on as it is.
    """
    #  void QGraphicsWidgetPrivate::setWidth(qreal a0)
    ritual = 'ritual_ZN22QGraphicsWidgetPrivate8setWidthEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QGraphicsWidgetPrivate8setWidthEd'
    self.uglySide.call(ritual, w)

  @overload(float)
  def setHeight(self, h: float) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::setHeight(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#setHeight

    Parameters
    ----------

    h : float
      Passed on as it is.
    """
    #  void QGraphicsWidgetPrivate::setHeight(qreal a0)
    ritual = 'ritual_ZN22QGraphicsWidgetPrivate9setHeightEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QGraphicsWidgetPrivate9setHeightEd'
    self.uglySide.call(ritual, h)

  def setGeometryFromSetPos(self) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::setGeometryFromSetPos()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#setGeometryFromSetPos
    """
    #  void QGraphicsWidgetPrivate::setGeometryFromSetPos()
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate21setGeometryFromSetPosEv',
    )

  @overload(Qt.WidgetAttribute, bool)
  def setAttribute(self, att: Qt.WidgetAttribute, value: bool) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::setAttribute(Qt::WidgetAttribute
    att, bool value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#setAttribute

    Parameters
    ----------

    att : Qt.WidgetAttribute
      Passed on as its number.

    value : bool
      Passed on as it is.
    """
    #  void QGraphicsWidgetPrivate::setAttribute(Qt::WidgetAttribute att,
    #      bool value)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate12setAttributeEN2Qt15WidgetAttrib'
        'uteEb',
        att.value, value,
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
    'QGraphicsWidgetPrivate::QGraphicsWidgetPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#QGraphicsWidgetPrivate
    """
    #  QGraphicsWidgetPrivate::QGraphicsWidgetPrivate()
    self._noteCreation(QGraphicsWidgetPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QGraphicsWidgetPrivateC1Ev',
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

  def q_func(self) -> Optional[QGraphicsWidget]:
    """
    Calls Qt's 'QGraphicsWidget *QGraphicsWidgetPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsWidget *QGraphicsWidgetPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate6q_funcEv',
    )
    from . import QGraphicsWidget
    return QGraphicsWidget._cuteAt(address)

  @overload(QGraphicsItem, Qt.WindowFlags)
  @overload(NoneType, Qt.WindowFlags)
  def init(
      self,
      parentItem: Optional[QGraphicsItem],
      wFlags: Qt.WindowFlags,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::init(QGraphicsItem *parentItem,
    Qt::WindowFlags wFlags)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#init

    Parameters
    ----------

    parentItem : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    wFlags : Qt.WindowFlags
      Passed on as its number.
    """
    #  void QGraphicsWidgetPrivate::init(QGraphicsItem *parentItem,
    #      Qt::WindowFlags wFlags)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate4initEP13QGraphicsItem6QFlagsIN2Q'
        't10WindowTypeEE',
        self._addressOf(parentItem, 'QGraphicsItem'), wFlags.value,
    )

  def ensureMargins(self) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::ensureMargins() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#ensureMargins
    """
    #  void QGraphicsWidgetPrivate::ensureMargins() const
    self.uglySide.call('ritual_ZNK22QGraphicsWidgetPrivate13ensureMarginsEv')

  @overload(QGraphicsWidget, QGraphicsScene)
  @overload(QGraphicsWidget, NoneType)
  @overload(NoneType, QGraphicsScene)
  @overload(NoneType, NoneType)
  @overload(QGraphicsWidget, QGraphicsScene, QGraphicsScene)
  @overload(QGraphicsWidget, QGraphicsScene, NoneType)
  @overload(QGraphicsWidget, NoneType, QGraphicsScene)
  @overload(QGraphicsWidget, NoneType, NoneType)
  @overload(NoneType, QGraphicsScene, QGraphicsScene)
  @overload(NoneType, QGraphicsScene, NoneType)
  @overload(NoneType, NoneType, QGraphicsScene)
  @overload(NoneType, NoneType, NoneType)
  def fixFocusChainBeforeReparenting(
      self,
      newParent: Optional[QGraphicsWidget],
      oldScene: Optional[QGraphicsScene],
      newScene: Optional[QGraphicsScene] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsWidgetPrivate::fixFocusChainBeforeReparenting(QGraphicsWidget
    *newParent, QGraphicsScene *oldScene, QGraphicsScene *newScene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html

    Parameters
    ----------

    newParent : Optional[QGraphicsWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldScene : Optional[QGraphicsScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newScene : Optional[QGraphicsScene]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QGraphicsWidgetPrivate::fixFocusChainBeforeReparenting(
    #      QGraphicsWidget *newParent, QGraphicsScene *oldScene,
    #      QGraphicsScene *newScene)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate30fixFocusChainBeforeReparentingE'
        'P15QGraphicsWidgetP14QGraphicsSceneS3_',
        self._addressOf(newParent), self._addressOf(oldScene),
        self._addressOf(newScene),
    )

  def resolveLayoutDirection(self) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::resolveLayoutDirection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#resolveLayoutDirection
    """
    #  void QGraphicsWidgetPrivate::resolveLayoutDirection()
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate22resolveLayoutDirectionEv',
    )

  @overload(int)
  def resolvePalette(self, inheritedMask: int) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::resolvePalette(uint
    inheritedMask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#resolvePalette

    Parameters
    ----------

    inheritedMask : int
      Passed on as it is.
    """
    #  void QGraphicsWidgetPrivate::resolvePalette(uint inheritedMask)
    ritual = 'ritual_ZN22QGraphicsWidgetPrivate14resolvePaletteEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QGraphicsWidgetPrivate14resolvePaletteEj'
    self.uglySide.call(ritual, inheritedMask)

  @overload(QPalette)
  def updatePalette(self, palette: QPalette) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::updatePalette(const QPalette
    &palette)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#updatePalette

    Parameters
    ----------

    palette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QGraphicsWidgetPrivate::updatePalette(const QPalette &palette)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate13updatePaletteERK8QPalette',
        self._valueOf(palette),
    )

  @overload(int)
  def resolveFont(self, inheritedMask: int) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::resolveFont(uint
    inheritedMask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#resolveFont

    Parameters
    ----------

    inheritedMask : int
      Passed on as it is.
    """
    #  void QGraphicsWidgetPrivate::resolveFont(uint inheritedMask)
    ritual = 'ritual_ZN22QGraphicsWidgetPrivate11resolveFontEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QGraphicsWidgetPrivate11resolveFontEj'
    self.uglySide.call(ritual, inheritedMask)

  @overload(QFont)
  def updateFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::updateFont(const QFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#updateFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QGraphicsWidgetPrivate::updateFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate10updateFontERK5QFont',
        self._valueOf(font),
    )

  @overload(QStyleOptionTitleBar)
  @overload(NoneType)
  def initStyleOptionTitleBar(
      self,
      option: Optional[QStyleOptionTitleBar],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsWidgetPrivate::initStyleOptionTitleBar(QStyleOptionTitleBar
    *option)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html

    Parameters
    ----------

    option : Optional[QStyleOptionTitleBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsWidgetPrivate::initStyleOptionTitleBar(
    #      QStyleOptionTitleBar *option)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate23initStyleOptionTitleBarEP20QSty'
        'leOptionTitleBar',
        self._addressOf(option),
    )

  @overload(int)
  @overload(NoneType)
  def adjustWindowFlags(self, wFlags: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QGraphicsWidgetPrivate::adjustWindowFlags(Qt::WindowFlags *wFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#adjustWindowFlags

    Parameters
    ----------

    wFlags : Optional[int]
      The address of a 'Qt::WindowFlags', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QGraphicsWidgetPrivate::adjustWindowFlags(Qt::WindowFlags
    #      *wFlags)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate17adjustWindowFlagsEP6QFlagsIN2Qt'
        '10WindowTypeEE',
        wFlags,
    )

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def windowFrameMouseReleaseEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::windowFrameMouseReleaseEvent(
    QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsWidgetPrivate::windowFrameMouseReleaseEvent(
    #      QGraphicsSceneMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate28windowFrameMouseReleaseEventEP2'
        '4QGraphicsSceneMouseEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def windowFrameMousePressEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::windowFrameMousePressEvent(
    QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsWidgetPrivate::windowFrameMousePressEvent(
    #      QGraphicsSceneMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate26windowFrameMousePressEventEP24Q'
        'GraphicsSceneMouseEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def windowFrameMouseMoveEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::windowFrameMouseMoveEvent(
    QGraphicsSceneMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsWidgetPrivate::windowFrameMouseMoveEvent(
    #      QGraphicsSceneMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate25windowFrameMouseMoveEventEP24QG'
        'raphicsSceneMouseEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def windowFrameHoverMoveEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::windowFrameHoverMoveEvent(
    QGraphicsSceneHoverEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsWidgetPrivate::windowFrameHoverMoveEvent(
    #      QGraphicsSceneHoverEvent *event)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate25windowFrameHoverMoveEventEP24QG'
        'raphicsSceneHoverEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def windowFrameHoverLeaveEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::windowFrameHoverLeaveEvent(
    QGraphicsSceneHoverEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsWidgetPrivate::windowFrameHoverLeaveEvent(
    #      QGraphicsSceneHoverEvent *event)
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate26windowFrameHoverLeaveEventEP24Q'
        'GraphicsSceneHoverEvent',
        self._addressOf(event),
    )

  def resetWidth(self) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::resetWidth()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#resetWidth
    """
    #  void QGraphicsWidgetPrivate::resetWidth()
    ritual = 'ritual_ZN22QGraphicsWidgetPrivate10resetWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QGraphicsWidgetPrivate10resetWidthEv'
    self.uglySide.call(ritual)

  def resetHeight(self) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::resetHeight()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#resetHeight
    """
    #  void QGraphicsWidgetPrivate::resetHeight()
    ritual = 'ritual_ZN22QGraphicsWidgetPrivate11resetHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QGraphicsWidgetPrivate11resetHeightEv'
    self.uglySide.call(ritual)

  def ensureWindowData(self) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::ensureWindowData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html#ensureWindowData
    """
    #  void QGraphicsWidgetPrivate::ensureWindowData()
    self.uglySide.call(
        'ritual_ZN22QGraphicsWidgetPrivate16ensureWindowDataEv',
    )

  def ensureWindowFrameMargins(self) -> None:
    """
    Calls Qt's 'void QGraphicsWidgetPrivate::ensureWindowFrameMargins()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicswidgetprivate.html
    """
    #  void QGraphicsWidgetPrivate::ensureWindowFrameMargins() const
    self.uglySide.call(
        'ritual_ZNK22QGraphicsWidgetPrivate24ensureWindowFrameMarginsEv',
    )
