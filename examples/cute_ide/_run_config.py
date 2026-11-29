"""RunConfig is one way of running a script that Cute IDE keeps."""
from __future__ import annotations

import os
import shlex
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List


class RunConfig:
  """
  One way of running a script of Python, kept by name in the session, as
  a run configuration of PyCharm: the script; the arguments it is given,
  written as a shell writes them, as "--size 3 'two words'"; the folder
  it runs in, where it is not the one Cute IDE picks for the file; more
  of the environment, a line 'NAME=value' for each; and the Python it
  runs with, where it is not the one Cute IDE runs with.

  'fromRecord' refuses, with 'ValueError', a record whose arguments or
  environment cannot be read; 'getArguments' and 'getEnvironment' read
  them.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readEnvironment(text: str) -> Dict[str, str]:
    """
    Gives the environment written one 'NAME=value' to a line; blank lines
    and lines beginning with '#' are passed over.

    Raises
    ------

    ValueError
      A line has no '=', or no name before it.
    """
    found = dict()
    for number, line in enumerate(text.split('\n'), 1):
      line = line.strip()
      if not line or line.startswith('#'):
        continue
      name, equals, value = line.partition('=')
      if not equals or not name.strip():
        raise ValueError(
            "line %d of the environment is no 'NAME=value': %r" % (
                number, line))
      found[name.strip()] = value
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  __fields__ = ('name', 'script', 'arguments', 'folder', 'environment',
                'python')

  #  Fallback Variables

  #  Private Variables
  __config_name__ = ''
  __config_script__ = ''
  __config_arguments__ = ''
  __config_folder__ = ''
  __config_environment__ = ''
  __config_python__ = ''

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getName(self) -> str:
    """Gives the name the configuration is kept and picked by."""
    return self.__config_name__

  def getScript(self) -> str:
    """Gives the path of the script run."""
    return self.__config_script__

  def getArgumentText(self) -> str:
    """Gives the arguments as written."""
    return self.__config_arguments__

  def getArguments(self) -> List[str]:
    """
    Gives the arguments, split as a shell splits them.

    Raises
    ------

    ValueError
      A quote is not closed.
    """
    return shlex.split(self.__config_arguments__)

  def getFolder(self) -> str:
    """Gives the folder the script runs in, '' for the one Cute IDE
    picks for the file."""
    return self.__config_folder__

  def getEnvironmentText(self) -> str:
    """Gives the environment as written."""
    return self.__config_environment__

  def getEnvironment(self) -> Dict[str, str]:
    """Gives the environment added; see 'readEnvironment'."""
    return self.readEnvironment(self.__config_environment__)

  def getPython(self) -> str:
    """Gives the Python the script runs with, '' for Cute IDE's own."""
    return self.__config_python__

  def describe(self) -> str:
    """Gives in a few words what is run, as 'tool.py --size 3'."""
    words = [os.path.basename(self.__config_script__) or '(no script)']
    if self.__config_arguments__.strip():
      words.append(self.__config_arguments__.strip())
    return ' '.join(words)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setName(self, name: str) -> None:
    """Sets the name."""
    self.__config_name__ = str(name)

  def setScript(self, script: str) -> None:
    """Sets the path of the script run."""
    self.__config_script__ = str(script)

  def setArgumentText(self, text: str) -> None:
    """Sets the arguments, written as a shell writes them."""
    self.__config_arguments__ = str(text)

  def setFolder(self, folder: str) -> None:
    """Sets the folder the script runs in, '' for the one Cute IDE picks."""
    self.__config_folder__ = str(folder)

  def setEnvironmentText(self, text: str) -> None:
    """Sets the environment added, one 'NAME=value' to a line."""
    self.__config_environment__ = str(text)

  def setPython(self, python: str) -> None:
    """Sets the Python run with, '' for Cute IDE's own."""
    self.__config_python__ = str(python)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __eq__(self, other: Any) -> bool:
    """Two configurations are equal when every field is."""
    if not isinstance(other, RunConfig):
      return NotImplemented
    return self.toRecord() == other.toRecord()

  def __repr__(self) -> str:
    """Gives the configuration as 'RunConfig(name, what is run)'."""
    return 'RunConfig(%r, %r)' % (self.__config_name__, self.describe())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toRecord(self) -> Dict[str, str]:
    """Gives the configuration as the session keeps it."""
    return {
        'name': self.__config_name__,
        'script': self.__config_script__,
        'arguments': self.__config_arguments__,
        'folder': self.__config_folder__,
        'environment': self.__config_environment__,
        'python': self.__config_python__,
    }

  @classmethod
  def fromRecord(cls, record: Dict[str, Any]) -> RunConfig:
    """
    Gives the configuration the session kept.

    Raises
    ------

    ValueError
      The record is no configuration: not a mapping, a field Cute IDE
      does not know, one that is not text, no name, or arguments or an
      environment that cannot be read.
    """
    if not isinstance(record, dict):
      raise ValueError('a run configuration is no mapping: %r' % (record,))
    unknown = sorted(set(record) - set(cls.__fields__))
    if unknown:
      raise ValueError('a run configuration has unknown fields: %s' % (
          ', '.join(unknown)))
    for key, value in record.items():
      if not isinstance(value, str):
        raise ValueError('the %s of a run configuration is no text: %r' % (
            key, value))
    made = cls()
    made.setName(record.get('name', ''))
    made.setScript(record.get('script', ''))
    made.setArgumentText(record.get('arguments', ''))
    made.setFolder(record.get('folder', ''))
    made.setEnvironmentText(record.get('environment', ''))
    made.setPython(record.get('python', ''))
    if not made.getName():
      raise ValueError('a run configuration has no name')
    made.getArguments()
    made.getEnvironment()
    return made
