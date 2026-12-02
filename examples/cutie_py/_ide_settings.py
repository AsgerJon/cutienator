"""IdeSettings are the settings of CutiePy the user chooses: the style
of code, the actions on save, auto-save, AI completion and the keys of
the commands."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from ._inspections import Inspections
from ._managed_pins import ManagedPins

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Tuple


class IdeSettings:
  """
  The settings, each a name with a value of one type, a default, and
  for a number the least and the most it may be, for a text the texts
  it may be, where it may not be any:

  The style of code: 'indentSize', the spaces of a step of indentation;
  'useTabs', a tab for each step instead; 'tabWidth', how wide a tab is
  drawn; 'detectIndent', whether a file is edited with the indentation
  it has, not the style's; 'maxLineLength', where the margin is drawn,
  a longer line being a weak problem; 'blankLinesTopLevel' and
  'blankLinesNested', the least blank lines around a class or function
  at the top of a file and inside one; 'keepBlankLines', the most blank
  lines in a row; 'spacesBeforeComment', before a comment after code;
  'spacesAroundOperators' and 'spaceAfterComma', for a reformat.

  The inspections: 'inspectionProfiles', the profiles of the
  inspections by name, each what the user changed of them, and
  'inspectionProfile', the name of the one in use, 'Default' unless
  the user chose another; see 'Inspections'. A session that has the
  setting 'inspections' of before, the inspections turned 'on' or
  'off' by key, has them in the profile 'Default'.

  The look: 'colorScheme', the name of the color scheme of the code,
  one CutiePy comes with or one of 'colorSchemes', those the user
  saved, a dict of colors by name each, see 'ColorScheme'; a scheme in
  a folder, as an artist makes one, shows pictures behind the kinds of
  lines as well and names the font of code, see 'SchemePack' and
  'IdeWindow.getSchemeFolders'; the others have the fixed font of the
  system.

  The editor: 'stickyLines', the most headers of the blocks the top of
  the view is in, as a 'class' and a 'def', drawn at the top of it, 0
  for none; 'startWindow', whether CutiePy begins with its start
  window, the projects to choose from, rather than the last project;
  'hoverDocs', whether the mouse resting on a class or a
  function shows what it accepts, and 'hoverDelay', after how many
  milliseconds.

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
  'autoSaveSeconds'; 'autoSaveFocus', the files saved when CutiePy
  loses the focus to another program.

  AI completion: 'aiComplete', a language model on this machine offers
  how to go on with the code once typing stops for 'aiDelay'
  milliseconds, writing at most 'aiMaxTokens' of its tokens. 'aiMode',
  who runs the model: 'managed', CutiePy itself, which downloads
  llama.cpp's server and the model 'aiManagedModel' when asked, one of
  'ManagedPins.MODELS', and runs it on the GPU with 'aiGpu', else
  light, on the processor, see 'AiRuntime'; or 'external', a server of
  the user's own at 'aiServer', an API as OpenAI's, as LM Studio's,
  asking 'aiModel', '' for the first the server has. See
  'AiCompletion'.
  'aiLearn', each suggestion taken with Tab remembered as kept when it
  still stands 'aiKeepSeconds' later, else as erased, and the model
  shown those kept before each question, at most 'aiHistoryChars'
  letters of them, fewer where the context of the model CutiePy runs
  has no room; see 'AiMemory' and 'HistoryLibrary'.
  'aiChatModel', the model the panel AI Chat asks: '', the model of the
  completion, which is a base model and answers poorly; or one of
  'ManagedPins.CHAT_MODELS', an instruct model CutiePy runs in a server
  of its own, beside the completion's, on the GPU with 'aiGpu', which
  is downloaded at the first question once chosen.
  'aiPackages', the model shown the packages the project imports and
  the names they offer, before the suggestions kept: in full for a big
  model, a few names of each for a small one; see 'DependencyFinder'.

  The rituals: 'scrollsFolder', the folder of the scrolls of the four
  horsemen the states of the rituals are read from, '' for the newest in
  the project; see 'ScrollReader'.

  Run on a remote machine, see 'RemoteRun': 'remoteHost', the machine as
  ssh takes it, 'user@host', or with 'gcloudInstance' the user alone,
  '' for the one ssh picks; 'remoteSsh', more options of ssh, as typed
  after 'ssh'; 'remoteFolder', the folder there the project is copied
  into, under its own name, from home unless it begins with '/';
  'remotePython', the Python there, a path from home where it begins
  with '~/'; 'remoteExclude', the patterns of rsync of what is not
  copied, split as a shell splits words; 'remoteKeepAlive', a command
  run there before the copy and every minute while the program runs,
  '' for none. 'gcloudInstance', an instance of Google Cloud as the
  machine, '' for none, in 'gcloudZone', '' for the zone of gcloud's own
  settings; 'gcloudStart', the instance started where it is stopped;
  'gcloudStop', stopped after each run.

  The live templates: 'liveTemplates', the user's, their bodies by
  word, before those of CutiePy, a body '' taking one of CutiePy's
  away; see 'LiveTemplates'.

  The keymap: 'keymap', the keys of the commands of the menus the user
  changed, by the text of the command without '&', as 'Save All', each
  in Qt's portable text, as 'Ctrl+Alt+Shift+S', or '' for no keys; a
  command it does not name has the keys CutiePy gives it.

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
    if isinstance(default, dict) and len(field) > 1:
      return field[1](value)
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
    if isinstance(default, str) and len(field) > 1 and (
        value not in field[1]):
      raise ValueError("The setting '%s' is one of %s, not %r." % (
          name, ', '.join(field[1]), value))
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
      The record is no dict, names a setting there is not, nor was in
      'RETIRED', or gives one a value it does not take.
    """
    if not isinstance(record, dict):
      raise ValueError('The settings are a dict, not %r.' % (record,))
    values = {name: value for name, value in record.items()
              if name not in cls.RETIRED}
    if 'inspections' in values:
      values = cls._moveInspections(values)
    return cls(**values)

  @staticmethod
  def _moveInspections(values: Dict[str, Any]) -> Dict[str, Any]:
    """
    Gives the values of a record of before the profiles of inspections:
    the inspections it turned 'on' or 'off' moved into the profile
    'Default', where that profile does not exist yet.

    Raises
    ------

    ValueError
      The setting holds what is not 'on' or 'off' by the key of an
      inspection, or the record has the profile 'Default' already.
    """
    moved = dict(values)
    chosen = moved.pop('inspections')
    if not isinstance(chosen, dict) or not all(
        isinstance(key, str) and value in ('on', 'off')
        for key, value in chosen.items()):
      raise ValueError("The setting 'inspections' is 'on' or 'off' by the "
                       'key of an inspection, not %r.' % (chosen,))
    profiles = dict(moved.get('inspectionProfiles', {}))
    if Inspections.DEFAULT in profiles:
      raise ValueError("The settings have both 'inspections' of before "
                       "and the profile 'Default'.")
    profile = {}
    for key, value in chosen.items():
      if (value == 'on') != Inspections.getEntry(key)[5]:
        profile[key] = {'on': value == 'on'}
    if profile:
      profiles[Inspections.DEFAULT] = profile
    moved['inspectionProfiles'] = profiles
    return moved

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Settings CutiePy had and has no more, dropped from a session read:
  #  'aiExamples', how many suggestions kept the model was shown, before
  #  'aiHistoryChars'.
  #  'themePack', the theme pack apart from the color scheme, before the
  #  schemes in folders took its place.
  #  'codeFont', the font of code apart from the scheme, before the
  #  schemes named their fonts.
  RETIRED = ('aiExamples', 'themePack', 'codeFont')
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
      'aiMode': ('managed', ('managed', 'external')),
      'aiManagedModel': ('qwen2.5-coder-1.5b', tuple(ManagedPins.MODELS)),
      'aiGpu': (True,),
      'aiChatModel': ('', ('',) + tuple(ManagedPins.CHAT_MODELS)),
      'aiServer': ('http://127.0.0.1:1234/v1',),
      'aiModel': ('',),
      'aiDelay': (400, 100, 5000),
      'aiMaxTokens': (96, 8, 1024),
      'aiLearn': (True,),
      'aiPackages': (True,),
      'aiKeepSeconds': (30, 1, 600),
      'aiHistoryChars': (60000, 1000, 300000),
      'keymap': ({},),
      'inspectionProfile': ('Default',),
      'inspectionProfiles': ({}, Inspections.checkProfiles),
      'colorScheme': ('Cute Dark',),
      'colorSchemes': ({},),
      'stickyLines': (5, 0, 10),
      'hoverDocs': (True,),
      'startWindow': (True,),
      'hoverDelay': (1000, 100, 5000),
      'scrollsFolder': ('',),
      'remoteHost': ('',),
      'remoteSsh': ('',),
      'remoteFolder': ('cutiepy-runs',),
      'remotePython': ('python3',),
      'remoteExclude': ('.git __pycache__ *.pyc .venv .conda .idea '
                        '.mypy_cache .pytest_cache',),
      'remoteKeepAlive': ('',),
      'gcloudInstance': ('',),
      'gcloudZone': ('',),
      'gcloudStart': (True,),
      'gcloudStop': (False,),
      'liveTemplates': ({},),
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
      return copy.deepcopy(value)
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
      A name is no setting, a value is not one it takes, or the profile
      of inspections in use is not there.
    """
    for name in values:
      if name not in self.FIELDS:
        raise ValueError("There is no setting '%s'." % name)
    made = {}
    for name, field in self.FIELDS.items():
      made[name] = self._check(name, values.get(name, field[0]), field)
    chosen = made['inspectionProfile']
    if chosen != Inspections.DEFAULT and (
        chosen not in made['inspectionProfiles']):
      raise ValueError("The profile of inspections '%s' in use is none of "
                       'the profiles: %s.' % (chosen, ', '.join(sorted(
                           made['inspectionProfiles'])) or 'none'))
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
