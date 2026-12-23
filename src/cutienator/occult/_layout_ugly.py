"""
LayoutUgly is the Ugly of a layout item: it knows the layout the item is in,
and whether the widget the item is for is there still.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import re
from typing import TYPE_CHECKING

from . import Rituals, SoughtUgly, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional


class LayoutUgly(SoughtUgly):
  """
  Stands for one QLayoutItem of Qt: an item for a widget, a spacer, or a
  layout, which is a QObject beside. Two things of an item Qt does not look
  at, and C++ reads memory that is gone where the program got them wrong:

  - An item is in one layout. A layout removes its items with itself, so one
    put in twice is removed twice. The layout an item was handed to, or found
    in, is noted by 'noteLaid', and 'refuseLaid' asks C++ whether the item is
    there still, before a layout is handed it.
  - An item for a widget has nothing but the address of that, and nearly
    every function reads through it. A widget takes its item out of the
    layout of its parent as it goes, but one the program took out is there
    still. So C++ is asked before each such function, and 'RuntimeError' is
    raised where the widget is gone; 'widget' alone gives None then. See
    'cute_layout_items.cpp'.

  What was taken out of a layout is the program's, and is removed with its
  cute object; see 'takeOut'. A layout is not: Qt removes a QObject.

  Written by hand on 2026-12-23 (the ledger's P227).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _useOf(ritualName: str) -> str:
    """Says what the function of a ritual does with the widget of an item:
    'reads' it, 'gives' it, or '' for neither."""
    found, use = LayoutUgly.__widget_words__.fullmatch(ritualName), ''
    if found is not None:
      use = 'gives' if any(found.groups()) else 'reads'
    LayoutUgly.__widget_uses__[ritualName] = use
    return use

  @staticmethod
  def layoutAt(address: int) -> Optional[int]:
    """
    Gives the address of the layout an item was handed to last, for one whose
    cute side is gone, or None where that is not known, or where the layout
    is gone: Qt has no function that tells. Only for one with a function a
    program wrote, which Qt calls; see 'CuteMixin._findHolderAt' (the
    ledger's P234).
    """
    layout, watcher = Ugly.__laid_items__.get(address, (None, None))
    if layout is None:
      return None
    if Rituals.callFrom('QtCore', Ugly.__watch_ask_ritual__, watcher):
      Ugly.dropLaid(address)
      return None
    return layout

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The rituals of the functions of QLayoutItem, QWidgetItem and
  #  QWidgetItemV2 that read the widget of an item, or give it.
  __widget_words__ = re.compile(
      r'ritual_(?:own_)?ZNK?1[13]Q(?:Layout|Widget)Item(?:V2)?\d+(?:'
      r'(widget)|sizeHint|minimumSize|maximumSize|expandingDirections|'
      r'setGeometry|geometry|isEmpty|hasHeightForWidth|heightForWidth|'
      r'minimumHeightForWidth|controlTypes)E.*'
      r'|ritual_get_11QWidgetItem3(wid)')
  #  What '_useOf' found for each ritual.
  __widget_uses__ = dict()  # type: Dict[str, str]
  #  The ritual that looks whether the widget of an item is there, as the
  #  target file offers it, once it was asked for: it is called before every
  #  function that reads the widget, and runs nothing of Python's.
  __widget_look__ = None  # type: Optional[Any]
  #  The ritual that removes an item taken out of its layout.
  __remove_item_ritual__ = 'ritual_cute_layout_item_remove'

  #  Fallback Variables

  #  Private Variables
  #  The Ugly of the layout the item was handed to or found in last; see
  #  'noteLaid'.
  __laid_in__ = None  # type: Optional[Ugly]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isLaid(self) -> bool:
    """Says whether the item is in the layout it was noted in last, by a look
    at the items of that. Only for one that is no layout."""
    holder = self.__laid_in__
    if holder is None or holder.isGone() or holder.isEmptied():
      return False
    return SoughtUgly.isThere(
        holder.__cpp_address__, self.getAddress(), 'layout item')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def noteLaid(self, layout: Ugly) -> None:
    """Notes the layout the item is about to be handed to, or was found in.
    Whether it is there is asked anew each time; see 'isLaid'."""
    self.__laid_in__ = layout
    if self.__taken_keys__:
      address, place = self.getAddress(), layout.getAddress()
      Ugly.dropLaid(address)
      Ugly.__laid_items__[address] = place, Rituals.callFrom(
          'QtCore', Ugly.__watch_make_ritual__, place)

  def takeOut(self) -> None:
    """
    Notes that Qt has taken the item out of its layout and handed it to the
    caller, who removes it in C++: Python owns it from here on, and removes
    it with its cute object, until another layout is handed it. Does nothing
    for a layout, which is a QObject.
    """
    if self.isWatched():
      return
    self.__laid_in__ = None
    self.stopSeeking('layout item')
    self.takeBack(self.__remove_item_ritual__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def refuseLaid(self) -> None:
    """
    Raises where a layout cannot be handed the item, as it is in one.

    Raises
    ------

    RuntimeError
      The item is gone.

    ValueError
      The item is in a layout.
    """
    if self.isLaid():
      infoSpec = """The item at %s is in a %s already, which removes it with
      itself; in another place as well it would be removed twice. Take it out
      first, by 'removeItem' or 'takeAt'."""
      side = self.__laid_in__._liveSide()
      named = 'layout' if side is None else type(side).__name__
      info = infoSpec % (hex(self.getAddress()), named)
      raise ValueError(' '.join(info.split()))

  def refuseWidgetless(self) -> None:
    """
    Raises where the item is one for a widget that is gone.

    Raises
    ------

    RuntimeError
      The widget is gone, or the item is.
    """
    if self.hasWidget():
      return
    infoSpec = """The widget the layout item at %s was for is gone, and Qt
    reads through it for nearly all an item is asked. Its 'widget()' gives
    None."""
    info = infoSpec % hex(self.getAddress())
    raise RuntimeError(' '.join(info.split()))

  def hasWidget(self) -> bool:
    """Says whether the item can be read: False for one for a widget that is
    gone, and True for one for no widget."""
    look = LayoutUgly.__widget_look__
    if look is not None:
      return look(self.getAddress())
    name, address = 'ritual_cute_layout_item_has_widget', self.getAddress()
    found = Rituals.callFrom('QtWidgets', name, address)
    LayoutUgly.__widget_look__ = getattr(
        Rituals.getOpened('QtWidgets'), name)
    return found

  def isWithout(self, ritualName: str) -> bool:
    """
    Looks at the widget of the item, where the function a ritual runs has to
    do with it, before it runs.

    Returns
    -------

    bool
      True for a function giving the widget where that is gone: it gives
      None, and Qt is not asked. False where the ritual is to run.

    Raises
    ------

    RuntimeError
      The function reads the widget, and that is gone.
    """
    use = LayoutUgly.__widget_uses__.get(ritualName, None)
    if use is None:
      use = LayoutUgly._useOf(ritualName)
    if not use or self.isWatched() or self.hasWidget():
      return False
    if use == 'reads':
      self.refuseWidgetless()
    return True

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def call(self, ritualName: str, *args: Any) -> Any:
    """Runs one ritual on the item, as 'Ugly.call' does, once its widget was
    looked at where the function has to do with that; see 'isWithout'."""
    if self.isWithout(ritualName):
      return None
    return SoughtUgly.call(self, ritualName, *args)
