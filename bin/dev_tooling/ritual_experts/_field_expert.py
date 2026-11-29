"""FieldExpert writes the rituals that read and write the data members of
a class of Qt."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from . import ConditionExpert, RitualExpert, RitualFileExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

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
  - Any other member is given as a function giving one of its type
    would give it: a number as a number, text as text, an object of
    Qt held by its address as that address.

  The writing ritual takes what a function taking the type takes, and
  assigns it to the member. A member C++ does not let be changed has
  none: one the class declares 'const', and one that is a reference.

  Every data member is taken, whatever C++ says of who may use it: the
  rituals are compiled with '-fno-access-control'. A member the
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

  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The kinds of type that a member of is given in place: a value the
  #  class holds itself, by its address.
  __in_place_kinds__ = ('value', 'list', 'map')

  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFieldMembers(self) -> List[Record]:
    """Gives the record of each data member of the class, in the order
    the class declares them."""
    generator = self.getGenerator()
    record = generator._readRecord(generator.getClassName())
    return [
        member for member in record.get('inner', ())
        if isinstance(member, dict) and member.get('kind') == 'FieldDecl'
    ]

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
    expert = generator.getTypeExpertOf(passing['kind'])
    constant = self.isConstant(cppType)
    reference = written.endswith('&')
    bitField = True if member.get('isBitfield') else False
    #  A member that is 'const', or a reference, which may be to a 'const'
    #  object, is read as a copy: nothing may change it through Python.
    inPlace = passing['kind'] in self.__in_place_kinds__ and not (
        constant or bitField or reference)
    conditionExpert = generator.getExpert(ConditionExpert)
    conditions = conditionExpert.findOwnConditions(member)
    field = dict(
        name=memberName, written=written, plain=plain, passing=passing,
        inPlace=inPlace, constant=constant or reference,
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
    body = ['  self->%s = %s;' % (field['name'], handed)]
    fileExpert = generator.getExpert(RitualFileExpert)
    plan['bare'] = fileExpert.writeRitual(plan, body)
    return plan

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
