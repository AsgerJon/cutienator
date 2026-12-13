"""Every item cutienator misses, sorted into gap categories: the
measure of bin/dev_tooling/missing_ledger.md.

  python gap_categories.py PACKAGE STUBS_TSV [UNSORTED_OUT]
      [--work WORK QTBASE]

PACKAGE is src/cutienator; STUBS_TSV what count_stubs.py, beside this
file, writes as its DETAIL. WORK is a work folder of the class run,
holding the folders 'headers' and 'readings', and QTBASE the folder
'qtbase' of Qt's source it was made from; with them the constants of
enums with no name are counted (see 'countAnonymous'), which takes the
DependencyTree of every part read there, about twenty seconds; without
them their row says it was not measured. Run with 'src' on PYTHONPATH
when WORK is given: the tooling imports cutienator. These kinds of
items are counted, public and private apart (a class file whose
heading says 'Qt means X to be private' is private):

- a stubbed function (a staticmethod raising NotImplementedError), by
  the reason its docstring gives, and for a reason naming a type by the
  kind of that type;
- a function Qt calls itself that Python cannot take over yet, from the
  '__virtual_left_out__' of each class body, by the kinds of the types
  it takes and gives;
- a whole class with no cute class, a stand-in ('UnsupportedMeta');
- an operator the class heading leaves out with no stub, as 'an
  operator Python has no name for', where Python does need it (see
  categoryOfOperator): a conversion operator, as 'QColor::operator
  QVariant() const', which C++ calls by itself; the step and the read of
  an iterator Python has no other way to walk; and a few odd ones;
- NOT counted since 2026-12-07: a function whose Qt declaration takes
  an enum as 'int role' or 'int alignment'. The door of CuteSpace
  ('DoorNumber') hands such a member over as its number, and did so
  before the row was first counted on 2026-12-06: that count was wrong;
- a name with both static and bound overloads where a static signature
  has no bound declaration: worktoy's dispatcher reaches the static ones
  only through the class, so a call C++ takes through an object
  ('info.exists(path)') is refused. A bound twin, which ClassText writes
  for each such signature, declares it; see 'countStaticAndBound';
- since 2026-12-12, a constant of an enum with no name that a cute
  class has none of, as 'QGraphicsItem::UserType' of 'enum { UserType
  = 65536 };': C++ makes each name of such an enum a constant of the
  class; see 'countAnonymous'.

Not a gap, and not in the total, since 2026-12-12: a function Qt calls
itself, or a stub, that names a class Qt keeps out of its public API,
which cutienator covers alone (his decision of 2026-12-08). A stub says
so itself, in RitualGenerator's words, its reason starting 'not a gap';
a function Qt calls itself is known by the classes the class files say
Qt keeps out of its public API (see 'readClosedNames'), as the 'Dom'
classes of Qt Designer's private header 'ui4_p.h'. Counted in a row of
its own, so that it is seen.

Prints one table; UNSORTED_OUT, when given, gets every item that fell
into no gap category but 'other', to sort further.
"""
from __future__ import annotations

import ast
import collections
import os
import re
import sys

#  The kind of a C++ type, the first rule that matches; order matters.
#  Enums of another class the generator fails to name where a type is
#  only named, as 'QFile::FileTime' (the reasons name the others).
ENUMS_UNNAMED = (r'\bQFile::(?:FileTime|Permissions)\b|\bQListView::'
                 r'ScrollHint\b|\bQLocale::Territory\b|\bQSurface3D'
                 r'Series::Shading\b')
