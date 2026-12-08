"""RetakeExpert brings a ritual file the repository ships up to what
RitualGenerator writes now, without writing the file anew."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import re
from typing import TYPE_CHECKING

from . import ConditionExpert, CopyExpert, CuteClassExpert, ProbeExpert
from . import RitualExpert
from .. import HeaderReader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

  Record = Dict[str, Any]


class RetakeExpert(RitualExpert):
  """
  Brings the ritual file the repository ships for the generator's class
  up to what RitualGenerator writes now, without writing the file
  anew, so the hand edits in it stay. Moved here on 2026-12-04, at his
  order, from 'tmp/keep/finish/gen/retake.py', which the finishing
  class run of 2026-12-01 used; RitualGenerator.retake calls it.

  What it brings in, and nothing else:

  1. The Cute++ class, where it now takes more functions over: its
     block, and the struct 'OwnX', are put in the place of the shipped
     ones; the rituals running just Qt's own function of each
     ('ritual_own_...') go at the end of the file. A file that ships no
     Cute++ class, of a class Python can take a function of over, gets
     the block right above its first ritual, the lines pulling in what
     it names, its ritual handing a Python function over
     ('ritual_take_...') at the end of the file, and each of its
     constructors written anew, to make an object of the Cute++ class;
     not a file edited by hand.
  2. The constructors of a class whose abstract methods Python now
     writes, which the shipped file lacks. Not in a file edited by
     hand: a hand may have taken one out.
  3. The rituals of a kind of list, set or map, and the method list,
     that the shipped file lacks, at the end of the file.
  4. A shipped ritual taking or giving a kind of 'NEW_KINDS', written
     anew where RitualGenerator now writes it otherwise.
  5. A whole ritual file, for a class inside another that declares it
     private or protected, where the repository ships none.
  6. The code taken from Qt's source that the rituals lean on, which
     the shipped file lacks; not in a file edited by hand.

  It never removes anything, and never writes a text the compiler
  refuses: where the compiler refuses what it would write, the shipped
  file stays as it is. A file 'by_hand.txt' marks 'LEFT_OUT' is not
  touched; one marked 'EDITED', or whose first comment says 'by hand',
  is changed only as said above, and what it did says 'byHand', so that
  each such file is looked over.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The comment over the rituals it adds at the end of a file.
  __added_heading__ = (
      '//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals\n'
      '//  running only Qt\'s own function of what Python takes over, and '
      'the\n'
      '//  constructors of a class whose abstract methods Python now writes.'
  )
  #  A key of the take table of a Cute++ class, as one text or as texts
  #  side by side, which C++ reads as one, on lines of their own where a
  #  hand broke a long one: 'std::strcmp(\n key,\n "_ZN..." "...")'.
  __take_key__ = re.compile(r'std::strcmp\(\s*key,\s*((?:"[^"]*"\s*)+)\)')
  #  The kinds whose shipped rituals are written anew: a ritual of the
  #  repository taking or giving one of them held the value whole.
  __new_kinds__ = ('optional', 'path')
  #  The marks of the code taken from Qt's source in a ritual file.
  __copied_line__ = re.compile(
      r'^//  from (\S+), line (\d+), as (\S+)$', re.M)
  __copied_marker__ = '//  ' + '-' * 71
  __not_common_start__ = '#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER'
  __not_common_end__ = '#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER'
  __heading_first__ = (
      "//  Qt's own code, from here to the line of dashes: taken from")
  __notice_start__ = (
      "//  Qt's source, because Qt's library carries it under no name.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readByHand(path: str) -> Dict[Tuple[str, str], str]:
    """Gives the (part, stem) of every file 'by_hand.txt' names, each
    with its word: 'EDITED' or 'LEFT_OUT'."""
    found = dict()
    with open(path) as file:
      for line in file:
        if not line.strip() or line.startswith('#'):
          continue
        words = line.split()
        found[(words[0], words[2])] = words[3]
    return found

  @staticmethod
  def isByHand(text: str) -> bool:
    """Says whether a ritual file's first comment says it was edited by
    hand."""
    head = []
    for line in text.split('\n'):
      if not line.startswith('//'):
        break
      head.append(line)
    return 'by hand' in ' '.join(' '.join(head).split())

  @staticmethod
  def findBlock(text: str, opening: str, start: int = 0) -> Tuple[int, int]:
    """Gives where the block beginning with the line 'opening' begins
    and ends, at the first line '};' after it; (-1, -1) where there is
    none."""
    begin = text.find(opening, start)
    if begin < 0:
      return -1, -1
    end = text.find('\n};', begin)
    if end < 0:
      return -1, -1
    return begin, end + 3

  @staticmethod
  def addSigils(jsonText: str, sigils: Record, names: List[str],
                path: str) -> str:
    """
    Gives the sigil file with entries for 'names' after its last one.

    Raises
    ------

    ValueError
      The sigil file ends unlike one RitualGenerator writes, or the
      entries did not come out right.
    """
    entries = []
    for name in names:
      words = ', '.join(json.dumps(w) for w in sigils[name])
      whole = '    %s: [%s]' % (json.dumps(name), words)
      if len(whole) > 77:
        whole = '    %s: [\n      %s\n    ]' % (json.dumps(name), words)
      entries.append(whole)
    jsonText = re.sub(r'"sigils": \{\}(\s*\n\}\s*)$',
                      '"sigils": {\n  }\\1', jsonText)
    head, sep, tail = jsonText.rpartition('\n  }\n}')
    if not sep:
      raise ValueError('the sigil file %s ends unlike one written' % path)
    joined = ',\n' if re.search(r'\]\s*$', head) else '\n'
    text = '%s%s%s%s%s' % (head, joined, ',\n'.join(entries), sep, tail)
    if any(name not in json.loads(text)['sigils'] for name in names):
      raise ValueError('the sigils of %s did not come out right' % path)
    return text

  @classmethod
  def usesNewKind(cls, plan: Record) -> bool:
    """Says whether a ritual takes or gives a kind of '__new_kinds__'."""
    giving = plan.get('giving') or dict()
    if giving.get('kind') in cls.__new_kinds__:
      return True
    return any(a['passing'].get('kind') in cls.__new_kinds__
               for a in plan.get('arguments') or ())

  @staticmethod
  def coreOf(ritualText: str) -> str:
    """Gives a ritual's text without the '#if' lines around it."""
    lines = ritualText.strip('\n').split('\n')
    while lines and lines[0].startswith('#if'):
      lines.pop(0)
    while lines and lines[-1].startswith('#endif'):
      lines.pop()
    return '\n'.join(lines)

  @staticmethod
  def findRitual(text: str, name: str, path: str) -> Tuple[int, int]:
    """
    Gives where the ritual 'name' stands in a ritual file: from the
    comment above its 'extern' line to its closing '}', as (start,
    end).

    Raises
    ------

    ValueError
      The file has no such ritual, or it does not end.
    """
    at = text.find(' %s(' % name)
    if at < 0:
      at = text.find('*%s(' % name)
    if at < 0:
      raise ValueError('%s has no ritual %s' % (path, name))
    start = text.rfind('\nextern "C"', 0, at)
    while True:
      above = text.rfind('\n', 0, start)
      if not text[above + 1:start].startswith('//'):
        break
      start = above
    end = text.find('\n}\n', at)
    if end < 0:
      raise ValueError('%s: the ritual %s does not end' % (path, name))
    return start + 1, end + 2

  @classmethod
  def isSameRitual(cls, text: str, name: str, ritualText: str,
                   path: str) -> bool:
    """Says whether the ritual file has the ritual 'name' as
    'ritualText' writes it, the breaking of lines aside."""
    start, end = cls.findRitual(text, name, path)
    return text[start:end].split() == cls.coreOf(ritualText).split()

  @classmethod
  def replaceRitual(cls, text: str, name: str, ritualText: str,
                    path: str) -> str:
    """Gives the ritual file with the ritual 'name' put anew."""
    start, end = cls.findRitual(text, name, path)
    return '%s%s%s' % (text[:start], cls.coreOf(ritualText), text[end:])

  @staticmethod
  def replaceSigil(jsonText: str, name: str, words: List[str],
                   path: str) -> str:
    """
    Gives the sigil file with the sigil of 'name' put anew.

    Raises
    ------

    ValueError
      The sigil did not come out right.
    """
    pattern = re.compile(r'"%s": \[[^\]]*\]' % re.escape(name))
    joined = ', '.join(json.dumps(w) for w in words)
    entry = '%s: [%s]' % (json.dumps(name), joined)
    if len(entry) + 4 > 77:
      entry = '%s: [\n      %s\n    ]' % (json.dumps(name), joined)
    text, count = pattern.subn(lambda found: entry, jsonText)
    if count != 1 or json.loads(text)['sigils'][name] != list(words):
      raise ValueError('the sigil of %s in %s did not come out right' % (
          name, path))
    return text

  @classmethod
  def takeOut(cls, text: str, jsonText: str, names: List[str],
              path: str) -> Tuple[str, str]:
    """
    Gives the ritual file and the sigil file without the rituals
    'names', each from the comment above its 'extern' line to its
    closing '}', and without their sigils.

    Raises
    ------

    ValueError
      A ritual is not in the file, or a sigil did not come out right.
    """
    for name in names:
      start, end = cls.findRitual(text, name, path)
      if text[end:end + 1] == '\n':
        end += 1
      text = text[:start] + text[end:]
      pattern = re.compile(
          r',?\s*\n\s*"%s": \[[^\]]*\]' % re.escape(name))
      jsonText, count = pattern.subn('', jsonText, count=1)
      if count != 1:
        raise ValueError('the sigil of %s is not in %s' % (name, path))
    jsonText = re.sub(r'\{\s*,', '{', jsonText)
    sigils = json.loads(jsonText)['sigils']
    if any(name in sigils for name in names):
      raise ValueError('the sigils of %s did not come out right' % path)
    return text, jsonText

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def retake(self, folder: str,
             byHand: Dict[Tuple[str, str], str]) -> Record:
    """
    Brings the ritual file of the generator's class, in the folder of
    ritual files of its part, up to what RitualGenerator writes now;
    see the class. Gives what was done: 'did' is 'new' (the file
    written whole), 'changed', 'same', 'kept' (the compiler refused
    what would be written), or 'skipped', with 'why'.

    Parameters
    ----------

    folder : str
      The folder of ritual files of the class's part, as
      '.../occult/rituals/QtCoreRituals'.

    byHand : Dict[Tuple[str, str], str]
      What 'readByHand' gives of 'bin/dev_tooling/by_hand.txt'.
    """
    generator = self.getGenerator()
    stem, partName = generator.getFileStem(), generator.getPartName()
    className = generator.getClassName()
    done = dict(part=partName, name=className, stem=stem)
    cppPath = os.path.join(folder, '%s.cpp' % stem)
    jsonPath = os.path.join(folder, '%s.json' % stem)
    if byHand.get((partName, stem)) == 'LEFT_OUT':
      return dict(done, did='skipped', why='left out by hand')
    if (partName, stem) in byHand:
      done['byHand'] = True
    if os.path.isfile(os.path.join(folder, '%s__objc.mm' % stem)):
      return dict(done, did='skipped', why='an Objective-C++ file')
    if not os.path.isfile(cppPath):
      if '::' in className and self._isNonPublic():
        generator.setWorkFolder(folder)
        generator.write()
        return dict(done, did='new')
      return dict(done, did='skipped', why='not shipped')
    cute = generator.getExpert(CuteClassExpert)
    with open(cppPath) as file:
      text = file.read()
    with open(jsonPath) as file:
      jsonText = file.read()
    #  Qt's public API alone (his decision of 2026-12-08): a file no
    #  hand has worked on is written whole, as RitualGenerator writes it
    #  now, without what is out of the public API and without the code
    #  taken from Qt's source for that. A file holds hand work where its
    #  heading says so, where 'by_hand.txt' names it, and wherever it
    #  ships a ritual RitualGenerator neither writes nor leaves out of
    #  the public API now: one a hand added, as 'QLatin1Char's
    #  'operator char16_t' of 2026-12-07, whose line names the class file.
    ownNames = {plan['ritualName'] for plan in generator.getWritten()}
    ownNames.update(generator.getClosedRituals())
    #  A Cute++ class's own rituals ('ritual_own_...') are RitualGenerator's
    #  alone; one it no longer writes, as that of a function Qt declares
    #  private (his decisions of 2026-12-08), marks no hand work.
    extra = {
        name for name in json.loads(jsonText).get('sigils', {})
        if name not in ownNames and not name.startswith('ritual_own_')}
    if not done.get('byHand') and not self.isByHand(text) and not extra:
      generator.setWorkFolder(folder)
      generator.write()
      return dict(done, did='anew')
    #  A file a hand has worked on keeps the hand's work, and loses the
    #  rituals RitualGenerator now leaves out of Qt's public API.
    shipped = json.loads(jsonText).get('sigils', {})
    closed = [n for n in generator.getClosedRituals() if n in shipped]
    #  And a Cute++ class's own ritual RitualGenerator no longer writes
    #  goes from a file a hand worked on as well; see above.
    closed += [
        n for n in shipped if n.startswith('ritual_own_')
        and n not in ownNames and n not in closed]
    if closed:
      text, jsonText = self.takeOut(text, jsonText, closed, cppPath)
      for name in closed:
        shipped.pop(name)
      done['closed'] = closed
    newKeys = [f['key'] for f in cute.getOverridable()] if (
        cute.hasCuteClass()) else []
    cuteName = generator.getCuteClassName()
    opening = '//  A %s that Python can take functions over in.' % className
    begin, end = self.findBlock(text, opening)
    if begin >= 0:
      classAt = text.find('\nclass %s ' % cuteName, begin)
      end = text.find('\n};', classAt) + 3 if classAt >= 0 else -1
    oldKeys = [
        ''.join(re.findall(r'"([^"]*)"', found))
        for found in self.__take_key__.findall(text[begin:end])
    ] if begin >= 0 else []
    sigils = generator.getSigils()
    changed = [
        plan for plan in generator.getWritten()
        if plan['ritualName'] in shipped and self.usesNewKind(plan)
        and not self.isSameRitual(
            text, plan['ritualName'], plan['text'], cppPath)]
    if self.isByHand(text):
      done['byHand'] = True
    newCtors = [] if done.get('byHand') else [
        plan for plan in generator.getWritten()
        if plan['kind'] == 'constructor'
        and plan['ritualName'] not in shipped]
    #  Every ritual RitualGenerator writes now that the file lacks, as one
    #  of a function that takes a list of lists, which no specialization
    #  stood for before: the class file calls it. Constructors are
    #  above, and the Cute++ class's own rituals ('take', 'own') come
    #  with its block below. A file edited by hand may lack a ritual on
    #  purpose, as one of a function Qt declares and defines nowhere,
    #  which the hand edit took out: it gets the rituals of lists, maps,
    #  method lists and meta types alone, as before 2026-12-04.
    if done.get('byHand'):
      appended = ('list', 'map', 'method list', 'meta type')
      newLists = [
          plan for plan in generator.getWritten()
          if plan['kind'] in appended and plan['ritualName'] not in shipped]
    else:
      newLists = [
          plan for plan in generator.getWritten()
          if plan['kind'] not in ('constructor', 'take', 'own')
          and plan['ritualName'] not in shipped]
    if (set(newKeys) == set(oldKeys) and not changed and not newCtors
        and not newLists):
      if done.get('closed'):
        return self._write(done, cppPath, text, jsonPath, jsonText, [], [],
                           [])
      if done.get('byHand') or not self._bringCopies(text, cppPath)[1]:
        return dict(done, did='same')
      return self._write(done, cppPath, text, jsonPath, jsonText, [], [],
                         [])
    for plan in changed:
      text = self.replaceRitual(
          text, plan['ritualName'], plan['text'], cppPath)
      jsonText = self.replaceSigil(
          jsonText, plan['ritualName'], sigils[plan['ritualName']],
          jsonPath)
    if set(newKeys) == set(oldKeys) and not newCtors:
      return self._appendRituals(done, cppPath, text, jsonPath, jsonText,
                                 [], newLists, changed)
    if not set(oldKeys) <= set(newKeys):
      return self._appendRituals(
          done, cppPath, text, jsonPath, jsonText, [], newLists, changed,
          why='the take table would lose %s' % (
              sorted(set(oldKeys) - set(newKeys)),))
    if begin < 0 and newKeys and not done.get('byHand'):
      #  The class gets its Cute++ class now: the block goes in, and is
      #  put in its own place below, as a shipped one is. Each shipped
      #  constructor is written anew, so that it makes an object of the
      #  Cute++ class, as the take ritual takes it to be. A file edited
      #  by hand is left as it is: its constructors may be a hand's.
      text = self._insertCuteClass(text, cppPath)
      begin, end = self.findBlock(text, opening)
      for plan in generator.getWritten():
        if plan['kind'] != 'constructor' or (
            plan['ritualName'] not in shipped):
          continue
        if self.isSameRitual(text, plan['ritualName'], plan['text'],
                             cppPath):
          continue
        text = self.replaceRitual(
            text, plan['ritualName'], plan['text'], cppPath)
        changed.append(plan)
    if begin < 0 or end < 3:
      return self._appendRituals(
          done, cppPath, text, jsonPath, jsonText, [], newLists, changed,
          why='no Cute++ class shipped')
    if set(newKeys) == set(oldKeys):
      return self._appendRituals(done, cppPath, text, jsonPath, jsonText,
                                 newCtors, newLists, changed)
    #  The rituals put anew are the same length or longer above the
    #  block, so the block is looked for again.
    begin, end = self.findBlock(text, opening)
    classAt = text.find('\nclass %s ' % cuteName, begin)
    end = text.find('\n};', classAt) + 3
    owned = [p for p in generator.getWritten() if p['kind'] == 'own']
    newOwn = cute.writeOwnClass(owned)
    ownName = 'Own%s' % className.replace('::', '_')
    text = '%s%s%s' % (text[:begin], cute.writeCuteClass(), text[end:])
    ownBegin, ownEnd = self.findBlock(
        text, '//  Only a class built on %s may call these' % className)
    if newOwn and ownBegin >= 0:
      if 'struct %s ' % ownName not in text[ownBegin:ownEnd]:
        raise ValueError('the struct %s of %s is not where it was looked '
                         'for' % (ownName, cppPath))
      text = '%s%s%s' % (text[:ownBegin], newOwn, text[ownEnd:])
    elif newOwn:
      at = text.find(opening)
      text = '%s%s\n\n%s' % (text[:at], newOwn, text[at:])
    added = [p for p in owned if p['ritualName'] not in shipped]
    added.extend(
        plan for plan in generator.getWritten()
        if plan['kind'] == 'take' and plan['ritualName'] not in shipped)
    return self._appendRituals(
        done, cppPath, text, jsonPath, jsonText, newCtors,
        [*added, *newLists], changed,
        keys=sorted(set(newKeys) - set(oldKeys)))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _isNonPublic(self) -> bool:
    """Says whether the generator's class stands, at any depth, inside
    another class that declares it private or protected."""
    generator = self.getGenerator()
    tree, partName = generator.getDependencyTree(), generator.getPartName()
    words = generator.getClassName().split('::')
    for end in range(1, len(words)):
      outer, own = '::'.join(words[:end]), words[end]
      try:
        record = tree.getClassRecord(outer, partName)
      except (LookupError, ValueError):
        continue
      access = 'private' if record.get('tagUsed') == 'class' else 'public'
      for member in record.get('inner', ()):
        if not isinstance(member, dict):
          continue
        if member.get('kind') == 'AccessSpecDecl':
          access = member['access']
        elif (member.get('kind') == 'CXXRecordDecl'
              and member.get('name') == own and access != 'public'):
          return True
    return False

  def _insertCuteClass(self, text: str, cppPath: str) -> str:
    """
    Gives the text of a ritual file that ships no Cute++ class with the
    block of the Cute++ class right above its first ritual, where
    RitualGenerator writes it, and the lines pulling in what the block
    names and the file does not pull in yet: Qt's 'std::strcmp', and the
    header file of each class a function of it hands over, after the
    file's last such line.

    Raises
    ------

    ValueError
      The file has no ritual, or no line pulling anything in.
    """
    generator = self.getGenerator()
    cute = generator.getExpert(CuteClassExpert)
    at = text.find('\nextern "C"')
    if at < 0:
      raise ValueError('%s has no ritual' % cppPath)
    #  The paragraph of the first ritual begins after the empty line
    #  above it, with its comment and any '#if' over it.
    start = text.rfind('\n\n', 0, at) + 2
    text = '%s%s\n\n%s' % (text[:start], cute.writeCuteClass(), text[start:])
    pulled = self._findIncludes(text, [*cute.getOverridable()])
    if '#include <cstring>' not in text:
      pulled.append('#include <cstring>')
    if not pulled:
      return text
    head = text[:text.find('\n\n')]
    last = head.rfind('\n#include ')
    if last < 0:
      raise ValueError('no include line in %s' % cppPath)
    last = head.find('\n', last + 1)
    last = len(head) if last < 0 else last
    return '%s\n%s%s' % (text[:last], '\n'.join(pulled), text[last:])

  def _appendRituals(self, done: Record, cppPath: str, text: str,
                     jsonPath: str, jsonText: str, newCtors: List[Record],
                     added: List[Record], changed: List[Record],
                     keys: Any = (), why: str = '') -> Record:
    """Appends the new rituals, constructors first, at the end of the
    ritual file under the conditions of the file, with their sigils, and
    writes both files. A ritual of a set brings in Qt's header of sets
    where the file lacks it."""
    generator = self.getGenerator()
    sigils = generator.getSigils()
    added = [*newCtors, *added]
    setHeader = '#include <QtCore/qset.h>'
    if any((p.get('listed') or {}).get('container') == 'QSet'
           for p in added) and setHeader not in text:
      first = text.find('\n#include ')
      if first < 0:
        raise ValueError('no include line in %s' % cppPath)
      lines = [setHeader]
      if '#include <iterator>' not in text:
        lines.append('#include <iterator>')
      text = '%s\n%s%s' % (text[:first], '\n'.join(lines), text[first:])
    if added:
      conditions = [
          *generator.getExpert(ConditionExpert).getFileConditions()]
      block = [self.__added_heading__]
      pulled = self._findIncludes(text, added)
      if pulled:
        #  Pulled in right above the rituals needing them, under no
        #  '#if' of the file's own include lines.
        block.append('\n'.join(pulled))
      if conditions:
        block.append('\n'.join('#if %s' % one for one in conditions))
      block.extend(plan['text'] for plan in added)
      if conditions:
        block.append('\n'.join(
            '#endif  // %s' % one for one in reversed(conditions)))
      text = '%s\n\n%s\n' % (text.rstrip('\n'), '\n\n'.join(block))
      jsonText = self.addSigils(
          jsonText, sigils, [p['ritualName'] for p in added], jsonPath)
    return self._write(done, cppPath, text, jsonPath, jsonText, [*keys],
                       added, changed, why=why)

  def _findIncludes(self, text: str, added: List[Record]) -> List[str]:
    """
    Gives the include lines the new rituals need that the file does not
    have yet: those of each class a ritual takes or gives, and Qt's
    header of lists or maps. A header file Qt installs for some systems
    only is left out; a ritual needing it does not compile there, and
    goes.
    """
    from . import ListExpert, MapExpert
    generator = self.getGenerator()
    tree = generator.getDependencyTree()
    partName = generator.getPartName()
    folder = HeaderReader.getHeaderFolder()
    wanted = []  # type: List[str]
    for plan in added:
      for name in plan['needs']:
        headerPath = tree.getHeaderPath(name, partName)
        if folder.getInstallCondition(headerPath):
          continue
        lines = tree.getHeaderReader(name, partName).getIncludeLines(
            headerPath)
        #  Named without the version of Qt, as the file names them.
        lines = HeaderReader.dropVersion(lines)
        wanted.extend(one for one in lines.split('\n') if one.strip())
    if any(ListExpert.isUsedBy(plan) for plan in added):
      wanted.append('#include <QtCore/qlist.h>')
    if any(MapExpert.isUsedBy(plan) for plan in added):
      wanted.extend(('#include <QtCore/qmap.h>',
                     '#include <QtCore/qhash.h>', '#include <iterator>'))
    if any(plan['kind'] == 'meta type' for plan in added):
      #  A ritual giving a QMetaType, a QMetaSequence or a
      #  QMetaAssociation; see MetaTypeExpert.
      wanted.append('#include <QtCore/qmetatype.h>')
    missing = []  # type: List[str]
    for line in wanted:
      if line not in text and line not in missing:
        missing.append(line)
    return missing

  def _refusedBy(self, text: str) -> Dict[int, str]:
    """Gives what the compiler refuses in the text of a ritual file, as
    Summon compiles the shipped file: by line, what it said; empty when
    it refuses nothing."""
    probe = self.getGenerator().getExpert(ProbeExpert)
    if probe.findShippedHead() is not None:
      setattr(probe, '__as_summoned__', True)
    return probe.probeText(text)[0]

  def _write(self, done: Record, cppPath: str, text: str, jsonPath: str,
             jsonText: str, keys: List[str], added: List[Record],
             changed: List[Record], why: str = '') -> Record:
    """
    Writes both files, once both texts are whole, with the code taken
    from Qt's source that the rituals put in now lean on; gives what was
    done.

    Never a text the compiler refuses: the text with the code taken from
    Qt's source is tried, then the text without it, and where the
    compiler refuses both, the shipped file stays as it is ('did':
    'kept'). A file edited by hand gets no code taken from Qt's source.
    """
    json.loads(jsonText)
    candidates = [(text, [])]
    if not done.get('byHand'):
      withCopies, brought = self._bringCopies(text, cppPath)
      if brought:
        candidates.insert(0, (withCopies, brought))
    chosen, said = None, {}
    for candidate, brought in candidates:
      refused = self._refusedBy(candidate)
      if not refused:
        chosen = (candidate, brought)
        break
      said = said or refused
    if chosen is None:
      shown = '; '.join('line %d: %s' % pair for pair in sorted(
          said.items()))[:300]
      return dict(done, did='kept',
                  why='the compiler refuses what would be written: %s' % (
                      shown,))
    text, brought = chosen
    with open(cppPath, 'w') as file:
      file.write(text)
    with open(jsonPath, 'w') as file:
      file.write(jsonText)
    done = dict(done, did='changed', keys=keys,
                added=[p['ritualName'] for p in added],
                anew=[p['ritualName'] for p in changed])
    if brought:
      done['copied'] = brought
    if why:
      done['why'] = why
    return done

  def _bringCopies(self, text: str, cppPath: str) -> Tuple[str, List[str]]:
    """
    Gives the text of a shipped ritual file with every piece of code
    taken from Qt's source that CopyExpert takes now and the file lacks,
    and the names of those pieces. A piece goes before the line of
    dashes, in CopyExpert's order, and the notice of licenses is written
    anew for every file the code then comes from. A file with no code
    taken before gets it whole, under its head, as RitualGenerator
    writes it.

    Raises
    ------

    ValueError
      The file has no lines pulling in what its code taken needs, though
      it has code taken from Qt's source.
    """
    generator = self.getGenerator()
    copyExpert = generator.getExpert(CopyExpert)
    fresh = copyExpert.getSourceText()
    if not fresh:
      return text, []
    copied, marker = self.__copied_line__, self.__copied_marker__
    found = [*copied.finditer(fresh)]
    end = fresh.index(marker)
    pieces = []
    for index, match in enumerate(found):
      stop = found[index + 1].start() if index + 1 < len(found) else end
      pieces.append((
          (match.group(1), int(match.group(2))), match.group(3),
          fresh[match.start():stop].strip('\n')))
    have = {(m.group(1), int(m.group(2))) for m in copied.finditer(text)}
    missing = [piece for piece in pieces if piece[0] not in have]
    if not missing:
      return text, []
    includes = [*copyExpert.getSourceIncludes()]
    start, finish = self.__not_common_start__, self.__not_common_end__
    if marker not in text:
      head, _, rest = text.partition('\n\n')
      if includes:
        head = '\n'.join((head, start, *includes, finish))
      return '%s\n\n%s\n\n%s' % (head, fresh, rest), [
          piece[1] for piece in pieces]
    lines = text.split('\n')
    usings = [
        line for line in fresh.split('\n')
        if line.startswith('using namespace ') and line not in lines]
    pulled = [
        line for line in includes
        if line.strip().startswith('#include') and line not in lines]
    if pulled:
      heading = lines.index(self.__heading_first__)
      ends = [i for i in range(heading) if lines[i] == finish]
      if not ends:
        raise ValueError('%s has no lines pulling in what its code taken '
                         'from Qt\'s source needs' % cppPath)
      last = ends[-1]
      begin = max(i for i in range(last) if lines[i] == start)
      shippedLines = [
          line for line in lines[begin + 1:last]
          if line.strip().startswith('#include')]
      if any(line not in includes for line in shippedLines):
        lines[last + 1:last + 1] = [start, *includes, finish]
      else:
        lines[begin + 1:last] = includes
      text = '\n'.join(lines)
    at = text.index(marker)
    added = ''.join('\n%s\n' % piece[2] for piece in missing)
    text = '%s\n%s%s' % (text[:at].rstrip('\n'), added, text[at:])
    folder = generator.getDependencyTree().getSourceReader(
    ).getSourceFolder()
    paths = dict.fromkeys(
        os.path.join(folder, m.group(1)) for m in copied.finditer(text))
    notice = CopyExpert.writeLicenseNotice(*paths)
    lines = text.split('\n')
    first = lines.index(self.__notice_start__) + 1
    stop = first
    while stop < len(lines) and lines[stop].startswith('//'):
      stop += 1
    lines[first:stop] = notice
    if usings:
      at = first + len(notice)
      while at < len(lines) and (
          not lines[at] or lines[at].startswith('using namespace ')):
        at += 1
      while at > first + len(notice) and not lines[at - 1]:
        at -= 1
      if at == first + len(notice):
        usings = ['', *usings]
      lines[at:at] = usings
    return '\n'.join(lines), [piece[1] for piece in missing]
