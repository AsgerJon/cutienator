"""TwinExpert writes the calls of a test in C++, and has Qt answer them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
import subprocess
import time
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Record = Dict[str, Any]
  Answers = Dict[int, Dict[str, str]]


class TwinExpert:
  """
  Writes a twin: a program of C++ that makes the very calls a test makes in
  Python, in the same order, on the same objects, and says what Qt answers.
  It is compiled and run once, as the test file is written; the test itself
  has the answers as plain text and needs no compiler.

    expert = TwinExpert()
    expert.setWorkFolder('/tmp/charon')
    expert.setQtFolder('/home/me/Qt/6.12.0/gcc_64')
    answers = expert.ask('q_line_f', methods)

  A step is one call. It is left out of the twin, and of the test, where

  - C++ does not compile it;
  - it ends the program, or does not come back in time;
  - the twin says something else a second later in another time zone,
    language and home folder: that is an answer of the machine.

  'getRefused' has each of these with the reason.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _readAnswers(said: str) -> Answers:
    """Gives what a twin said, by the number of the step and the word for
    what it is."""
    out = dict()  # type: Answers
    for line in said.split('\n'):
      parts = line.split('\t')
      if len(parts) == 3 and parts[0].isdigit():
        out.setdefault(int(parts[0]), dict())[parts[1]] = parts[2]
    return out

  @staticmethod
  def _writeReadings(
      word: str, readings: List, refused: Dict[int, str]) -> List[str]:
    """Gives the lines that name what is read of an object after a call."""
    lines = ['  charon::Readings of_%s;' % word]
    for number, name, text in readings:
      if -number not in refused:
        lines.append('#line 1 "read_%d"' % number)
        lines.append('  of_%s.add("%s.%s", [&] { return std::as_const(%s)'
                     '.%s; });' % (word, word, name, word, text))
    return lines

  @staticmethod
  def _writeStep(
      step: Record, readings: List, refused: Dict[int, str]) -> str:
    """Gives the C++ of one step: the arguments, the call, and what is said
    of the object and of the arguments it writes into."""
    lines = ['#line 1 "step_%d"' % step['number'], '  {']
    for name, typeName, text in step['cppArguments']:
      lines.append('    %s %s = %s;' % (typeName, name, text))
    if step['made']:
      lines.append('    %s made(%s);' % step['made'])
      lines.append('    charon::put(%d, "gives", "made");' % step['number'])
      if readings:
        lines.extend(TwinExpert._writeReadings('made', readings, refused))
        lines.append('    of_made.beginAs(of_one);')
        lines.append('    of_made.changed(%d);' % step['number'])
      return '\n'.join([*lines, '  }'])
    lines.append('    charon::answer(%s);' % ', '.join([
        str(step['number']),
        '[&]() -> decltype(auto) { return %s; }' % step['cpp'],
        *step['cppNumbers']]))
    for word, text in step['cppAfter']:
      lines.append('    charon::put(%d, "%s", charon::say(%s));' % (
          step['number'], word, text))
    if step['read'] and readings:
      lines.append('    of_%s.changed(%d);' % (step['read'], step['number']))
    return '\n'.join([*lines, '  }'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Two machines a twin runs on: an answer of Qt is the same on both.
  __two_places__ = (
      {'TZ': 'UTC', 'LANG': 'C', 'LC_ALL': 'C'},
      {'TZ': 'Asia/Kolkata', 'LANG': 'ar_EG.UTF-8', 'LC_ALL': 'ar_EG.UTF-8'})
  #  How many seconds a twin may take.
  __time_limit__ = 5

  #  Private Variables
  __work_folder__ = None  # type: Optional[str]
  __qt_folder__ = None  # type: Optional[str]
  __part_names__ = ('QtCore',)  # type: Tuple[str, ...]
  __refused_steps__ = None  # type: Optional[Dict[int, str]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getRefused(self) -> Dict[int, str]:
    """Gives why each step left out was, by its number."""
    return {number: why for number, why in (
        self.__refused_steps__ or {}).items() if number > 0}

  def _getFolder(self, name: str) -> str:
    """Gives one of the two folders, which have to be there."""
    folder = getattr(self, name)
    if folder is None:
      raise MissingVariable(self, name, str)
    return folder

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setWorkFolder(self, folder: str) -> None:
    """Takes the folder the twins are written in: one that is there."""
    if not isinstance(folder, str):
      raise TypeException('folder', folder, str)
    self.__work_folder__ = folder

  def setQtFolder(self, folder: str) -> None:
    """Takes the folder of Qt: the one with 'include' and 'lib'."""
    if not isinstance(folder, str):
      raise TypeException('folder', folder, str)
    self.__qt_folder__ = folder

  def setPartNames(self, *partNames: str) -> None:
    """Takes the parts of Qt the twin is joined to, as 'QtCore'."""
    self.__part_names__ = partNames

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def ask(self, name: str, methods: List[Record]) -> Answers:
    """
    Gives what Qt answers to each step, by its number: under 'gives' what
    the call gave, under 'one', 'other' and the names of the arguments what
    they are after it.

    Parameters
    ----------

    name : str
      The name of the twin, as 'q_line_f'.

    methods : List[Record]
      The methods of the test: 'cppSetup', the lines that make its objects,
      and 'steps'.
    """
    self.__refused_steps__ = refused = dict()
    program = self._compile(name, methods)
    first = self._run(program, methods, 0)
    time.sleep(1.1)
    second = self._run(program, methods, 1)
    out = dict()  # type: Answers
    for number, answers in first.items():
      if number in refused:
        continue
      others = second.get(number, {})
      if others.get('gives', None) != answers.get('gives', ''):
        refused[number] = 'it answers otherwise on another machine'
      else:
        out[number] = {word: said for word, said in answers.items()
                       if others.get(word, None) == said}
    return out

  def _compile(self, name: str, methods: List[Record]) -> str:
    """Compiles the twin, without the steps C++ refuses, and gives the path
    of the program."""
    folder = self._getFolder('__work_folder__')
    source = os.path.join(folder, 'twin_%s.cpp' % name)
    program = os.path.join(folder, 'twin_%s' % name)
    refused = self.__refused_steps__
    while True:
      with open(source, 'w', encoding='utf-8') as file:
        file.write(self._writeTwin(methods))
      done = subprocess.run(
          self._getCommand(source, program), capture_output=True, text=True)
      if not done.returncode:
        return program
      found = self._readErrors(done.stderr)
      fresh = {n: why for n, why in found.items() if n not in refused}
      if not fresh:
        infoSpec = """The twin of '%s' does not compile, and no step of it
        is to blame: %s"""
        info = infoSpec % (name, done.stderr[-1500:])
        raise RuntimeError(' '.join(info.split()))
      refused.update(fresh)

  def _writeTwin(self, methods: List[Record]) -> str:
    """Gives the text of the twin, without the steps refused so far."""
    refused = self.__refused_steps__
    lines = ['static int skipped[%d];' % (
        1 + max((s['number'] for m in methods for s in m['steps']),
                default=0)), '']
    for index, method in enumerate(methods):
      lines.extend(['static void method_%d() {' % index,
                    '#line 1 "setup_0"'])
      lines.extend('  %s' % line for line in method['cppSetup'])
      readings = method['cppReadings']
      for word in ('one', 'other') if readings else ():
        lines.extend(self._writeReadings(word, readings, refused))
        lines.append('  of_%s.begin();' % word)
      for step in method['steps']:
        if step['number'] not in refused:
          lines.append('  if (!skipped[%d])' % step['number'])
          lines.append(self._writeStep(step, readings, refused))
      lines.append('}')
    lines.extend([
        '', 'int main(int count, char **words) {',
        '  for (int at = 2; at < count; ++at)',
        '    skipped[atoi(words[at])] = 1;',
        '  const int from = atoi(words[1]);',
        *('  if (from <= %d) method_%d();' % (index, index)
          for index in range(len(methods))), '}', ''])
    return '\n'.join(lines)

  def _getCommand(self, source: str, program: str) -> List[str]:
    """Gives the command that compiles a twin and joins it to Qt."""
    qtFolder = self._getFolder('__qt_folder__')
    return [
        *self._getCompiler(), '-include-pch', self._findPrecompiled(),
        source, '-o', program, '-L', os.path.join(qtFolder, 'lib'),
        '-Wl,-rpath,%s' % os.path.join(qtFolder, 'lib'),
        '-Wl,--allow-shlib-undefined',
        *('-lQt6%s' % part[2:] for part in self.__part_names__)]

  def _getCompiler(self) -> List[str]:
    """Gives the compiler with what it is told of every twin."""
    include = os.path.join(self._getFolder('__qt_folder__'), 'include')
    return [
        'clang++', '-std=gnu++17', '-O0', '-fPIC', '-w', '-ferror-limit=0',
        '-I', os.path.dirname(os.path.abspath(__file__)), '-I', include,
        *('-I%s' % os.path.join(include, part)
          for part in self.__part_names__)]

  def _findPrecompiled(self) -> str:
    """Gives the path of 'charon.h', compiled in advance for the parts of Qt
    of the twin: made at the first need, and again where the header is
    newer. Several Charons may work in one folder."""
    header = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 'charon.h')
    name = 'charon_%s.pch' % '_'.join(self.__part_names__)
    path = os.path.join(self._getFolder('__work_folder__'), name)
    if not os.path.isfile(path) or (
        os.path.getmtime(path) < os.path.getmtime(header)):
      own = '%s.%d' % (path, os.getpid())
      subprocess.run(
          [*self._getCompiler(), '-x', 'c++-header', header, '-o', own],
          check=True, capture_output=True, text=True)
      os.replace(own, path)
    return path

  @staticmethod
  def _readErrors(said: str) -> Dict[int, str]:
    """
    Gives the steps the compiler blames, each with what it said first, and
    the readings, by their number below 0. An error in a header names the
    step in a note below it.

    Raises
    ------

    LookupError
      It blames the lines that make the objects.
    """
    out, error = dict(), None
    for line in said.split('\n'):
      found = re.match(r'(\S+?):\d+:\d+: (?:fatal )?error: (.*)', line)
      if found is not None:
        error = found.group(2)
      named = re.match(r'(step|read|setup)_(\d+):\d+', line)
      if named is not None and error is not None:
        number = int(named.group(2))
        if named.group(1) == 'setup':
          raise LookupError('C++ makes no such object: %s' % error)
        out.setdefault(number if named.group(1) == 'step' else -number,
                       'C++ refuses it: %s' % error)
    return out

  def _run(
      self, program: str, methods: List[Record], place: int) -> Answers:
    """Runs the twin, once more from the next method on for each step that
    ends it, and gives what it said."""
    folder = os.path.join(
        self._getFolder('__work_folder__'), 'home_%d' % place)
    os.makedirs(folder, exist_ok=True)
    env = dict(
        os.environ, HOME=folder, TMPDIR=folder, XDG_RUNTIME_DIR=folder,
        QT_QPA_PLATFORM='offscreen', **self.__two_places__[place])
    out, start = dict(), 0  # type: Answers, int
    refused = self.__refused_steps__
    while start < len(methods):
      words = [program, str(start), *(
          str(number) for number in refused if number > 0)]
      try:
        done = subprocess.run(
            words, capture_output=True, cwd=folder, env=env,
            timeout=self.__time_limit__)
        said, code = done.stdout, done.returncode
        why = 'it ends the program (%d)' % code
      except subprocess.TimeoutExpired as expired:
        said, code, why = expired.stdout or b'', 1, 'it does not come back'
      found = self._readAnswers(said.decode('utf-8', 'replace'))
      out.update(found)
      if not code:
        break
      last = max(found, default=-1)
      start, number = self._findNext(methods, start, last, refused)
      if number is None:
        break
      #  A function that waits does so each time: it is not asked again.
      blamed = [step for method in methods for step in method['steps']
                if step['number'] == number]
      for step in methods[start]['steps']:
        if step['number'] == number or 'come back' in why and (
            step['declaration'] == blamed[0]['declaration']):
          refused[step['number']] = why
      out.pop(number, None)
    return out

  @staticmethod
  def _findNext(
      methods: List[Record], start: int, last: int,
      refused: Dict[int, str]) -> Tuple[int, Optional[int]]:
    """Gives the method and the step a twin ended in: the one after the last
    that said something."""
    for index in range(start, len(methods)):
      for step in methods[index]['steps']:
        if step['number'] > last and step['number'] not in refused:
          return index, step['number']
    return len(methods), None