KINDS = (
    ('Vulkan handles and lists', r'\bVk[A-Z]\w*|PFN_vk|QVulkanInfoVector'),
    ('Native handles of the system (EGL, GLX, Wayland, X11, Windows, '
     'macOS, Android)',
     r'\b(?:EGL[A-Z]\w*|GLX\w+|wl_\w+|xcb_\w+|xkb_\w+|Qt::HANDLE|HWND|'
     r'HDC|HGLRC|HMONITOR|HICON|HBITMAP|HMENU|HINSTANCE|LPARAM|WPARAM|'
     r'LRESULT|IDXGI\w*|ID3D\w*|IUnknown|IDispatch|MTL\w+|NSView|'
     r'NSWindow|CGContext\w*|CFTypeRef|jobject|JNIEnv|AHardwareBuffer|'
     r'GLuint|GLenum|GLint|Display\s*\*|EGLNativeWindowType)'),
    ('Callbacks (std::function, function types)',
     r'std::function|Callback\b|Filter\b|SchemaHandler|ModifyParameters'
     r'Function|Modifier\b|ResourceProvider|Handler\b|\(\*|Fn\b|Functor'),
    ('QBindable (bindable properties)', r'QBindable<'),
    ('C++ iterators', r'iterator\b|Iterator\b'),
    ('QSpan (a view of memory)', r'QSpan<|std::span'),
    ('Smart pointers (QSharedPointer, unique_ptr, ...Ptr)',
     r'QSharedPointer|QWeakPointer|std::shared_ptr|std::unique_ptr|'
     r'std::weak_ptr|QScopedPointer|QExplicitlySharedDataPointer|'
     r'QSharedDataPointer|QArrayDataPointer|QPointer<|\w*Ptr\b|'
     r'MessagePointer'),
    ('Futures (QFuture, QPromise)', r'QFuture|QPromise'),
    ('Pairs and tuples', r'QPair<|std::pair|std::tuple'),
    ('QQmlListProperty', r'QQmlListProperty'),
    ('QDBusReply<T>', r'QDBusReply'),
    ('Standard-library types (std::string, vector, optional, ...)',
     r'std::'),
    #  A name ending in 'Array' is a class, not a list: 'QByteArray',
    #  'QBitArray', 'QJsonArray', 'QCborArray'; the array of Qt that is
    #  a list is the template 'QVarLengthArray<'.
    ('Lists, maps, sets of kinds not made yet',
     r'\bQ(?:Vector|List|VarLengthArray|Hash|Map|MultiHash|MultiMap|Set|'
     r'Queue|Stack|Cache|ContiguousCache)<|\w+(?:List|Hash|Map|'
     r'Vector|Set|Values|Descriptions|Stops)\b'),
    ('Values moved in (&&)', r'&&'),
    ('Pointers to pointers, references to pointers', r'\*\s*&|\*\s*\*'),
    ('Raw memory (void *, char *, uchar *)',
     r'\b(?:void|char|uchar|unsigned char|char16_t|char32_t|wchar_t|'
     r'std::byte|quint8|qint8|uint8_t)\s*\*'),
    ('A number by reference or pointer (int &, qreal *, ...)',
     r'\b(?:int|uint|qreal|float|double|bool|short|ushort|long|ulong|'
     r'qint\w*|quint\w*|qsizetype|qintptr|quintptr|size_t|QRgb|'
     r'unsigned|signed)\s*[&*]'),
    ('Other templates with no cute class', r'<|\bQMatrix\dx\d\b'),
)
OTHER_CLASS = 'Other classes with no cute class yet'
ENUM_CATEGORY = (
    'Enums with no class to name them, or of a class the generator fails '
    'to name')
VIRTUAL_UNSORTED = (
    'Methods Qt calls that Python cannot take over: cause not recorded')
#  Items that are no gap: they name a class Qt keeps out of its public
#  API (his decision of 2026-12-08). Counted apart, never in the total.
NOT_A_GAP = ("Not a gap: names a class Qt keeps out of its public API "
             "(not in the total)")
#  The words RitualGenerator gives a function naming such a class, as
#  "not a gap: it takes or gives 'X', which Qt keeps out of its public
#  API", which ClassText writes into the class docstring; see
#  'readClosedNames'.
CLOSED_WORDS = 'which Qt keeps out of its public API'
#  A class named in quotes, as "'DomUI'": a name of C++, a word or words
#  joined by '::', starting with a capital letter.
QUOTED_CLASS = re.compile(r"'([A-Z]\w*(?:::\w+)*)'")
ANONYMOUS_CATEGORY = ('Constants of enums with no name of cute classes '
                      '(QGraphicsItem.UserType)')

