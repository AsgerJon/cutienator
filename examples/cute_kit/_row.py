"""Row is one row of a 'RowList'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Sequence, Tuple, Union


class Row:
  """
  One row of a 'RowList': its text; a detail drawn after it in gray; a
  badge before it, a letter and the name of a color of the 'Theme', as
  ('C', 'cyan'); the places of the letters of the text drawn bold, as
  the letters a picker matched; how many steps it is indented; whether
  the text is bold; and whatever the program keeps with it, as the
  path of a file. A row may have a check box, checked, not, or
  'partial', as a group some of whose rows are checked; and its text
  may have a color of the 'Theme' of its own, as 'blue'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __row_text__ = None
  __row_detail__ = None
  __row_badge__ = None
  __row_payload__ = None
  __row_indent__ = 0
  __row_bold__ = False
  __row_places__ = ()
  __row_check__ = None
  __row_color__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getText(self) -> str:
    """Gives the text."""
    return self.__row_text__

  def getDetail(self) -> str:
    """Gives the detail."""
    return self.__row_detail__

  def getBadge(self) -> Optional[Tuple[str, str]]:
    """Gives the letter and the color of the badge, or None."""
    return self.__row_badge__

  def getPayload(self) -> Any:
    """Gives what the program keeps with the row."""
    return self.__row_payload__

  def getIndent(self) -> int:
    """Gives how many steps the row is indented."""
    return self.__row_indent__

  def isBold(self) -> bool:
    """Tells whether the text is bold."""
    return self.__row_bold__

  def getPlaces(self) -> Sequence[int]:
    """Gives the places of the letters drawn bold."""
    return self.__row_places__

  def getCheck(self) -> Optional[Union[bool, str]]:
    """Gives the state of the check box: True, False or 'partial', or
    None for a row without one."""
    return self.__row_check__

  def getColor(self) -> Optional[str]:
    """Gives the color of the text, a name of the 'Theme', or None for
    the color of text."""
    return self.__row_color__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Says the text."""
    return 'Row(%r)' % (self.__row_text__,)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, text: str, detail: str = '',
               badge: Optional[Tuple[str, str]] = None, payload: Any = None,
               indent: int = 0, bold: bool = False,
               places: Sequence[int] = (),
               check: Optional[Union[bool, str]] = None,
               color: Optional[str] = None) -> None:
    """
    A row of a text, and what else it shows and holds.

    Raises
    ------

    ValueError
      The check is none of True, False, 'partial' and None.
    """
    if check not in (None, True, False, 'partial'):
      raise ValueError("A check is True, False, 'partial' or None, not "
                       '%r.' % (check,))
    self.__row_text__ = text
    self.__row_detail__ = detail
    self.__row_badge__ = badge
    self.__row_payload__ = payload
    self.__row_indent__ = indent
    self.__row_bold__ = bold
    self.__row_places__ = frozenset(places)
    self.__row_check__ = check
    self.__row_color__ = color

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
