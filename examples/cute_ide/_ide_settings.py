"""IdeSettings are the settings of Cute IDE the user chooses: the style
of code, the actions on save, auto-save, AI completion and the keys of
the commands."""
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

  The inspections: 'inspections', those the user turned off, or on,
  'off' or 'on' by key, as 'E302'; any other is as 'Inspections' has
  it by default.

  The look: 'colorScheme', the name of the color scheme of the code,
  one Cute IDE comes with or one of 'colorSchemes', those the user
  saved, a dict of colors by name each, see 'ColorScheme'; 'codeFont',
  the family of the font of code, '' for the fixed font of the system.

  The editor: 'stickyLines', the most headers of the blocks the top of
  the view is in, as a 'class' and a 'def', drawn at the top of it, 0
  for none.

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

  AI completion: 'aiComplete', a language model on this machine offers
  how to go on with the code once typing stops for 'aiDelay'
  milliseconds, writing at most 'aiMaxTokens' of its tokens; the server
  at 'aiServer', an API as OpenAI's, as LM Studio's; 'aiModel', the
  model asked, '' for the first the server has; see 'AiCompletion'.
  'aiLearn', each suggestion taken with Tab remembered as kept when it
  still stands 'aiKeepSeconds' later, else as erased, and the model
  shown at most 'aiExamples' of those kept most like the code at the
  cursor; see 'AiMemory'.

  The keymap: 'keymap', the keys of the commands of the menus the user
  changed, by the text of the command without '&', as 'Save All', each
  in Qt's portable text, as 'Ctrl+Alt+Shift+S', or '' for no keys; a
  command it does not name has the keys Cute IDE gives it.

  A settings object does not change; 'replace' gives a new one, and a
  value that is a dict is given as a copy.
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
    if isinstance(default, dict):
      made = {}
      for key, text in value.items():
        inner = text if isinstance(text, dict) else {'': text}
        if not isinstance(key, str) or not all(
            isinstance(word, str) and isinstance(said, str)
            for word, said in inner.items()):
          raise ValueError("The setting '%s' takes texts by texts, or "
                           "dicts of them, not %r: %r." % (name, key, text))
        made[key] = dict(text) if isinstance(text, dict) else text
      return made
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
      'aiComplete': (True,),
      'aiServer': ('http://127.0.0.1:1234/v1',),
      'aiModel': ('',),
      'aiDelay': (400, 100, 5000),
      'aiMaxTokens': (96, 8, 1024),
      'aiLearn': (True,),
      'aiKeepSeconds': (30, 1, 600),
      'aiExamples': (3, 0, 8),
      'keymap': ({},),
      'inspections': ({},),
      'colorScheme': ('Cute Dark',),
      'colorSchemes': ({},),
      'codeFont': ('',),
      'stickyLines': (5, 0, 10),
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
    value = self.__settings_values__[name]
    if isinstance(value, dict):
      return {key: dict(inner) if isinstance(inner, dict) else inner
              for key, inner in value.items()}
    return value

  def getIndentUnit(self) -> str:
    """Gives a step of indentation of the style: a tab, or spaces."""
    if self.get('useTabs'):
      return '\t'
    return ' ' * self.get('indentSize')

  def toRecord(self) -> Dict[str, Any]:
    """Gives the settings as the session keeps them."""
    return {name: self.get(name) for name in self.__settings_values__}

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
    """Settings hash by their values, a dict by its items."""
    def frozen(value: Any) -> Any:
      if isinstance(value, dict):
        return tuple(sorted((key, frozen(inner))
                            for key, inner in value.items()))
      return value
    return hash(tuple(sorted(
        (name, frozen(value)) for name, value in self.toRecord().items())))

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