#  Reasons that say themselves what is missing.
REASONS = (
    (NOT_A_GAP, r'^not a gap'),
    ('Not exported by Qt\'s library, and no code of it can be copied',
     r'^cannot be called and cannot be called through the meta-object'),
    ('Leans on something Qt\'s library does not export and that has no '
     'code to copy', r'^leans on |^the class keeps '),
    ('Qt\'s code does not compile copied out of its .cpp file',
     r'does not compile apart from its file'),
    ('The compiler refuses the ritual as written',
     r'^the compiler refuses'),
    ('Function Templates: a pattern, no single function',
     r'^a template: a pattern'),
    ('Abstract classes whose abstract methods cannot all be handed over:'
     ' no constructor', r'^the class is abstract'),
    (ENUM_CATEGORY,
     r'enum .*whose class cannot be named|list of the enum .* which no '
     r'class declares'),
    ('C++ iterators', r'an iterator of C\+\+'),
    ('QBindable (bindable properties)', r'^gives a binding of Qt'),
    ('Lists, maps, sets of kinds not made yet',
     r'(?:list|map) (?:of|to) .*whose class has no rituals'),
    ('Single odd cases',
     r'^takes any number of arguments|^can only be called on a value about'
     r'|^takes a number or text to change, which a constructor|^gives a '
     r'value of .* which Python cannot own|not equally wide on every '
     r'system'),
)
#  Reasons that name a type: sorted by the kind of that type.
NAMED = (
    r"^(?:names|gives) '(?P<type>[^']*)', which has no cute class yet",
    r'^takes or gives a type that cannot be passed yet: (?P<type>.*)\.$',
)
MOVED_CATEGORY = 'Values moved in (&&)'
ITERATOR_CATEGORY = 'C++ iterators'
CONVERSION_CATEGORY = ("Conversion operators and '!' (operator "
                       'int(), operator QPointF(), operator!())')
ODD_CATEGORY = 'Single odd cases'
#  A heading item of an operator the class heading leaves out with no
#  stub, as 'an operator Python has no name for'.
NO_NAME = re.compile(r"Qt's '([^']*)': an operator Python has no name for")
#  A conversion operator: 'X::operator T()', T a type (a word, not a
#  sign), and neither 'new' nor 'delete'.
CONVERSION = re.compile(r'::operator (?!(?:new|delete)\b)[A-Za-z_]')
#  The step and the read of a C++ iterator.
ITERATOR_STEP = re.compile(
    r'([\w:]*(?:iterator|Iterator|It))::operator(?:\+\+|--|->|\*)\(')
#  Compound assignments, by the Python names that take them.
COMPOUND = {'+=': 'add', '-=': 'sub', '*=': 'mul', '/=': 'truediv',
            '|=': 'or'}
STATIC_CATEGORY = ('A static overload called through an object '
                   "(info.exists(path)): refused")


def readOverloads(text: str) -> dict:
  """
  The signatures of each overloaded name of the class of a class file,
  by kind: '{name: {'static': [...], 'bound': [...], 'class': [...]}}',
  each signature the text between the brackets of one '@overload(...)'
  with its spaces and a trailing comma taken out, as the file writes it,
  so a static and a bound function written alike have the same one. A
  decorator written on several lines is read whole.
  """
  kinds, decorators = {}, []
  lines = text.splitlines()
  at = 0
  while at < len(lines):
    line = lines[at]
    at += 1
    if line.startswith('  @'):
      decorator = line.strip()
      while decorator.count('(') > decorator.count(')') and at < len(lines):
        decorator = '%s %s' % (decorator, lines[at].strip())
        at += 1
      decorators.append(decorator)
      continue
    found = re.match(r'  def (\w+)\(', line)
    signatures = [
        re.sub(r'\s+', '', one[len('@overload('):-1]).rstrip(',')
        for one in decorators if one.startswith('@overload(')]
    if found and signatures:
      if '@staticmethod' in decorators:
        kind = 'static'
      elif '@classmethod' in decorators:
        kind = 'class'
      else:
        kind = 'bound'
      held = kinds.setdefault(found.group(1), {})
      held.setdefault(kind, []).extend(signatures)
    decorators = []
  return kinds


CLASS_LINE = re.compile(r'^class (\w+)\(([^)]*)\)', re.M)


