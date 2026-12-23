"""FunctionPlan is how one ritual of a class of Qt becomes one function
of its cute class."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import keyword
import re
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from . import RitualGenerator
from .class_tables import (
    BINARY_OPERATORS, CTYPES_NUMBERS, IN_PLACE_OPERATORS, NEVER_NONE,
    PYTHON_NUMBERS, QUIET_EVENTS, TAKES_NO_EVENT, UNARY_OPERATORS)
from .ritual_experts import NumberExpert, ValueExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Record = Dict[str, Any]


class FunctionPlan:
  """
  How one ritual of a class of Qt becomes one function of its cute
  class: the name the function has in Python, how each of its arguments
  looks there and what the ritual is handed for it, what it gives, the
  section of the class body it stands in, and the signatures it takes.
  'findFunction' works it out:

    functionPlan = FunctionPlan()
    functionPlan.setPlan(plan)    # one plan of 'RitualGenerator'
    functionPlan.setViewer(classGenerator)
    functionPlan.findFunction()   # the function, or why there is none

  What depends on other classes, as whether a class the function names
  has a cute class and how the body names it, is asked of the
  'ClassGenerator' writing the class, the viewer, and what the file
  then needs, the viewer is told. Which of the functions of one name
  keeps which call, and in which order they are stacked, depends on the
  others of that name, and the viewer decides it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _findSection(function: Record) -> str:
    """Gives the section of the class body a function stands in."""
    plan = function['plan']
    if function.get('operator') is not None:
      return 'Python API'
    if function['kind'] == 'constructor':
      return 'CONSTRUCTORS'
    if function['kind'] == 'static method':
      return 'STATIC METHODS'
    name = plan['name']
    if name.startswith('set') and name[3:4].isupper():
      return 'SETTERS'
    if 'const' in plan['words'] and function['gives']['kind'] != 'nothing':
      return 'GETTERS'
    return 'PUBLIC METHODS'

  @staticmethod
  def _createSignatures(function: Record) -> None:
    """
    Gives a function its signatures: the full call first decided, then
    one for each call that leaves out what Qt fills in, and one more
    for each place None is taken. A signature naming a late class is
    one of them as any other. Text whose None stands only for Qt's
    null QString where it is left out, 'leftNull', takes no None.
    """
    parameters = [p for p in function['parameters'] if not p.get('hidden')]
    fewest = len(parameters)
    for parameter in reversed(parameters):
      if parameter['default'] is None:
        break
      fewest -= 1
    signatures = []  # type: List[Tuple[str, ...]]
    keys = []  # type: List[Tuple[str, ...]]
    for count in range(fewest, len(parameters) + 1):
      built = [((), ())]  # type: List[Tuple[Tuple, Tuple]]
      for parameter in parameters[:count]:
        #  The class of an enum has two names where Qt names its
        #  combinations apart, and a class of Qt may be written as
        #  'THIS'. What a signature takes goes by the class itself.
        entry = parameter['entry']
        entries = [(entry, parameter.get('key', entry))]
        if parameter['nullable'] and not parameter.get('leftNull'):
          entries.append(('NoneType', 'NoneType'))
        built = [
            ((*shown, text), (*known, key))
            for shown, known in built for text, key in entries
        ]
      signatures.extend(shown for shown, _ in built)
      keys.extend(known for _, known in built)
    function['signatures'] = signatures
    function['signatureKeys'] = keys

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The words of C++ that end a type, never a name: an argument
  #  written as 'unsigned int' has no name.
  __type_words__ = frozenset((
      'int', 'char', 'bool', 'short', 'long', 'float', 'double', 'void',
      'unsigned', 'signed', 'const', 'volatile', 'auto', 'wchar_t',
      'char16_t', 'char32_t'))
  #  What memory of bytes holds, as the compiler writes it, or memory of
  #  no type: memory a length after it measures in bytes; see
  #  'findHandedWords'.
  __byte_types__ = ('void', 'char', 'signed char', 'unsigned char')
  #  The functions of Qt that keep where the bytes or the text they are
  #  handed begin, not a copy, as 'QByteArray::setRawData': what Qt
  #  made of them reads there for as long as it lives. See
  #  '_keepHanded'.
  __keeping_names__ = frozenset(('setRawData', 'fromRawData'))
  #  What a function of OpenGL writes one number to through its
  #  address, as the 'GLsizei *length' of 'glGetShaderInfoLog'. At any
  #  other address of numbers it writes as many as the call asks for,
  #  as at the 'GLint *params' of 'glGetIntegerv'. See
  #  '_isNumbersWritten'.
  __one_number_names__ = frozenset((
      'length', 'size', 'type', 'count', 'binaryFormat', 'precision'))
  #  Outside OpenGL, the addresses of numbers Qt reads or writes more
  #  than one of, by their names: the 'float *values' of
  #  'QMatrix4x4::copyDataTo', the 'int *types' of
  #  'QMetaMethod::getParameterTypes', the 'int *tabarray' of
  #  'QFontMetrics::boundingRect' and the 'quint32 *glyphIndexes' of
  #  'QRawFont::glyphIndexesForChars'.
  __numbers_names__ = frozenset((
      'values', 'types', 'tabarray', 'glyphIndexes'))

  #  Private Variables
  __ritual_plan__ = None  # type: Optional[Record]
  __class_generator__ = None  # type: Any

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getPlan(self) -> Record:
    """
    Gives the plan of the ritual, as 'RitualGenerator.getWritten' gives
    it.

    Provided by you, through 'setPlan'.

    Raises
    ------

    MissingVariable
      'setPlan' has not been called.
    """
    if self.__ritual_plan__ is None:
      raise MissingVariable(self, '__ritual_plan__', dict)
    return self.__ritual_plan__

  def getViewer(self) -> Any:
    """
    Gives the 'ClassGenerator' of the cute class the function is of.

    Provided by you, through 'setViewer'.

    Raises
    ------

    MissingVariable
      'setViewer' has not been called.
    """
    if self.__class_generator__ is None:
      raise MissingVariable(self, '__class_generator__', object)
    return self.__class_generator__

  def getParts(self) -> Record:
    """
    Gives what the ritual is made of, as its plan has it: 'name', the
    name Qt gives the function, as 'resize' or 'operator+'; 'kind', as
    'method', 'static method', 'constructor', 'friend' or 'destructor';
    'declared', the function as Qt declares it; 'ritualName';
    'arguments', the names of its arguments; 'operator', whether it is
    an operator.
    """
    plan = self.getPlan()
    names = (*(argument['name'] for argument in plan['arguments']),)
    return dict(
        name=plan['name'], kind=plan['kind'], declared=plan['function'],
        ritualName=plan['ritualName'], arguments=names,
        operator=plan['name'].startswith('operator'))

  def getPythonName(self) -> Optional[str]:
    """
    Gives the name the function has in Python, whether or not it gets
    one: '__init__' for a constructor, else the name Qt gives it, with
    an underscore after a word of Python, as 'raise_'. None for a
    destructor, for an operator and for one of Qt's own inner workings,
    named 'qt_...': nothing stands in for those when they are left out.
    """
    plan = self.getPlan()
    kind, name = plan['kind'], plan['name']
    if kind == 'destructor':
      return None
    if name.startswith('operator') or name.startswith('qt_'):
      return None
    if kind == 'constructor':
      return '__init__'
    return '%s_' % name if keyword.iskeyword(name) else name

  def findFunction(self) -> Any:
    """
    Works out the function of the ritual.

    Returns
    -------

    Union[Record, str]
      The reason, in words, when the ritual gets no function. Else the
      function, as 'ClassGenerator.getFunctions' gives it, before the
      viewer weighs it against the other functions of its name:
      'pythonName', 'plan', 'kind', 'parameters', 'gives', 'operator',
      'selfPassed', 'inPlace', 'section', 'signatures' and
      'signatureKeys'.
    """
    function = self._planFunction()
    if isinstance(function, str):
      return function
    function['section'] = self._findSection(function)
    self._createSignatures(function)
    return function

  def _planFunction(self) -> Any:
    """
    Works out the function of one ritual: its name, its arguments and
    what it gives, in Python.

    Returns
    -------

    Union[Record, str]
      The reason, in words, when the ritual gets no function. Else the
      function, as 'ClassGenerator.getFunctions' gives it, with its
      section and signatures still to be decided.
    """
    viewer, plan = self.getViewer(), self.getPlan()
    kind, name = plan['kind'], plan['name']
    if kind == 'destructor':
      if viewer.getDeleteRitual() is None:
        return 'the destructor: Python never removes a C++ %s' % (
            viewer.getClassName(),)
      infoSpec = """the destructor: Python removes its C++ %s by it, and
      has no other use for it"""
      return ' '.join((infoSpec % viewer.getClassName()).split())
    operator = None  # type: Optional[Record]
    if name.startswith('operator'):
      operator = self._planOperator()
      if isinstance(operator, str):
        return operator
    if name.startswith('qt_'):
      return "one of Qt's own inner workings"
    static = kind != 'method'
    parameters = []  # type: List[Record]
    arguments = [*plan['arguments']]
    selfPassed = ''
    if operator is not None and operator['selfIndex'] is not None:
      #  Qt writes the operator as a function of no object, and hands it
      #  the object as an argument. In Python that argument is 'self'.
      taken = dict(arguments.pop(operator['selfIndex']), name='self')
      own = self._planParameter(taken, True)
      if isinstance(own, str):
        return own
      selfPassed = own['passed']
    sourceNames = self._findSourceNames()
    #  A name from Qt's source that the header gives another argument
    #  already is not taken: Python refuses two arguments of one name.
    headerNames = {argument['name'] for argument in arguments}
    while arguments:
      argument = arguments.pop(0)
      named = self._nameFromSource(argument, sourceNames)
      if named in headerNames:
        named = None
      if named is not None:
        argument = dict(argument, name=named)
      passing = argument['passing']
      following = arguments[0]['passing']['kind'] if arguments else ''
      if passing['kind'] == 'number address':
        if following == 'texts address':
          #  The texts a program was started with, and how many they
          #  are, are one argument in Python: a list of them.
          texts = arguments.pop(0)
          helper = 'CuteMixin' if static and kind != 'constructor' else (
              'self')
          infoSpec = """The texts the program was started with, as
          'sys.argv'. Passed on as Qt takes them: how many they are,
          and where the first one is."""
          parameters.append(dict(
              name=texts['name'], kind='texts', late=False,
              nullable=False, default=None, entry='list',
              annotation='list',
              passed='*%s._startTextsOf(%s)' % (helper, texts['name']),
              words=' '.join(infoSpec.split()),
          ))
          continue
      if passing['kind'] == 'chars' and arguments:
        size = arguments[0]
        named = self._nameFromSource(size, sourceNames)
        if named is not None:
          size = dict(size, name=named)
        if self._isSizeOf(size):
          #  Bytes and how many they are, as 'const char *data,
          #  qsizetype size', are one argument in Python: the bytes.
          arguments.pop(0)
          bytesName = argument['name']
          if keyword.iskeyword(bytesName):
            bytesName = '%s_' % bytesName
          infoSpec = """Passed on as Qt takes them: where the bytes
          begin, and how many there are."""
          parameters.append(dict(
              name=bytesName, kind='bytes', late=False, nullable=False,
              default=None, entry='bytes', annotation='bytes',
              passed='%s, len(%s)' % (bytesName, bytesName),
              words=' '.join(infoSpec.split()), key='bytes',
          ))
          continue
      parameter = self._planParameter(
          argument, static and kind != 'constructor')
      if isinstance(parameter, str):
        return parameter
      parameter['argument'] = argument
      parameters.append(parameter)
    if name in self.__keeping_names__ and kind != 'constructor':
      kept = self._keepHanded(parameters, static)
      if kept is not None:
        return kept
    changed = [p for p in parameters
               if p['kind'] in ('changed', 'held', 'filled')]
    if changed and kind == 'constructor':
      infoSpec = """takes a number, text or list to change, which a
      constructor cannot give back"""
      return ' '.join(infoSpec.split())
    gives = None  # type: Optional[Record]
    if kind != 'constructor':
      gives = self._planGiving(static)
      if isinstance(gives, str):
        return gives
    if changed and operator is not None:
      return 'an operator taking a number, text or list to change'
    pythonName = '__init__' if kind == 'constructor' else name
    if operator is not None:
      pythonName = operator['pythonName']
    if keyword.iskeyword(pythonName):
      pythonName = '%s_' % pythonName
    #  What Qt fills in, from the last argument backwards for as long as
    #  it can be said in Python.
    for parameter in reversed(parameters):
      if parameter.get('hidden'):
        continue
      argument = parameter.get('argument')
      if argument is None or argument['default'] is None:
        break
      default = viewer.getDefaultValue(argument, parameter).findPython()
      if default is None:
        break
      parameter['default'] = default
    shown = [p for p in parameters if not p.get('hidden')]
    for parameter in parameters:
      #  C++ lets nothing be given wherever an address is taken; a
      #  reference always names an object.
      if parameter['kind'] in (
          'address', 'chars', 'handle') and not parameter.get('reference'):
        place = shown.index(parameter) if parameter in shown else -1
        never = self.isNeverNone(plan, place, parameter)
        #  Of these events None is refused inside, where it is.
        parameter['needed'] = never and plan['name'] in QUIET_EVENTS
        parameter['neverNone'] = never and not parameter['needed']
        parameter['nullable'] = not parameter['neverNone']
        if never and parameter['kind'] == 'handle':
          #  Nor is it 0, which says the same as None.
          parameter['passed'] = re.sub(
              r'(_anAddress\(.*)\)$', r'\1, True)', parameter['passed'])
      elif (parameter['default'] or dict()).get('null'):
        #  Text Qt fills in as a null QString: None stands for it, and
        #  only where it is left out; no signature takes None for it.
        #  See 'DefaultValue.findPython'.
        parameter['nullable'] = True
        parameter['leftNull'] = True
    return dict(
        pythonName=pythonName, plan=plan, kind=kind,
        parameters=parameters, gives=gives, operator=operator,
        selfPassed=selfPassed, inPlace=plan.get('inPlace', False),
    )

  @staticmethod
  def isNeverNone(plan: Record, place: int, parameter: Record) -> bool:
    """
    Says whether an argument C++ takes by its address is never None, as Qt
    reads through it without a look: what 'never_none.txt' names, an event,
    and a QPainter. One that Qt itself fills in may be None as there (the
    ledger's P244).

    Parameters
    ----------

    plan : Record
      The plan of the ritual.

    place : int
      Which of the arguments a program hands over it is, from 0 on.

    parameter : Record
      What 'findFunction' knows of it so far.
    """
    if parameter['default'] is not None:
      return False
    symbol = re.sub('^ritual_(?:own_)?', '', plan.get('ritualName') or '')
    named = '%s::%s' % (plan.get('className', ''), plan['name'])
    if place in NEVER_NONE.get(symbol, NEVER_NONE.get(named, ())):
      return True
    if plan['name'] in TAKES_NO_EVENT or plan['name'] in QUIET_EVENTS:
      return False
    holder = (parameter.get('holder') or '').rpartition('.')[2]
    return holder == 'QPainter' or holder.endswith('Event')

  @staticmethod
  def _isSizeOf(argument: Record) -> bool:
    """Says whether an argument right after text as C has it is how
    many bytes that text is, by its name: 'size', 'len', 'length', or
    one ending in 'Size' or 'Length', as 'dataSize'. Any other number
    there, as the 'n' of 'tr(const char *s, const char *c, int n)', is
    an argument of its own."""
    if argument['passing']['kind'] != 'number':
      return False
    name = argument['name']
    if name in ('size', 'len', 'length'):
      return True
    return name.endswith(('Size', 'Length'))

  @classmethod
  def _isLengthOf(cls, argument: Record) -> bool:
    """Says whether an argument right after memory is how many bytes
    the memory holds, by its name: as '_isSizeOf' says it, or the most
    there may be, 'max' and one of those names, as the 'maxlen' of
    'QIODevice::readData(char *data, qint64 maxlen)'."""
    if cls._isSizeOf(argument):
      return True
    if argument['passing']['kind'] != 'number':
      return False
    name = argument['name']
    return name[:3] == 'max' and name[3:].lower() in (
        'len', 'size', 'length')

  @staticmethod
  def _keepHanded(parameters: List[Record], static: bool) -> Optional[str]:
    """
    Has the bytes and the text a function of Qt keeps the address of,
    as 'QByteArray::setRawData', live as long as the cute object: each
    call adds them to the object's '__kept_raw_data__', never removed,
    as a copy of the C++ object may still read them. A function of no
    object, as 'QByteArray::fromRawData', hands Qt the caller's own
    bytes, which the caller keeps as long as what Qt made of them
    lives, as in C++.

    Returns
    -------

    Optional[str]
      The reason, in words, when the function cannot be written: one of
      no object that keeps the address of text, whose bytes Python makes
      for the call alone. Else None.
    """
    for parameter in parameters:
      kind, name = parameter['kind'], parameter['name']
      if kind not in ('chars', 'bytes'):
        continue
      if static and kind == 'chars':
        infoSpec = """keeps the address of text, whose bytes Python
        makes for the call alone and frees after it"""
        return ' '.join(infoSpec.split())
      if static:
        infoSpec = """%s Qt keeps where they begin, not a copy: keep the
        bytes as long as what Qt made of them lives, as in C++."""
        parameter['words'] = ' '.join(
            (infoSpec % parameter['words']).split())
        continue
      made = 'self._bytesOf(%s)' % name if kind == 'chars' else name
      #  'CuteMixin._createUglySide' sets '__kept_bytes__' when the
      #  object is first used, which may be in this very call.
      parameter['memory'] = (
          "self.__kept_raw_data__ = (*self.__dict__.get("
          "'__kept_raw_data__', ()), %s)" % made)
      if kind == 'chars':
        parameter['passed'] = '%s[-1]' % name
      else:
        parameter['passed'] = '%s[-1], len(%s[-1])' % (name, name)
      infoSpec = """%s Qt keeps where they begin, not a copy: this
      object keeps the bytes for as long as it lives."""
      parameter['words'] = ' '.join(
          (infoSpec % parameter['words']).split())
    return None

  @classmethod
  def findHandedWords(
      cls,
      function: Record,
  ) -> Tuple[str, List[Tuple[str, str, int]]]:
    """
    Says how the function a class of a program writes in the place of
    Qt's is handed what Qt hands it, where that is memory or a number
    Qt takes back, so that it has the shape of this cute function of
    the same name: the same arguments in the same order, giving what
    this one gives. The words are those of '__virtual_functions__'; see
    'CuteMixin._turnHanded'.

    - 'memory': raw memory, as 'void *message', a thing of the system,
      as 'wl_surface *', or the address of a function: Python is handed
      its address, a whole number, as this function takes one. Where
      Qt's function gives one, as 'void *getResource()', Python gives an
      address back. Not the address of text, an enum, a list or a map,
      which this function takes as a number where it is to take what
      lies there; see '_isHandedOtherwise'.
    - 'chars': text as C has it alone, 'const char *': a 'str', as this
      function takes one.
    - 'bytes': memory Qt hands to be read with its length right after
      it, as 'const char *data, qint64 len', or 'const void *data,
      quint32 size': 'bytes' of that length. Where this function took
      the two as one argument, 'writeData(data)', the length is
      'length', no argument; else it stays an argument of its own.
    - 'buffer': memory Qt lends to be filled with its length right after
      it, as 'char *data, qint64 maxlen': a memoryview of that length,
      the length an argument of its own, as this function takes it.
    - 'number given back': a number Qt takes back through its address,
      as 'qintptr *result', which this function takes no argument for
      and gives back after its result.

    Memory goes with the length after it where it is memory of bytes or
    of no type, and the length is named as one; see '_isLengthOf'.

    Parameters
    ----------

    function : Record
      The function, as 'findFunction' gives it.

    Returns
    -------

    Tuple[str, List[Tuple[str, str, int]]]
      The word of what Qt's function gives, and, for each argument of
      Qt's function in order: its word; its third place in the table,
      which for 'bytes' and 'buffer' is the place of the length among
      the arguments, as '1', else ''; and the place of the parameter of
      this function it is handed in, among all of them. The word is ''
      where the type alone says how it is handed, as for an object, a
      number or text; see 'ClassGenerator.findHandedWhere'.
    """
    parameters = function['parameters']
    words = []  # type: List[Tuple[str, str, int]]
    for place, parameter in enumerate(parameters):
      kind = parameter['kind']
      following = parameters[place + 1:place + 2]
      length = bool(following) and following[0].get('argument') is not None
      length = length and cls._isLengthOf(following[0]['argument'])
      lengthPlace = '%d' % (len(words) + 1)
      if kind == 'bytes':
        #  Qt's two arguments, taken as one.
        words.append(('bytes', lengthPlace, place))
        words.append(('length', '', place))
      elif kind == 'texts':
        #  How many texts, and the texts: two arguments of Qt.
        words.extend((('', '', place), ('', '', place)))
      elif kind == 'chars':
        word = ('bytes', lengthPlace) if length else ('chars', '')
        words.append((*word, place))
      elif kind == 'memory' and parameter.get('otherwise'):
        words.append(('', '', place))
      elif kind == 'memory':
        ofBytes = parameter['held'] in cls.__byte_types__
        if length and ofBytes:
          word = 'bytes' if parameter['readOnly'] else 'buffer'
          words.append((word, lengthPlace, place))
        else:
          words.append(('memory', '', place))
      elif kind == 'handle' and not parameter.get('otherwise'):
        words.append(('memory', '', place))
      elif kind == 'changed' and parameter.get('hidden'):
        words.append(('number given back', '', place))
      else:
        words.append(('', '', place))
    gives = function['gives'] or dict()
    return ('memory' if gives.get('kind') == 'handle' else ''), words

  def _findSourceNames(self) -> Optional[List[Optional[str]]]:
    """
    Gives the names Qt's own source gives the arguments of the function
    where its header leaves one unnamed, which the plan then calls
    'a0', 'a1' and so on; or None. The definitions of the function in
    the '.cpp' files of its part that take as many arguments are read,
    or, for a function the class never defines, as a pure virtual one,
    those of the classes that write it anew. A place gets the name the
    definitions that name it give, when they all give the same; else,
    or when none names it, None.
    """
    plan = self.getPlan()
    arguments = plan['arguments']
    if not any(a['name'] == 'a%d' % i for i, a in enumerate(arguments)):
      return None
    viewer = self.getViewer()
    source = viewer.getDependencyTree().getSourceReader()
    if source is None:
      return None
    className = viewer.getClassName()
    name = plan['name']
    if plan['kind'] == 'constructor':
      name = className.split('::')[-1]
    found = source.findDefinitions(
        viewer.getPartName(), '%s::%s' % (className, name))
    if not found and plan['kind'] != 'constructor':
      #  A function declared and never defined, as one each class built
      #  on this one writes itself: those classes name its arguments.
      found = source.findDefinitionsNamed(viewer.getPartName(), name)
    #  For each place, the names the definitions give it.
    given = [set() for _ in arguments]  # type: List[set]
    for definition in found:
      if len(definition['arguments']) != len(arguments):
        continue
      for place, written in enumerate(definition['arguments']):
        name = self._readArgumentName(written)
        if name is not None:
          given[place].add(name)
    names = [next(iter(one)) if len(one) == 1 else None for one in given]
    return names if any(names) else None

  @staticmethod
  def _readArgumentName(written: str) -> Optional[str]:
    """Gives the name an argument written in a definition has, as 'mode'
    of 'MoveMode mode = MoveAnchor', or None when it has none."""
    depth, cut = 0, len(written)
    for index, character in enumerate(written):
      if character in '<([{':
        depth += 1
      elif character in '>)]}':
        depth -= 1
      elif character == '=' and depth == 0:
        cut = index
        break
    text = re.sub(r'\[[^\]]*\]\s*$', '', written[:cut].strip()).strip()
    found = re.search(r'([A-Za-z_]\w*)$', text)
    if found is None:
      return None
    head = text[:found.start()].strip()
    if not head or found.group(1) in FunctionPlan.__type_words__:
      return None
    return found.group(1)

  @staticmethod
  def _nameFromSource(argument: Record,
                      sourceNames: Optional[List[Optional[str]]]
                      ) -> Optional[str]:
    """Gives the name from Qt's source for an argument the header left
    unnamed, or None to keep the name it has."""
    if not sourceNames:
      return None
    name = argument['name']
    if not re.fullmatch(r'a\d+', name):
      return None
    index = int(name[1:])
    if index >= len(sourceNames) or sourceNames[index] is None:
      return None
    named = sourceNames[index]
    others = [n for i, n in enumerate(sourceNames) if i != index]
    return None if named in others else named

  def _planParameter(self, argument: Record, static: bool) -> Any:
    """
    Says how one argument of a Qt function looks in Python.

    Parameters
    ----------

    argument : Record
      The argument as the plan of the ritual has it.

    static : bool
      Whether the function is called on no object, so that it has no
      'self' to reach a helper through.

    Returns
    -------

    Union[Record, str]
      The reason, in words, when the function cannot be written for
      this argument. Else a record: 'name', 'kind', 'entry' (what
      stands for it in a signature), 'annotation', 'passed' (what the
      ritual is handed), 'words' (what its docstring says) and 'late'.
    """
    viewer = self.getViewer()
    passing, name = argument['passing'], argument['name']
    if keyword.iskeyword(name):
      name = '%s_' % name
    kind = passing['kind']
    helper = 'CuteMixin' if static else 'self'
    record = dict(
        name=name, kind=kind, late=False, nullable=False, default=None,
    )
    if kind == 'number':
      number = passing['className']
      if number == 'char':
        infoSpec = """A single letter, a 'str' of one letter, passed on
        as the one byte C has for it. Other text is refused with
        ValueError."""
        return dict(
            record, kind='letter', entry='str', annotation='str',
            passed="%s.encode('latin-1')" % name,
            words=' '.join(infoSpec.split()),
        )
      annotation = PYTHON_NUMBERS.get(number, 'int')
      return dict(
          record, entry=annotation, annotation=annotation, passed=name,
          words='Passed on as it is.',
      )
    if kind in ('text', 'view'):
      words = 'Passed on as it is: a QString is made of it for the call.'
      return dict(
          record, kind='text', entry='str', annotation='str',
          passed=name, words=words,
      )
    if kind == 'chars':
      return dict(
          record, entry='str', annotation='str',
          passed='%s._bytesOf(%s)' % (helper, name),
          words='Passed on as the bytes of the text.',
      )
    if kind in ('enum', 'flags'):
      plain = argument['plain']
      if kind == 'flags':
        enumName = passing['className'][len('QFlags<'):-1]
      else:
        enumName = plain
      found = viewer.getCuteName(enumName).findEnumEntry(kind == 'flags')
      if found is None:
        infoSpec = """names the enum '%s', whose class cannot be named
        here"""
        return ' '.join((infoSpec % enumName).split())
      if found['owner']:
        viewer._note('classes', found['owner'])
      return dict(
          record, entry=found['entry'], annotation=found['shown'],
          passed='%s.value' % name, words='Passed on as its number.',
          enumGenerator=found['generator'], key='enum %s' % enumName,
      )
    if kind == 'duration':
      annotation = 'float' if passing['word'] == 'double' else 'int'
      infoSpec = """A span of time, as the number of its steps, each
      step as long as Qt's '%s' says. Passed on as it is."""
      return dict(
          record, entry=annotation, annotation=annotation, passed=name,
          words=' '.join((infoSpec % passing['className']).split()),
      )
    if kind in ('raw address', 'function address'):
      return self._planRawAddress(argument, record, helper)
    if kind == 'path':
      viewer._note('top', 'os')
      infoSpec = """A path, a str or any os.PathLike, as a
      'pathlib.Path': passed on as its text, of which the path of C++
      is made for the call."""
      return dict(
          record, entry='object', annotation='str',
          passed='os.fsdecode(%s)' % name, key='object',
          words=' '.join(infoSpec.split()),
      )
    if kind == 'optional':
      return self._planOptional(argument, record, helper)
    if kind == 'smart':
      return self._planSmart(passing, record, helper)
    if kind == 'map':
      found = viewer._findMap(passing['mapped'])
      if isinstance(found, str):
        return 'names %s' % found
      infoSpec = """Passed on as a map of Qt: Qt reads the C++ map,
      which stays Python's own. A dict of Python is made into one
      first, and refused when a key or a value does not fit."""
      return dict(
          record, entry=found['entry'], annotation=found['name'],
          passed='%s._valueOf(%s)' % (helper, name),
          words=' '.join(infoSpec.split()), late=found['late'],
          lateName=found['lateName'], className=found['className'],
          bring=found['bring'], hint=found['hint'],
          holder=found['holder'], key='map %s' % found['entry'],
      )
    if kind == 'list':
      found = viewer._findList(passing['listed'])
      if isinstance(found, str):
        return 'names %s' % found
      infoSpec = """Passed on as a list of Qt: Qt reads the C++ list,
      which stays Python's own. A list or tuple of Python is made into
      one first, and refused when an element does not fit."""
      key = self._keyOfList(passing['listed'], found)
      if passing['listed'].get('container') == 'QSet':
        infoSpec = """Passed on as a set of Qt: Qt reads the C++ set,
        which stays Python's own. A set, frozenset, list or tuple of
        Python is made into one first, and refused when an element does
        not fit."""
        key = 'set %s' % found['className']
      return dict(
          record, entry=found['entry'], annotation=found['name'],
          passed='%s._valueOf(%s)' % (helper, name),
          words=' '.join(infoSpec.split()), late=found['late'],
          lateName=found['lateName'], className=found['className'],
          bring=found['bring'], hint=found['hint'],
          holder=found['holder'], key=key,
      )
    if kind in ('address', 'value'):
      if kind == 'address':
        pointed = argument['plain'][:-2]
        if '*' in pointed:
          #  An address of addresses, as 'GLvoid *const *'.
          return self._planRawAddress(argument, record, helper)
        readOnly = pointed.startswith('const ')
        if readOnly:
          pointed = pointed[6:]
        numbers = self._planNumbers(record, pointed, readOnly, helper)
        if numbers is not None:
          return numbers
      else:
        pointed = passing['className']
      found = viewer.getCuteName(pointed).findClassEntry()
      if isinstance(found, str):
        return found
      if found is None and kind == 'address':
        #  An address of something no cute class stands for, as a
        #  'struct wl_resource *' of Wayland: an address as a number.
        return dict(self._planHandle(record, pointed, helper),
                    otherwise=self._isHandedOtherwise(pointed))
      if found is None:
        return "names '%s', which has no cute class yet" % pointed
      #  A class other classes are built on beside another is named, so
      #  that the address is that of its part of the object.
      isPart = viewer._isCute(pointed) and (
          viewer._keyOf(pointed) in viewer._getPartNames())
      part = ", '%s'" % pointed if isPart else ''
      if kind == 'address':
        passed = '%s._addressOf(%s%s)' % (helper, name, part)
        words = 'Passed on as the address of its C++ object.'
      else:
        passed = '%s._valueOf(%s%s)' % (helper, name, part)
        infoSpec = """Passed on as a value: Qt reads the C++ %s, which
        stays Python's own."""
        words = ' '.join((infoSpec % pointed).split())
      return dict(
          record, entry=found['entry'], annotation=found['name'],
          passed=passed, words=words, late=found['late'],
          className=pointed, bring=found['bring'], hint=found['hint'],
          holder=found['holder'], key='class %s' % pointed,
      )
    if kind == 'number address':
      return self._planChanged(argument, record, helper)
    if kind == 'reference':
      return self._planReference(argument, record, helper)
    return self._findHeldReason(passing, 'takes')

  def _planNumbers(
      self,
      record: Record,
      pointed: str,
      readOnly: bool,
      helper: str,
  ) -> Any:
    """
    Says how the address of numbers, or of memory of no type, looks in
    Python, as 'const GLfloat *values' of 'QOpenGLFunctions' or 'const
    void *data': memory, see '_planMemory'. A list of numbers is made
    into numbers as C has them where their size is the same on every
    system, and text is taken where the numbers are letters. None for
    the address of anything but numbers or 'void'.
    """
    viewer = self.getViewer()
    generator = viewer.getRitualGenerator()
    number = generator._followAliases(pointed.strip())
    if number == 'void':
      return self._planMemory(record, '', readOnly, helper, number)
    if number not in NumberExpert.getNumberTypes():
      return None
    word = NumberExpert.findNumberWord(pointed.strip(), number)
    if word == 'char':
      return self._planMemory(record, 'c_char', readOnly, helper, number)
    return self._planMemory(
        record, CTYPES_NUMBERS.get(word, ''), readOnly, helper, number)

  def _planMemory(
      self,
      record: Record,
      maker: str,
      readOnly: bool,
      helper: str,
      held: str,
  ) -> Record:
    """
    Says how an address of memory Qt reads or writes looks in Python,
    as 'const void *data' or 'GLint *params': any object holding memory
    by the buffer protocol, as bytes, a bytearray, a memoryview, an
    array.array or an array of numpy. The memory is not copied where it
    can be written, and Qt is handed where it begins. Memory Qt writes
    has to be writable, and as large as Qt needs: Python cannot know
    how much Qt writes, so the caller sizes it. An int is an address
    passed on as it is, and None no address. 'CuteMixin._memoryOf'
    does the work, and keeps what it made for the call.

    Parameters
    ----------

    maker : str
      The 'ctypes' number of the numbers there, as 'c_float', by which
      a list or tuple of numbers is made into numbers as C has them; ''
      where no list is taken, as for 'void' and for numbers of another
      size on each system. 'c_char' takes text too, and 'c_char_p' a
      list of texts.

    held : str
      What lies there, as the compiler writes it: 'void', a number, as
      'unsigned char', or 'address' for addresses. The record keeps it,
      and whether Qt only reads there, 'readOnly', for
      'findHandedWords'.
    """
    name = record['name']
    if maker:
      self.getViewer()._note('top', 'ctypes')
    words = []  # type: List[str]
    if readOnly:
      words.append("""Memory Qt reads: any object with the buffer
      protocol, as bytes, a bytearray, a memoryview or an array.array.
      Qt is handed where it begins and reads as much as it needs, as in
      C++.""")
    else:
      words.append("""Memory Qt writes: a writable object with the
      buffer protocol, as a bytearray, a writable memoryview or an
      array.array, as large as Qt needs: Python cannot know how much Qt
      writes there. Qt is handed where it begins.""")
    if maker == 'c_char' and readOnly:
      words.append("""A str is passed on as its bytes in UTF-8, with a
      zero byte after them.""")
    elif maker == 'c_char_p':
      words.append("""A list or tuple of texts, each a str or bytes, is
      passed on as the addresses of the texts, each ending in a zero
      byte.""")
    elif maker and readOnly:
      words.append("""A list or tuple of numbers is made into numbers as
      C has them for the call.""")
    words.append("""An int is taken as an address and passed on as it
    is, and None as no address.""")
    made = 'ctypes.%s' % maker if maker else 'None'
    return dict(
        record, kind='memory', entry='object', annotation='object',
        passed='%s[0]' % name, key='object',
        memory='%s._memoryOf(%s, %s, %s)' % (
            helper, name, made, 'False' if readOnly else 'True'),
        words=' '.join(' '.join(words).split()), held=held,
        readOnly=readOnly,
    )

  def _planOptional(
      self,
      argument: Record,
      record: Record,
      helper: str,
  ) -> Any:
    """
    Says how a value that may be there or not looks in Python, as the
    'std::optional<QFile::Permissions>' of 'QDir::mkdir': the value,
    as the type inside would look alone, or None for none. A value of a
    class is passed on by its address; a number, an enum or flags as
    the address of its number as 'OptionalExpert' has it, made for the
    call by 'CuteMixin._memoryOf'.
    """
    passing, name = argument['passing'], record['name']
    inner = passing['inner']
    planned = self._planParameter(dict(
        argument, passing=inner, plain=inner['plain'],
        written=inner['written']), helper == 'CuteMixin')
    if isinstance(planned, str):
      return planned
    planned = dict(planned, kind='optional', nullable=True)
    if inner['kind'] == 'value':
      planned['passed'] = 'None if %s is None else %s' % (
          name, planned['passed'])
      return planned
    maker = dict(
        double='c_double', bool='c_bool', **{
            'unsigned long long': 'c_ulonglong', 'long long': 'c_longlong',
        })[passing['held']]
    self.getViewer()._note('top', 'ctypes')
    number = name if inner['kind'] == 'number' else '%s.value' % name
    planned['passed'] = '%s[0]' % name
    planned['memory'] = '%s._memoryOf(None if %s is None else [%s], %s)' % (
        helper, name, number, 'ctypes.%s' % maker)
    return planned

  def _planSmart(self, passing: Record, record: Record, helper: str) -> Any:
    """
    Says how a smart pointer to an object of a cute class looks in
    Python, as 'QSharedPointer<QFileDialogOptions>': the cute object
    itself, or None for none; see 'SmartPointerExpert'. A shared or weak
    one is passed on as the copy of the pointer the object holds,
    'CuteMixin._sharedOf'; a unique one hands the object over to Qt, as
    an address does, 'CuteMixin._addressOf'; a guarded one is passed on
    as the address.
    """
    viewer = self.getViewer()
    inner, how, name = passing['inner'], passing['how'], record['name']
    found = viewer.getCuteName(inner).findClassEntry()
    if isinstance(found, str):
      return found
    if found is None:
      return "names '%s', which has no cute class yet" % inner
    if how in ('shared', 'weak'):
      passed = '%s._sharedOf(%s, %r, %r)' % (
          helper, name, viewer.getPartName(), passing['tag'])
      infoSpec = """Passed on as a %s Qt shares the object by: the one
      the object holds, or, for an object Python owned alone, a first
      one, which takes the object over."""
      words = infoSpec % passing['className']
    elif how == 'unique':
      passed = '%s._addressOf(%s)' % (helper, name)
      infoSpec = """Handed over to Qt, which owns the object from here
      on, as a %s<%s> of C++; Python must have owned it alone."""
      words = infoSpec % (passing['template'], inner)
    else:
      passed = '%s._addressOf(%s)' % (helper, name)
      words = 'Passed on as the address of its C++ object.'
    return dict(
        record, entry=found['entry'], annotation=found['name'],
        passed=passed, words=' '.join(words.split()), late=found['late'],
        className=inner, bring=found['bring'], hint=found['hint'],
        holder=found['holder'], key='class %s' % inner, nullable=True,
    )

  def _planGivenSmart(self, giving: Record) -> Any:
    """
    Says how a smart pointer Qt gives looks in Python: the cute object
    it points at, or None for none. Of a shared or weak one, the object
    holds the copy of the pointer the ritual made, so Qt keeps it as
    long as Python does, 'CuteMixin._cuteShared'; the object of a
    unique one given by value is Python's, 'CuteMixin._cuteTaken'; any
    other is Qt's, 'CuteMixin._cuteAt'.
    """
    viewer = self.getViewer()
    inner, how = giving['inner'], giving['how']
    found = viewer.getCuteName(inner).findClassEntry()
    if isinstance(found, str):
      return found.replace('names', 'gives', 1)
    if found is None:
      return "gives '%s', which has no cute class yet" % inner
    viewer._note('typing', 'Optional')
    if how in ('shared', 'weak'):
      maker = '_cuteShared'
      making = (viewer.getPartName(), giving['tag'])
      infoSpec = """The cute object the %s Qt gave back points at, which
      holds a copy of it, so the object lives as long as Python holds
      it; None when it points at none."""
      words = infoSpec % giving['className']
    elif how == 'unique' and not giving['reference']:
      maker, making = '_cuteTaken', ()
      words = """The object Qt gave out of its %s<%s>, which Python owns
      from here on; None when there was none."""
      words = words % (giving['template'], inner)
    else:
      maker, making = '_cuteAt', ()
      words = """The cute object standing for the object Qt points at,
      which stays Qt's; None when it points at none."""
    return dict(
        kind='smart', annotation='Optional[%s]' % found['name'],
        name=found['name'], words=' '.join(words.split()),
        late=found['late'], bring=found['bring'], hint=found['hint'],
        holder=found['holder'], maker=maker, making=making,
    )

  def _isHandedOtherwise(self, pointed: str) -> bool:
    """
    Says whether the address of a type is that of one Python hands over
    as something else than memory: text, an enum, a list, a set or a
    map, as the 'QString *errorString' or the 'QGeoServiceProvider::Error
    *error' Qt writes into, or the 'QStringList *errors' it fills. This
    function takes such an address as a number; the function a class of
    a program writes in the place of Qt's is not handed one, so it is
    left out until this one takes the address as what lies there; see
    'findHandedWords'.
    """
    generator = self.getViewer().getRitualGenerator()
    plain = generator._followAliases(pointed.strip())
    if plain in (ValueExpert.getTextName(), *ValueExpert.getViewNames()):
      return True
    if plain in generator._getTypeTables()['enums']:
      return True
    if generator._findListSpecialization(plain) is not None:
      return True
    return generator._findMapSpecialization(plain) is not None

  @staticmethod
  def _planHandle(record: Record, pointed: str, helper: str) -> Record:
    """
    Says how an address of something no cute class stands for looks in
    Python, as 'struct wl_resource *', OpenGL's 'GLsync' or the address
    of a function: a number, passed on as it is, or None for no
    address. What lies there is for whoever got the address to know. A
    number that is no address is refused by 'CuteMixin._anAddress', but
    not where OpenGL takes places in a buffer in this way, as 'const
    GLvoid *indices', nor for its 'GLsync'.
    """
    infoSpec = """The address of a '%s', which no cute class stands
    for, as a number: an int, passed on as it is."""
    passed = record['name']
    if re.search(r'\bGLvoid\b|__GLsync\b|\bGLsync\b', pointed) is None:
      passed = '%s._anAddress(%s)' % (helper, passed)
    return dict(
        record, kind='handle', entry='int', annotation='int',
        passed=passed, nullable=True, key='int',
        words=' '.join((infoSpec % pointed.strip()).split()),
    )

  def _planRawAddress(
      self,
      argument: Record,
      record: Record,
      helper: str,
  ) -> Any:
    """
    Says how an address 'RawAddressExpert' or 'FunctionAddressExpert'
    passes looks in Python. An address that may not change itself, as
    'const QOpenGLPixelTransferOptions *const', is an address as any
    other. A thing of the system that is an address by its name, as
    'GLsync', and the address of a function, are numbers; see
    '_planHandle'. An address of addresses, as 'void **' or 'const
    GLchar *const *', is memory holding addresses, see '_planMemory':
    a list or tuple of texts is taken for addresses of letters, and of
    numbers for any other.
    """
    plain = argument['plain'].strip()
    if argument['passing']['kind'] == 'function address':
      return self._planHandle(record, plain, helper)
    if not plain.endswith('*') and not plain.endswith('const'):
      return self._planHandle(record, plain, helper)
    bare = re.sub(r'\*\s*const$', '*', plain).strip()
    if bare.count('*') == 1:
      plainArgument = dict(argument, plain=bare)
      return self._planParameter(
          dict(plainArgument, passing=dict(
              argument['passing'], kind='address')),
          helper == 'CuteMixin')
    inner = bare[:-1].strip()
    readOnly = inner.endswith('const')
    if readOnly:
      inner = inner[:-5].strip()
    pointed = inner[:-1].strip() if inner.endswith('*') else ''
    if pointed.startswith('const '):
      pointed = pointed[6:]
    generator = self.getViewer().getRitualGenerator()
    letters = generator._followAliases(pointed) == 'char'
    maker = 'c_char_p' if letters and readOnly else 'c_void_p'
    planned = self._planMemory(record, maker, readOnly, helper, 'address')
    #  What lies at the address may be no address at all, as the list of
    #  'QList<QWidget *> *', whose '*' inside made it look like one.
    held = bare[:-1].strip()
    if held.endswith('const'):
      held = held[:-5].strip()
    return dict(planned, otherwise=self._isHandedOtherwise(held))

  def _planChanged(
      self,
      argument: Record,
      record: Record,
      helper: str,
  ) -> Any:
    """
    Says how a number Qt may change looks in Python. The address of
    one, as 'int *x', is how Qt gives more than one thing back: Python
    takes nothing for it, and the number Qt wrote there is given back
    after the result. A reference to one, as 'int &pos', is a number Qt
    reads and may change: Python takes it, and gives it back as Qt left
    it. Either way the number lives in a 'ctypes' number of its own for
    the call, whose address the ritual is handed. An address where Qt
    reads or writes more than one number, as the 'GLint *params' of
    'glGetIntegerv', is memory the caller sizes; see
    '_isNumbersWritten' and '_planMemory'.
    """
    passing, name = argument['passing'], record['name']
    number = passing['className']
    held = argument['written'].strip()[:-1].strip()
    if held.startswith('const '):
      held = held[6:]
    if passing['pointed'] and self._isNumbersWritten(argument['name']):
      numbers = self._planNumbers(record, held, False, helper)
      if numbers is None:
        infoSpec = """writes numbers at the address of '%s', which is
        no number"""
        return ' '.join((infoSpec % held).split())
      return numbers
    word = NumberExpert.findNumberWord(held, number)
    maker = CTYPES_NUMBERS.get(word)
    if maker is None:
      infoSpec = """takes a number to change, '%s', whose size is not the
      same on every system"""
      return ' '.join((infoSpec % held).split())
    annotation = PYTHON_NUMBERS.get(number, 'int')
    pointed = passing['pointed']
    if pointed:
      infoSpec = """Not taken: Qt writes a number at its address, which
      is given back after the result."""
    else:
      infoSpec = """Qt reads it and may change it: the number as Qt left
      it is given back after the result."""
    return dict(
        record, kind='changed', entry=annotation, annotation=annotation,
        passed='ctypes.addressof(%s)' % name, hidden=pointed,
        maker='ctypes.%s' % maker, words=' '.join(infoSpec.split()),
    )

  def _isNumbersWritten(self, name: str) -> bool:
    """
    Says whether the address of numbers that Qt may change, named
    'name', is where Qt reads or writes more than one number, as the
    'GLint *params' of 'glGetIntegerv' or the 'float *values' of
    'QMatrix4x4::copyDataTo', and not one number it gives back. A
    function of OpenGL writes as many numbers as the call asks for at
    any such address but those named in '__one_number_names__'.
    Elsewhere the names in '__numbers_names__' are such addresses.
    """
    if not isinstance(name, str):
      raise TypeException('name', name, str)
    if re.match(r'gl[A-Z]', self.getPlan()['name']):
      return name not in self.__one_number_names__
    return name in self.__numbers_names__

  def _planReference(self, argument: Record, record: Record,
                     helper: str) -> Any:
    """
    Says how an object Qt takes by a reference it may change, as
    'QDataStream &stream', looks in Python. Qt reads and changes the
    C++ object of the cute object itself, so the change is seen in
    Python: the ritual is handed its address. Text, 'QString &', has no
    object in Python that could change: it is taken as a 'str', made a
    QString for the call, and given back as Qt left it, after the
    result.
    """
    viewer, name = self.getViewer(), record['name']
    pointed = argument['plain'].strip()[:-1].strip()
    if pointed.startswith('const '):
      pointed = pointed[6:]
    if pointed == ValueExpert.getTextName():
      infoSpec = """Qt reads the text and may change it: the text as Qt
      left it is given back after the result."""
      return dict(
          record, kind='held', entry='str', annotation='str',
          passed=name, hidden=False, words=' '.join(infoSpec.split()),
      )
    filled = self._planFilled(pointed, record, helper)
    if filled is not None:
      return filled
    found = viewer.getCuteName(pointed).findClassEntry()
    if isinstance(found, str):
      return found
    if found is None:
      return "names '%s', which has no cute class yet" % pointed
    isPart = viewer._isCute(pointed) and (
        viewer._keyOf(pointed) in viewer._getPartNames())
    part = ", '%s'" % pointed if isPart else ''
    #  'swap' exchanges what two C++ objects hold and keeps neither: the
    #  other stays Python's own, which removes it when it is let go of
    #  (the ledger's P109, his word of 2026-12-20).
    helping = '_addressOf'
    if self.getPlan()['name'] == 'swap':
      helping = '_valueOf'
    infoSpec = """Passed on as the address of its C++ object, which Qt
    reads and may change: the change is seen in the object."""
    return dict(
        record, kind='address', entry=found['entry'],
        annotation=found['name'],
        passed='%s.%s(%s%s)' % (helper, helping, name, part),
        words=' '.join(infoSpec.split()), late=found['late'],
        className=pointed, bring=found['bring'], hint=found['hint'],
        holder=found['holder'], key='class %s' % pointed, reference=True,
    )

  def _planFilled(self, pointed: str, record: Record,
                  helper: str) -> Any:
    """
    Says how a list, set or map Qt takes by a reference it may change,
    as 'QStringList &result', looks in Python: the cute list, whose C++
    list Qt reads and changes, given back after the result as Qt left
    it. A list of Python given in its place is made a cute list of the
    kind for the call, so what Qt put in it is given back all the same.
    None for a type that is no list, set or map.
    """
    viewer = self.getViewer()
    rituals = viewer.getRitualGenerator()
    listed = rituals._findListSpecialization(pointed)
    mapped = None if listed else rituals._findMapSpecialization(pointed)
    if listed is None and mapped is None:
      return None
    if listed is not None:
      found = viewer._findList(listed)
    else:
      found = viewer._findMap(mapped)
    if isinstance(found, str):
      return 'names %s' % found
    infoSpec = """Passed on as the address of its C++ list, which Qt
    reads and may change: the list as Qt left it is given back after the
    result."""
    return dict(
        record, kind='filled', entry=found['entry'],
        annotation=found['name'], passed='%s._valueOf(%s)' % (
            helper, record['name']),
        words=' '.join(infoSpec.split()), late=found['late'],
        lateName=found['lateName'], className=found['className'],
        bring=found['bring'], hint=found['hint'], holder=found['holder'],
        key=('list %s' % found['className'] if listed is None
             else self._keyOfList(listed, found)),
    )

  @staticmethod
  def _keyOfList(listed: Record, found: Record) -> str:
    """Gives what a signature takes in the place of a list goes by, as
    'list QUrl', so two overloads taking lists of two specializations
    are told apart: 'list list QBarDataItem' for a list of lists."""
    key = 'list %s' % found['className']
    while listed['crossing'] == 'list':
      key = 'list %s' % key
      listed = listed['inner']
    return key

  def _planGiving(self, static: bool, giving: Optional[Record] = None
                  ) -> Any:
    """
    Says how what a Qt function gives looks in Python: what the plan
    gives, or 'giving' where it is given, as the type inside a
    'std::optional'.

    Returns
    -------

    Union[Record, str]
      The reason, in words, when the function cannot be written for
      what it gives. Else a record: 'kind', 'annotation', 'words'
      (what the docstring says under 'Returns', or ''), and for a class
      'name' and 'late'.
    """
    viewer, plan = self.getViewer(), self.getPlan()
    giving = plan['giving'] if giving is None else giving
    kind = giving['kind']
    if kind == 'nothing':
      return dict(kind=kind, annotation='None', words='')
    if kind == 'number':
      annotation = PYTHON_NUMBERS.get(giving['className'], 'int')
      if giving['className'] == 'char':
        words = 'The letter Qt gave back, of the one byte C has for it.'
        return dict(kind='letter', annotation='str', words=words)
      return dict(kind=kind, annotation=annotation, words='')
    if kind == 'duration':
      annotation = 'float' if giving['word'] == 'double' else 'int'
      infoSpec = """The span of time Qt gave back, as the number of its
      steps, each step as long as Qt's '%s' says."""
      return dict(kind='number', annotation=annotation, words=' '.join(
          (infoSpec % giving['className']).split()))
    if kind in ('raw address', 'function address'):
      return self._planGivenHandle(
          viewer.getRitualGenerator()._followAliases(giving['written']))
    if kind == 'path':
      return dict(kind='text', annotation='str',
                  words='The path Qt gave back, as its text.')
    if kind == 'optional':
      return self._planGivenOptional(static, giving)
    if kind in ('text', 'view'):
      words = 'The text Qt gave back.'
      return dict(kind='text', annotation='str', words=words)
    if kind == 'chars':
      viewer._note('typing', 'Optional')
      words = 'The text Qt gave back. None when Qt gave back no text.'
      return dict(kind=kind, annotation='Optional[str]', words=words)
    if kind in ('enum', 'flags'):
      written = RitualGenerator._stripReadOnly(giving['written'])
      tables = viewer.getRitualGenerator()._getTypeTables()
      plain = viewer.getRitualGenerator()._followAliases(written)
      if kind == 'flags':
        enumName = giving['className'][len('QFlags<'):-1]
      else:
        enumName = plain if plain in tables['enums'] else written
      found = viewer.getCuteName(enumName).findEnumEntry(kind == 'flags')
      if found is None:
        infoSpec = """gives the enum '%s', whose class cannot be named
        here"""
        return ' '.join((infoSpec % enumName).split())
      if found['owner']:
        viewer._note('classes', found['owner'])
      if kind == 'enum':
        infoSpec = """The member standing for the number Qt gave back.
        For a number Qt gives no name it is the member without a name
        that '%s(number)' gives."""
        words = ' '.join((infoSpec % found['shown']).split())
      else:
        words = 'The value standing for the combination Qt gave back.'
      maker = found['entry']
      if found.get('own'):
        #  An enum of this class, and the name Qt has for the
        #  combinations of a flags enum of it, are bound in the body of
        #  the class alone, so a function reaches them through the class.
        maker = '%s.%s' % (viewer.getLocalName(), maker)
      return dict(
          kind=kind, annotation=found['shown'], words=words,
          entry=found['entry'], maker=maker,
      )
    if kind == 'map':
      found = viewer._findMap(giving['mapped'])
      if isinstance(found, str):
        return 'gives %s' % found
      infoSpec = """A new cute map around the copy Qt gave back. Python
      owns it."""
      return dict(
          kind=kind, annotation=found['name'], name=found['name'],
          words=' '.join(infoSpec.split()), late=found['late'],
          bring=found['bring'], hint=found['hint'],
          holder=found['holder'],
      )
    if kind == 'list':
      found = viewer._findList(giving['listed'])
      if isinstance(found, str):
        return 'gives %s' % found
      infoSpec = """A new cute list around the copy Qt gave back. Python
      owns it."""
      if giving['listed'].get('container') == 'QSet':
        infoSpec = """A new cute set around the copy Qt gave back. Python
        owns it."""
      return dict(
          kind=kind, annotation=found['name'], name=found['name'],
          words=' '.join(infoSpec.split()), late=found['late'],
          bring=found['bring'], hint=found['hint'],
          holder=found['holder'],
      )
    if kind in ('address', 'value'):
      if kind == 'address':
        pointed = viewer.getRitualGenerator()._followAliases(
            giving['written'])
        pointed = pointed[:-2] if pointed.endswith(' *') else pointed
        if pointed.startswith('const '):
          pointed = pointed[6:]
        pointed = viewer.getRitualGenerator()._followAliases(pointed)
      else:
        pointed = giving['className']
      if kind == 'address':
        number = viewer.getRitualGenerator()._followAliases(pointed)
        if number == 'void' or number in NumberExpert.getNumberTypes():
          #  The address of numbers, or of memory of no type.
          return self._planGivenHandle(giving['written'])
      found = viewer.getCuteName(pointed).findClassEntry()
      if isinstance(found, str):
        return found.replace('names', 'gives', 1)
      if found is None and kind == 'address':
        return self._planGivenHandle(giving['written'])
      if found is None:
        return "gives '%s', which has no cute class yet" % pointed
      if kind == 'value' and not viewer._canBeOwned(pointed):
        infoSpec = """gives a value of '%s', which Python cannot own: no
        ritual removes one"""
        return ' '.join((infoSpec % pointed).split())
      if kind == 'address':
        viewer._note('typing', 'Optional')
        annotation = 'Optional[%s]' % found['name']
        infoSpec = """The cute object standing for what Qt gave back.
        None when Qt gave back no object."""
      else:
        annotation = found['name']
        infoSpec = """A new cute %s around the copy Qt gave back. Python
        owns it."""
        infoSpec = infoSpec % pointed
      return dict(
          kind=kind, annotation=annotation, name=found['name'],
          words=' '.join(infoSpec.split()), late=found['late'],
          bring=found['bring'], hint=found['hint'],
          holder=found['holder'],
      )
    if kind == 'reference':
      return self._planGivenReference(giving)
    if kind == 'smart':
      return self._planGivenSmart(giving)
    return self._findHeldReason(giving, 'gives')

  def _findHeldReason(self, passing: Record, how: str) -> str:
    """
    Says why a type Python has no way to hand over or take is refused,
    as 'how' ('takes' or 'gives') says: a binding of Qt's properties,
    'QBindable<T>', is read and written by the property's own getter
    and setter; an iterator of C++ is gone through by '__iter__' where
    the class has 'at' and 'size'; any other in general words.
    """
    className = passing.get('className', '') or ''
    if className.startswith('QBindable<'):
      infoSpec = """%s a binding of Qt's properties, '%s', which has no
      cute class: the property is read and written by its own getter and
      setter"""
      return ' '.join((infoSpec % (how, className)).split())
    if re.search(r'(?:^|::)(?:const_)?(?:reverse_)?(?:key_value_)?'
                 r'[Ii]terator$|Iterator$', className):
      infoSpec = """%s an iterator of C++, '%s', which has no cute
      class: '__iter__' goes through the elements where the class has
      'at' and 'size'"""
      return ' '.join((infoSpec % (how, className)).split())
    if how == 'takes':
      return 'takes a type Python has no way to hand over yet'
    return 'gives a type Python has no way to take yet'

  def _planGivenOptional(self, static: bool, giving: Record) -> Any:
    """
    Says how a value that may be there or not, which a Qt function
    gives, looks in Python: the value, as the type inside would look
    alone, or None for none. 'OptionalExpert' gives the address of
    the value, or of its number, and no address for none.
    """
    inner = giving['inner']
    planned = self._planGiving(static, dict(inner, written=inner['written']))
    if isinstance(planned, str):
      return planned
    viewer = self.getViewer()
    viewer._note('typing', 'Optional')
    annotation = 'Optional[%s]' % planned['annotation']
    words = '%s None where Qt gave back none.' % (
        planned['words'] or 'What Qt gave back.')
    if inner['kind'] == 'value':
      return dict(planned, kind='optional value', annotation=annotation,
                  words=words)
    maker = dict(
        double='c_double', bool='c_bool', **{
            'unsigned long long': 'c_ulonglong', 'long long': 'c_longlong',
        })[giving['held']]
    viewer._note('top', 'ctypes')
    reader = 'ctypes.%s.from_address(address).value' % maker
    made = planned['maker'] if inner['kind'] in ('enum', 'flags') else ''
    return dict(planned, kind='optional number', annotation=annotation,
                words=words, reader=reader, made=made)

  def _planGivenHandle(self, written: str) -> Record:
    """
    Says how an address Qt gives of something no cute class stands for
    looks in Python, as the 'void *' of 'QOpenGLBuffer::map' or OpenGL's
    'GLsync': a number, the address as it is, or None for no address.
    What lies there is for the caller to know.
    """
    self.getViewer()._note('typing', 'Optional')
    infoSpec = """The address Qt gave back, a '%s', as a number; None
    when Qt gave back no address."""
    return dict(
        kind='handle', annotation='Optional[int]',
        words=' '.join((infoSpec % written.strip()).split()),
    )

  def _planGivenReference(self, giving: Record) -> Any:
    """
    Says how an object Qt gives by a reference looks in Python: the
    cute object standing for Qt's own object, which Qt keeps owning, as
    an address gives it; text, 'QString &', is read from Qt's own
    QString, which stays Qt's.
    """
    viewer = self.getViewer()
    generator = viewer.getRitualGenerator()
    pointed = generator._followAliases(giving['written']).strip()
    if pointed.endswith('&'):
      pointed = pointed[:-1].strip()
    if pointed.startswith('const '):
      pointed = pointed[6:]
    pointed = generator._followAliases(pointed)
    if pointed == ValueExpert.getTextName():
      return dict(kind='text reference', annotation='str',
                  words='The text Qt gave back, read from its own QString.')
    found = viewer.getCuteName(pointed).findClassEntry()
    if isinstance(found, str):
      return found.replace('names', 'gives', 1)
    if found is None:
      return "gives '%s', which has no cute class yet" % pointed
    viewer._note('typing', 'Optional')
    infoSpec = """The cute object standing for Qt's own object, which Qt
    keeps owning. None when Qt gave back no object."""
    return dict(
        kind='address', annotation='Optional[%s]' % found['name'],
        name=found['name'], words=' '.join(infoSpec.split()),
        late=found['late'], bring=found['bring'], hint=found['hint'],
        holder=found['holder'],
    )

  def _planOperator(self) -> Any:
    """
    Says which name Python has for an operator of Qt, and which of its
    arguments is the object in Python.

    Python has solved operators already, and the cute class goes by
    it: 'a + b' asks 'a.__add__(b)', and when that gives
    'NotImplemented' it asks 'b.__radd__(a)'. An operator Qt writes
    with 'friend' inside the class is a function of no object, taking
    both sides as arguments. Where the class stands first it is the
    plain name, and where it stands second the name Python asks the
    right side for.

    Returns
    -------

    Union[Record, str]
      The reason, in words, when Python has no name for the operator.
      Else 'pythonName': the name, as '__add__'; and 'selfIndex': the
      place of the argument that is 'self' in Python, or None for an
      operator Qt writes as a function of the object.
    """
    viewer, plan = self.getViewer(), self.getPlan()
    kind, symbol = plan['kind'], plan['name'][len('operator'):].strip()
    count, className = len(plan['arguments']), viewer.getClassName()
    binary, unary = BINARY_OPERATORS, UNARY_OPERATORS
    noName = 'an operator Python has no name for'
    if kind == 'friend':
      own = [
          argument['passing'].get('kind') == 'value'
          and argument['passing'].get('className') == className
          for argument in plan['arguments']
      ]
      if count == 1 and own[0] and symbol in unary:
        return dict(pythonName=unary[symbol], selfIndex=0)
      if count != 2 or symbol not in binary:
        return noName
      if own[0]:
        return dict(pythonName=binary[symbol][0], selfIndex=0)
      if own[1]:
        return dict(pythonName=binary[symbol][1], selfIndex=1)
      return 'an operator between other classes, written inside this one'
    if kind != 'method':
      return noName
    if symbol == '=':
      return 'assignment: Python binds a name and has no operator for it'
    if symbol in IN_PLACE_OPERATORS and count == 1:
      if not plan.get('inPlace', False):
        return noName
      name = IN_PLACE_OPERATORS[symbol]
      return dict(pythonName=name, selfIndex=None)
    if count == 1 and symbol in binary:
      return dict(pythonName=binary[symbol][0], selfIndex=None)
    if count == 0 and symbol in unary:
      return dict(pythonName=unary[symbol], selfIndex=None)
    if symbol == '[]' and count == 1:
      return dict(pythonName='__getitem__', selfIndex=None)
    if symbol == '()':
      return dict(pythonName='__call__', selfIndex=None)
    if symbol == 'bool' and count == 0:
      return dict(pythonName='__bool__', selfIndex=None)
    return noName

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setPlan(self, plan: Record) -> None:
    """
    Sets the plan of the ritual, as 'RitualGenerator.getWritten' gives
    it.

    Raises
    ------

    TypeException
      The plan is not a dict.
    """
    if not isinstance(plan, dict):
      raise TypeException('plan', plan, dict)
    self.__ritual_plan__ = plan

  def setViewer(self, viewer: Any) -> None:
    """Sets the 'ClassGenerator' of the cute class the function is of."""
    self.__class_generator__ = viewer
