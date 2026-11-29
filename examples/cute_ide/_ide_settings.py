"""IdeSettings are the settings of Cute IDE the user chooses: the style
of code, the actions on save, and auto-save."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Tuple


class IdeSettings:
  """
  The settings, each a name with a value of one type, a default, and
  for a number the least and the most it may be:

  The style of code: 'indentSize', the spaces of a step of indentation;
  'useTabs', a tab for each step instead; 'tabWidth', how wide a tab is
  drawn; 'detectIndent', whether a file is edited with the indentation
  it has, not the style's; 'maxLineLength', where the margin is drawn,
  a longer line being a weak problem; 'blankLinesTopLevel' and
  'blankLinesNested', the least blank lines around a class or function
  at the top of a file and inside one; 'keepBlankLines', the most blank
  lines in a row; 'spacesBeforeComment', before a comment after code;
  'spacesAroundOperators' and 'spaceAfterComma', for a reformat.

  The actions on save, each run when the user saves, not when the IDE
  saves by itself, and run before it is asked whether the file has
  changes, so a file with none is written when they change it:
  'importsOnSave', the imports never used taken out; 'noticeOnSave', the
  notice of copyright and license put in, or its year brought up to
  date, from 'noticeText', in which '$year', '$author' and '$file' are
  filled in, after the docstring of the module, or at the top with
  'noticeAtTop'; 'reformatOnSave', the code reformatted to the style;
  'stripSpacesOnSave', the spaces at the ends of lines taken away;
  'newlineOnSave', the file ended by one line break.

  Auto-save: 'autoSaveIdle', the files saved once typing stops for
  'autoSaveSeconds'; 'autoSaveFocus', the files saved when Cute IDE
  loses the focus to another program.

  A settings object does not change; 'replace' gives a new one.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _check(name: str, value: Any, field: Tuple[Any, ...]) -> Any:
    """
    Gives a value for a setting, as it is, when it is of the type of the
    default and within its bounds.

    Raises
    ------

    ValueError
      The value is of another type, or out of bounds.
    """
    default = field[0]
    if type(value) is not type(default):
      raise ValueError("The setting '%s' takes a %s, not %r." % (
          name, type(default).__name__, value))
    if isinstance(default, int) and not isinstance(default, bool):
      least, most = field[1], field[2]
      if not least <= value <= most:
        raise ValueError("The setting '%s' is from %d to %d, not %d." % (
            name, least, most, value))
    return value

  @classmethod
  def fromRecord(cls, record: Dict[str, Any]) -> IdeSettings:
    """
    Gives the settings a record of the session holds, the defaults for
    those it does not.

    Raises
    ------

    ValueError
      The record is no dict, names a setting there is not, or gives one a
      value it does not take.
    """
    if not isinstance(record, dict):
      raise ValueError('The settings are a dict, not %r.' % (record,))
    return cls(**record)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  FIELDS = {
      'indentSize': (4, 1, 8),
      'useTabs': (False,),
      'tabWidth': (4, 1, 16),
      'detectIndent': (True,),
      'maxLineLength': (79, 20, 240),
      'blankLinesTopLevel': (2, 0, 4),
      'blankLinesNested': (1, 0, 4),
      'keepBlankLines': (2, 0, 9),
      'spacesBeforeComment': (2, 1, 8),
      'spacesAroundOperators': (True,),
      'spaceAfterComma': (True,),
      'importsOnSave': (False,),
      'noticeOnSave': (False,),
      'noticeText': ('Apache-2.0 license\nCopyright (c) $year $author',),
      'noticeAtTop': (False,),
      'reformatOnSave': (False,),
      'stripSpacesOnSave': (False,),
      'newlineOnSave': (False,),
      'autoSaveIdle': (True,),
      'autoSaveSeconds': (15, 1, 600),
      'autoSaveFocus': (True,),
  }

  #  Fallback Variables

  #  Private Variables
  __settings_values__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def get(self, name: str) -> Any:
    """
    Gives the value of a setting by its name.

    Raises
    ------

    KeyError
      There is no setting of the name.
    """
    if name not in self.FIELDS:
      raise KeyError("There is no setting '%s'." % name)
    return self.__settings_values__[name]

  def getIndentUnit(self) -> str:
    """Gives a step of indentation of the style: a tab, or spaces."""
    if self.get('useTabs'):
      return '\t'
    return ' ' * self.get('indentSize')

  def toRecord(self) -> Dict[str, Any]:
    """Gives the settings as the session keeps them."""
    return dict(self.__settings_values__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __eq__(self, other: object) -> bool:
    """Settings are equal when every value is."""
    if not isinstance(other, IdeSettings):
      return NotImplemented
    return self.toRecord() == other.toRecord()

  def __hash__(self) -> int:
    """Settings hash by their values."""
    return hash(tuple(sorted(self.toRecord().items())))

  def __repr__(self) -> str:
    """Names the settings that differ from the defaults."""
    changed = ['%s=%r' % (name, value) for name, value in sorted(
        self.toRecord().items()) if value != self.FIELDS[name][0]]
    return 'IdeSettings(%s)' % ', '.join(changed)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, **values: Any) -> None:
    """
    The defaults, with the values given in their place.

    Raises
    ------

    ValueError
      A name is no setting, or a value is not one it takes.
    """
    for name in values:
      if name not in self.FIELDS:
        raise ValueError("There is no setting '%s'." % name)
    made = {}
    for name, field in self.FIELDS.items():
      made[name] = self._check(name, values.get(name, field[0]), field)
    self.__settings_values__ = made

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

  def replace(self, **changes: Any) -> IdeSettings:
    """Gives settings with some values changed, the rest as here."""
    values = self.toRecord()
    values.update(changes)
    return IdeSettings(**values)