def readAncestors(package: str) -> dict:
  """Every class a class of a class file of the package is built on,
  through however many steps, each by its name, by the name of the
  class: the classes written at the top of the files of every part, as
  their class statements name them. Two parts with a class of one name
  give it the classes of both."""
  bases = collections.defaultdict(set)
  for part in sorted(os.listdir(package)):
    folder = os.path.join(package, part)
    if not part.startswith('Qt') or not os.path.isdir(folder):
      continue
    for name in os.listdir(folder):
      if not name.endswith('.py') or name == '__init__.py':
        continue
      with open(os.path.join(folder, name)) as file:
        for className, named in CLASS_LINE.findall(file.read()):
          bases[className].update(
              one.strip().rpartition('.')[2] for one in named.split(',')
              if one.strip() and '=' not in one)
  ancestors = {}
  for className in bases:
    found, waiting = set(), [*bases[className]]
    while waiting:
      one = waiting.pop()
      if one not in found:
        found.add(one)
        waiting.extend(bases.get(one, ()))
    ancestors[className] = found
  return ancestors


def splitSignature(signature: str) -> list:
  """The entries of a signature as 'readOverloads' gives it, split where
  no bracket is open; each as the class it names: 'builtins.' and a
  'WAIT[...]' around it taken off, and a part before a colon."""
  entries, depth, now = [], 0, ''
  for letter in signature:
    depth += 1 if letter in '[(' else -1 if letter in '])' else 0
    if letter == ',' and depth == 0:
      entries.append(now)
      now = ''
    else:
      now += letter
  if now:
    entries.append(now)
  named = []
  for entry in entries:
    waited = re.match(r"^WAIT\['(?:[^':]+:)?([^']+)'\]$", entry)
    entry = waited.group(1) if waited else entry
    named.append(entry[len('builtins.'):] if entry.startswith(
        'builtins.') else entry)
  return named


def takesEvery(bound: str, static: str, ancestors: dict) -> bool:
  """Whether a bound signature takes every call a static signature
  takes, as 'ClassText._takesEvery' has it: as many entries, and at each
  place 'object', the same class, or a class the class of the static one
  is built on."""
  boundEntries, staticEntries = splitSignature(bound), splitSignature(
      static)
  if len(boundEntries) != len(staticEntries):
    return False
  for one, other in zip(boundEntries, staticEntries):
    if one == other or one == 'object':
      continue
    if one.rpartition('.')[2] not in ancestors.get(
        other.rpartition('.')[2], ()):
      return False
  return True


def countStaticAndBound(text: str, ancestors: dict) -> int:
  """The names of a class file that have both static and bound
  overloads (stubs left out) and a static signature no bound function
  of the name is given, and no bound signature takes every call of (see
  'takesEvery'): called through an object, such a call is refused. A
  name whose every static signature has a bound declaration, as a bound
  twin gives it (see 'ClassText._findTwins'), is done."""
  count = 0
  for held in readOverloads(text).values():
    bound = held.get('bound', [])
    if bound and any(
        one not in bound and not any(
            takesEvery(other, one, ancestors) for other in bound)
        for one in held.get('static', ())):
      count += 1
  return count


TAKES = r'^takes a type Python has no way to hand over yet'
GIVES = r'^gives a type Python has no way to take yet'


def kindOf(text: str) -> str:
  """The gap category of the kind of a C++ type, or of the first of
  several types that has one. A value moved in ('&&') and a range of
  keys and values ('QKeyValueRange') are what they are whatever they
  hold, as 'QHash<QByteArray, QByteArray> &&' is moved in."""
  if re.search(ENUMS_UNNAMED, text):
    return ENUM_CATEGORY
  if '&&' in text:
    return MOVED_CATEGORY
  if 'QKeyValueRange<' in text:
    return ITERATOR_CATEGORY
  for name, pattern in KINDS:
    if re.search(pattern, text):
      return name
  return OTHER_CLASS


