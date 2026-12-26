"""TwinExpert writes the calls of a test in C++, and has Qt answer them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
import signal
import subprocess
import tempfile
import time
import zlib
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Set, Tuple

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
    language, style and home folder, and with no fonts: that is an answer of
    the machine.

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
      qtClass: str, readings: List, refused: Dict[int, str]) -> List[str]:
    """Gives the function that names what is read of an object of the class:
    written once, for a widget tells some hundred things."""
    lines = ['static void readAll(charon::Readings &of, const %s &object) {'
             % qtClass]
    for number, name, text in readings:
      if -number not in refused:
        lines.append('#line 1 "read_%d"' % number)
        lines.append('  of.add("%s", [&object] { return object.%s; });' % (
            name, text))
    return [*lines, '}', '']

  @staticmethod
  def _writeStep(step: Record, readings: List) -> str:
    """Gives the C++ of one step: the arguments, the call, and what is said
    of the object and of the arguments it writes into."""
    lines = ['#line 1 "step_%d"' % step['number'], '  {']
    for name, typeName, text in step['cppArguments']:
      lines.append('    %s %s = %s;' % (typeName, name, text))
    if step['made']:
      #  Not 'QTimer made();', which declares a function.
      lines.append('    %s made = %s(%s);' % (
          step['made'][0], *step['made']))
      lines.append('    charon::put(%d, "gives", "made");' % step['number'])
      if readings:
        lines.append('    charon::Readings of_made("made");')
        lines.append('    readAll(of_made, made);')
        lines.append('    of_made.beginAs(of_one);')
        lines.append('    of_made.changed(%d);' % step['number'])
    else:
      answer = '    charon::emits(%d, %s, %s, [&] { %s; });' % (
          step['number'], step['read'], step['emits'], step['cpp']) if step[
              'emits'] else '    charon::answer(%s);' % ', '.join([
          str(step['number']),
          '[&]() -> decltype(auto) { return %s; }' % step['cpp'],
          *step['cppNumbers']])
      if step.get('asked', ''):
        #  An object with no words of its own: what it tells otherwise than
        #  a new one of its class.
        isBare = step.get('bare', False)
        lines.extend(line % {
            'call': step['cpp'], 'class': step['asked'],
            'number': step['number'], 'answer': answer.strip()} for line in (
                '    if constexpr (charon::Sayable<std::decay_t<decltype('
                '%(call)s)>>::value) {', '      %(answer)s', '    } else {',
                '      auto &&given = %(call)s;',
                '      charon::put(%(number)d, "gives", "given");',
                '      charon::Readings of_given("given", "%(class)s");',
                '      readAll(of_given, given);', *((
                    #  With no plain one to compare with all is told.
                    '      of_given.tell(%(number)d);',) if isBare else (
                    '      %(class)s plain{};',
                    '      charon::Readings of_plain("given", "%(class)s");',
                    '      readAll(of_plain, plain);',
                    '      of_plain.begin();',
                    '      of_given.beginAs(of_plain);',
                    '      of_given.changed(%(number)d);')), '    }'))
      else:
        lines.append(answer)
    for word, text in step['cppAfter']:
      lines.append('    charon::put(%d, "%s", charon::say(%s));' % (
          step['number'], word, text))
    if step['read'] and readings:
      lines.append('    of_%s.changed(%d);' % (step['read'], step['number']))
    return '\n'.join([*lines, '  }'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Three machines a twin runs on, the second 400 days later, behind some
  #  things made before (both by 'CHARON_LATER', see charon.h), with another
  #  time zone and language, no fonts, letters of another size, another
  #  style, and fresh memory filled with other numbers, for what Qt never
  #  sets, and the last with a screen: an answer of Qt is the same on each.
  __three_places__ = (
      {'TZ': 'UTC', 'LANG': 'C', 'LC_ALL': 'C',
       'QT_QPA_PLATFORM': 'offscreen'},
      {'TZ': 'Asia/Kolkata', 'LANG': 'ar_EG.UTF-8', 'LC_ALL': 'ar_EG.UTF-8',
       'FONTCONFIG_FILE': '/dev/null', 'QT_STYLE_OVERRIDE': 'windows',
       'QT_FONT_DPI': '120', 'CHARON_LATER': '1',
       'MALLOC_PERTURB_': '165', 'QT_QPA_PLATFORM': 'offscreen',
       #  Else small pieces go through a store that overwrites nothing.
       'GLIBC_TUNABLES': 'glibc.malloc.tcache_count=0'},
      {'TZ': 'UTC', 'LANG': 'C', 'LC_ALL': 'C', 'QT_QPA_PLATFORM': 'xcb'})
  #  How many seconds a twin may take, and with a screen, which has to be
  #  made first. A widget is asked some hundred things of itself.
  __time_limit__ = 12
  __screen_limit__ = 30

  #  Private Variables
  __work_folder__ = None  # type: Optional[str]
  __qt_folder__ = None  # type: Optional[str]
  __screen_command__ = None  # type: Optional[str]
  __own_parts__ = ()  # type: Tuple[str, ...]
  __part_names__ = ('QtCore',)  # type: Tuple[str, ...]
  __header_lines__ = ()  # type: Tuple[str, ...]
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

  def setScreenCommand(self, command: str) -> None:
    """Takes a command that runs another one with a screen, as 'xvfb-run':
    what needs an application is asked there too. Without it no twin sees a
    screen."""
    self.__screen_command__ = command

  def setHeaderLines(self, *lines: str) -> None:
    """Takes the lines that bring in the headers of the class, as
    '#include <QtCore/qpoint.h>'."""
    self.__header_lines__ = lines

  def setPartNames(self, *partNames: str) -> None:
    """Takes the parts of Qt the twin is joined to, as 'QtCore'."""
    self.__part_names__ = partNames
    self.__own_parts__ = (*(part for part in partNames[-1:] if part not in (
        'QtCore', 'QtGui', 'QtWidgets')),)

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
    later = [self._run(program, methods, 1)]
    if self.__screen_command__ and self._writeApplication():
      later.append(self._run(program, methods, 2))
    out = dict()  # type: Answers
    unsure = set()  # type: Set[str]
    steps = {step['number']: step for each in methods
             for step in each['steps']}
    changing = {number for number, step in steps.items()
                if step['read'] or step['cppAfter']}
    for number, answers in first.items():
      step = steps[number]
      if not step['cppArguments'] and not step['made'] and any(
          each.get(number, {}).get('gives', '') != answers.get('gives', '')
          for each in later):
        #  What takes nothing says something else now and then: of no object
        #  is its answer to be trusted.
        unsure.add(step['declaration'])
    for number, answers in first.items():
      if number in refused:
        continue
      if steps[number]['declaration'] in unsure:
        refused[number] = 'it answers otherwise on another machine'
        continue
      if not {word for word, _ in steps[number]['cppAfter']} <= {*answers}:
        refused[number] = 'the program ended while it was read'
        continue
      others = [each.get(number, {}) for each in later]
      isSame = all(each.get('gives', None) == answers.get('gives', '')
                   for each in others)
      if not isSame and (number not in changing or not all(others)):
        refused[number] = 'it answers otherwise on another machine'
        continue
      out[number] = {word: said for word, said in answers.items()
                     if all(each.get(word, None) == said for each in others)}
      #  What comes after a call that changes something rests on it: it is
      #  made, whatever it gives.
      out[number].setdefault('gives', '?')
    return out

  def _compile(self, name: str, methods: List[Record]) -> str:
    """Compiles the twin, without the steps C++ refuses, and gives the path
    of the program."""
    folder = self._getFolder('__work_folder__')
    source = os.path.join(folder, 'twin_%s.cpp' % name)
    program = os.path.join(folder, 'twin_%s' % name)
    refused = self.__refused_steps__
    steps = {step['number']: step for each in methods
             for step in each['steps']}
    while True:
      with open(source, 'w', encoding='utf-8') as file:
        file.write(self._writeTwin(methods))
      done = subprocess.run(
          self._getCommand(source, program), capture_output=True, text=True)
      if not done.returncode:
        return program
      found = self._readErrors(done.stderr) or self._readMissing(
          done.stderr, steps)
      fresh = {n: why for n, why in found.items() if n not in refused}
      opened = [number for number, why in fresh.items()
                if self._openStep(steps.get(number, {}), why)]
      for number in opened:
        fresh.pop(number)
      if not fresh and not opened:
        infoSpec = """The twin of '%s' does not compile, and no step of it
        is to blame: %s"""
        info = infoSpec % (name, done.stderr[-1500:])
        raise RuntimeError(' '.join(info.split()))
      refused.update(fresh)

  @staticmethod
  def _openStep(step: Record, why: str) -> bool:
    """Has a step call a protected function through the class 'Opened' of
    the twin, which is built on the class and lets everybody call it: Python
    may call it too. Says whether that was to be done."""
    if step.get('asked', ''):
      #  As of a class with no plain constructor. Where that is not it, only
      #  whether the object is made is asked.
      if step.get('bare', False):
        step['asked'] = ''
      step['bare'] = True
      return True
    found = re.search(r"'(\w+)' is a protected member", why)
    if found is None or 'opened' in step or not step:
      return False
    name, before = found.group(1), step['cpp']
    after = re.sub(r'std::as_const\((\w+)\)\.%s\(' % name,
                   r'static_cast<const Opened &>(\1).%s(' % name, before)
    after = re.sub(r'(?<![\w.)])(one|other|empty)\.%s\(' % name,
                   r'static_cast<Opened &>(\1).%s(' % name, after)
    after = re.sub(r'(?<![\w:])[\w:]+::%s\(' % name,
                   'Opened::%s(' % name, after)
    if after == before:
      return False
    step.update({'cpp': after, 'opened': name})
    return True

  @staticmethod
  def _writeOpened(methods: List[Record], refused: Dict[int, str]
                   ) -> List[str]:
    """Gives the class that lets everybody call the protected functions the
    steps need, or nothing."""
    names = dict()  # type: Dict[str, int]
    for method in methods:
      for step in method['steps']:
        if 'opened' in step and step['number'] not in refused:
          names.setdefault(step['opened'], step['number'])
    if not names:
      return []
    qtClass = methods[0]['qtClass']
    lines = ['struct Opened : public %s {' % qtClass]
    for name, number in names.items():
      lines.append('#line 1 "step_%d"' % number)
      lines.append('  using %s::%s;' % (qtClass, name))
    return [*lines, '};', '']

  def _writeTwin(self, methods: List[Record]) -> str:
    """Gives the text of the twin, without the steps refused so far."""
    refused = self.__refused_steps__
    lines = [*(
        #  A part may leave out a header where this machine lacks something.
        '#if __has_include(%s)\n%s\n#endif' % (line.split()[1], line)
        for line in self.__header_lines__), 'static int skipped[%d];' % (
        1 + max((s['number'] for m in methods for s in m['steps']),
                default=0)), '']
    lines.extend(self._writeOpened(methods, refused))
    written = {method['qtClass']: method['cppReadings']
               for method in methods if method['cppReadings']}
    for method in methods:
      for step in method['steps']:
        if step.get('asked', ''):
          written.setdefault(step['asked'], step['cppAsked'])
        if step['made'] and method['cppReadings']:
          #  The objects may be of one that stands in for the class.
          written.setdefault(step['made'][0], method['cppReadings'])
    for qtClass, readings in written.items():
      lines.extend(self._writeReadings(qtClass, readings, refused))
    for index, method in enumerate(methods):
      lines.extend(['static void method_%d() {' % index,
                    '#line 1 "setup_0"'])
      lines.extend('  %s' % line for line in method['cppSetup'])
      readings = method['cppReadings']
      for word in ('one', 'other') if readings else ():
        lines.append('  charon::Readings of_%s("%s");' % (word, word))
        lines.append('  readAll(of_%s, %s);' % (word, word))
        lines.append('  of_%s.begin();' % word)
      for step in method['steps']:
        if step['number'] not in refused:
          lines.append('  if (!skipped[%d])' % step['number'])
          lines.append(self._writeStep(step, readings))
      lines.append('}')
    lines.extend([
        '', 'int main(int count, char **words) {',
        *self._writeApplication(), '  charon::makeSome();',
        '  for (int at = 2; at < count; ++at)',
        '    skipped[atoi(words[at])] = 1;',
        '  const int from = atoi(words[1]);',
        *('  if (from <= %d) method_%d();' % (index, index)
          for index in range(len(methods))), '}', ''])
    return '\n'.join(lines)

  def _writeApplication(self) -> List[str]:
    """Gives the line that makes the application the parts of Qt need."""
    for part, name in (('QtWidgets', 'QApplication'),
                       ('QtGui', 'QGuiApplication'),
                       ('QtQml', 'QCoreApplication')):
      if part in self.__part_names__:
        return ['  int none = 1;', '  %s application(none, words);' % name]
    return []

  def _getCommand(self, source: str, program: str) -> List[str]:
    """Gives the command that compiles a twin and joins it to Qt."""
    qtFolder = self._getFolder('__qt_folder__')
    return [
        *self._getCompiler(), '-include-pch', self._findPrecompiled(),
        source, '-o', program, '-L', os.path.join(qtFolder, 'lib'),
        '-Wl,-rpath,%s' % os.path.join(qtFolder, 'lib'),
        '-Wl,--allow-shlib-undefined',
        #  A part may be headers alone, as QtQmlIntegration.
        *('-lQt6%s' % part[2:] for part in self.__part_names__
          if os.path.exists(os.path.join(
              qtFolder, 'lib', 'libQt6%s.so' % part[2:])))]

  def _getCompiler(self) -> List[str]:
    """Gives the compiler with what it is told of every twin."""
    include = os.path.join(self._getFolder('__qt_folder__'), 'include')
    return [
        'clang++', '-std=gnu++17', '-O0', '-fPIC', '-w', '-ferror-limit=0',
        #  As a ritual file is: Python may call what is protected.
        '-fno-access-control',
        *('-DCHARON_%s' % part.upper() for part in self.__part_names__),
        *('-DCHARON_PART=<%s/%s>' % (part, part)
          for part in self.__own_parts__ if os.path.isfile(
              os.path.join(include, part, part))),
        '-I', os.path.dirname(os.path.abspath(__file__)), '-I', include,
        *('-I%s' % folder for folder in self._findFolders(include))]

  def _findFolders(self, include: str) -> List[str]:
    """Gives the folder of headers of each part, and where the class needs
    a header that lies deeper, as 'QtDesigner/private/ui4_p.h', those with
    the version in their names: 'QtDesigner/6.12.0'."""
    #  The own part first: two parts may each have a header of one name.
    parts = [name for name in dict.fromkeys(
        (*reversed(self.__part_names__), *sorted(os.listdir(include))))
             if name.startswith('Qt') and os.path.isdir(
                 os.path.join(include, name))]
    out = [os.path.join(include, part) for part in parts]
    named = [re.search(r'<(.*)>', line).group(1)
             for line in self.__header_lines__]
    if all(os.path.isfile(os.path.join(include, name)) for name in named):
      return out
    for part in parts:
      for name in sorted(os.listdir(os.path.join(include, part))):
        if re.match(r'\d+\.\d+\.\d+$', name):
          out.extend((os.path.join(include, part, name),
                      os.path.join(include, part, name, part)))
    return out

  def _findPrecompiled(self) -> str:
    """Gives the path of 'charon.h', compiled in advance for the parts of Qt
    of the twin: made at the first need, one for each text of the header.
    Several Charons may work in one folder."""
    header = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 'charon.h')
    #  The names of all the parts are more than the name of a file may be.
    parts = '_'.join(self.__part_names__)
    with open(header, 'rb') as file:
      number = zlib.crc32(file.read(), zlib.crc32(parts.encode()))
    name = 'charon_%s_%08x.pch' % (self.__part_names__[-1], number)
    path = os.path.join(self._getFolder('__work_folder__'), name)
    if not os.path.isfile(path):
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

  def _readMissing(
      self, said: str, steps: Dict[int, Record]) -> Dict[int, str]:
    """
    Gives the steps that call what Qt declares and has nowhere, as the
    linker says once everything else is fine: a function, one that needs
    such a thing, or a class whose own functions are nowhere.

    Raises
    ------

    LookupError
      The objects the calls are made on need it.
    """
    names = {*re.findall(
        r"undefined reference to `(?:[^'(]*::)?(~?\w+)\(", said)}
    names.update(re.findall(
        r"in function `(?!charon::|std::)(?:[^'(]*::)(\w+)\(", said))
    names.update(found.rpartition('::')[2] for found in re.findall(
        r"undefined reference to `vtable for ([\w:]+)'", said))
    if 'undefined reference' not in said:
      return {}
    out = dict()
    for name in names:
      for number, step in steps.items():
        #  An object a call gives is compared with a plain new one.
        isPlain = step.get('asked', '').rpartition('::')[2] == name
        if number not in self.__refused_steps__ and (isPlain or re.search(
            r'(?<!\w)%s\(' % re.escape(name), ' '.join((
                step['cpp'], *(text for _, _, text in step['cppArguments']),
                '%s(' % (step['made'] or ('',))[0].rpartition('::')[2])))):
          out[number] = (
              "C++ refuses it: Qt declares '%s' and has it nowhere" % name)
    if not out:
      raise LookupError('C++ makes no such object: Qt declares %s and has '
                        'it nowhere' % ', '.join(sorted(names)))
    return out

  def _run(
      self, program: str, methods: List[Record], place: int) -> Answers:
    """Runs the twin, once more from the next method on for each step that
    ends it, and gives what it said. A step that does not come back is asked
    a second time before it is left out: on a machine with much to do one is
    slow now and then (2026-12-26)."""
    #  An empty one each time: a dialog keeps in it what the last one had.
    folder = tempfile.mkdtemp(
        prefix='home_%d_' % place, dir=self._getFolder('__work_folder__'))
    own = {name: folder for name in ('HOME', 'TMPDIR', 'XDG_RUNTIME_DIR')}
    env = dict(os.environ, **self.__three_places__[place])
    screen = []  # type: List[str]
    if place == 2:
      #  The command that makes the screen has the home of the machine.
      screen = [self.__screen_command__, 'env', *(
          '%s=%s' % pair for pair in own.items())]
    else:
      env.update(own)
    out, start = dict(), 0  # type: Answers, int
    again = set()  # type: Set[int]
    refused = self.__refused_steps__
    while start < len(methods):
      words = [*screen, program, str(start), *(
          str(number) for number in refused if number > 0)]
      limit = self.__screen_limit__ if screen else self.__time_limit__
      said, code, why = self._ask(words, folder, env, limit)
      found = self._readAnswers(said.decode('utf-8', 'replace'))
      out.update(found)
      if not code:
        break
      last = max(found, default=-1)
      start, number = self._findNext(methods, start, last, refused)
      if number is None:
        break
      if 'come back' in why and number not in again:
        again.add(number)
        continue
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
  def _ask(words: List[str], folder: str, env: Dict[str, str],
           limit: int) -> Tuple[bytes, int, str]:
    """Runs a twin for so many seconds, and gives what it said, its code, and
    what is to be said of it if that is not 0. One that does not come back is
    ended with all it began: the command that makes a screen left the screen
    and the twin behind, 62 of them after one run (2026-12-26)."""
    twin = subprocess.Popen(
        words, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        cwd=folder, env=env, start_new_session=True)
    with twin:
      try:
        said, _ = twin.communicate(timeout=limit)
      except subprocess.TimeoutExpired:
        os.killpg(twin.pid, signal.SIGKILL)
        said, _ = twin.communicate()
        return said, 1, 'it does not come back'
    code = twin.returncode
    return said, code, 'it ends the program (%d)' % code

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
