"""SmartPointerExpert says how a smart pointer of C++ to an object of a
cute class crosses: as the cute object itself."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

from . import CppText, TypeExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Record = Dict[str, Any]
  Taken = Tuple[str, str, Tuple[str, ...]]
  Given = Tuple[str, str, str, Tuple[str, ...]]


class SmartPointerExpert(TypeExpert):
  """
  Says how a smart pointer of C++ to an object of a class with a cute
  class crosses, as 'QSharedPointer<QFileDialogOptions>',
  'std::shared_ptr<QAbstractGrpcChannel>',
  'std::unique_ptr<QGrpcCallReply>',
  'QWeakPointer<Qt3DCore::QAspectJob>' or 'QPointer<QWidget>', also
  under a second name, as Qt3D's 'QAspectJobPtr'. Python has the cute
  object itself: a name of Python already is what a smart pointer is in
  C++, a way to an object that keeps it alive.

  How each crosses, its word in the sigil always 'address':

  - Shared ('QSharedPointer', 'std::shared_ptr'): given back, the ritual
    makes a copy of the pointer with 'new' and gives its address. Python
    reads the object through it, by a ritual of its own,
    'ritual_get_<tag>', and holds the copy as long as the cute object
    lives, then removes it by 'ritual_drop_<tag>'; see
    'CuteMixin._cuteShared'. Taken, the ritual takes the address of
    such a copy: the one the cute object holds, or, for an object Python
    owns alone, a first one made by 'ritual_share_<tag>', which takes the
    object over; see 'CuteMixin._sharedOf'. The tag names the class and
    the pointer, as 'QPlatformFileDialogHelper__qsp_QFileDialogOptions'.
  - Weak ('QWeakPointer'): crosses as the 'QSharedPointer' it is made
    from, and given back, as the 'QSharedPointer' it gives.
  - Unique ('std::unique_ptr' with its own deleter): given back by
    value, the ritual gives the object out of it, which Python then owns;
    see 'CuteMixin._cuteTaken'. Given back by reference, Python reads
    the object and owns nothing. Taken, the ritual takes the address of
    the object and makes the pointer of it: Qt takes the object over,
    as of any object handed by its address; see 'CuteMixin._addressOf'.
  - Guarded ('QPointer'): the object it points at, or none.

  A smart pointer Qt keeps for its own data ('QSharedDataPointer',
  'QExplicitlySharedDataPointer', 'QArrayDataPointer') or to a type no
  cute class stands for is no smart pointer here: 'HeldValueExpert'
  holds it whole.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  How each smart pointer crosses, by the class template it is of.
  __templates__ = {
      'QSharedPointer': 'shared',
      'std::shared_ptr': 'shared',
      'QWeakPointer': 'weak',
      'std::unique_ptr': 'unique',
      'QPointer': 'guarded',
  }
  #  The short names of the shared pointers in the names of the rituals
  #  of the copies Python holds; see '_findSmart'.
  __codes__ = {'QSharedPointer': 'qsp', 'std::shared_ptr': 'ssp'}
  #  The header file of C++ defining each.
  __headers__ = {
      'QSharedPointer': '#include <QtCore/qsharedpointer.h>',
      'QWeakPointer': '#include <QtCore/qsharedpointer.h>',
      'std::shared_ptr': '#include <memory>',
      'std::unique_ptr': '#include <memory>',
      'QPointer': '#include <QtCore/qpointer.h>',
  }

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKinds(self) -> Tuple[str, ...]:
    """Gives the one kind of record this expert gives."""
    return ('smart',)

  def getIncludeLines(self) -> Tuple[str, ...]:
    """Gives the lines pulling in the header files of the smart pointers
    the rituals of the class name."""
    found = []  # type: List[str]
    for plan in self.getGenerator().getWritten():
      for template in self._findTemplates(plan):
        line = self.__headers__[template]
        if line not in found:
          found.append(line)
    return (*found,)

  @classmethod
  def _findTemplates(cls, plan: Record) -> List[str]:
    """Gives the class templates of the smart pointers a ritual takes,
    gives or keeps."""
    records = [plan.get('giving') or dict()]
    records.extend(a['passing'] for a in plan.get('arguments') or ())
    found = [r['template'] for r in records if r.get('kind') == 'smart']
    if plan.get('kind') == 'smart helper':
      found.append(plan['template'])
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _splitTemplate(cls, cppType: str) -> Optional[Tuple[str, str, str]]:
    """
    Gives the class template, the type inside and how the type is
    written around it (' &', ' &&' or ''), for a smart pointer of
    '__templates__' with one type inside, as ('QSharedPointer',
    'QFileDialogOptions', ' &') for 'const QSharedPointer<
    QFileDialogOptions> &'; 'std::unique_ptr' may name its own deleter,
    'std::default_delete' of the same type. None for any other type.
    """
    bare = cppType.strip()
    if bare.startswith('const '):
      bare = bare[6:].strip()
    tail = ''
    for ending in (' &&', ' &'):
      if bare.endswith(ending):
        bare, tail = bare[:-len(ending)].strip(), ending
        break
    found = re.fullmatch(r'([A-Za-z_][\w:]*)\s*<(.*)>', bare)
    if found is None or found.group(1) not in cls.__templates__:
      return None
    template, inside = found.group(1), found.group(2).strip()
    pieces, depth, start = [], 0, 0
    for index, letter in enumerate(inside):
      depth += {'<': 1, '>': -1}.get(letter, 0)
      if letter == ',' and depth == 0:
        pieces.append(inside[start:index].strip())
        start = index + 1
    pieces.append(inside[start:].strip())
    if len(pieces) == 2 and template == 'std::unique_ptr':
      deleter = pieces[1].replace(' ', '')
      if deleter != 'std::default_delete<%s>' % pieces[0].replace(' ', ''):
        return None
      pieces = pieces[:1]
    if len(pieces) != 1 or not pieces[0]:
      return None
    inner = pieces[0]
    if inner.startswith('const '):
      #  A pointer to an object it may not change, as
      #  'QSharedPointer<const QQmlJSScope>': not yet.
      return None
    return template, inner, tail

  def _findSmart(self, written: str, plain: str) -> Optional[Record]:
    """Gives how the smart pointer crosses, or None where it is no smart
    pointer to an object of a class with a cute class. A second name
    taken to be read only, as 'const Qt3DCore::QAspectJobPtr &', is
    followed under the 'const' and '&': the compiler's records hold no
    type behind such a reference."""
    generator = self.getGenerator()
    split = self._splitTemplate(plain)
    if split is None:
      bare = CppText.stripReadOnly(plain.strip())
      followed = generator._followAliases(bare)
      if followed != bare and plain.strip().endswith(' &'):
        plain = 'const %s &' % followed
        split = self._splitTemplate(plain)
    if split is None:
      return None
    template, inner, tail = split
    how = self.__templates__[template]
    if tail == ' &&' and how != 'unique':
      return None
    if tail == ' &' and not plain.strip().startswith('const '):
      #  A pointer Qt changes where it is: 'ReferenceExpert''s.
      return None
    inner = generator._followAliases(inner)
    tables = generator._getTypeTables()
    if inner not in tables['classes']:
      return None
    held = template
    if how == 'weak':
      held = 'QSharedPointer'
    className = '%s<%s>' % (held, inner)
    #  The rituals of the copies Python holds are named by the class
    #  whose ritual file has them, as each name is unique in the target
    #  file of the part, and the pointer, short: 'qsp' for
    #  'QSharedPointer', 'ssp' for 'std::shared_ptr'.
    classTag = generator.getClassName().replace('::', '_')
    innerTag = re.sub(r'[^A-Za-z0-9]+', '_', inner).strip('_')
    code = self.__codes__.get(held, 'sp')
    tag = '%s__%s_%s' % (classTag, code, innerTag)
    return dict(
        kind='smart', word='address', how=how, template=template,
        held=held, className=className, inner=inner,
        reference=tail == ' &', moved=tail == ' &&', tag=tag,
        getRitual='ritual_get_%s' % tag,
        shareRitual='ritual_share_%s' % tag,
        dropRitual='ritual_drop_%s' % tag,
    )

  def claims(self, written: str, plain: str) -> bool:
    """Claims a smart pointer to an object of a class with a cute
    class."""
    return self._findSmart(written, plain) is not None

  def findPassing(self, written: str, plain: str) -> Optional[Record]:
    """
    Says how the smart pointer crosses: 'how', one of 'shared', 'weak',
    'unique' and 'guarded'; 'template', its class template; 'held', the
    smart pointer Python holds a copy of for a shared or weak one, as
    'QSharedPointer'; 'className', that pointer to the type inside;
    'inner', the class of the object; 'reference', whether it is given
    by reference; and the names of the rituals reading, making and
    removing a held copy.
    """
    return self._findSmart(written, plain)

  def writeTaken(self, name: str, written: str, passing: Record) -> Taken:
    """
    A shared or weak pointer is taken as the address of a copy Python
    holds; a unique or a guarded one as the address of the object, of
    which the pointer is made here. No address is no object.
    """
    how, inner = passing['how'], passing['inner']
    if how in ('shared', 'weak'):
      held = passing['className']
      if how == 'weak':
        made = 'QWeakPointer<%s>' % inner
        handed = '%s ? %s(*%s) : %s()' % (name, made, name, made)
      else:
        handed = '%s ? *%s : %s()' % (name, name, held)
      return 'const %s *' % held, handed, (inner,)
    made = '%s<%s>' % (passing['template'], inner)
    return '%s *' % inner, '%s(%s)' % (made, name), (inner,)

  def writeGiven(self, given: str, giving: Record) -> Given:
    """
    A shared or weak pointer goes back as the address of a copy made
    with 'new'; the object of a unique pointer given by value goes back
    out of it, and of one given by reference, or of a guarded one, as
    the address it points at.
    """
    how, inner = giving['how'], giving['inner']
    if how == 'shared':
      held = giving['className']
      return '%s *' % held, 'return new %s(' % held, '));', (inner,)
    #  What stands after the call closes the call itself as well.
    if how == 'weak':
      held = giving['className']
      return ('%s *' % held, 'return new %s((' % held,
              ')).toStrongRef());', (inner,))
    if how == 'unique' and not giving['reference']:
      return '%s *' % inner, 'return (', ')).release();', (inner,)
    ending = ')).get();' if how == 'unique' else ')).data();'
    return '%s *' % inner, 'return (', ending, (inner,)

  def _planHelpers(self, written: List[Record]) -> List[Record]:
    """
    Works out, for each shared or weak pointer a ritual takes or gives,
    the rituals Python reads, makes and removes its held copies by:
    'ritual_get_...' gives the object a copy points at,
    'ritual_share_...' makes a first copy of an object Python owned
    alone, which takes it over, and 'ritual_drop_...' removes a copy.
    """
    from . import RitualFileExpert
    generator = self.getGenerator()
    fileExpert = generator.getExpert(RitualFileExpert)
    found = dict()  # type: Dict[str, Record]
    for plan in written:
      records = [plan.get('giving') or dict()]
      records.extend(a['passing'] for a in plan.get('arguments') or ())
      for record in records:
        if record.get('kind') == 'smart' and record['how'] in (
            'shared', 'weak'):
          found.setdefault(record['className'], record)
    plans = []  # type: List[Record]
    for className, record in found.items():
      inner, held = record['inner'], record['held']
      for role, gives, takes, sigil, body in (
          ('get', '%s *' % inner, '%s *' % className,
           ('address', 'address'), '  return self->get();'),
          ('share', '%s *' % className, '%s *' % inner,
           ('address', 'address'),
           '  return new %s(self);' % className),
          ('drop', 'void', '%s *' % className, ('nothing', 'address'),
           '  delete self;'),
      ):
        plan = dict(
            ritualName=record['%sRitual' % role],
            function='a %s Python holds (%s)' % (className, role),
            kind='smart helper', gives=gives, takes=(('self', takes),),
            sigil=sigil, needs=(inner,), unknownTypes=(),
            unsureNumbers=(), words=(), variadic=False, name='',
            arguments=(), giving=None, inPlace=False, template=held,
            held=className,
        )
        plan['text'] = fileExpert.writeRitual(plan, [body])
        plans.append(plan)
    return plans

  def settle(
      self,
      written: List[Record],
      unwritten: List[Tuple[str, str]],
  ) -> None:
    """Adds the rituals reading, making and removing the copies of
    shared pointers Python holds; whether the compiler takes each,
    'ProbeExpert.settle' asks it next."""
    written.extend(self._planHelpers(written))

  def forgetHelpers(self, written: List[Record]) -> None:
    """Takes out each helper ritual of a shared pointer no ritual takes
    or gives any more, once others were taken out."""
    kept = set()
    for plan in written:
      if plan.get('kind') == 'smart helper':
        continue
      records = [plan.get('giving') or dict()]
      records.extend(a['passing'] for a in plan.get('arguments') or ())
      kept.update(
          r['className'] for r in records if r.get('kind') == 'smart')
    for plan in [*written]:
      if plan.get('kind') == 'smart helper' and plan['held'] not in kept:
        written.remove(plan)