def splitArguments(func: str) -> list:
  """The arguments of a function as Qt declares it, split where no
  bracket is open."""
  if '(' not in func:
    return []
  inside = func[func.index('(') + 1:func.rindex(')')]
  parts, depth, now = [], 0, ''
  for letter in inside:
    depth += 1 if letter in '<(' else -1 if letter in '>)' else 0
    if letter == ',' and depth == 0:
      parts.append(now)
      now = ''
    else:
      now += letter
  parts.append(now)
  return [re.sub(r'\s*=.*$', '', p).strip() for p in parts if p.strip()]


def givenType(func: str) -> str:
  """What a function as Qt declares it gives, the words before its
  name."""
  head = func.split('(')[0].strip()
  return head.rsplit(' ', 1)[0] if ' ' in head else ''


def categoryOfStub(func: str, info: str) -> str:
  """The gap category of one stubbed function, by its reason."""
  for name, pattern in REASONS:
    if re.search(pattern, info):
      return name
  for pattern in NAMED:
    match = re.search(pattern, info)
    if match:
      return kindOf(match.group('type'))
  if re.search(GIVES, info):
    return kindOf(givenType(func))
  if re.search(TAKES, info):
    for argument in splitArguments(func):
      kind = kindOf(argument)
      if kind != OTHER_CLASS:
        return kind
    return OTHER_CLASS
  return 'Unsorted: ' + info[:60]


def readClosedNames(package: str, cuteNames: set) -> set:
  """
  The classes the class files of the package say Qt keeps out of its
  public API: each class named in quotes in the words leading up to
  'which Qt keeps out of its public API' (RitualGenerator's words for a
  function naming such a class, which ClassText writes into the class
  docstring; a docstring written by hand says it in the same words), back
  to the colon or full stop before them, as 'DomUI' in "not a gap:
  names 'DomUI', which Qt keeps out of its public API". A name that is a
  cute class, in 'cuteNames', is passed by: Qt keeps no class with a
  cute class out of its public API. A file name, as 'ui4_p.h', is no
  name of C++ and is passed by too.
  """
  closed = set()
  for part in sorted(os.listdir(package)):
    folder = os.path.join(package, part)
    if not part.startswith('Qt') or not os.path.isdir(folder):
      continue
    for name in sorted(os.listdir(folder)):
      if not name.endswith('.py') or name == '__init__.py':
        continue
      with open(os.path.join(folder, name)) as file:
        flat = ' '.join(file.read().split())
      start = 0
      for found in re.finditer(re.escape(CLOSED_WORDS), flat):
        words = flat[start:found.start()]
        start = found.end()
        cut = max(words.rfind(': '), words.rfind('. '))
        for named in QUOTED_CLASS.findall(words[cut + 1:]):
          if named.rpartition('::')[2] not in cuteNames:
            closed.add(named.rpartition('::')[2])
  return closed


def namesClosed(written: str, closed: set) -> bool:
  """Whether a function as Qt declares it names one of the classes Qt
  keeps out of its public API, as 'readClosedNames' gives them."""
  return any(re.search(r'(?<!\w)%s\b' % re.escape(name), written)
             for name in closed)


