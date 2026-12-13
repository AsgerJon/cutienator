"""FieldExpert writes the rituals that read and write the data members of
a class of Qt."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
from typing import TYPE_CHECKING

from . import ConditionExpert, RitualExpert, RitualFileExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, FrozenSet, List, Optional, Set, Tuple

  Record = Dict[str, Any]
  Reason = Tuple[str, str]


class FieldExpert(RitualExpert):
  """
  Writes the rituals that read and write the data members of a class of
  Qt, as 'cursor' and 'format' of 'QTextEdit::ExtraSelection'. They are
  no functions of Qt, so they have names of their own, made of the words
  of the class and of the member, each with its length in front as the
  compiler writes them: 'ritual_get_9QTextEdit14ExtraSelection6cursor'
  reads the member and 'ritual_set_9QTextEdit14ExtraSelection6cursor'
  writes it.

  How a member is read depends on how its type crosses:

  - A member that is a value of a class, a list or a map, as the
    QTextCursor 'cursor', is given in place: the reading ritual gives
    its address, and a change made through it is a change of the
    member, as in C++. One the class declares 'const', and one that is
    a reference, is given as a copy instead, which Python owns.
  - A member of a second name whose class Qt picks by the system, as
    Qt3D's 'Vector3D', is given as a copy too, and written anew; see
    'isConverted'.
  - Any other member is given as a function giving one of its type
    would give it: a number as a number, text as text, an object of
    Qt held by its address as that address.

  The writing ritual takes what a function taking the type takes, and
  assigns it to the member. A member C++ does not let be changed has
  none: one the class declares 'const', and one that is a reference.
  A member of text as C has it, 'const char *', is assigned a copy of
  the letters that lives as long as the program; see 'writeKeptText'.

  Every data member Qt declares 'public' or 'protected' is taken, the
  rituals being compiled with '-fno-access-control'; one it declares
  'private' is not, nor one of a type naming a class Qt keeps out of
  its public API (his decision of 2026-12-08; see 'getClosedMembers').
  A member the
  compiler leaves without a name, as an anonymous union, and one whose
  type no expert can pass, gets no ritual, and the reason says why.
  """

  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isConstant(cppType: str) -> bool:
    """Says whether the member itself is 'const', as 'const int' or
    'QObject *const', and not merely what it points at, as
    'const QObject *'."""
    cppType = cppType.strip()
    if cppType.endswith('const'):
      return True
    if '*' in cppType or '&' in cppType:
      return False
    return cppType.startswith('const ')

  @staticmethod
  def stripConstant(cppType: str) -> str:
    """Gives the type of a member without the 'const' of the member
    itself, as 'int' for 'const int'."""
    cppType = cppType.strip()
    if cppType.endswith('const'):
      return cppType[:-len('const')].rstrip()
    if '*' in cppType or '&' in cppType:
      return cppType
    if cppType.startswith('const '):
      return cppType[len('const '):]
    return cppType

  @staticmethod
  def writeConverted(className: str, reached: str) -> str:
    """
    Gives the C++ that turns a member read as 'isConverted' says into a
    value of the cute class: the member itself where its class is that
    class, as on a processor without SSE, else what its function
    'to<Class>()' gives, as 'toQVector3D()' of 'Vector3D_SSE'. A lambda
    taking 'auto' decides it, so that the branch that does not hold is
    never compiled.
    """
    bare = className.split('::')[-1]
    lines = (
        '[](const auto &member) -> %s {' % className,
        '    if constexpr (std::is_same_v<',
        '        std::decay_t<decltype(member)>, %s>) {' % className,
        '      return member;',
        '    } else {',
        '      return member.to%s();' % bare,
        '    }',
        '  }(%s)' % reached,
    )
    return '\n'.join(lines)

  @staticmethod
  def writeKeptText(reached: str, handed: str) -> List[str]:
    """
    Gives the lines of the ritual writing a member of text as C has it,
    'const char *', as 'QMessageLogContext::file', where 'reached' is
    the member, as 'self->file', and 'handed' what the ritual takes, as
    'value'.

    Python hands over letters that live for the call alone (the cute
    class makes them with '_bytesOf' and drops them when the call
    returns), while the member keeps their address, as it keeps the
    address of a literal in C++, which lives as long as the program.
    So the member is given a copy of the letters that lives as long as
    the program too, and is never freed: Qt may have handed the address
    on, as 'QMessageLogContext::copyContextFrom' does. One copy is made
    of each text, so that writing a text again takes no more memory.
    The copies are kept in a list that only grows, joined without a
    lock through 'QAtomicPointer', which 'qglobal.h', the first header
    file of every ritual file, pulls in; nothing else is needed. No
    address leaves the member with no address.
    """
    lines = (
        '  //  The letters Python hands over live for this call alone,',
        '  //  and the member keeps their address: it is given a copy',
        '  //  that lives as long as the program, one for each text.',
        '  struct Kept {',
        '    const char *text;',
        '    Kept *next;',
        '  };',
        '  static QAtomicPointer<Kept> keptFirst;',
        '  const char *letters = %s;' % handed,
        '  const char *kept = nullptr;',
        '  if (letters != nullptr) {',
        '    Kept *head = keptFirst.loadAcquire();',
        '    for (Kept *one = head; one != nullptr && kept == nullptr;',
        '         one = one->next) {',
        '      const char *given = letters;',
        '      const char *known = one->text;',
        "      while (*given != '\\0' && *given == *known) {",
        '        ++given;',
        '        ++known;',
        '      }',
        '      if (*given == *known)',
        '        kept = one->text;',
        '    }',
        '    if (kept == nullptr) {',
        '      qsizetype size = 0;',
        "      while (letters[size] != '\\0')",
        '        ++size;',
        '      char *copy = new char[size + 1];',
        '      for (qsizetype index = 0; index <= size; ++index)',
        '        copy[index] = letters[index];',
        '      Kept *made = new Kept{copy, head};',
        '      while (!keptFirst.testAndSetOrdered(head, made)) {',
        '        head = keptFirst.loadAcquire();',
        '        made->next = head;',
        '      }',
        '      kept = copy;',
        '    }',
        '  }',
        '  %s = kept;' % reached,
    )
    return [*lines]

  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The kinds of type that a member of is given in place: a value the
  #  class holds itself, by its address.
  __in_place_kinds__ = ('value', 'list', 'map')

  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFieldMembers(self) -> List[Record]:
    """Gives the record of each data member of the class that is of Qt's
    public API, in the order the class declares them; see
    'getClosedMembers' for the others."""
    return [
        member for member, reason in self._readFieldMembers()
        if reason is None]

  def getClosedMembers(self) -> List[Tuple[Record, str]]:
    """
    Gives the record of each data member of the class that is out of
    Qt's public API, which cutienator covers alone (his decision of
    2026-12-08), with the reason in words: one Qt declares 'private',
    and one of a type naming a class or enum Qt keeps out of its public
    API (see 'DependencyTree.isPublicClass'), as
    'QFutureInterfaceBasePrivate *d'. Neither is a gap. A ritual file
    kept by hand may hold their rituals from before; 'planFields' notes
    them as closed, so that 'RetakeExpert' takes them out.
    """
    return [
        (member, reason) for member, reason in self._readFieldMembers()
        if reason is not None]

  def _readFieldMembers(self) -> List[Tuple[Record, Optional[str]]]:
    """Gives the record of each data member of the class, in the order
    the class declares them, with the reason it is out of Qt's public
    API, or None for one that is of it."""
    generator = self.getGenerator()
    record = generator._readRecord(generator.getClassName())
    access = 'private' if record.get('tagUsed') == 'class' else 'public'
    found = []  # type: List[Tuple[Record, Optional[str]]]
    for member in record.get('inner', ()):
      if not isinstance(member, dict):
        continue
      if member.get('kind') == 'AccessSpecDecl':
        access = member['access']
        continue
      if member.get('kind') != 'FieldDecl':
        continue
      if access == 'private':
        infoSpec = """not a gap: Qt declares it private, and cutienator
        covers Qt's public API alone"""
        found.append((member, ' '.join(infoSpec.split())))
        continue
      cppType = member.get('type', dict()).get('qualType', '')
      closed = generator._findClosedClass((cppType,))
      if closed is not None:
        infoSpec = """not a gap: it is of '%s', which Qt keeps out of its
        public API, and cutienator covers that alone"""
        found.append((member, ' '.join((infoSpec % closed).split())))
        continue
      found.append((member, None))
    return found

  def getRitualName(self, role: str, memberName: str) -> str:
    """Gives the name of the ritual of one role, 'get' or 'set', of a
    data member: 'ritual_get_9QTextEdit14ExtraSelection6cursor'."""
    pieces = self.getGenerator().getNamePieces()
    return 'ritual_%s_%s%d%s' % (
        role, ''.join(pieces), len(memberName), memberName)

  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def planFields(self) -> Tuple[List[Record], List[Reason]]:
    """
    Works out the rituals of every data member of the class.

    Returns
    -------

    Tuple[List[Record], List[Reason]]
      The plans of the rituals, the reading one of a member before its
      writing one, and, for each member that gets no ritual, what it is
      as C++ writes it and the reason, in words.
    """
    plans, reasons = [], []  # type: List[Record], List[Reason]
    generator = self.getGenerator()
    for member, reason in self.getClosedMembers():
      memberName = member.get('name', '')
      cppType = member.get('type', dict()).get('qualType', '')
      reasons.append(('the data member %s %s::%s' % (
          cppType, generator.getClassName(), memberName), reason))
      if memberName:
        for role in ('get', 'set'):
          generator._noteClosed(
              dict(ritualName=self.getRitualName(role, memberName)))
    for member in self.getFieldMembers():
      found = self._planMember(member)
      if isinstance(found, tuple):
        reasons.append(found)
        continue
      plans.extend(found)
    return plans, reasons

  def _planMember(self, member: Record) -> Any:
    """Gives the plans of the rituals of one data member, or what it is
    and why it gets none."""
    generator = self.getGenerator()
    className = generator.getClassName()
    memberName = member.get('name', '')
    cppType = member.get('type', dict()).get('qualType', '')
    plainType = member.get('type', dict()).get('desugaredQualType', cppType)
    shown = 'the data member %s %s::%s' % (cppType, className, memberName)
    if not memberName:
      return shown, 'a data member the compiler gives no name'
    written = generator._spellOutside(self.stripConstant(cppType))
    plain = generator._spellOutside(self.stripConstant(plainType))
    passing = generator._findPassing(written, plain)
    if passing is None:
      infoSpec = """a data member of a type that cannot be passed yet:
      %s"""
      return shown, ' '.join((infoSpec % plain).split())
    if not passing['word']:
      infoSpec = """a data member of a number that is not equally wide on
      every system: %s"""
      return shown, ' '.join((infoSpec % written).split())
    if passing['kind'] == 'held value':
      #  Python could only hold it whole, and many such values cannot be
      #  copied at all, as a 'std::unique_ptr'.
      infoSpec = """a data member of a type no cute class stands for:
      %s"""
      return shown, ' '.join((infoSpec % written).split())
    if passing['kind'] == 'smart' and passing['how'] == 'unique':
      #  Read, its object would be taken out of it; see
      #  'SmartPointerExpert.writeGiven'.
      infoSpec = """a data member that owns its object alone, a
      std::unique_ptr: %s"""
      return shown, ' '.join((infoSpec % written).split())
    expert = generator.getTypeExpertOf(passing['kind'])
    constant = self.isConstant(cppType)
    reference = written.endswith('&')
    bitField = True if member.get('isBitfield') else False
    converted = self.isConverted(written, plain, passing)
    #  A member that is 'const', or a reference, which may be to a 'const'
    #  object, is read as a copy: nothing may change it through Python.
    #  So is one whose type is another class here than the cute class it
    #  is passed as; see 'isConverted'.
    inPlace = passing['kind'] in self.__in_place_kinds__ and not (
        constant or bitField or reference or converted)
    conditionExpert = generator.getExpert(ConditionExpert)
    conditions = conditionExpert.findOwnConditions(member)
    field = dict(
        name=memberName, written=written, plain=plain, passing=passing,
        inPlace=inPlace, constant=constant or reference,
        converted=converted,
    )
    getting = self._planGetting(field, expert, shown)
    if isinstance(getting, str):
      return shown, getting
    plans = [getting]
    if not (constant or reference):
      setting = self._planSetting(field, expert, shown)
      if isinstance(setting, dict):
        plans.append(setting)
    for plan in plans:
      plan['conditions'] = conditions
      plan['text'] = ConditionExpert.wrapInConditions(
          plan['bare'], conditions)
    return plans

  def _planGetting(self, field: Record, expert: Any, shown: str) -> Any:
    """Gives the plan of the ritual reading a member, or the reason it
    has none, in words."""
    generator = self.getGenerator()
    className = generator.getClassName()
    memberName, passing = field['name'], field['passing']
    reached = 'self->%s' % memberName
    if field['inPlace']:
      given = '%s *' % passing['className']
      body = ['  return &%s;' % reached]
      needs = ()  # type: Tuple[str, ...]
      word = 'address'
    else:
      if not expert.canGiveBack():
        return 'a data member of a type no ritual can give back'
      given, opening, closing, needs = expert.writeGiven(
          field['written'], dict(passing, written=field['written']))
      #  The expert closes a call: here no call is made, so its
      #  bracket goes.
      closing = closing[1:] if closing.startswith(')') else closing
      if field.get('converted'):
        reached = self.writeConverted(passing['className'], reached)
      body = ['  %s%s%s' % (opening, reached, closing)]
      word = passing['word']
    plan = self._createPlan('get', field, shown)
    plan.update(
        gives=given, takes=(('self', '%s *' % className),),
        sigil=(word, 'address'), needs=(*needs,),
        giving=dict(passing, written=field['written']),
    )
    fileExpert = generator.getExpert(RitualFileExpert)
    plan['bare'] = fileExpert.writeRitual(plan, body)
    return plan

  def _planSetting(self, field: Record, expert: Any, shown: str) -> Any:
    """Gives the plan of the ritual writing a member, or None when
    Python has nothing to hand for it."""
    generator = self.getGenerator()
    className = generator.getClassName()
    passing = field['passing']
    if not expert.isTakenFromPython():
      return None
    taken, handed, needs = expert.writeTaken(
        'value', field['written'], passing)
    plan = self._createPlan('set', field, shown)
    plan.update(
        gives='void',
        takes=(('self', '%s *' % className), ('value', taken)),
        sigil=('nothing', 'address', passing['word']), needs=(*needs,),
        arguments=(dict(
            name='value', written=field['written'], plain=field['plain'],
            passing=passing, default=None,
        ),),
    )
    if field.get('converted'):
      #  Made anew by the member's own constructor from the cute class:
      #  'Qt3DCore::Vector3D_SSE' has one taking a 'QVector3D'.
      reached = 'self->%s' % field['name']
      handed = 'decltype(%s)(%s)' % (reached, handed)
    if passing['kind'] == 'chars':
      #  The letters Python hands over are freed when the call returns;
      #  the member is given a copy that is not.
      body = self.writeKeptText('self->%s' % field['name'], handed)
    else:
      body = ['  self->%s = %s;' % (field['name'], handed)]
    fileExpert = generator.getExpert(RitualFileExpert)
    plan['bare'] = fileExpert.writeRitual(plan, body)
    return plan

  def isConverted(self, written: str, plain: str, passing: Record) -> bool:
    """
    Says whether a data member, passed as a value of a cute class, is of
    another class where the compiler reads Qt's headers here: its type
    is a second name, whose class Qt picks by the system, as Qt3D's
    'Vector3D', which is 'Qt3DCore::Vector3D_SSE' where the processor
    has SSE and 'QVector3D' elsewhere. No address of such a member is
    one of the cute class, so it is read as a copy and written anew.
    """
    if passing.get('kind') != 'value':
      return False
    className = passing.get('className', '')
    if not className:
      return False
    #  The name itself, without the 'const' and '&' of a member that is
    #  a reference, as 'const Matrix4x4 &m_viewMatrix' of Qt3DRender's
    #  'UniformBlockValueBuilder'.
    bareWritten = re.sub(r'\bconst\b|[&*]', '', written).strip()
    name = bareWritten.split('::')[-1].strip()
    if name != className.split('::')[-1] and name in self.getChosenNames():
      #  The headers were read with one of the classes; where the ritual
      #  is compiled, it may be the other.
      return True
    if written == plain:
      return False
    bare = re.sub(r'^(?:struct|class)\s+', '', plain.strip())
    return bare != className

  def getChosenNames(self) -> FrozenSet[str]:
    """
    Gives the second names that a header file of the part of the class,
    or of a part it needs, gives two different classes, one under each
    branch of an '#if', as 'vector3d_p.h' of Qt3DCore gives 'Vector3D'
    'Qt3DCore::Vector3D_SSE' where '__SSE2__' holds and 'QVector3D'
    elsewhere. Qt's header files were read under one branch only, so the
    records name one class; the text of the files has both. Kept on the
    tree for each part.
    """
    generator = self.getGenerator()
    tree = generator.getDependencyTree()
    partName = generator.getPartName()
    kept = tree.getKept('chosen names')
    if partName in kept:
      return kept[partName]
    needed = set(tree.getNeededParts(partName))
    folders = [
        reader.getPartFolder() for reader in tree.getHeaderReaders()
        if reader.getPartName() in needed]
    pattern = re.compile(
        r'^\s*(?:using\s+(\w+)\s*=\s*([^;]+);'
        r'|typedef\s+([^;]+?)\s+(\w+)\s*;)', re.M)
    found = set()  # type: Set[str]
    for folder in folders:
      for root, _, names in os.walk(folder):
        for fileName in names:
          if not fileName.endswith('.h'):
            continue
          with open(os.path.join(root, fileName), errors='replace') as file:
            text = file.read()
          targets = dict()  # type: Dict[str, Set[str]]
          for match in pattern.finditer(text):
            name = match.group(1) or match.group(4)
            target = ' '.join((match.group(2) or match.group(3)).split())
            targets.setdefault(name, set()).add(target)
          found.update(n for n, many in targets.items() if len(many) > 1)
    kept[partName] = frozenset(found)
    return kept[partName]


  def _createPlan(self, role: str, field: Record, shown: str) -> Record:
    """Gives what the plans of both rituals of a member have alike."""
    memberName = field['name']
    shown = shown[len('the data member '):]
    if role == 'get':
      function = 'reads the data member %s' % shown
    else:
      function = 'writes the data member %s' % shown
    return dict(
        ritualName=self.getRitualName(role, memberName),
        function=function, kind='field', fieldRole=role, field=field,
        unknownTypes=(), unsureNumbers=(), words=(), variadic=False,
        name=memberName, arguments=(), giving=None, inPlace=False,
    )
