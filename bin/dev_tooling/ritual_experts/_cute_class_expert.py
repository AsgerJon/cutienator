"""CuteClassExpert writes the Cute++ class through which Python can
take functions of a class of Qt over."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import collections
import re
import textwrap
from typing import TYPE_CHECKING

from . import ConditionExpert, CppText, RitualExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Set, Tuple

  Record = Dict[str, Any]
  Records = Tuple[Record, ...]


class CuteClassExpert(RitualExpert):
  """
  Writes the Cute++ class built on the class of Qt, as
  'CuteQWidget', through which Python can take functions over: those C++
  looks up in the object, the class's own and inherited, that a class
  built on this one may replace and whose arguments can be handed to
  Python; see 'getOverridable'. Every object Python makes of the class
  is of that C++ class, and each such function asks Python first, when
  Python has handed a function over for it.

  With it come the rituals of the Cute++ class: the one handing a
  Python function over ('planTake'), and, for each function of its
  own, the one that runs just Qt's function ('planOwn').
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The classes that get a Cute++ class, through which Python can
  #  take a function over, or None for every class that has such a
  #  function. It is set while the way is tried on a few classes.
  __cute_class_limit__ = None  # type: Optional[Tuple[str, ...]]
  #  The functions C++ looks up in the object that are Qt's own
  #  workings, and are never taken over.
  __qt_own_virtuals__ = ('metaObject', 'qt_metacast', 'qt_metacall')
  #  What a class with no constructor taking nothing is made of where a
  #  function of the Cute++ class has nothing else to give; see
  #  '_findMadeOfNothing'.
  __made_of_nothing__ = {'QPartialOrdering': 'QPartialOrdering::Unordered'}

  #  Private Variables
  __has_cute_class__ = None  # type: Optional[bool]
  __overridable_functions__ = None  # type: Optional[Records]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isWithinLimit(self, className: str) -> bool:
    """Says whether the class is one that gets the rituals of its own
    functions, while the way is tried on a few classes only; see
    '__cute_class_limit__'."""
    limit = self.__cute_class_limit__
    return limit is None or className in limit

  def hasCuteClass(self) -> bool:
    """
    Says whether the class gets a Cute++ class built on it. Every
    object Python makes of the class is then of that C++ class, in
    which each function of 'getOverridable' asks Python first, when
    Python has handed a function over for it.
    """
    if self.__has_cute_class__ is None:
      self.__has_cute_class__ = self._findCuteClass()
    return self.__has_cute_class__

  def getOverridable(self) -> Records:
    """
    Gives the functions of the class that Python can take over: those
    C++ looks up in the object, the class's own and inherited, that a
    class built on this one may replace and whose arguments can be
    handed to Python.

    Decided for you. Each is the plan of the function as the nearest
    class declares it, with 'key': the compiler's name of the function
    where it was first declared, by which Python names it to C++;
    'owner': the class whose function Qt runs when Python takes nothing
    over; 'rootOwner': the class that first declared it; 'access';
    'pure': whether Qt has no function of its own for it; and what
    '_planCallback' gives.
    """
    if self.__overridable_functions__ is not None:
      return self.__overridable_functions__
    generator = self.getGenerator()
    found = []  # type: List[Record]
    for virtual in self._findVirtuals():
      nearest, root = virtual['nearest'], virtual['root']
      name = virtual['name']
      if name in self.__qt_own_virtuals__ or name.startswith('operator'):
        continue
      if nearest['final']:
        continue
      if 'mangledName' not in root['member']:
        continue
      if nearest['member'].get('explicitlyDeleted'):
        #  Qt forbids the function in the nearest class.
        continue
      if nearest['access'] == 'private':
        #  cutienator covers Qt's public API alone (his decisions of
        #  2026-12-08): a virtual function Qt declares private in the
        #  nearest class is Qt's own there. The Cute++ class does not put
        #  one in its place: it would have to fall back on Qt's private
        #  one. One declared private in the place of a public or
        #  protected one of a class it is built on, as
        #  'QAbstractListModel::columnCount', is still called, through
        #  that class; see 'RitualGenerator._findOpenRoot'.
        continue
      other = generator._getOther(nearest['owner'])
      plan = other._planFunction(nearest['member'])
      if plan['unknownTypes'] or plan['unsureNumbers'] or plan['variadic']:
        continue
      if '&&' in plan['words'] or '&' in plan['words']:
        continue
      shape = self._planCallback(plan)
      if shape is None:
        continue
      if self._namesUnknownClass(nearest['owner'], plan):
        continue
      #  A type Qt keeps for classes built on its class, as the enum
      #  'QAbstractSlider::SliderChange', is named like any other: the
      #  rituals are compiled with '-fno-access-control'.
      #  Where Qt declares the function under an '#if', what is written
      #  for it here stands under the same: every '#if' around it in
      #  the class that declares it first and in the nearest one.
      conditions = ConditionExpert.findConditions(root['member'])
      for condition in ConditionExpert.findConditions(nearest['member']):
        if condition not in conditions:
          conditions = (*conditions, condition)
      #  One function a class declares anew spelling a type another
      #  way, as 'QPainter::PixmapFragmentHints' for
      #  'QFlags<QPainter::PixmapFragmentHint>', or 'QIODevice::OpenMode'
      #  for 'QIODeviceBase::OpenMode', is the one already found: C++
      #  refuses a class overriding it twice. The types are compared
      #  as the compiler reads them.
      shape = dict(shape, same=(name, *(
          generator._followAliases(CppText.stripReadOnly(a['plain']))
          for a in plan['arguments']), 'const' in plan['words']))
      if any(one['same'] == shape['same'] for one in found):
        continue
      found.append(dict(
          plan, key=root['member']['mangledName'], owner=nearest['owner'],
          rootOwner=root['owner'], access=nearest['access'],
          pure=nearest['pure'], conditions=conditions, **shape))
    self.__overridable_functions__ = (*found,)
    return self.__overridable_functions__

  def hasVirtuals(self) -> bool:
    """Says whether the class has a function Qt calls itself, its own
    or one of a class it is built on: a function C++ looks up in the
    object, which a class built on this one can write anew."""
    return True if self._findVirtuals() else False

  def getDeclaredVirtuals(self) -> Records:
    """
    Gives every function Qt calls itself that the class is the first
    to declare and that a class built on it may put its own in the
    place of, whether or not Python can take it over.

    Decided for you. The class generator needs it to name, in the
    class file, the functions that cannot be handed to Python yet: a
    class of a program that writes one of those anew is refused, where
    Qt would otherwise never call what it wrote.

    Returns
    -------

    Records
      For each function its 'name', and 'written': the function as Qt
      declares it, as 'void QWidget::paintEvent(QPaintEvent *)'.
    """
    found = []  # type: List[Record]
    className = self.getGenerator().getClassName()
    for virtual in self._findVirtuals():
      nearest, root = virtual['nearest'], virtual['root']
      name = virtual['name']
      if root['owner'] != className:
        continue
      if name in self.__qt_own_virtuals__ or name.startswith('operator'):
        continue
      if nearest['final']:
        continue
      functionType = root['member']['type']['qualType']
      gives, taken, words = CppText.splitFunctionType(functionType)
      space = '' if gives.endswith(('*', '&')) else ' '
      written = '%s%s%s::%s(%s)' % (gives, space, className, name, taken)
      found.append(dict(name=name, written=' '.join([written, *words])))
    return (*found,)

  def fillsEveryOpenFunction(self) -> bool:
    """
    Says whether the Cute++ class has a function for every one the
    class of Qt leaves open, its own and those of the classes it is
    built on: every function Qt declares '= 0' and no class between
    gives. C++ can then make an object of the Cute++ class where it
    cannot make one of an abstract class of Qt. Without an answer from
    Python, such a function of the Cute++ class gives what its type is
    made of from nothing, as
    '_writeOverride' writes it.
    """
    if not self.hasCuteClass():
      return False
    filled = {
        function['key'] for function in self.getOverridable()
        if function['pure']}
    for virtual in self._findVirtuals():
      if not virtual['nearest']['pure']:
        continue
      if virtual['root']['member'].get('mangledName') not in filled:
        return False
    return True

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findCuteClass(self) -> bool:
    """Does the looking for 'hasCuteClass', which keeps the answer."""
    generator = self.getGenerator()
    className = generator.getClassName()
    limit = self.__cute_class_limit__
    if limit is not None and className not in limit:
      return False
    record = generator._readRecord(className)
    access = 'private' if record.get('tagUsed') == 'class' else 'public'
    for child in record.get('inner', ()):
      if not isinstance(child, dict):
        continue
      kind = child.get('kind')
      if kind == 'AccessSpecDecl':
        access = child['access']
      elif kind == 'FinalAttr':
        #  Qt forbids building a class on this one.
        return False
      elif kind == 'CXXDestructorDecl' and access == 'private' and (
          not child.get('isImplicit')):
        #  Only Qt may remove one, so no class can be built on it. The
        #  destructor the compiler writes itself, where Qt declares
        #  none, is public whatever section its record comes after:
        #  'QStringListModel' ends with 'private:' and declares none.
        return False
    return True if self.getOverridable() else False

  def _findVirtuals(self) -> List[Record]:
    """
    Gives every function of the class that C++ looks up in the object
    when it is called, its own and those of the classes it is built
    on. Qt calls such a function itself, and a class built on this one
    can put a function of its own in its place.

    Returns
    -------

    List[Record]
      For each 'name'; 'nearest': where the function Qt runs for an
      object of this class is declared, as 'owner', 'member', 'access',
      'final' and 'pure'; and 'root': the same for the class that first
      declared it.
    """
    generator = self.getGenerator()
    tree, className = generator.getDependencyTree(), generator.getClassName()
    ancestors = tree.getAncestors(className, generator.getPartName())
    chain = (className, *(name for _, name in reversed(ancestors)))
    groups = dict()  # type: Dict[Tuple[str, str], List[Record]]
    for owner in chain:
      record = generator._readRecord(owner)
      access = 'private' if record.get('tagUsed') == 'class' else 'public'
      for member in record.get('inner', ()):
        kind = member.get('kind')
        if kind == 'AccessSpecDecl':
          access = member['access']
          continue
        if kind != 'CXXMethodDecl' or member.get('isImplicit'):
          continue
        if member.get('storageClass') == 'static':
          continue
        marks = [
            child.get('kind') for child in member.get('inner', ())
            if isinstance(child, dict)
        ]
        looked = True if member.get('virtual') else False
        if 'OverrideAttr' in marks or 'FinalAttr' in marks:
          looked = True
        #  One function is known by its name, what it takes and whether
        #  it leaves the object as it is. What it gives is left out: a
        #  class may declare it anew giving a class built on what the
        #  first one gave.
        functionType = member['type']['qualType']
        _, taken, words = CppText.splitFunctionType(functionType)
        shape = '%s|%s' % (taken, 'const' if 'const' in words else '')
        groups.setdefault((member['name'], shape), []).append(dict(
            owner=owner, member=member, access=access, virtual=looked,
            final='FinalAttr' in marks,
            pure=True if member.get('pure') else False,
        ))
    virtuals = []  # type: List[Record]
    for name, declared in self._joinSpelledApart(chain, groups):
      if any(entry['virtual'] for entry in declared):
        virtuals.append(
            dict(name=name, nearest=declared[0], root=declared[-1]))
    return virtuals

  def _joinSpelledApart(self, chain: Any, groups: Any) -> List[Any]:
    """
    Joins the declarations of one function that two classes spell
    apart. A class may shorten the name of a type a class it is built
    on declares: 'QIODevice::open(QIODeviceBase::OpenMode)' is
    'QBuffer::open(OpenMode)' in QBuffer, and both are one function.

    Parameters
    ----------

    chain : Any
      The class and the classes it is built on, the nearest first.

    groups : Any
      The declarations gathered by name and by what the function takes
      as its class spells it, each list the nearest first.

    Returns
    -------

    List[Any]
      For each function its name and its declarations, the nearest
      first. Only a name with more than one group is spelled out in
      full, which is where two spellings of one function can be.
    """
    generator = self.getGenerator()
    counts = collections.Counter(name for name, _ in groups)
    joined = collections.OrderedDict()  # type: Dict[Any, List[Record]]
    for (name, shape), declared in groups.items():
      if counts[name] < 2:
        joined[name, shape] = declared
        continue
      for entry in declared:
        other = generator._getOther(entry['owner'])
        spelled = [
            other._spellOutside(child['type']['qualType'])
            for child in entry['member'].get('inner', ())
            if isinstance(child, dict) and child.get('kind') == 'ParmVarDecl'
        ]
        full = '%s|%s' % (', '.join(spelled), shape.rpartition('|')[2])
        joined.setdefault((name, full), []).append(entry)
    out = []  # type: List[Any]
    for (name, _), declared in joined.items():
      declared.sort(key=lambda entry: chain.index(entry['owner']))
      out.append((name, declared))
    return out

  def _planCallback(self, plan: Record) -> Optional[Record]:
    """
    Says how a function Qt calls is handed on to Python: what C++ hands
    the Python function and what it takes back. Each type expert says
    it for its kind; see 'TypeExpert.handOver' and
    'TypeExpert.handBack'.

    Returns
    -------

    Optional[Record]
      None when something of it cannot be handed over yet. Else
      'cTakes': the C++ types handed over after the object; 'cPassed':
      what is handed over; 'takes': for Python, the word of each
      ('address', 'int', ...) with what it is ('address' of a class,
      'value' of a class, 'number', 'enum' of an enum, 'flags' of an
      enum, 'text'); 'cGives', 'gives' and 'given': the same for what
      comes back.
    """
    generator = self.getGenerator()
    cTakes, cPassed, takes = [], [], []
    for argument in plan['arguments']:
      passing = argument['passing']
      expert = generator.getTypeExpertOf(passing['kind'])
      if expert is None:
        return None
      handed = expert.handOver(
          argument['name'], argument['written'], passing)
      if handed is None:
        return None
      cTake, cPass, take = handed
      cTakes.append(cTake)
      cPassed.append(cPass)
      takes.append(take)
    giving = plan['giving']
    expert = generator.getTypeExpertOf(giving['kind'])
    if expert is None:
      return None
    back = expert.handBack(giving['written'], giving)
    if back is None:
      return None
    cGives, gives, given = back
    return dict(
        cTakes=(*cTakes,), cPassed=(*cPassed,), takes=(*takes,),
        cGives=cGives, gives=gives, given=given,
    )

  def writeCuteClass(self) -> str:
    """
    Gives the C++ text of the Cute++ class built on the class of Qt.

    It holds, for each function of 'getOverridable', a place for the
    Python function handed over and the function Qt calls: that one
    asks the Python function when there is one, and runs Qt's own when
    there is none or when Python says it did not take the call.
    """
    generator = self.getGenerator()
    className = generator.getClassName()
    cuteName = generator.getCuteClassName()
    wrap = ConditionExpert.wrapInConditions
    functions = self.getOverridable()
    lines = [
        '//  A %s that Python can take functions over in. Every %s' % (
            className, className),
        '//  Python makes is one. Each function below asks the Python',
        '//  function handed over for it, and runs Qt\'s own without one.',
    ]
    for index, function in enumerate(functions):
      handed = ['const void *', *(
          self._spellFor(function, one) for one in function['cTakes']),
          'int *']
      named = 'typedef %s (*%sCall%d)(%s);' % (
          self._spellFor(function, function['cGives']), cuteName, index,
          ', '.join(handed))
      lines.append(wrap(named, function['conditions']))
    lines.append('class %s : public %s {' % (cuteName, className))
    lines.append('public:')
    lines.append('  using %s::%s;' % (className, className.split('::')[-1]))
    forwarded = []  # type: List[str]
    if className in generator._getTypeTables()['copyable']:
      #  A copy of an object of Qt is an object of the Cute++ class as well.
      forwarded.append('const %s &' % className)
    #  C++ does not hand a class its base's constructors that copy or
    #  move a base, as 'QEvent(const QEvent &)': where a ritual makes an
    #  object so, ours takes the object and hands it on.
    for plan in generator.getWritten():
      #  What a class made in place has its 'operator new' take comes
      #  first, and is no argument of the constructor.
      arguments = plan.get('arguments', ())[plan.get('placed', 0):]
      if plan['kind'] != 'constructor' or len(arguments) != 1:
        continue
      argument = arguments[0]
      if argument['passing']['kind'] not in ('reference', 'moved'):
        continue
      written = argument['written']
      own = written.replace('const ', '').replace('&', '').strip()
      if own == className and written not in forwarded:
        forwarded.append(written)
    for written in forwarded:
      handed = 'std::move(other)' if written.endswith('&&') else 'other'
      lines.append('  %s(%s other) : %s(%s) {}' % (
          cuteName, written, className, handed))
    lines.append('  void *taken[%d] = {};' % len(functions))
    lines.append('')
    lines.append('  bool take(const char *key, void *call) {')
    for index, function in enumerate(functions):
      #  Where a Qt has no such function, its key is not known here
      #  and 'take' says no for it: Qt would never call what Python
      #  hands over.
      asked = '\n'.join((
          '    if (!std::strcmp(key, "%s")) {' % function['key'],
          '      taken[%d] = call;' % index,
          '      return true;',
          '    }'))
      lines.append(wrap(asked, function['conditions']))
    lines.append('    return false;')
    lines.append('  }')
    for index, function in enumerate(functions):
      lines.append('')
      written = '\n'.join(self._writeOverride(index, function))
      lines.append(wrap(written, function['conditions']))
    if (self.isQObject() and not self.isMetaCallFinal()
        and not self.isMetaObjectAmbiguous()):
      lines.append('')
      lines.extend(self.writeClassMeta(className))
    lines.append('};')
    return '\n'.join(lines)

  def isQObject(self) -> bool:
    """Says whether the class is QObject or is built on it, so that Qt
    calls its methods by their index, through 'qt_metacall'."""
    generator = self.getGenerator()
    className = generator.getClassName()
    if className == 'QObject':
      return True
    tree = generator.getDependencyTree()
    ancestors = tree.getAncestors(className, generator.getPartName())
    return any(name == 'QObject' for _, name in ancestors)

  def isMetaCallFinal(self) -> bool:
    """Says whether Qt declares 'metaObject' or 'qt_metacall' of the
    class, or of a class it is built on, 'final', as
    'QRemoteObjectSourceBase' does its 'qt_metacall': the Cute++ class
    cannot then tell Qt an extra method list, and a class of Python built
    on it cannot declare signals of its own."""
    return any(
        virtual['name'] in ('metaObject', 'qt_metacall')
        and virtual['nearest']['final'] for virtual in self._findVirtuals())

  def isMetaObjectAmbiguous(self) -> bool:
    """
    Says whether 'metaObject' of the class is more than one thing to
    C++: the class declares none, and more than one class it is built on
    directly has one, itself or from a class it is built on, as
    'QSoundEffectPrivateSynchronous' built on 'QIODevice' and
    'QSoundEffectPrivate', whose 'QObjectData' has a data member of the
    name. The Cute++ class cannot then name the one to
    run, nor its 'staticMetaObject', and a class of Python built on it
    cannot declare signals of its own.
    """
    generator = self.getGenerator()
    tree = generator.getDependencyTree()
    className = generator.getClassName()

    def declares(name: str) -> bool:
      #  A data member of the name counts too, as the 'metaObject' of
      #  'QObjectData' that 'QObjectPrivate' is built on.
      record = generator._readRecord(name)
      return any(
          member.get('kind') in ('CXXMethodDecl', 'FieldDecl')
          and member.get('name') == 'metaObject'
          for member in record.get('inner', ()))

    if declares(className):
      return False
    having = 0
    for base in generator._readRecord(className).get('bases', ()):
      baseName = generator._followAliases(
          base.get('type', {}).get('qualType', ''))
      try:
        key = generator._keyOf(baseName)
        ancestors = tree.getAncestors(key[1], key[0])
      except LookupError:
        continue
      if declares(baseName) or any(
          declares(name) for _, name in ancestors):
        having += 1
    return having > 1

  @staticmethod
  def writeClassMeta(className: str) -> List[str]:
    """
    Gives the lines by which the Cute++ class built on a QObject of Qt
    tells Qt the extra method list of the class of Python its object is
    of, as moc's 'metaObject' and 'qt_metacall' tell the method list of
    a class of C++. The list is one for each class of Python, made by
    'ritual_cute_class_meta' of the hand ritual file 'cute_slot_object',
    and handed to each object as it is made by
    'ritual_cute_set_class_meta', with the function running its
    methods, through 'qt_metacall' with a call kind Qt never makes
    ('CustomCall' at the index -0x43757465, 'Cute' in ASCII), since
    every class of Qt has that function and no other for it. A call of
    a method of the extra method list by its number, as QtDBus makes
    one (qdbusintegrator.cpp, 'deliverCall'), or a signal connected by
    text to a slot of it, goes to that function, which emits a signal
    and hands a slot to Python; every other call goes to Qt's own
    'qt_metacall'.
    """
    return [
        '  //  The extra method list of the class of Python this object is',
        '  //  of: one for each class, made by ritual_cute_class_meta and',
        '  //  handed over by ritual_cute_set_class_meta, with the function',
        '  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt',
        "  //  asks 'metaObject()' for the list, as of every class moc",
        '  //  wrote.',
        '  const QMetaObject *cuteClassMeta = nullptr;',
        '  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,',
        '                        void **) = nullptr;',
        '',
        '  const QMetaObject *metaObject() const override {',
        '    return cuteClassMeta ? cuteClassMeta : %s::metaObject();' % (
            className),
        '  }',
        '',
        "  //  Takes the extra method list (the index -0x43757465 is 'Cute'",
        '  //  in ASCII) and its function, and hands that function each',
        '  //  call of a method of the list by its number, with the list',
        '  //  the method is in and its place there; every other call goes',
        '  //  to Qt. The lists of the classes of Python a class is built',
        '  //  on come before its own, as moc chains them. A list Python',
        "  //  made has no 'static_metacall', where every one moc wrote has",
        "  //  one: so no 'staticMetaObject' is named, which Qt does not",
        '  //  offer for every class.',
        '  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,',
        '                  void **cuteArguments) override {',
        '    if (cuteKind == QMetaObject::CustomCall',
        '        && cuteIndex == -0x43757465) {',
        '      cuteClassMeta =',
        '          static_cast<const QMetaObject *>(cuteArguments[0]);',
        '      cuteMetaInvoke = reinterpret_cast<int (*)(',
        '          QObject *, const QMetaObject *, int, void **)>(',
        '          cuteArguments[1]);',
        '      return 1;',
        '    }',
        '    if (cuteKind == QMetaObject::InvokeMetaMethod',
        '        && cuteClassMeta && cuteMetaInvoke) {',
        '      const QMetaObject *cuteOwner = cuteClassMeta;',
        '      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())',
        '        cuteOwner = cuteOwner->superClass();',
        '      if (cuteOwner && !cuteOwner->d.static_metacall)',
        '        return cuteMetaInvoke(this, cuteOwner,',
        '                              cuteIndex',
        '                              - cuteOwner->methodOffset(),',
        '                              cuteArguments);',
        '    }',
        '    return %s::qt_metacall(cuteKind, cuteIndex, cuteArguments);' % (
            className),
        '  }',
    ]

  def _namesUnknownClass(self, owner: str, plan: Record) -> bool:
    """
    Says whether a function of a class Qt writes in a namespace names a
    class by a short name the tree does not know, as 'create' of
    'QtWayland::ClientBufferIntegrationPlugin' names the
    'ClientBufferIntegration' Qt's headers only declare. The Cute++
    class stands outside the namespace and cannot write it in full, so
    Python cannot take the function over.
    """
    if '::' not in owner:
      return False
    generator = self.getGenerator()
    tree, partName = generator.getDependencyTree(), generator.getPartName()
    known = generator._getKnownNames()
    other = generator
    if owner != generator.getClassName():
      other = generator._getOther(owner)
    written = [(plan.get('giving') or {}).get('written', '')]
    written.extend(a['written'] for a in plan['arguments'])
    for one in written:
      #  A short name the tree knows inside the class or a class it is
      #  built on is written in full first; what stays short is looked
      #  for at the top.
      spelled = other._spellOutside(one or '')
      for name in re.findall(r'(?<![\w:])[A-Z]\w*(?![\w:])', spelled):
        if name in known or tree.hasClass(name, partName):
          continue
        return True
    return False

  def _spellFor(self, function: Record, cppType: str) -> str:
    """Writes a type of a function Python can take over in full, as the
    class whose function it is declares it, as 'QtWayland::
    ClientBufferIntegration' for the 'ClientBufferIntegration' its
    header writes inside the namespace: the Cute++ class stands outside
    every class and namespace."""
    generator = self.getGenerator()
    owner = function['owner']
    if owner != generator.getClassName():
      generator = generator._getOther(owner)
    spelled = generator._spellOutside(cppType)
    #  A class the tree has but no cute class stands for, as
    #  'QtWayland::ClientBufferIntegration', is no name 'spellOutside'
    #  knows: it is looked for in the namespaces around the owner.
    tree, partName = generator.getDependencyTree(), generator.getPartName()
    scopes = []  # type: List[str]
    scope = owner.rpartition('::')[0]
    while scope:
      scopes.append(scope)
      scope = scope.rpartition('::')[0]

    def spell(match: Any) -> str:
      name = match.group(0)
      for one in scopes:
        fullName = '%s::%s' % (one, name)
        if tree.hasClass(fullName, partName):
          return fullName
      return name

    if not scopes:
      return spelled
    return re.sub(r'(?<![\w:])[A-Za-z_]\w*(?![\w:])', spell, spelled)

  @staticmethod
  def _joinArgument(cppType: str, name: str) -> str:
    """Writes one argument of a function of the Cute++ class, a type
    and its name, as 'CppText.joinType' does; the address of a function,
    as 'void (*)()', gets its name inside the brackets, 'void
    (*callback)()', as C++ declares one."""
    if '(*)' in cppType and name:
      return cppType.replace('(*)', '(*%s)' % name, 1)
    return CppText.joinType(cppType, name)

  def _writeOverride(self, index: int, function: Record) -> List[str]:
    """Gives the lines of one function of the Cute++ class."""
    cuteName = self.getGenerator().getCuteClassName()
    name = function['name']
    giving, words = function['giving'], function['words']
    arguments = function['arguments']
    shown = ', '.join(
        self._joinArgument(self._spellFor(function, a['written']), a['name'])
        for a in arguments)
    tail = ''.join(' %s' % w for w in ('const', 'noexcept') if w in words)
    givingWritten = self._spellFor(function, giving['written'])
    head = CppText.joinType(givingWritten, '%s(%s)' % (name, shown))
    lines = textwrap.wrap(
        function['function'], 75, initial_indent='  //  ',
        subsequent_indent='  //      ')
    whole = '  %s%s override {' % (head, tail)
    if len(whole) <= 77 or not arguments:
      #  A function that takes nothing has no place to break its line
      #  at, as 'QPlatformScreen::subpixelAntialiasingTypeHint()'.
      lines.append(whole)
    else:
      opening = CppText.joinType(givingWritten, '%s(' % name)
      lines.append('  %s' % opening)
      for place, argument in enumerate(arguments):
        end = ')%s override {' % tail if place == len(arguments) - 1 else ','
        lines.append('      %s%s' % (self._joinArgument(
            self._spellFor(function, argument['written']),
            argument['name']), end))
    callName = '%sCall%d' % (cuteName, index)
    passed = ', '.join(['this', *function['cPassed'], '&cuteHandled'])
    nothing = function['cGives'] == 'void'
    lines.append('    if (taken[%d]) {' % index)
    lines.append('      int cuteHandled = 0;')
    lines.append('      %s cuteCall = reinterpret_cast<%s>(taken[%d]);' % (
        callName, callName, index))
    if nothing:
      lines.append('      cuteCall(%s);' % passed)
      lines.append('      if (cuteHandled) return;')
    else:
      lines.append('      %s cuteGiven = cuteCall(%s);' % (
          self._spellFor(function, function['cGives']), passed))
      test = 'cuteHandled'
      if function['given'] == '*cuteGiven':
        test = 'cuteHandled && cuteGiven'
      if function['gives'][1] == 'text':
        #  The text was made for this call alone, so it is removed here.
        lines.append('      if (%s) {' % test)
        lines.append(
            '        %s cuteBack(*cuteGiven);' % giving['className'])
        lines.append('        delete cuteGiven;')
        lines.append('        return cuteBack;')
        lines.append('      }')
      else:
        lines.append('      if (%s) return %s;' % (
            test, self._spellFor(function, function['given'])))
    lines.append('    }')
    names = ', '.join(a['name'] for a in arguments)
    if not function['pure']:
      own = '%s::%s(%s);' % (function['owner'], name, names)
      lines.append('    %s%s' % ('' if nothing else 'return ', own))
    elif not nothing:
      #  Qt has no function of its own here. Without an answer from
      #  Python, what the type is made of from nothing goes back.
      lines.append('    return %s;' % self._findMadeOfNothing(
          givingWritten))
    lines.append('  }')
    return lines

  def _findMadeOfNothing(self, written: str) -> str:
    """
    Gives what a function of the Cute++ class giving a type gives
    where Python answers nothing and Qt has no function of its own:
    'nullptr' for an address; 'T()' for a type of one word, which also
    makes a class whose constructor taking nothing is 'explicit', as
    'QQmlJS::SourceLocation', where '{}' does not; what
    '__made_of_nothing__' names for a class with no such constructor,
    as 'QPartialOrdering'; '{}' for anything else.
    """
    given = written.strip()
    if given.startswith('const ') and not given.endswith(('*', '&')):
      given = given[6:].strip()
    if given in self.__made_of_nothing__:
      return self.__made_of_nothing__[given]
    if given.endswith('*'):
      return 'nullptr'
    if re.fullmatch(r'[A-Za-z_][\w:]*(?:<[^&*]*>)?', given):
      return '%s()' % given
    return '{}'

  def planTake(self) -> Record:
    """Works out the ritual that hands a Python function over to an
    object of the Cute++ class, for one of its functions."""
    from . import RitualFileExpert
    generator = self.getGenerator()
    className = generator.getClassName()
    cuteName = generator.getCuteClassName()
    plan = dict(
        ritualName='ritual_take_%s' % className.replace('::', '_'),
        function='a Python function taken by a %s, for the function '
                 'named by the key' % cuteName,
        kind='take', gives='bool',
        takes=(('self', '%s *' % className), ('key', 'const char *'),
               ('call', 'void *')),
        sigil=('bool', 'address', 'chars', 'address'), needs=(),
        unknownTypes=(), unsureNumbers=(), words=(), variadic=False,
        name='', arguments=(), giving=None, inPlace=False,
    )
    body = ['  return static_cast<%s *>(self)->take(key, call);' % cuteName]
    fileExpert = generator.getExpert(RitualFileExpert)
    plan['text'] = fileExpert.writeRitual(plan, body)
    return plan

  def planMethodList(self) -> Record:
    """Works out the ritual that gives the method list moc wrote for a
    QObject of Qt, 'staticMetaObject', which needs no object: MetaCute
    builds on it the extra method list of a class of Python as the
    class is made."""
    from . import RitualFileExpert
    generator = self.getGenerator()
    className = generator.getClassName()
    plan = dict(
        ritualName='ritual_method_list_%s' % className.replace('::', '_'),
        function="the method list moc wrote for %s, for the extra method "
                 "lists of the classes of Python built on it" % className,
        kind='method list', gives='const QMetaObject *', takes=(),
        sigil=('address',), needs=(),
        unknownTypes=(), unsureNumbers=(), words=(), variadic=False,
        name='', arguments=(), giving=None, inPlace=False,
    )
    body = ['  return &%s::staticMetaObject;' % className]
    fileExpert = generator.getExpert(RitualFileExpert)
    plan['text'] = fileExpert.writeRitual(plan, body)
    return plan

  def planOwn(self) -> List[Record]:
    """
    Works out, for each function of 'getOverridable' the class declares
    itself, the ritual that runs just that function of Qt and no other:
    'self->QWidget::sizeHint()'. The cute function calls it for an
    object of a Cute++ class, where the ordinary call would come back to
    Python.
    """
    generator = self.getGenerator()
    className = generator.getClassName()
    plans = []  # type: List[Record]
    record = generator._readRecord(className)
    for child in record.get('inner', ()):
      if isinstance(child, dict) and child.get('kind') == 'FinalAttr':
        #  Qt forbids building a class on this one, so no object of it
        #  is of a Cute++ class, and the ordinary call never comes
        #  back to Python.
        return plans
    #  The names the class also has a function of that only Qt itself
    #  may call. A function of such a name that a class built on this
    #  one may call cannot be reached apart from the other one.
    access = 'private' if record.get('tagUsed') == 'class' else 'public'
    closed = set()  # type: Set[str]
    for member in record.get('inner', ()):
      if member.get('kind') == 'AccessSpecDecl':
        access = member['access']
      elif member.get('kind') == 'CXXMethodDecl' and access == 'private':
        closed.add(member.get('name'))
    for function in self.getOverridable():
      if function['owner'] != className or function['pure']:
        continue
      if function['access'] == 'protected' and function['name'] in closed:
        continue
      for member in self._findOwnMembers(function['name']):
        if member.get('mangledName') != function['ritualName'][6:]:
          continue
        hidden = function['access'] == 'protected'
        plan = generator._planFunction(member, own=True, hidden=hidden)
        plan['kind'], plan['key'] = 'own', function['key']
        plan['access'] = function['access']
        plans.append(plan)
    return plans

  def _findOwnMembers(self, name: str) -> List[Record]:
    """Gives the functions of a name the class declares itself."""
    generator = self.getGenerator()
    record = generator._readRecord(generator.getClassName())
    return [
        member for member in record.get('inner', ())
        if member.get('kind') == 'CXXMethodDecl'
        and member.get('name') == name
    ]

  def writeOwnClass(self, plans: List[Record]) -> str:
    """Gives the C++ text of the class through which a ritual reaches
    the functions of Qt that only a class built on it may call."""
    className = self.getGenerator().getClassName()
    ownName = 'Own%s' % className.replace('::', '_')
    names = []  # type: List[str]
    for plan in plans:
      if plan['access'] == 'protected' and plan['name'] not in names:
        names.append(plan['name'])
    if not names:
      return ''
    lines = [
        '//  Only a class built on %s may call these functions of it.' % (
            className,),
        '//  This one is, and makes them free for the rituals to call.',
        'struct %s : %s {' % (ownName, className),
    ]
    lines.extend('  using %s::%s;' % (className, name) for name in names)
    lines.append('};')
    return '\n'.join(lines)