def countAnonymous(package: str, work: str, qtbase: str) -> list:
  """
  The constants of enums with no name that cute classes have none of,
  each as (public or not, path of the class file, 'Class::Name'). C++
  makes each name of an enum with no name in a class a constant of the
  class, as 'QGraphicsItem::UserType' of 'enum { UserType = 65536 };'
  in QGraphicsItem, and 'DependencyTree.getAnonymousRecords' gives them.
  Counted: the public and protected ones of each class of a part read in
  WORK that has a class file, where 'ClassGenerator.getClassFile' says
  its file is, where the class body sets no class value of that
  name and no enum in it of a name cutienator invented, written
  'invented=True', has a member of that name (2026-12-13). A class Qt
  keeps out of its public API has no class file, and
  an enum in a namespace or in no class is no constant of a class.

  Raises
  ------

  FileNotFoundError
    WORK holds no folder 'readings', or no part was read there.
  """
  here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
  if here not in sys.path:
    sys.path.insert(0, here)
  from dev_tooling import (ClassGenerator, DependencyTree, HeaderFolder,
                           HeaderReader)
  readings = os.path.join(work, 'readings')
  if not os.path.isdir(readings):
    raise FileNotFoundError('no folder of readings: %s' % readings)
  folder = HeaderFolder()
  folder.setSourceFolder(qtbase)
  folder.setFolder(os.path.join(work, 'headers'))
  HeaderReader.setHeaderFolder(folder)
  parts = []
  for name in sorted(os.listdir(readings)):
    part = HeaderReader()
    part.setPartName(name)
    part.setPrivate(True)
    part.setWorkFolder(readings)
    if part.isRead():
      parts.append(part)
  if not parts:
    raise FileNotFoundError('no part was read in %s' % readings)
  tree = DependencyTree()
  tree.setHeaderReaders(*parts)
  found = []
  for partName, owner in tree.getAnonymousOwners():
    records = [record for record in tree.getAnonymousRecords(
        owner, partName) if record['insideClass']
               and record.get('access') != 'private']
    if not records:
      continue
    generator = ClassGenerator()
    generator.setDependencyTree(tree)
    generator.setPartName(partName)
    generator.setClassName(owner)
    generator.setWorkFolder(package)
    path = generator.getClassFile()
    if not os.path.isfile(path):
      continue
    with open(path) as file:
      text = file.read()
    #  The enum itself, written by hand in the class body under a name
    #  cutienator invented, 'class ItemType(CuteNum, invented=True)',
    #  whose names the class then has; see 'ShortNameMeta'.
    inside = ''.join(body for _, body in re.findall(
        r'^( +)class \w+\([^)\n]*\binvented=True\).*\n((?:\1 .*\n|\n)*)',
        text, re.M))
    for record in records:
      for name, _ in record['members']:
        if re.search(r'^  %s\b\s*(?::[^=\n]*)?=' % re.escape(name), text,
                     re.M):
          continue
        if re.search(r'^ +%s\b\s*=' % re.escape(name), inside, re.M):
          continue
        found.append((not isPrivate(text), path, '%s::%s' % (owner, name)))
  print('constants of enums with no name: %d parts read in %s' % (
      len(parts), readings))
  return found


def categoryOfVirtual(written: str) -> str:
  """The gap category of one function Qt calls itself that Python cannot
  take over, by the first of its types that has a kind."""
  for text in (*splitArguments(written), givenType(written)):
    kind = kindOf(text)
    if kind != OTHER_CLASS:
      return kind
  return VIRTUAL_UNSORTED


def categoryOfOperator(func: str, text: str) -> str:
  """
  The gap category of an operator a class heading leaves out as 'an
  operator Python has no name for', or '' where Python does without it:
  - a conversion operator, which C++ calls by itself wherever the type
    it makes is taken, and 'bool X::operator!() const' of a class with no
    '__bool__' (Python's 'not' would never ask Qt);
  - the step or the read of a C++ iterator, where the class file defines
    no '__iter__' (Python then has no way to walk what it walks);
  - '!', '&&' and '||' that make an object (QtTaskTree's Group): Python
    lets no class take 'not', 'and' and 'or'; and a compound assignment
    of a class with neither its in-place nor its plain Python name.
  Comparisons with nullptr, 'new' and 'delete', '->' of a class that
  holds data, '++' of a number and the like Python does without.
  """
  if '::operator QVariant()' in func:
    #  Covered since 2026-12-06: QVariant takes any value of a class of
    #  Qt by its QMetaType (QVariant.__cast_as__, by hand).
    return ''
  if CONVERSION.search(func):
    return CONVERSION_CATEGORY
  if re.match(r'bool \S+::operator!\(\) const', func):
    return '' if 'def __bool__(' in text else CONVERSION_CATEGORY
  if ITERATOR_STEP.search(func):
    return '' if 'def __iter__(' in text else ITERATOR_CATEGORY
  if re.search(r'operator(?:!|&&|\|\|)\(', func):
    return ODD_CATEGORY
  for sign, name in COMPOUND.items():
    if 'operator%s(' % sign in func:
      for pythonName in ('__i%s__' % name, '__%s__' % name):
        if 'def %s(' % pythonName in text:
          return ''
      return ODD_CATEGORY
  return ''


