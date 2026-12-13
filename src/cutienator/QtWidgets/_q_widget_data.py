"""
QWidgetData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qwidget.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import Qt


class QWidgetData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWidgetData: a plain Python object standing in front
  of one C++ QWidgetData.

  C++ hands a QWidgetData around as a copy, so every C++ QWidgetData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QWidgetData yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QWidgetData that Python can read
  are attributes, 18 in all: 'winid', 'widget_attributes', 'window_flags',
  'window_state', 'focus_policy', 'sizehint_forced', 'is_closing', 'in_show',
  'in_set_window_state', 'fstrut_dirty', 'context_menu_policy',
  'window_modality', 'in_destructor', 'unused', 'crect', 'pal', 'fnt',
  'wrect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWidgetData::~QWidgetData()': the destructor: Python removes its
    C++ QWidgetData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QWidgetData is created by 'QWidgetData(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWidgetData back gives a copy the ritual made for
    Python, in a new cute QWidgetData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWidgetData'

  #  Qt's '~QWidgetData()'. Naming it makes this a value class: Python owns
  #  every C++ QWidgetData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QWidgetDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWidgetData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  winid = Field()
  widget_attributes = Field()
  window_flags = Field()
  window_state = Field()
  focus_policy = Field()
  sizehint_forced = Field()
  is_closing = Field()
  in_show = Field()
  in_set_window_state = Field()
  fstrut_dirty = Field()
  context_menu_policy = Field()
  window_modality = Field()
  in_destructor = Field()
  unused = Field()
  crect = Field()
  pal = Field()
  fnt = Field()
  wrect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @winid.GET
  def _getWinid(self) -> int:
    """
    Reads Qt's data member 'WId QWidgetData::winid'.
    """
    #  reads the data member WId QWidgetData::winid
    return self.uglySide.call('ritual_get_11QWidgetData5winid')

  @widget_attributes.GET
  def _getWidget_attributes(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::widget_attributes'.
    """
    #  reads the data member uint QWidgetData::widget_attributes
    return self.uglySide.call('ritual_get_11QWidgetData17widget_attributes')

  @window_flags.GET
  def _getWindow_flags(self) -> Qt.WindowFlags:
    """
    Reads Qt's data member 'Qt::WindowFlags QWidgetData::window_flags'.
    """
    #  reads the data member Qt::WindowFlags QWidgetData::window_flags
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_get_11QWidgetData12window_flags',
    ))

  @window_state.GET
  def _getWindow_state(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::window_state'.
    """
    #  reads the data member uint QWidgetData::window_state
    return self.uglySide.call('ritual_get_11QWidgetData12window_state')

  @focus_policy.GET
  def _getFocus_policy(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::focus_policy'.
    """
    #  reads the data member uint QWidgetData::focus_policy
    return self.uglySide.call('ritual_get_11QWidgetData12focus_policy')

  @sizehint_forced.GET
  def _getSizehint_forced(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::sizehint_forced'.
    """
    #  reads the data member uint QWidgetData::sizehint_forced
    return self.uglySide.call('ritual_get_11QWidgetData15sizehint_forced')

  @is_closing.GET
  def _getIs_closing(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::is_closing'.
    """
    #  reads the data member uint QWidgetData::is_closing
    return self.uglySide.call('ritual_get_11QWidgetData10is_closing')

  @in_show.GET
  def _getIn_show(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::in_show'.
    """
    #  reads the data member uint QWidgetData::in_show
    return self.uglySide.call('ritual_get_11QWidgetData7in_show')

  @in_set_window_state.GET
  def _getIn_set_window_state(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::in_set_window_state'.
    """
    #  reads the data member uint QWidgetData::in_set_window_state
    return self.uglySide.call(
        'ritual_get_11QWidgetData19in_set_window_state',
    )

  @fstrut_dirty.GET
  def _getFstrut_dirty(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::fstrut_dirty'.
    """
    #  reads the data member uint QWidgetData::fstrut_dirty
    return self.uglySide.call('ritual_get_11QWidgetData12fstrut_dirty')

  @context_menu_policy.GET
  def _getContext_menu_policy(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::context_menu_policy'.
    """
    #  reads the data member uint QWidgetData::context_menu_policy
    return self.uglySide.call(
        'ritual_get_11QWidgetData19context_menu_policy',
    )

  @window_modality.GET
  def _getWindow_modality(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::window_modality'.
    """
    #  reads the data member uint QWidgetData::window_modality
    return self.uglySide.call('ritual_get_11QWidgetData15window_modality')

  @in_destructor.GET
  def _getIn_destructor(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::in_destructor'.
    """
    #  reads the data member uint QWidgetData::in_destructor
    return self.uglySide.call('ritual_get_11QWidgetData13in_destructor')

  @unused.GET
  def _getUnused(self) -> int:
    """
    Reads Qt's data member 'uint QWidgetData::unused'.
    """
    #  reads the data member uint QWidgetData::unused
    return self.uglySide.call('ritual_get_11QWidgetData6unused')

  @crect.GET
  def _getCrect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QWidgetData::crect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWidgetData. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QWidgetData::crect
    address = self.uglySide.call('ritual_get_11QWidgetData5crect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @pal.GET
  def _getPal(self) -> QPalette:
    """
    Reads Qt's data member 'QPalette QWidgetData::pal' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWidgetData. It keeps this object alive while it is held.
    """
    #  reads the data member QPalette QWidgetData::pal
    address = self.uglySide.call('ritual_get_11QWidgetData3pal')
    from ..QtGui import QPalette
    return QPalette._cuteInside(address, self)

  @fnt.GET
  def _getFnt(self) -> QFont:
    """
    Reads Qt's data member 'QFont QWidgetData::fnt' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWidgetData. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QWidgetData::fnt
    address = self.uglySide.call('ritual_get_11QWidgetData3fnt')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @wrect.GET
  def _getWrect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QWidgetData::wrect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWidgetData. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QWidgetData::wrect
    address = self.uglySide.call('ritual_get_11QWidgetData5wrect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @winid.SET
  def _setWinid(self, value: int) -> None:
    """
    Writes Qt's data member 'WId QWidgetData::winid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('winid', value, int)
    #  writes the data member WId QWidgetData::winid
    self.uglySide.call('ritual_set_11QWidgetData5winid', value)

  @widget_attributes.SET
  def _setWidget_attributes(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::widget_attributes'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('widget_attributes', value, int)
    #  writes the data member uint QWidgetData::widget_attributes
    self.uglySide.call('ritual_set_11QWidgetData17widget_attributes', value)

  @window_flags.SET
  def _setWindow_flags(self, value: Qt.WindowFlags) -> None:
    """
    Writes Qt's data member 'Qt::WindowFlags QWidgetData::window_flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowFlags):
      raise TypeException('window_flags', value, Qt.WindowFlags)
    #  writes the data member Qt::WindowFlags QWidgetData::window_flags
    self.uglySide.call('ritual_set_11QWidgetData12window_flags', value.value)

  @window_state.SET
  def _setWindow_state(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::window_state'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('window_state', value, int)
    #  writes the data member uint QWidgetData::window_state
    self.uglySide.call('ritual_set_11QWidgetData12window_state', value)

  @focus_policy.SET
  def _setFocus_policy(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::focus_policy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('focus_policy', value, int)
    #  writes the data member uint QWidgetData::focus_policy
    self.uglySide.call('ritual_set_11QWidgetData12focus_policy', value)

  @sizehint_forced.SET
  def _setSizehint_forced(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::sizehint_forced'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sizehint_forced', value, int)
    #  writes the data member uint QWidgetData::sizehint_forced
    self.uglySide.call('ritual_set_11QWidgetData15sizehint_forced', value)

  @is_closing.SET
  def _setIs_closing(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::is_closing'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('is_closing', value, int)
    #  writes the data member uint QWidgetData::is_closing
    self.uglySide.call('ritual_set_11QWidgetData10is_closing', value)

  @in_show.SET
  def _setIn_show(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::in_show'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('in_show', value, int)
    #  writes the data member uint QWidgetData::in_show
    self.uglySide.call('ritual_set_11QWidgetData7in_show', value)

  @in_set_window_state.SET
  def _setIn_set_window_state(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::in_set_window_state'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('in_set_window_state', value, int)
    #  writes the data member uint QWidgetData::in_set_window_state
    self.uglySide.call(
        'ritual_set_11QWidgetData19in_set_window_state', value,
    )

  @fstrut_dirty.SET
  def _setFstrut_dirty(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::fstrut_dirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fstrut_dirty', value, int)
    #  writes the data member uint QWidgetData::fstrut_dirty
    self.uglySide.call('ritual_set_11QWidgetData12fstrut_dirty', value)

  @context_menu_policy.SET
  def _setContext_menu_policy(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::context_menu_policy'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('context_menu_policy', value, int)
    #  writes the data member uint QWidgetData::context_menu_policy
    self.uglySide.call(
        'ritual_set_11QWidgetData19context_menu_policy', value,
    )

  @window_modality.SET
  def _setWindow_modality(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::window_modality'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('window_modality', value, int)
    #  writes the data member uint QWidgetData::window_modality
    self.uglySide.call('ritual_set_11QWidgetData15window_modality', value)

  @in_destructor.SET
  def _setIn_destructor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::in_destructor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('in_destructor', value, int)
    #  writes the data member uint QWidgetData::in_destructor
    self.uglySide.call('ritual_set_11QWidgetData13in_destructor', value)

  @unused.SET
  def _setUnused(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QWidgetData::unused'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unused', value, int)
    #  writes the data member uint QWidgetData::unused
    self.uglySide.call('ritual_set_11QWidgetData6unused', value)

  @crect.SET
  def _setCrect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QWidgetData::crect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('crect', value, QRect)
    #  writes the data member QRect QWidgetData::crect
    self.uglySide.call(
        'ritual_set_11QWidgetData5crect', self._valueOf(value),
    )

  @pal.SET
  def _setPal(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette QWidgetData::pal'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPalette
    if not isinstance(value, QPalette):
      raise TypeException('pal', value, QPalette)
    #  writes the data member QPalette QWidgetData::pal
    self.uglySide.call('ritual_set_11QWidgetData3pal', self._valueOf(value))

  @fnt.SET
  def _setFnt(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QWidgetData::fnt'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('fnt', value, QFont)
    #  writes the data member QFont QWidgetData::fnt
    self.uglySide.call('ritual_set_11QWidgetData3fnt', self._valueOf(value))

  @wrect.SET
  def _setWrect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QWidgetData::wrect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('wrect', value, QRect)
    #  writes the data member QRect QWidgetData::wrect
    self.uglySide.call(
        'ritual_set_11QWidgetData5wrect', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWidgetData:
    """
    Gives a new QWidgetData made by Qt's copy constructor: a C++ QWidgetData
    of its own, which Python owns, holding what this one holds.
    """
    return QWidgetData(self)

  def __deepcopy__(self, memo: dict) -> QWidgetData:
    """As '__copy__': C++ copies a QWidgetData whole."""
    return QWidgetData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QWidgetData::QWidgetData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetdata.html#QWidgetData
    """
    #  QWidgetData::QWidgetData()
    self._noteCreation(QWidgetData, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QWidgetDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QWidgetData) -> None:
    """
    Calls Qt's 'QWidgetData::QWidgetData(const QWidgetData &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetdata.html#QWidgetData

    Parameters
    ----------

    other : QWidgetData
      Passed on as a value: Qt reads the C++ QWidgetData, which stays
      Python's own.
    """
    #  QWidgetData::QWidgetData(const QWidgetData &other)
    self._noteCreation(QWidgetData, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QWidgetDataC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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
