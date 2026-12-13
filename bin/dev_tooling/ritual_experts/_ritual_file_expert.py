"""RitualFileExpert writes the text of the ritual file and of the sigil
file of a class."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import re
import textwrap
from typing import TYPE_CHECKING

from .. import HeaderFolder, HeaderReader
from . import CppText, RitualExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Set, Tuple

  Record = Dict[str, Any]


class RitualFileExpert(RitualExpert):
  """
  Writes the text of the ritual file of a class and of the sigil file
  that goes with it, from what the generator decided: a heading, the
  lines pulling in the header files the rituals need, the code taken
  from Qt's source, the Cute++ classes, and each ritual under the Qt
  function it calls; see 'getRitualText' and 'getSigilText'. Nothing is
  written to a file here; 'RitualGenerator.write' does that.

  A header file no Qt installs, as those of QtWaylandCompositorQtShell,
  a part Qt builds as a QML plugin alone, is not pulled in by its name:
  Qt's text of it stands in the place of that line; see
  '_writeUninstalled'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def writeBody(
      opening: str,
      called: str,
      passed: List[str],
      closing: str,
  ) -> List[str]:
    """
    Gives the lines between the curly brackets of one ritual: the call
    of the Qt function. They are kept to 77 letters where the names
    allow it.

    Parameters
    ----------

    opening : str
      What stands before the call, as 'return ' or 'return new QSize('.

    called : str
      What is called, as 'self->expandedTo' or 'new QSize'.

    passed : List[str]
      What is passed on, in order, as '*otherSize'.

    closing : str
      What stands after the last thing passed on, as '));'.
    """
    whole = '  %s%s(%s%s' % (opening, called, ', '.join(passed), closing)
    if len(whole) <= 77:
      return [whole]
    lines, indent = [], '  '
    if opening.endswith('('):
      lines.append('%s%s' % (indent, opening))
      indent, opening = '      ', ''
    lines.append('%s%s%s(' % (indent, opening, called))
    if not passed:
      lines[-1] = '%s%s' % (lines[-1], closing)
      return lines
    for index, entry in enumerate(passed):
      end = closing if index == len(passed) - 1 else ','
      lines.append('%s    %s%s' % (indent, entry, end))
    return lines

  @classmethod
  def findRitualAt(cls, lines: List[str], lineNumber: int) -> str:
    """
    Gives the name of the ritual a line of the text of a ritual file
    belongs to, the first line being 1: the ritual whose whole text
    holds it, from the first '#if' line over it, as
    'ConditionExpert.wrapInConditions' writes them, through its comment
    and its 'extern "C"' line, its own line as 'writeRitual' writes it,
    and its body, to the last '#endif' line under it. So a line of the
    '#if' lines over a ritual is that ritual's, not the one above it.
    A ritual a hand wrote with the type it gives on a line of its own,
    between its 'extern "C"' line and its name, is found as well.
    '' for a line of no ritual: a line pulling a file in, code taken
    from Qt's source, a Cute++ class, or a line between rituals.
    """
    if not 0 < lineNumber <= len(lines):
      return ''
    index = lineNumber - 1
    for at, line in enumerate(lines):
      match = cls.__ritual_line__.match(line)
      if match is None:
        continue
      start = at
      if match.start(1) == 0 and start > 1 and (
          lines[start - 2].startswith('extern "C"')):
        #  The type it gives, on the line above its name.
        start -= 1
      while start > 0 and cls._isAboveRitual(lines, start - 1):
        start -= 1
      end = at
      while end < len(lines) - 1 and lines[end].rstrip() != '}':
        end += 1
      while end < len(lines) - 1 and lines[end + 1].startswith('#endif'):
        end += 1
      if start <= index <= end:
        return match.group(1)
      if index < start:
        return ''
    return ''

  @staticmethod
  def _isAboveRitual(lines: List[str], index: int) -> bool:
    """Says whether a line stands right over a ritual as part of it: its
    comment, its 'extern "C"' line, an '#if' line over it, or a line an
    '#if' line goes on in after a backslash."""
    line = lines[index]
    if line.startswith(('//', 'extern "C"', '#if')):
      return True
    return index > 0 and lines[index - 1].rstrip().endswith('\\') and (
        line.strip() != '')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The lines around lines pulling files in that stay with the ritual
  #  file: 'Summon' puts only the lines under no '#if' into its common
  #  header, and nothing defines this name.
  __not_common_start__ = '#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER'
  __not_common_end__ = '#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER'
  #  The line of a ritual's own name, as 'writeRitual' writes it: at
  #  the edge, the type it gives, its name and the bracket; or, as a
  #  hand wrote some, its name and the bracket alone, at the edge.
  __ritual_line__ = re.compile(
      r'^(?:[A-Za-z_][^/#]*?\b)?(ritual_\w+)\(')
  #  A line pulling in a header file of a part by its name, as '#include
  #  <QtWaylandCompositorQtShell/qwaylandqtshell.h>'; and one pulling in
  #  a file beside the one it stands in, as '#include "qfoo.h"'.
  __part_include__ = re.compile(r'^\s*#\s*include\s*<(Qt\w+)/([^>]+)>')
  __near_include__ = re.compile(r'^\s*#\s*include\s*"([^"]+)"')
  #  For each part asked of '_isPluginAlone', whether Qt builds it as a
  #  QML plugin alone, so that no Qt installs its header files.
  __plugin_alone__ = dict()  # type: Dict[str, bool]


  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getHeading(self) -> str:
    """Says who wrote a file, from what, and that it is written anew."""
    generator = self.getGenerator()
    headerReader = generator.getHeaderReader()
    headerPath = generator.getDependencyTree().getHeaderPath(
        generator.getClassName(), generator.getPartName())
    relative = os.path.relpath(headerPath, headerReader.getQtHeaderFolder())
    infoSpec = """Written by dev_tooling.RitualGenerator from the records
    of %s, Qt %s. Changes made here are lost."""
    info = infoSpec % (relative, headerReader.getQtVersion())
    return ' '.join(info.split())

  def getRitualText(self) -> str:
    """
    Gives the whole text of the ritual file, without writing it.

    Written for you from 'RitualGenerator.getWritten': a heading, the
    lines pulling in the header file of the class, as
    'HeaderReader.getIncludeLines' gives them, the same for each value
    class a ritual copies, and then each ritual under the Qt function it
    calls.
    """
    from . import (ConditionExpert, CopyExpert, CuteClassExpert,
                   HeldValueExpert, ListExpert, MapExpert,
                   SmartPointerExpert)
    generator = self.getGenerator()
    #  The plan first: settling it finds what has to be pulled in first.
    generator.getWritten()
    copyExpert = generator.getExpert(CopyExpert)
    cuteExpert = generator.getExpert(CuteClassExpert)
    conditionExpert = generator.getExpert(ConditionExpert)
    tree = generator.getDependencyTree()
    className = generator.getClassName()
    heading = textwrap.wrap(self.getHeading(), 73)
    blocks = ['\n'.join('//  %s' % line for line in heading)]
    #  The class Qt keeps the data of another class in, as
    #  'QWidgetTextControlPrivate', names that class in its 'q_func'
    #  ('Q_DECLARE_PUBLIC'), and its header file may not pull in the
    #  one declaring it: Qt's own '.cpp' files pull that one in first.
    needed = [
        *self._findPublicClasses(), *copyExpert.getPulledFirst(),
        className]
    for ritual in generator.getWritten():
      needed.extend(n for n in ritual['needs'] if n not in needed)
    if cuteExpert.hasCuteClass():
      #  The Cute++ class holds the functions of the classes this
      #  one is built on as well, and a value one of them takes or
      #  gives has to be known in full here.
      for function in cuteExpert.getOverridable():
        needed.extend(n for n in function['needs'] if n not in needed)
    includeLines = []  # type: List[str]
    privateLine = self._getPrivateGlobalLine()
    if privateLine:
      #  The file may ask of a part Qt keeps to itself: the class is
      #  declared in a header file Qt calls private, or code taken from
      #  Qt's source stands in it. The private list of the part answers
      #  that, and is read before any '#if'.
      includeLines.append(privateLine)
    partName = generator.getPartName()
    folder = HeaderReader.getHeaderFolder()
    for name in needed:
      headerReader = tree.getHeaderReader(name, partName)
      headerPath = tree.getHeaderPath(name, partName)
      lines = headerReader.getIncludeLines(headerPath)
      installed = folder.getInstallCondition(headerPath)
      #  Only a condition asking for a system: one asking for a feature,
      #  'QT_CONFIG(action)', reads the part's list of features, which
      #  may not be pulled in yet where the line stands.
      if installed and 'QT_CONFIG' in installed:
        installed = ''
      if name != className and installed:
        #  A class another needs, declared in a header file Qt installs
        #  for some systems only, as 'qquick3dxrinputmanager_visionos_p.h'
        #  for visionOS: pulled in where Qt installs it. A ritual that
        #  needs it elsewhere does not compile there, and goes.
        pulled = [one for one in lines.split('\n') if one.strip()]
        if not all(one in includeLines for one in pulled):
          includeLines.extend(('#if %s' % installed, *pulled, '#endif'))
        continue
      for line in lines.split('\n'):
        if line.strip() and line not in includeLines:
          includeLines.append(line)
    #  A function whose code lies in another header file than the one
    #  its class is declared in: that header file is pulled in as well.
    ownPath = tree.getHeaderPath(className, partName)
    for ritual in generator.getWritten():
      ritualName = ritual['ritualName']
      for start in ('ritual_own', 'ritual'):
        if ritualName.startswith(start):
          break
      codePath = tree.getDefinedPath(ritualName[len(start):], partName)
      if codePath is None or codePath == ownPath:
        continue
      for headerReader in tree.getHeaderReaders():
        if not codePath.startswith('%s/' % headerReader.getPartFolder()):
          continue
        for line in headerReader.getIncludeLines(codePath).split('\n'):
          if line.strip() and line not in includeLines:
            includeLines.append(line)
    owned = [r for r in generator.getWritten() if r['kind'] == 'own']
    if any(ListExpert.isUsedBy(ritual) for ritual in generator.getWritten()):
      includeLines.append('#include <QtCore/qlist.h>')
    if any(ListExpert.usesSet(ritual) for ritual in generator.getWritten()):
      #  A set's 'at' steps through it with 'std::next'.
      includeLines.append('#include <QtCore/qset.h>')
      if '#include <iterator>' not in includeLines:
        includeLines.append('#include <iterator>')
    if any(MapExpert.isUsedBy(ritual) for ritual in generator.getWritten()):
      includeLines.append('#include <QtCore/qmap.h>')
      includeLines.append('#include <QtCore/qhash.h>')
      includeLines.append('#include <iterator>')
    if cuteExpert.hasCuteClass():
      includeLines.append('#include <cstring>')
    if any(plan['kind'] == 'meta type' for plan in generator.getWritten()):
      #  The rituals of MetaTypeExpert, ListExpert and MapExpert giving a
      #  QMetaType, a QMetaSequence or a QMetaAssociation.
      if '#include <QtCore/qmetatype.h>' not in includeLines:
        includeLines.append('#include <QtCore/qmetatype.h>')
    #  What the held values of the rituals name, defined in full.
    heldExpert = generator.getExpert(HeldValueExpert)
    smartExpert = generator.getExpert(SmartPointerExpert)
    for line in (*heldExpert.getIncludeLines(),
                 *smartExpert.getIncludeLines()):
      if line not in includeLines:
        includeLines.append(line)
    #  A header file Qt keeps apart, as 'qabstractspinbox_p.h', stays
    #  with this file as well, out of the common header 'Summon' makes:
    #  Qt writes those for its own files one at a time, and all of them
    #  together do not mean what each means alone. That one declares an
    #  'operator+' of two QVariant for everybody, which makes the '+' of
    #  two QLatin1StringView in 'qdbusabstractinterface.cpp' ambiguous.
    #  Qt's header files for everybody are meant to be read together.
    #  Each named without the version of Qt, as Qt's own files name
    #  them ('QtCore/private/qobject_p.h'): 'Summon' looks in the folder
    #  of the version it builds against, so the file compiles against
    #  any version of Qt.
    includeLines = [HeaderReader.dropVersion(one) for one in includeLines]
    apart = re.compile(r'^#include <(\S+)>$')
    grouped = []  # type: List[str]
    for line in includeLines:
      named = apart.match(line)
      if line == privateLine or named is None or (
          not HeaderReader.isApartName(named.group(1))):
        grouped.append(line)
        continue
      if grouped and grouped[-1] == self.__not_common_end__:
        grouped.insert(len(grouped) - 1, line)
        continue
      grouped.extend((self.__not_common_start__, line,
                      self.__not_common_end__))
    includeLines = grouped
    #  What the code taken from Qt's source needs comes as Qt's files
    #  have it, with the '#if' lines around it, so no line of it is
    #  left out for standing above already. It stays with this file,
    #  out of the common header 'Summon' makes of the lines under no
    #  '#if': a header file of Qt's source may be one to be read once
    #  only, as 'qmetaobject_moc_p.h', which has no guard.
    if copyExpert.getSourceIncludes():
      includeLines.extend((
          self.__not_common_start__, *copyExpert.getSourceIncludes(),
          self.__not_common_end__))
    #  A header file no Qt installs, as those of a part Qt builds as a
    #  QML plugin alone, stands here as Qt's text of it.
    includeLines = self._writeUninstalled(includeLines)
    conditions = conditionExpert.getFileConditions()
    #  A switch another part has, asked by an '#if' of the file, as
    #  'QT_CONFIG(http)' of QtNetwork in a file of QtHttpServer, is
    #  answered by the list of that part, pulled in first.
    asking = [*conditions]
    for ritual in generator.getWritten():
      asking.extend(ritual.get('conditions', ()))
    if cuteExpert.hasCuteClass():
      for function in cuteExpert.getOverridable():
        asking.extend(function.get('conditions', ()))
    switchLines = conditionExpert.findSwitchLines(asking, privateLine)
    if conditions:
      #  Qt declares the class under an '#if', so the whole file stands
      #  under it: where a Qt has no such class, nothing of the file is
      #  compiled. What an '#if' of Qt's asks can only be answered once
      #  the header file of the part has been read, so that comes first.
      asked = ['#include <%s/%s>' % (
          partName, HeaderFolder.getGlobalHeader(partName))]
      if privateLine:
        asked.append(privateLine)
      opening = [
          *self._writeUninstalled([*switchLines, *asked]),
          *('#if %s' % one for one in conditions)]
      blocks[0] = '\n'.join((blocks[0], *opening, *includeLines))
    else:
      blocks[0] = '\n'.join((
          blocks[0], *self._writeUninstalled(switchLines), *includeLines))
    if copyExpert.getSourceText():
      blocks.append(copyExpert.getSourceText())
    ownClass = cuteExpert.writeOwnClass(owned)
    if ownClass:
      blocks.append(ownClass)
    if cuteExpert.hasCuteClass():
      blocks.append(cuteExpert.writeCuteClass())
    blocks.extend(ritual['text'] for ritual in generator.getWritten())
    if conditions:
      blocks.append('\n'.join(
          '#endif  // %s' % one for one in reversed(conditions)))
    return '%s\n' % '\n\n'.join(blocks)

  def getSigilText(self) -> str:
    """
    Gives the whole text of the sigil file, without writing it.

    Written for you from 'RitualGenerator.getSigils', as JSON: under
    'about' the heading of the ritual file; for a part of
    'HeaderReader.getOwnOrderParts' only, under 'parts first' the part
    and the parts it needs, the nearest first, whose folders the
    compiler looked in first, so that 'Rituals.summon' does the same;
    and under 'sigils' each ritual with its sigil.
    """
    generator = self.getGenerator()
    about = textwrap.wrap(self.getHeading(), 66)
    lines = ['{', '  "about": [']
    lines.extend(
        '    %s%s' % (json.dumps(line), ',' if line is not about[-1] else '')
        for line in about
    )
    lines.append('  ],')
    partName = generator.getPartName()
    if partName in HeaderReader.getOwnOrderParts():
      first = HeaderReader.getNeededParts(partName)
      lines.append('  "parts first": [')
      packed = '   '
      for position, name in enumerate(first):
        piece = json.dumps(name)
        if position < len(first) - 1:
          piece = '%s,' % piece
        if len(packed) + 1 + len(piece) > 77 and packed.strip():
          lines.append(packed)
          packed = '   '
        packed = '%s %s' % (packed, piece)
      lines.append(packed)
      lines.append('  ],')
    lines.append('  "sigils": {')
    sigils = [*generator.getSigils().items()]
    for index, (ritualName, sigil) in enumerate(sigils):
      end = '' if index == len(sigils) - 1 else ','
      words = ', '.join(json.dumps(word) for word in sigil)
      whole = '    %s: [%s]%s' % (json.dumps(ritualName), words, end)
      if len(whole) <= 77:
        lines.append(whole)
        continue
      lines.append('    %s: [' % json.dumps(ritualName))
      #  The words are put on lines one by one. A word may hold a space,
      #  as 'unsigned int', and must not be broken there.
      packed = '     '
      for position, word in enumerate(sigil):
        piece = json.dumps(word)
        if position < len(sigil) - 1:
          piece = '%s,' % piece
        if len(packed) + 1 + len(piece) > 77 and packed.strip():
          lines.append(packed)
          packed = '     '
        packed = '%s %s' % (packed, piece)
      lines.append(packed)
      lines.append('    ]%s' % end)
    lines.extend(('  }', '}'))
    return '%s\n' % '\n'.join(lines)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findPublicClasses(self) -> Tuple[str, ...]:
    """
    Gives the class whose data the class of the generator keeps, as
    'QWidgetTextControl' for 'QWidgetTextControlPrivate': the class its
    function 'q_func' gives, which Qt's 'Q_DECLARE_PUBLIC' writes.
    Nothing for a class with no such function, or one giving a class
    the tree does not know.
    """
    generator = self.getGenerator()
    tree = generator.getDependencyTree()
    className = generator.getClassName()
    found = []  # type: List[str]
    for member in generator._readRecord(className).get('inner', ()):
      if not isinstance(member, dict) or member.get('name') != 'q_func':
        continue
      qualType = member.get('type', dict()).get('qualType', '')
      match = re.match(r'\s*(?:const\s+)?([\w:]+)\s*\*', qualType)
      if match is None:
        continue
      name = match.group(1)
      if name != className and tree.hasClass(name, generator.getPartName()):
        if name not in found:
          found.append(name)
    return (*found,)

  def _getPrivateGlobalLine(self) -> str:
    """
    Gives the line pulling in the private global header file of the
    part of the class, as '#include <QtWidgets/private/
    qtwidgetsglobal_p.h>', where the ritual file needs it: the class is
    declared in a header file Qt keeps apart, or code taken from Qt's
    source stands in the file. Else ''.
    """
    from . import CopyExpert
    generator = self.getGenerator()
    tree = generator.getDependencyTree()
    className, partName = generator.getClassName(), generator.getPartName()
    headerReader = tree.getHeaderReader(className, partName)
    headerPath = tree.getHeaderPath(className, partName)
    apart = any(
        headerPath.startswith(folder)
        for folder in headerReader.getApartFolders())
    sourceText = generator.getExpert(CopyExpert).getSourceText()
    if not apart and not sourceText:
      return ''
    if not HeaderFolder.getPrivateGlobalHeader(partName):
      #  A part with no such file of its own, as QtXml, has no private
      #  switches: its files ask those of QtCore.
      partName = 'QtCore'
    return '#include <%s/private/%s>' % (
        partName, HeaderFolder.getPrivateGlobalHeader(partName))

  @classmethod
  def _isPluginAlone(cls, partName: str) -> bool:
    """
    Says whether Qt builds a part as a QML plugin alone: in Qt's source
    its module is a 'qt_internal_add_qml_module' whose 'PLUGIN_TARGET'
    is the module itself, as that of QtWaylandCompositorQtShell
    ('qtwayland/src/imports/compositor-extensions/qtshell'). Qt builds
    no library of such a part and installs none of its header files:
    only the plugin, in its QML folder, which offers the functions of
    the classes the part exports. False for a part the header folder
    knows no folder of, as no part of Qt's source.

    Read from the 'CMakeLists.txt' of the part once, and kept.
    """
    if partName in cls.__plugin_alone__:
      return cls.__plugin_alone__[partName]
    folder = HeaderReader.getHeaderFolder()
    found = False
    if partName in folder.getPartNames():
      listPath = os.path.join(
          folder.getPartFolder(partName), 'CMakeLists.txt')
      commands = ()  # type: Any
      if os.path.isfile(listPath):
        with open(listPath) as file:
          commands = HeaderFolder._readCommands(file.read())
      for word, arguments in commands:
        words = arguments.split()
        if word != 'qt_internal_add_qml_module' or not words:
          continue
        if 'Qt%s' % words[0] != partName:
          continue
        plugin = re.search(r'\bPLUGIN_TARGET\s+(\S+)', arguments)
        found = plugin is not None and plugin.group(1) == words[0]
    cls.__plugin_alone__[partName] = found
    return found

  def _writeUninstalled(self, lines: List[str]) -> List[str]:
    """
    Gives the lines pulling in header files of the ritual file, each
    line naming a header file no Qt installs, as '#include
    <QtWaylandCompositorQtShell/qwaylandqtshell.h>', given as Qt's text
    of that file in its place, taken from the header folder made from
    Qt's source. Those are the header files of a part Qt builds as a
    QML plugin alone; see '_isPluginAlone'. The text stays with the
    ritual file, out of the common header 'Summon' makes. A header file
    the text pulls in that no Qt installs either is given as its text
    in its place too; each once. Every other line comes back as it is.

    Raises
    ------

    LookupError
      A line names a header file Qt keeps apart, as one in a folder
      'private', of such a part: no ritual file pulls one in, and no Qt
      installs it.

    FileNotFoundError
      The header folder has no file of the name a line gives.
    """
    written = []  # type: List[str]
    seen = set()  # type: Set[str]
    for line in lines:
      named = self.__part_include__.match(line)
      if named is None or not self._isPluginAlone(named.group(1)):
        written.append(line)
        continue
      text = self._readUninstalled(named.group(1), named.group(2), seen)
      if not text:
        continue
      written.extend((
          self.__not_common_start__,
          "//  Qt's '%s/%s', which no Qt installs: Qt builds %s as a QML"
          % (named.group(1), named.group(2), named.group(1)),
          '//  plugin alone. The text of the header folder made from',
          "//  Qt's source, as Qt's file has it:",
          *text,
          "//  The end of Qt's '%s/%s'." % named.groups(),
          self.__not_common_end__,
      ))
    return written

  def _readUninstalled(
      self, partName: str, name: str, seen: Set[str]) -> List[str]:
    """
    Gives the lines of the header file 'name' of a part Qt builds as a
    QML plugin alone, as the header folder made from Qt's source has
    it, with each line pulling in another header file of such a part
    given as that file's lines in its place; nothing for a file given
    already, whose guard would leave it out. See '_writeUninstalled'.
    """
    if name.startswith('private/') or '/private/' in name or (
        name.endswith('_p.h')):
      infoSpec = """A ritual file would pull in '%s/%s', a header file
      Qt keeps apart, of %s, which Qt builds as a QML plugin alone: no
      Qt installs it, and no ritual file pulls in a header file Qt keeps
      apart (his ruling of 2026-12-08, Qt's public API alone)."""
      info = infoSpec % (partName, name, partName)
      raise LookupError(' '.join(info.split()))
    path = os.path.join(
        HeaderReader.getHeaderFolder().getFolder(), partName, name)
    if not os.path.isfile(path):
      infoSpec = """A ritual file would pull in '%s/%s', of %s, which Qt
      builds as a QML plugin alone, and the header folder has no such
      file: '%s'."""
      info = infoSpec % (partName, name, partName, path)
      raise FileNotFoundError(' '.join(info.split()))
    real = os.path.realpath(path)
    if real in seen:
      return []
    seen.add(real)
    with open(path) as file:
      text = file.read()
    lines = []  # type: List[str]
    for line in text.rstrip('\n').split('\n'):
      named = self.__part_include__.match(line)
      near = self.__near_include__.match(line)
      if named is not None and self._isPluginAlone(named.group(1)):
        lines.extend(
            self._readUninstalled(named.group(1), named.group(2), seen))
        continue
      if near is not None:
        #  A file beside it in Qt's source, of the same part, as Qt's
        #  build finds it.
        beside = os.path.join(os.path.dirname(real), near.group(1))
        if not os.path.isfile(beside):
          infoSpec = """Qt's '%s/%s' pulls in '%s', which is not beside
          it in Qt's source: '%s'."""
          info = infoSpec % (partName, name, near.group(1), beside)
          raise FileNotFoundError(' '.join(info.split()))
        lines.extend(self._readUninstalled(
            partName, os.path.basename(near.group(1)), seen))
        continue
      lines.append(line)
    return lines

  def writeRitual(self, plan: Record, body: List[str]) -> str:
    """
    Gives the C++ text of one ritual, under the function it calls.

    Every ritual starts with the line 'extern "C" Q_DECL_EXPORT'. The
    first part gives it the plain name Python finds it by. The second is
    Qt's own mark for a function a shared object is to offer: Windows
    offers only what carries it, and on Linux and macOS it changes
    nothing.
    """
    lines = textwrap.wrap(
        plan['function'], 77, initial_indent='//  ',
        subsequent_indent='//      ',
    ) or ['//  ']
    takes = [CppText.joinType(t, n) for n, t in plan['takes']]
    named = CppText.joinType(plan['gives'], plan['ritualName'])
    lines.append('extern "C" Q_DECL_EXPORT')
    head = '%s(' % named
    whole = '%s%s) {' % (head, ', '.join(takes))
    if len(whole) <= 77:
      lines.append(whole)
    else:
      lines.append(head)
      for index, take in enumerate(takes):
        end = ') {' if index == len(takes) - 1 else ','
        lines.append('    %s%s' % (take, end))
      if not takes:
        lines[-1] = '%s) {' % head
    lines.extend(body)
    lines.append('}')
    return '\n'.join(lines)
