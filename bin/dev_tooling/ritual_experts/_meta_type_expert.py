"""MetaTypeExpert writes the rituals that tell Python what Qt's meta-type
system knows of a class: its QMetaType, and the meta-object moc wrote
for a class Qt marks 'Q_GADGET'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from . import RitualExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List

  Record = Dict[str, Any]


class MetaTypeExpert(RitualExpert):
  """
  Writes, for the class of the generator, the rituals that tell Python
  what Qt's meta-type system knows of it:

  - 'ritual_meta_type_<Class>', kind 'meta type': the QMetaType of the
    class, as 'QMetaType::fromType<QFileInfo>()' gives it in C++, made
    for Python with 'new'. At run time Qt finds a type by its name only
    once something has registered it; in C++ the compiler fills it in,
    and so it does in this ritual. QVariant of a value of the class,
    'QMetaType.fromType' and the other templates of Qt that choose a
    type at the call stand on it. A QObject gets none: its method list
    gives it ('metaObject().metaType()'), and 'fromType' of a QObject
    names its 'staticMetaObject', which Qt's library offers for few of
    the private ones.
  - 'ritual_method_list_<Class>', kind 'method list', for a class Qt
    marks 'Q_GADGET': one that declares its own 'staticMetaObject' and
    is no QObject. It gives the meta-object moc wrote for the class, as
    'CuteClassExpert.planMethodList' does for a QObject, for its enums
    ('QMetaEnum.fromType') and 'QMetaObject.staticMetaObject'.

  A class of a template ('<' in its name) gets neither, and a class
  that declares a constructor or its destructor 'private' gets no
  QMetaType: 'fromType' would make and remove objects through them, as
  'QStandardPaths()', which Qt declares only so that nobody calls it and
  defines nowhere; cutienator covers Qt's public API alone (his decision
  of 2026-12-08). Where the
  compiler refuses one for a class, 'ProbeExpert' takes it out with
  what the compiler said, as any other ritual.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isGadget(self) -> bool:
    """
    Says whether Qt marks the class 'Q_GADGET': it declares a data member
    'staticMetaObject' itself, as the macro writes it, and is no QObject,
    whose 'Q_OBJECT' writes the same.
    """
    from . import CuteClassExpert
    generator = self.getGenerator()
    if generator.getExpert(CuteClassExpert).isQObject():
      return False
    record = generator._readRecord(generator.getClassName())
    return any(
        member.get('kind') == 'VarDecl'
        and member.get('name') == 'staticMetaObject'
        for member in record.get('inner', ()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def planMetaTypes(self) -> List[Record]:
    """Gives the plans of the rituals of the class: its QMetaType, where
    it is no QObject, and its meta-object, where Qt marks it
    'Q_GADGET'."""
    from . import CuteClassExpert
    generator = self.getGenerator()
    className = generator.getClassName()
    if '<' in className:
      return []
    plans = []  # type: List[Record]
    if not generator.getExpert(CuteClassExpert).isQObject() and (
        not self._declaresPrivateMaking()):
      plans.append(self._planMetaType())
    if self.isGadget():
      plans.append(self._planGadgetMethodList())
    return plans

  def _declaresPrivateMaking(self) -> bool:
    """Says whether the class declares a constructor or its destructor
    'private', and not deleted; see the class."""
    generator = self.getGenerator()
    record = generator._readRecord(generator.getClassName())
    access = 'private' if record.get('tagUsed') == 'class' else 'public'
    for member in record.get('inner', ()):
      if not isinstance(member, dict) or member.get('isImplicit'):
        continue
      kind = member.get('kind')
      if kind == 'AccessSpecDecl':
        access = member['access']
      elif kind in ('CXXConstructorDecl', 'CXXDestructorDecl') and (
          access == 'private' and not member.get('explicitlyDeleted')):
        return True
    return False

  def _planMetaType(self) -> Record:
    """Works out the ritual giving the QMetaType of the class."""
    from . import RitualFileExpert
    generator = self.getGenerator()
    className = generator.getClassName()
    plan = dict(
        ritualName='ritual_meta_type_%s' % className.replace('::', '_'),
        function='the QMetaType of %s, as QMetaType::fromType gives it'
                 % className,
        kind='meta type', gives='QMetaType *', takes=(),
        sigil=('address',), needs=(),
        unknownTypes=(), unsureNumbers=(), words=(), variadic=False,
        name='', arguments=(), giving=None, inPlace=False,
    )
    body = ['  return new QMetaType(QMetaType::fromType<%s>());' % className]
    fileExpert = generator.getExpert(RitualFileExpert)
    plan['text'] = fileExpert.writeRitual(plan, body)
    return plan

  def _planGadgetMethodList(self) -> Record:
    """Works out the ritual giving the meta-object moc wrote for a class
    Qt marks 'Q_GADGET'."""
    from . import RitualFileExpert
    generator = self.getGenerator()
    className = generator.getClassName()
    plan = dict(
        ritualName='ritual_method_list_%s' % className.replace('::', '_'),
        function='the meta-object moc wrote for %s, which Qt marks '
                 'Q_GADGET' % className,
        kind='method list', gives='const QMetaObject *', takes=(),
        sigil=('address',), needs=(),
        unknownTypes=(), unsureNumbers=(), words=(), variadic=False,
        name='', arguments=(), giving=None, inPlace=False,
    )
    body = ['  return &%s::staticMetaObject;' % className]
    fileExpert = generator.getExpert(RitualFileExpert)
    plan['text'] = fileExpert.writeRitual(plan, body)
    return plan