def isPrivate(text: str) -> bool:
  """Whether a class file is of a class Qt means to be private."""
  return re.search(r'^#  Qt means .* to be private', text, re.M) is not None


def readArguments(args: list) -> tuple:
  """
  PACKAGE, STUBS_TSV, UNSORTED_OUT or None, and WORK and QTBASE or
  None, from the words after the name of the script.

  Raises
  ------

  SystemExit
    The words are not as the docstring of the module says.
  """
  work = qtbase = None
  if '--work' in args:
    at = args.index('--work')
    if len(args) < at + 3:
      raise SystemExit('--work takes two folders: WORK and QTBASE')
    work, qtbase = args[at + 1:at + 3]
    args = args[:at] + args[at + 3:]
  if len(args) not in (2, 3):
    raise SystemExit(__doc__)
  unsortedPath = args[2] if len(args) > 2 else None
  return args[0], args[1], unsortedPath, work, qtbase


def main() -> None:
  package, stubsPath, unsortedPath, work, qtbase = readArguments(
      sys.argv[1:])
  counts = collections.defaultdict(lambda: [0, 0])
  unsorted = []
  with open(stubsPath) as file:
    lines = file.read().splitlines()
  for line in lines:
    pub, _, path, func, info = line.split('\t')
    category = categoryOfStub(func, info)
    counts[category][0 if pub == 'pub' else 1] += 1
    if category.endswith(OTHER_CLASS) or 'Unsorted' in category:
      unsorted.append('%s\t%s\t%s\t%s' % (category, path, func, info))
  ancestors = readAncestors(package)
  closed = readClosedNames(package, set(ancestors))
  for part in sorted(os.listdir(package)):
    folder = os.path.join(package, part)
    if not part.startswith('Qt') or not os.path.isdir(folder):
      continue
    for name in sorted(os.listdir(folder)):
      if not name.endswith('.py') or name == '__init__.py':
        continue
      path = os.path.join(folder, name)
      with open(path) as file:
        text = file.read()
      side = 1 if isPrivate(text) else 0
      if 'metaclass=UnsupportedMeta' in text:
        counts['Whole classes with no cute class (stand-ins)'][side] += 1
        continue
      flat = ' '.join(text.split())
      for func in NO_NAME.findall(flat):
        category = categoryOfOperator(func, text)
        if category:
          counts[category][side] += 1
      counts[STATIC_CATEGORY][side] += countStaticAndBound(
          text, ancestors)
      for block in re.finditer(
          r'^( *)__virtual_left_out__ = (\{.*?\n\1\})', text, re.M | re.S):
        for written in ast.literal_eval(block.group(2)).values():
          for one in written:
            if namesClosed(one, closed):
              category = NOT_A_GAP
            else:
              category = categoryOfVirtual(one)
            counts[category][side] += 1
            if category == VIRTUAL_UNSORTED:
              unsorted.append('%s\t%s\t%s' % (category, path, one))
  if work is not None:
    #  The row is made before the count, so that a measured 0 is printed.
    anonymous = counts[ANONYMOUS_CATEGORY]
    for public, _, _ in countAnonymous(package, work, qtbase):
      anonymous[0 if public else 1] += 1
  rows = sorted(counts.items(), key=lambda item: -sum(item[1]))
  width = max(len(name) for name, _ in rows)
  width = max(width, len(ANONYMOUS_CATEGORY))
  print('%-*s %8s %8s %8s' % (width, 'Missing', 'Public', 'Private',
                              'Total'))
  for name, (public, private) in rows:
    print('%-*s %8d %8d %8d' % (width, name, public, private,
                                public + private))
  if work is None:
    print('%-*s %8s %8s %8s  not measured: give --work WORK QTBASE' % (
        width, ANONYMOUS_CATEGORY, '-', '-', '-'))
  public = sum(one[0] for name, one in counts.items() if name != NOT_A_GAP)
  private = sum(one[1] for name, one in counts.items()
                if name != NOT_A_GAP)
  print('%-*s %8d %8d %8d' % (width, 'Total', public, private,
                              public + private))
  if unsortedPath:
    with open(unsortedPath, 'w') as file:
      file.write('\n'.join(unsorted) + '\n')


if __name__ == '__main__':
  main()
