"""
CuteMixin provides shape
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import atexit
import ctypes
import importlib
import weakref
from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.dispatch import Dispatcher
from worktoy.mcls import BaseObject, BaseSpace
from worktoy.waitaminute import TypeException

from ..occult import Rituals, Ugly
from ._event_classes import EventClasses
from ._signal import Signal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Any, Callable, Dict, List, Tuple


class CuteMixin(BaseObject):
  """
  CuteMixin provides shape
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _addressOf(
      cuteSide: Optional[Any],
      qtClass: Optional[str] = None,
  ) -> Optional[int]:
    """
    Gives what a ritual takes in the place of a cute object that Qt
    takes by its address, as 'QObject *parent': the address of the C++
    object it stands for, or None for None, which C++ reads as no
    object. Asking makes the C++ object if it is not made yet.

    Where Qt takes a class that other classes are built on beside
    another, as 'QPaintDevice *', the class of Qt is named, and the
    address is that of the part of the object belonging to it; see
    '_addressAs'.

    Qt may keep an object it is handed by its address, and may remove
    it. So a C++ object that Python owned until now is Python's no
    more: it is never removed by Python after this. See 'Ugly.disown'.
    """
    if cuteSide is None:
      return None
    uglySide = cuteSide.uglySide
    uglySide.disown()
    if qtClass is None:
      return uglySide.getAddress()
    return cuteSide._addressAs(qtClass)

  @staticmethod
  def _valueOf(cuteSide: Any, qtClass: Optional[str] = None) -> int:
    """
    Gives what a ritual takes in the place of a cute object that Qt
    takes as a value, as 'const QSize &size': the address of the C++
    object it stands for. Asking makes the C++ object if it is not made
    yet.

    Qt copies a value it wants to keep, and knows nothing of the one it
    was handed once the ritual has run. So Python goes on owning its
    C++ object, and no None is taken: there is no such thing as no
    value. A class of Qt is named as for '_addressOf'.
    """
    if qtClass is None:
      return cuteSide.uglySide.getAddress()
    return cuteSide._addressAs(qtClass)

  @staticmethod
  def _bytesOf(text: Optional[str]) -> Optional[bytes]:
    """
    Gives what a ritual takes in the place of text: the text as bytes,
    or None for None, which C++ reads as no text.
    """
    if text is None:
      return None
    return text.encode()

  @staticmethod
  def _memoryOf(
      memory: Any,
      maker: Any = None,
      writable: bool = False,
  ) -> Tuple[Optional[int], Any]:
    """
    Gives what a ritual takes in the place of memory Qt reads or
    writes, as 'const void *data' or 'GLint *params': where the memory
    begins, and what was made for the call, which the caller keeps
    until the call is done. Memory is any object with the buffer
    protocol, as bytes, a bytearray, a memoryview, an array.array or
    an array of numpy; it is not copied where it can be written. An int
    is an address and passed on as it is; None is no address.

    Parameters
    ----------

    memory : Any
      What the function was given.

    maker : Any
      The 'ctypes' type of what lies there, as 'ctypes.c_float', of
      which a list or tuple is made; or None, where no list is taken.
      For 'ctypes.c_char' a str is taken too, as its bytes in UTF-8
      with a zero byte after them; for 'ctypes.c_char_p' a list of
      texts, each a str or bytes.

    writable : bool
      Whether Qt writes there. Memory Qt writes is never made for the
      call, as what Qt wrote there would be lost: it has to be a
      writable object, as large as Qt needs.

    Raises
    ------

    TypeError
      'memory' is no object of those, or cannot be written where Qt
      writes.

    ValueError
      The memory is not one piece, as a memoryview of every other
      element.
    """
    if memory is None:
      return None, None
    if isinstance(memory, int) and not isinstance(memory, bool):
      return memory, None
    if isinstance(memory, (str, list, tuple)):
      if writable:
        infoSpec = """Qt writes into this memory, so it has to be a
        writable object with the buffer protocol, as a bytearray or an
        array.array, not a '%s'."""
        raise TypeError(' '.join(
            (infoSpec % type(memory).__name__).split()))
      if isinstance(memory, str) and maker is ctypes.c_char:
        made = ctypes.create_string_buffer(memory.encode())
        return ctypes.addressof(made), made
      if isinstance(memory, (list, tuple)) and maker is not None:
        items = memory
        if maker is ctypes.c_char_p:
          items = [i.encode() if isinstance(i, str) else i for i in memory]
        made = (maker * len(items))(*items)
        return ctypes.addressof(made), made
      infoSpec = """A '%s' is not taken for this memory: give an object
      with the buffer protocol, as bytes, a bytearray or an
      array.array, or an address as an int."""
      raise TypeError(' '.join((infoSpec % type(memory).__name__).split()))
    try:
      view = memoryview(memory)
    except TypeError:
      infoSpec = """A '%s' holds no memory to hand Qt: give an object
      with the buffer protocol, as bytes, a bytearray or an
      array.array, or an address as an int."""
      raise TypeError(' '.join((infoSpec % type(memory).__name__).split()))
    if not view.c_contiguous:
      raise ValueError('The memory handed to Qt is not one piece.')
    if view.readonly:
      if writable:
        infoSpec = """Qt writes into this memory, and the '%s' cannot be
        written: give a bytearray, a writable memoryview or an
        array.array."""
        raise TypeError(' '.join(
            (infoSpec % type(memory).__name__).split()))
      if isinstance(memory, bytes):
        #  The bytes themselves, where Python keeps them.
        address = ctypes.cast(ctypes.c_char_p(memory), ctypes.c_void_p)
        return address.value, memory
      made = (ctypes.c_char * view.nbytes).from_buffer_copy(view)
      return ctypes.addressof(made), made
    made = (ctypes.c_char * view.nbytes).from_buffer(view)
    return ctypes.addressof(made), made

  @staticmethod
  def _startTextsOf(texts: list) -> Tuple[int, int]:
    """
    Gives what a ritual takes in the place of the texts a program was
    started with, as 'sys.argv': where their count is kept, and where
    the first of them is. Qt reads both for as long as its application
    lives, so 'Rituals' keeps them for as long as Python runs.
    """
    return Rituals.keepStartTexts(texts)

  @staticmethod
  def _findNamed(where: str) -> Any:
    """
    Gives the cute class or enum found at a place written as
    'QtGui:QPaintEvent' or 'QtCore:Qt.FocusPolicy': the part of Qt,
    and then the names leading to it. The part is brought in if it is
    not yet. The tables '__virtual_functions__' name classes that way,
    since a class file cannot bring in every class its functions are
    handed.
    """
    partName, _, dotted = where.partition(':')
    found = importlib.import_module('..%s' % partName, __package__)
    for word in dotted.split('.'):
      found = getattr(found, word)
    return found

  @staticmethod
  def _wroteItself(programClass: type, name: str) -> bool:
    """
    Says whether a class wrote a function of a name itself, in its body
    or put on it afterwards.

    That the name is in the class does not say so: worktoy gives every
    class a dispatcher of its own for each overloaded name it inherits.
    So an overloaded name counts when the namespace of the class has
    overloads of its own on record for it, and any other name when the
    class holds it.
    """
    try:
      held = programClass.__dict__[name]
    except KeyError:
      return False
    if not isinstance(held, Dispatcher):
      return True
    space = programClass.__dict__.get('__namespace__', None)
    if not isinstance(space, BaseSpace):
      return True
    return space.hasOverloads(name)

  @staticmethod
  def _cuteOfHanded(how: str, where: str, handed: Any) -> Any:
    """
    Turns one thing C++ hands a Python function into what the cute
    function takes in that place.

    Parameters
    ----------

    how : str
      What it is: 'number', 'text', 'enum', 'flags', 'address',
      'value', 'list' or 'map'; or 'text reference' or 'number
      reference' for a
      'QString &' or a number by reference, as 'int &', that Qt hands
      the function to change: the function is given what it holds, and
      gives back what it is to hold, see '_writeReferences'. Or
      'memory' for raw memory, as 'void *', or a handle of the system;
      or 'chars' for text as C has it alone, 'const char *'. Memory
      with its length after it, 'bytes' and 'buffer', is turned by
      '_turnMemory'; a number Qt takes back through its address, 'number
      given back', and the length of 'bytes', 'length', are handed to
      no argument; see '_turnHanded'.

    where : str
      Where its cute class or enum is found, as '_findNamed' reads it.
      Empty for a number, for text, for memory and for 'chars'. For a
      number by reference: its type of C, as 'int'. For a list or set:
      as '_findListSpecialization' reads it; for a map, as
      '_findMapSpecialization' does.

    handed : Any
      What C++ handed over: the number, the address of Qt's text, the
      number of the member or of the flags, the address of the C++
      object, or the address of the memory, None for no address.

    Returns
    -------

    Any
      The number itself, the text as a 'str', the member of the enum,
      the value of the flags, or the cute object standing for the C++
      object, None for no object. C++ says which
      class the object is of, so a cute object of another class found
      at the address stood for an object that was there before, and a
      new one is made: Qt hands one event first as a 'QEvent' and then
      as a 'QResizeEvent', and makes its events in places it uses over
      and over. For memory: its address as a whole number, or None for
      no address, as the cute function of the name takes it. For
      'chars': the text up to the zero byte C ends it with, read as
      UTF-8, as a 'str', or None for no text, as the cute function of
      the name takes it, whose 'str' is passed on in UTF-8.
    """
    if how in ('number', 'memory'):
      return handed
    if how == 'chars':
      if handed is None:
        return None
      return ctypes.string_at(handed).decode('utf-8')
    if how in ('text', 'text reference'):
      return Rituals.takeText(handed)
    if how == 'number reference':
      return CuteMixin.__reference_numbers__[where].from_address(
          handed).value
    if how == 'list':
      wanted = CuteMixin._findListSpecialization(where)
    elif how == 'map':
      wanted = CuteMixin._findMapSpecialization(where)
    else:
      wanted = CuteMixin._findNamed(where)
    if how in ('enum', 'flags'):
      return wanted(handed)
    found = wanted._cuteAt(handed)
    if found is None or isinstance(found, wanted):
      return found
    return wanted._cuteAnew(handed)

  @staticmethod
  def _writeReferences(
      name: str,
      gives: Tuple[str, str, str],
      takes: Tuple[Tuple[str, str, str], ...],
      handed: Tuple[Any, ...],
      given: Any,
  ) -> Any:
    """
    Writes back what a Python function called by Qt gave for each thing
    Qt handed it by reference to change, as the text and the place of
    'QValidator.validate', and gives what is left: what Qt's function
    gives.

    A function taking such things gives them back after its own result,
    in the order taken: '(state, text, pos)' for 'validate'. One giving
    nothing gives them alone, and one of them as it is: 'fixup' gives
    the text.

    A number Qt takes back through its address, 'number given back', as
    the 'qintptr *result' of 'nativeEventFilter', is no argument of the
    function, as it is none of the cute function of the name: the
    function gives it back all the same, in its place among the things
    given back, '(stopped, result)'. Where Qt handed no place, a null
    'bool *ok', it is written nowhere, as C++ writes 'if (ok) *ok =
    true;'. A whole number too large for its type of C is refused, as
    is a number where Qt holds a 'bool'.

    Parameters
    ----------

    name : str
      The name of the function, for the message.

    gives : Tuple[str, str, str]
      What Qt's function gives, as '_handBack' takes it.

    takes : Tuple[Tuple[str, str, str], ...]
      What Qt's function takes, each as '_cuteOfHanded' reads it.

    handed : Tuple[Any, ...]
      What C++ handed over, the addresses of the things by reference
      among it; for a number given back, None where Qt handed no place.

    given : Any
      What the Python function gave back.

    Returns
    -------

    Any
      What is left for '_handBack': the result, or None for a function
      giving nothing.

    Raises
    ------

    TypeError
      The function gave back another number of things, or a thing of
      another type than it was handed.

    OverflowError
      A whole number does not fit the type of C of its place.
    """
    places = [(index, how, where) for index, (_, how, where) in enumerate(
        takes) if how in (
        'text reference', 'number reference', 'number given back')]
    if not places:
      return given
    count = len(places) + (0 if gives[1] == 'nothing' else 1)
    if count == 1:
      given = (given,)
    if not isinstance(given, tuple) or len(given) != count:
      infoSpec = """'%s' has to give back %d things, %s, as Qt hands it
      what it may change, but gave %r."""
      said = ', '.join(['its result'] * (count - len(places)) + [
          'what it leaves in its argument %d' % (index + 1)
          if how != 'number given back' else
          'the number Qt takes back for its argument %d' % (index + 1)
          for index, how, _ in places])
      info = infoSpec % (name, count, said, given)
      raise TypeError(' '.join(info.split()))
    for (index, how, where), value in zip(places, given[count - len(
        places):]):
      if how == 'text reference':
        Rituals.writeText(handed[index], value)
        continue
      kind = CuteMixin.__reference_numbers__[where]
      wanted = float if kind in (ctypes.c_float, ctypes.c_double) else int
      if kind is ctypes.c_bool:
        wanted = bool
      if not isinstance(value, wanted) or isinstance(value, bool) and (
          kind is not ctypes.c_bool):
        infoSpec = """'%s' has to give back a '%s' for its argument %d,
        but gave %r."""
        info = infoSpec % (name, wanted.__name__, index + 1, value)
        raise TypeError(' '.join(info.split()))
      CuteMixin._checkWhole(
          kind, value, "'%s' gives back for its argument %d" % (
              name, index + 1))
      if handed[index] is not None:
        kind.from_address(handed[index]).value = value
    return None if gives[1] == 'nothing' else given[0]

  @staticmethod
  def _checkWhole(kind: Any, value: Any, what: str) -> None:
    """
    Refuses a whole number that the type of C it goes into cannot hold,
    as 2 ** 40 for an 'int': 'ctypes' would cut it down without a word.
    Nothing is checked for a type of C that holds no whole numbers, as
    'double' and 'bool'.

    Parameters
    ----------

    kind : Any
      The type of 'ctypes', as 'ctypes.c_int'.

    value : Any
      The number.

    what : str
      Says what the number is, for the message: "'pos' gives back".

    Raises
    ------

    OverflowError
      The number does not fit.
    """
    if kind not in CuteMixin.__whole_kinds__:
      return
    bits = 8 * ctypes.sizeof(kind)
    if kind(-1).value < 0:
      low, high = -(1 << (bits - 1)), (1 << (bits - 1)) - 1
    else:
      low, high = 0, (1 << bits) - 1
    if low <= value <= high:
      return
    infoSpec = """%s %d, which C++ cannot hold in the %d bits of its
    '%s': the number has to be from %d to %d."""
    info = infoSpec % (what, value, bits, kind.__name__, low, high)
    raise OverflowError(' '.join(info.split()))

  @staticmethod
  def _turnHanded(
      name: str,
      takes: Tuple[Tuple[str, str, str], ...],
      handed: Tuple[Any, ...],
      lent: List[Any],
  ) -> List[Any]:
    """
    Turns what C++ hands a Python function it calls into the arguments
    of the Python function, in Qt's order, with the very shape of the
    cute function of the name, which a program calls: each as
    '_cuteOfHanded' turns it, and memory with its length after it as
    '_turnMemory' does. What the cute function takes no argument for is
    left out: the length of 'bytes', 'length', which the bytes hold, as
    'writeData(data)' takes them; and a number Qt takes back through
    its address, 'number given back', which the function gives back
    after its result; see '_writeReferences'.

    Parameters
    ----------

    name : str
      The name of the function, for the messages.

    takes : Tuple[Tuple[str, str, str], ...]
      What Qt's function takes, each as '_cuteOfHanded' reads it.

    handed : Tuple[Any, ...]
      What C++ handed over.

    lent : List[Any]
      Where the memory Qt lends the function for the call is noted, for
      '_settleLent'.
    """
    turned = []  # type: List[Any]
    for index, ((_, how, where), one) in enumerate(zip(takes, handed)):
      if how in ('length', 'number given back'):
        continue
      if how in ('bytes', 'buffer'):
        size = handed[int(where)]
        turned.append(CuteMixin._turnMemory(
            name, how, index, one, size, lent))
        continue
      turned.append(CuteMixin._cuteOfHanded(how, where, one))
    return turned

  @staticmethod
  def _turnMemory(
      name: str,
      how: str,
      index: int,
      address: Optional[int],
      size: int,
      lent: List[Any],
  ) -> Any:
    """
    Turns memory C++ hands a Python function together with its length,
    as the 'char *data, qint64 maxlen' of 'QIODevice::readData', into
    what the function is handed in its place.

    - 'bytes', memory Qt hands to be read, as 'const char *data, qint64
      len' or 'const void *data, quint32 size': a copy of that many
      bytes, as 'bytes', which every cute function taking such memory
      takes. Where the length is 'length' it is no argument of its own,
      as for the cute function of the name, 'writeData(data)'; else it
      is handed after the bytes. Qt's memory is never None here: no
      address with no byte is b''.
    - 'buffer', memory Qt lends the function to fill, as 'char *data,
      qint64 maxlen': a writable memoryview of that many bytes, holding
      what Qt's memory holds, which the cute function of the name takes
      as memory Qt writes; None where Qt handed no address. The length
      is handed after it. As the function returns, what the view holds
      is written into Qt's memory, and the view is released; see
      '_settleLent'. The view is over memory of Python, which is copied
      in and out: a view over Qt's memory itself could not be taken
      back from a program that kept a slice of it, and would touch
      memory Qt has freed.

    Raises
    ------

    ValueError
      Qt handed a length below 0, or no address with bytes to be read.
    """
    if size < 0:
      infoSpec = """Qt handed '%s' memory of %d bytes in its argument %d,
      and memory has no length below 0."""
      info = infoSpec % (name, size, index + 1)
      raise ValueError(' '.join(info.split()))
    if how == 'bytes':
      if address is None and size:
        infoSpec = """Qt handed '%s' %d bytes to read in its argument %d
        at no address."""
        info = infoSpec % (name, size, index + 1)
        raise ValueError(' '.join(info.split()))
      return ctypes.string_at(address, size) if size else b''
    if address is None:
      return None
    scratch = bytearray(size)
    if size:
      window = (ctypes.c_char * size).from_buffer(scratch)
      ctypes.memmove(window, address, size)
      del window
    view = memoryview(scratch)
    lent.append((index, address, scratch, view))
    return view

  @staticmethod
  def _settleLent(name: str, lent: List[Any], returned: bool) -> None:
    """
    Takes back the memory '_turnMemory' lent a Python function, as the
    function returns or raises: each view handed to it is released, so
    that a view the program kept raises 'ValueError' at its next use.
    When the function returned, what each view holds is written into
    Qt's memory.

    A view made of the one handed over, as 'data[2:]', is no longer
    released with it. Whether one is left is told by the memory of
    Python under the views, which cannot be shrunk while any view of it
    lives: the memory stays for such a view, so it never touches
    memory Qt has freed, and the call is refused.

    Parameters
    ----------

    name : str
      The name of the function, for the message.

    lent : List[Any]
      For each memory lent: the place of the argument, the address of
      Qt's memory, the memory of Python and the view handed over.

    returned : bool
      Whether the function returned. When it raised, nothing is written
      into Qt's memory, and what it raised is the one kept.

    Raises
    ------

    BufferError
      The function returned and kept a view of memory lent to it.
    """
    kept = []  # type: List[int]
    for index, address, scratch, view in lent:
      try:
        view.release()
      except BufferError:
        #  Something holds the view's memory through the buffer
        #  protocol, as an array of numpy made of it.
        kept.append(index)
        continue
      if returned and scratch:
        window = (ctypes.c_char * len(scratch)).from_buffer(scratch)
        ctypes.memmove(address, window, len(scratch))
        del window
      try:
        del scratch[:]
      except BufferError:
        kept.append(index)
    if not kept or not returned:
      return
    infoSpec = """'%s' kept a view of the memory Qt lent it in its
    argument %s after it returned. That memory is Qt's for the call
    alone, and what is written into such a view after the call reaches
    nobody. Keep a copy, as 'bytes(data)', in its place."""
    places = ' and '.join('%d' % (index + 1) for index in kept)
    raise BufferError(' '.join((infoSpec % (name, places)).split()))

  @staticmethod
  def _findListSpecialization(where: str) -> type:
    """
    Gives the specialization of a list or set found at a place written
    as 'QList|QtCore:QUrl': the container, 'QList' or 'QSet' of QtCore,
    and what the kind holds: 'text', 'number:' with the name Qt writes
    the number by, as 'number:quint32', where its cute class or enum
    is found, as '_findNamed' reads it, or for a list of lists where the
    list it holds is, as 'QList|QList|QtGraphs:QBarDataItem'.
    """
    container, _, held = where.partition('|')
    root = CuteMixin._findNamed('QtCore:%s' % container)
    if held.startswith(('QList|', 'QSet|')):
      return root[CuteMixin._findListSpecialization(held)]
    if held == 'text':
      return root[str]
    if held.startswith('number:'):
      return root[held[len('number:'):]]
    return root[CuteMixin._findNamed(held)]

  @staticmethod
  def _findMapSpecialization(where: str) -> type:
    """Gives the specialization of a map found at a place written as
    'QMap|text|QtCore:QVariant': the pattern of QtCore, 'QMap', 'QHash',
    'QMultiMap' or 'QMultiHash', then the keys and the values, each
    written as a list writes what it holds ('text', 'number:' with the
    name Qt writes the number by, or where its cute class or enum is
    found, as '_findNamed' reads it). The keys written 'str' or 'int',
    as class files written before 2026-12-04 have them, are read too."""
    pattern, key, held = where.split('|')
    root = CuteMixin._findNamed('QtCore:%s' % pattern)
    sides = []
    for side in (key, held):
      if side in ('text', 'str'):
        sides.append(str)
      elif side == 'int':
        sides.append(int)
      elif side.startswith('number:'):
        sides.append(side[len('number:'):])
      else:
        sides.append(CuteMixin._findNamed(side))
    return root[sides[0], sides[1]]

  @staticmethod
  def _handBack(name: str, gives: Tuple[str, str, str], given: Any) -> Any:
    """
    Turns what a Python function called by Qt gave back into what C++
    takes back.

    Parameters
    ----------

    name : str
      The name of the function, as 'sizeHint', for the message.

    gives : Tuple[str, str, str]
      What Qt's function gives: the word of it as a sigil has it, what
      it is ('nothing', 'number', 'text', 'enum', 'flags', 'address',
      'value', 'list', 'map' or 'memory'), and where its cute class or
      enum is found. A list or set may be given as a list, tuple, set or
      frozenset of Python as well, and a map as a dict, which the kind
      takes, as a call of Qt does. Memory, as 'void *' or a handle of
      the system, is given as its address, a whole number, or None for
      no address.

    given : Any
      What the Python function gave back.

    Returns
    -------

    Any
      None for a function giving nothing, whatever the Python function
      gave. Else the number, the address of a text of Qt made from the
      'str', the number of the member or of the flags, the address of
      the C++ object, or the address of the memory.

    Raises
    ------

    TypeError
      The Python function gave something else than Qt's function
      gives, as None where Qt's gives a 'bool'.

    OverflowError
      The Python function gave a whole number that the type of C of
      Qt's function cannot hold.
    """
    word, how, where = gives
    if how == 'nothing':
      return None
    if how == 'memory':
      if given is None:
        return None
      if not isinstance(given, int) or isinstance(given, bool):
        infoSpec = """'%s' has to give an address, a whole number, or
        None for no address, as Qt's own does, but gave '%s'."""
        info = infoSpec % (name, type(given).__name__)
        raise TypeError(' '.join(info.split()))
      CuteMixin._checkWhole(
          ctypes.c_void_p, given, "'%s' gave the address" % name)
      return given
    if how == 'number':
      if word == 'bool':
        wanted = bool
      elif word in ('float', 'double'):
        wanted = float
      else:
        wanted = int
      fits = isinstance(given, (int, float) if wanted is float else wanted)
    elif how == 'text':
      wanted, fits = str, isinstance(given, str)
    elif how in ('list', 'map'):
      if how == 'list':
        wanted = CuteMixin._findListSpecialization(where)
      else:
        wanted = CuteMixin._findMapSpecialization(where)
      if not isinstance(given, wanted):
        cast = wanted.__cast_as__(given)
        given = given if cast is NotImplemented else cast
      fits = isinstance(given, wanted)
    else:
      wanted = CuteMixin._findNamed(where)
      fits = isinstance(given, wanted)
      if how == 'address' and given is None:
        fits = True
      cast = getattr(wanted, '__cast_as__', None)
      if not fits and how == 'value' and cast is not None:
        #  A value the class takes as one of its own, as a QColor where
        #  Qt's function gives a QVariant.
        made = cast(given)
        if made is not NotImplemented:
          given, fits = made, isinstance(made, wanted)
    if not fits:
      infoSpec = """'%s' has to give '%s', as Qt's own does, but gave
      '%s'."""
      info = infoSpec % (name, wanted.__name__, type(given).__name__)
      raise TypeError(' '.join(info.split()))
    if how == 'number':
      if wanted is int:
        CuteMixin._checkWhole(
            Rituals.__sigil_words__.get(word, None), given,
            "'%s' gave" % name)
      return given
    if how == 'text':
      return Rituals.giveText(given)
    if how in ('enum', 'flags'):
      return given.value
    if how in ('value', 'list', 'map'):
      Rituals.keepGiven(given)
      return CuteMixin._valueOf(given)
    return CuteMixin._addressOf(given)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The ritual removing a C++ object of the class, in a class whose C++
  #  objects are values: Python then owns each one it makes, and each
  #  copy a ritual hands it. None in every other class, whose C++
  #  objects Python never removes.
  __delete_ritual__: Optional[str] = None
  #  Whether a C++ object of the class is a QObject, which Qt can watch
  #  and tell the removal of. True in the cute QObject and so in every
  #  class built on it.
  __watched_by_qt__: bool = False
  #  The two rituals of Qt's QCoreApplication that give the application,
  #  or nothing, and that run the events posted to objects; and the
  #  number of the event 'deleteLater' posts. See '_finishDeletes'.
  __application_ritual__ = 'ritual_ZN16QCoreApplication8instanceEv'
  __posted_ritual__ = (
      'ritual_ZN16QCoreApplication16sendPostedEventsEP7QObjecti')
  __deferred_delete__ = 52
  #  The types of C of the numbers Qt hands a function it calls by
  #  reference to change, as the 'int &pos' of 'QValidator::validate',
  #  or by address to take back, as the 'qintptr *result' of
  #  'nativeEventFilter', by the word '__virtual_functions__' names them
  #  with.
  __reference_numbers__ = {
      'int': ctypes.c_int, 'unsigned int': ctypes.c_uint,
      'long long': ctypes.c_longlong,
      'unsigned long long': ctypes.c_ulonglong,
      'double': ctypes.c_double, 'float': ctypes.c_float,
      'bool': ctypes.c_bool,
      'signed char': ctypes.c_byte, 'unsigned char': ctypes.c_ubyte,
      'short': ctypes.c_short, 'unsigned short': ctypes.c_ushort,
      'long': ctypes.c_long, 'unsigned long': ctypes.c_ulong,
      'size_t': ctypes.c_size_t,
  }
  #  The types of C of whole numbers, whose bounds '_checkWhole' holds a
  #  number C++ is given to.
  __whole_kinds__ = (
      ctypes.c_byte, ctypes.c_ubyte, ctypes.c_short, ctypes.c_ushort,
      ctypes.c_int, ctypes.c_uint, ctypes.c_long, ctypes.c_ulong,
      ctypes.c_longlong, ctypes.c_ulonglong, ctypes.c_size_t,
      ctypes.c_void_p,
  )
  #  Whether '_finishDeletes' is set to run as Python ends.
  __finish_noted__: bool = False
  #  In a class whose class of Qt is built on more than one class: for
  #  each class of Qt after the first, the ritual that gives where the
  #  part of an object belonging to it is. None in every other class.
  #  See '_addressAs'.
  __cast_rituals__: Optional[Dict[str, str]] = None
  #  In a class of Qt that has functions Qt calls itself, as
  #  'paintEvent': the ritual that hands an object of the class a
  #  Python function for one of them. A C++ object Python makes of such
  #  a class is of a Cute++ class, built on the class of Qt. None
  #  in every other class. See '_takeOver'.
  __take_ritual__: Optional[str] = None
  #  The functions Qt calls itself that the class is the first to
  #  declare, and that a class of a program built on it may write anew.
  #  For each name, each function of that name: the key C++ knows it
  #  by, what it gives, and what it takes. None in every other class.
  __virtual_functions__: Optional[Dict[str, Any]] = None
  #  The functions Qt calls itself that the class is the first to
  #  declare and that cannot be handed to Python yet: for each name,
  #  each function of that name as Qt declares it. A class of a program
  #  that writes one anew is refused. None in every other class.
  __virtual_left_out__: Optional[Dict[str, Any]] = None

  #  Fallback Variables

  #  Private Variables
  __ugly_side__: Optional[object] = None
  #  What makes the C++ object, noted by the '__init__' that was called
  #  and kept until the first use. None when nothing was noted.
  __creation_call__: Optional[Callable] = None
  #  The bytes the rituals making the C++ object were handed, kept as
  #  long as this object lives: Qt may keep their address, as a
  #  QLatin1String does. See 'Rituals.keepBytesIn'.
  __kept_bytes__: Optional[Tuple[Any, ...]] = None
  #  The copies of smart pointers of C++ to the C++ object that Python
  #  holds, by the tag of their rituals; see '_cuteShared'.
  __smart_holds__: Optional[Dict[str, int]] = None
  #  For an object that lives inside another, as a data member of a
  #  struct read in place: the object it lives inside, held so that the
  #  C++ object holding the member lives as long as this one. See
  #  '_cuteInside'.
  __held_inside__: Optional[Any] = None
  #  The cute objects whose C++ objects the C++ object of this one reads
  #  for as long as it lives, its removal included, as an iterator reads
  #  its iterable: held so that they live as long as this one, and their
  #  C++ objects are removed after its own. See '_standOn'.
  __stands_on__: Optional[Tuple[Any, ...]] = None
  #  In a class of a program that wrote a function Qt calls itself: the
  #  function of C made for each, under its key. C++ holds the address
  #  of each alone, so they are kept for as long as the class lives.
  __taken_calls__: Optional[Dict[str, Any]] = None

  #  Public Variables
  uglySide: Field[object] = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteCreation(self, cuteClass: type, creationCall: Callable) -> None:
    """
    Notes what makes the C++ object, until the first use. Every
    '__init__' that a program wrote for a constructor of Qt ends with
    this. An object Qt watches, a QObject, is made at once, as C++ and
    PySide make it: its constructor may tie it to other objects, as a
    'QSyntaxHighlighter' to its document or a widget to its parent,
    which has to happen whether or not Python uses it again.

    A cute class has the '__init__' functions of the class it is built
    on as well, and those make the C++ object of that class. A
    'QThread' made as a 'QObject' is made would stand in front of a C++
    object that is no QThread, so such a call is refused here.

    Parameters
    ----------

    cuteClass : type
      The cute class whose constructor of Qt was chosen.

    creationCall : Callable
      Called with nothing at the first use. It gives the address of the
      new C++ object.

    Raises
    ------

    TypeError
      The object is of a cute class standing for another class of Qt
      than 'cuteClass'.
    """
    for cls in type(self).__mro__:
      if '__qt_class__' in cls.__dict__:
        break
    else:
      cls = cuteClass
    if cls is not cuteClass:
      infoSpec = """A '%s' cannot be made with what a '%s' is made
      with: Qt's %s has no such constructor that Python can call."""
      info = infoSpec % (cls.__name__, cuteClass.__name__, cls.__name__)
      raise TypeError(' '.join(info.split()))
    self.__creation_call__ = creationCall
    if self.__watched_by_qt__:
      self._getUglySide()

  def _findCast(self, qtClass: str) -> Optional[str]:
    """
    Gives the ritual that leads from the address of the C++ object to
    the address of its part belonging to a class of Qt, or None when
    that part begins where the object begins.

    A class of Qt may be built on more than one class, as QWidget on
    QObject and QPaintDevice. An object of it holds a part for each.
    The part of the first begins where the object begins, and so do
    the parts of what that one is built on first, all the way up. The
    part of a further class begins somewhere inside the object, and
    C++ has to be asked where: the cute class names a ritual for each
    such class in '__cast_rituals__'. The part of a class that further
    class is built on begins where it begins.
    """
    for cuteClass in type(self).__mro__:
      casts = cuteClass.__dict__.get('__cast_rituals__', None)
      if not casts:
        continue
      for baseName, ritualName in casts.items():
        for baseClass in cuteClass.__mro__:
          if baseClass.__dict__.get('__qt_class__', None) == baseName:
            break
        else:
          continue
        for partClass in baseClass.__mro__:
          if partClass.__dict__.get('__qt_class__', None) == qtClass:
            return ritualName
    return None

  def _addressAs(self, qtClass: str) -> int:
    """
    Gives the address of the part of the C++ object that belongs to one
    class of Qt the object is built on, as 'QPaintDevice' for a
    QWidget. A function of that class of Qt has to be handed this
    address, and not the address of the object.

    Parameters
    ----------

    qtClass : str
      The class of Qt, as Qt names it: 'QPaintDevice'.

    Returns
    -------

    int
      The address of that part. It is the address of the object for a
      class the object is built on first, all the way up.
    """
    address = self.uglySide.getAddress()
    ritualName = self._findCast(qtClass)
    if ritualName is None:
      return address
    #  A cast is run as the part of the object sees it, as every ritual
    #  of the object is; see 'Ugly.call'.
    return Rituals.callFrom(self._getPartName(), ritualName, address)

  def _callAs(self, qtClass: str, ritualName: str, *args: Any) -> Any:
    """
    Runs a ritual of one class of Qt on the C++ object, handing it the
    address of the part of the object that belongs to that class. A
    function of a class that others are built on beside another calls
    its ritual this way, as the functions of QPaintDevice do, since the
    object may be a QWidget.

    Parameters
    ----------

    qtClass : str
      The class of Qt the ritual belongs to: 'QPaintDevice'.

    ritualName : str
      The ritual.

    *args : Any
      What the ritual takes after the address.
    """
    return Rituals.callFrom(
        self._getPartName(), ritualName, self._addressAs(qtClass), *args)

  def _notePartAddresses(self, ugly: Any) -> None:
    """
    Tells the Ugly of this object the address of each part of the C++
    object that begins somewhere inside it, so that an address C++
    hands out for such a part leads back to this cute object.
    """
    address = ugly.getAddress()
    for cuteClass in type(self).__mro__:
      casts = cuteClass.__dict__.get('__cast_rituals__', None)
      for ritualName in (casts or dict()).values():
        ugly.addPartAddress(Rituals.callFrom(
            cuteClass._getPartName(), ritualName, address))

  def _findWritten(self) -> Tuple[Tuple[type, ...], Optional[type]]:
    """
    Tells the classes of a program in the class of this object from
    the cute classes the dev tooling wrote.

    Returns
    -------

    Tuple[Tuple[type, ...], Optional[type]]
      The classes of the program the object is of, the nearest first,
      and the nearest class the dev tooling wrote, which they are built
      on. No class of a program for an object of such a class itself,
      as a plain 'QWidget'. None in the second place when the object
      is of no class of Qt.
    """
    order = type(self).__mro__
    for place, cuteClass in enumerate(order):
      if '__qt_class__' in cuteClass.__dict__:
        return order[:place], cuteClass
    return order, None

  def _refuseLeftOut(self) -> None:
    """
    Refuses to make the object when a class of the program wrote a
    function Qt calls itself that cannot be handed to Python yet, as
    one taking text. '_createUglySide' calls this before the C++ object
    is made.

    Python would call the function the program wrote, and Qt would go
    on calling its own. So it is refused, loudly, where it would
    otherwise be wrong quietly.

    Raises
    ------

    NotImplementedError
      A class of the program wrote such a function. The message names
      the class and the function, as Qt declares it.
    """
    written, generated = self._findWritten()
    if not written or generated is None:
      return
    for holder in generated.__mro__:
      leftOut = holder.__dict__.get('__virtual_left_out__', None)
      for name, declarations in (leftOut or dict()).items():
        for programClass in written:
          if not self._wroteItself(programClass, name):
            continue
          infoSpec = """'%s' writes '%s' anew, a function Qt calls
          itself: %s. cutienator cannot hand that one to Python yet, so
          Qt would never call what '%s' wrote."""
          info = infoSpec % (
              programClass.__name__, name, '; '.join(declarations),
              programClass.__name__,
          )
          raise NotImplementedError(' '.join(info.split()))

  def _takeOver(self, ugly: Any) -> None:
    """
    Hands C++ a Python function for each function of Qt that a class
    of the program wrote anew, as 'paintEvent' in a class built on
    QWidget. '_createUglySide' calls this when the C++ object is made.

    Qt calls such a function itself, from C++. The C++ object Python
    made is of a Cute++ class, in which each such function asks
    the Python function handed over for it, and runs Qt's own when
    none was. Only the functions a class of the program really wrote
    are handed over, so every other one costs nothing. It is settled
    here, once, for the life of the object.

    Parameters
    ----------

    ugly : Any
      The Ugly of the C++ object just made.

    Raises
    ------

    TypeError
      A class of the program wrote a function Qt calls itself, and the
      Cute++ class takes no Python function for it: Qt keeps that
      function to itself in the class of Qt the program built on.
    """
    written, generated = self._findWritten()
    if generated is None:
      return
    takeRitual = generated.__dict__.get('__take_ritual__', None)
    if takeRitual is None:
      return
    ugly.setOurs()
    address = ugly.getAddress()
    for holder in generated.__mro__:
      table = holder.__dict__.get('__virtual_functions__', None)
      for name, variants in (table or dict()).items():
        if not any(self._wroteItself(one, name) for one in written):
          continue
        for key, gives, takes in variants:
          call = self._getTakenCall(key, name, gives, takes)
          handed = ctypes.cast(call, ctypes.c_void_p).value
          if Rituals.callFrom(
              generated._getPartName(), takeRitual, address, key.encode(),
              handed):
            continue
          infoSpec = """'%s' writes '%s' anew, a function Qt calls
          itself, and the C++ class behind '%s' takes no Python
          function for it, so Qt would never call what was written."""
          info = infoSpec % (type(self).__name__, name, generated.__name__)
          raise TypeError(' '.join(info.split()))

  @staticmethod
  def _finishDeletes() -> None:
    """
    Removes, as Python ends, each QObject whose removal Qt was asked
    for by 'deleteLater' and has not got to. Qt would otherwise remove
    them after Python, as the program itself ends, when the windows of
    the system are gone already: a widget removed then ends the program
    in a crash. Set to run at the end by the first QObject made; it does
    nothing when there is no application.
    """
    if not Rituals.callFrom('QtCore', CuteMixin.__application_ritual__):
      return
    Rituals.callFrom(
        'QtCore', CuteMixin.__posted_ritual__, None,
        CuteMixin.__deferred_delete__)

  def _createUglySide(self, ) -> None:
    """
    Creates the C++ object and the Ugly standing for it, by what the
    '__init__' that was called noted.

    'uglySide' calls this at its first read. In a value class the Ugly
    removes the C++ object when it goes itself. In a class that is a
    QObject, Qt watches the C++ object from here on. For an object of
    a class of a program, each function Qt calls itself that the
    program wrote anew is handed to C++; see '_takeOver'.

    Raises
    ------

    TypeError
      Nothing was noted: the class has no constructor of Qt that Python
      can call. Or a class of the program wrote a function that the C++
      class takes no Python function for; see '_takeOver'.

    NotImplementedError
      A class of the program wrote a function Qt calls itself that
      cannot be handed to Python yet; see '_refuseLeftOut'.
    """
    creationCall = self.__creation_call__
    if creationCall is None:
      infoSpec = """A '%s' cannot be made from Python: no ritual makes
      one. One is given by a function of another class."""
      info = infoSpec % type(self).__name__
      raise TypeError(' '.join(info.split()))
    self._refuseLeftOut()
    ugly = self._createUgly()
    kept = []  # type: List[Any]
    before = Rituals.keepBytesIn(kept)
    try:
      address = creationCall()
    finally:
      Rituals.keepBytesIn(before)
    if kept:
      self.__kept_bytes__ = (*kept,)
    ugly.setAddress(address)
    #  A QObject is removed by Qt alone, by 'deleteLater' or its parent;
    #  see 'Ugly.letGo'. A destructor ritual it has from a base that is
    #  no QObject, as 'QIODeviceBase' of every QIODevice, would remove
    #  it a second time, under Qt's feet: the program then crashes at
    #  the next round of Qt's loop.
    if self.__delete_ritual__ is not None and not self.__watched_by_qt__:
      ugly.setDeleteRitual(self.__delete_ritual__)
    #  What an '__init__' said the object stands on before it was made,
    #  as a copy of an iterator does; see '_standOn'.
    for other in self.__stands_on__ or ():
      ugly.standOn(other.uglySide)
    if self.__watched_by_qt__:
      ugly.watch()
    ugly.setCuteSide(self)
    self._notePartAddresses(ugly)
    self._takeOver(ugly)
    #  Only now is the object made: when a function the program wrote
    #  was refused above, the next use raises the same once more.
    self.__ugly_side__ = ugly
    self.__creation_call__ = None
    if self.__watched_by_qt__:
      if not CuteMixin.__finish_noted__:
        type.__setattr__(CuteMixin, '__finish_noted__', True)
        atexit.register(CuteMixin._finishDeletes)
      #  A QObject made with a parent is held by Qt from the start, and
      #  one made without is Python's alone until Qt takes it; see
      #  'Ugly.keepCuteSide' and 'Ugly.letGo'. The application is kept
      #  as long as the program runs, as PySide6 keeps it, though no
      #  name of the program holds it: 'QCoreApplication(argv)' alone
      #  makes the one every later 'QCoreApplication.instance()' gives.
      if ugly.hasParent() or self._isApplication():
        ugly.keepCuteSide()
      else:
        letting = weakref.finalize(self, ugly.letGo)
        letting.atexit = False
      #  The signals of the classes of a program, and the methods their
      #  bodies connect; see 'Signal.settleObject'.
      Signal.settleObject(self)

  @uglySide.GET
  def _getUglySide(self, **kwargs) -> object:
    if self.__ugly_side__ is None:
      if kwargs.get('_recursion', False):
        raise RecursionError
      self._createUglySide()
      return self._getUglySide(_recursion=True)
    return self.__ugly_side__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _isApplication(cls) -> bool:
    """Says whether the class is QCoreApplication, or built on it, as
    QGuiApplication, QApplication and a class of a program are."""
    return any(vars(holder).get('__qt_class__', None) == 'QCoreApplication'
               for holder in cls.__mro__)

  @classmethod
  def _getPartName(cls) -> Optional[str]:
    """
    Gives the part of Qt of the class, as 'QtWidgets' for 'QWidget' and
    for a class of a program built on it: the package of cutienator
    that holds the first class of its MRO lying in one named after a
    part of Qt. None when no class of its MRO lies in one, as for a
    class a test builds on 'CuteMixin' alone.
    """
    root = __package__.rpartition('.')[0]
    for holder in cls.__mro__:
      names = getattr(holder, '__module__', '').split('.')
      if len(names) > 2 and names[0] == root and names[1][:2] == 'Qt':
        return names[1]
    return None

  @staticmethod
  def _findPartOf(held: Any) -> Optional[str]:
    """
    Gives the part of Qt a class or an enum belongs to: for a cute class
    what its '_getPartName' gives, as 'QtGraphs' for QBarSet of QtGraphs;
    for an enum, as 'QLocale.Country', the part of the package whose
    class file declares it. A list, set or map runs its rituals from the
    part of the class it holds, which writes them. None for what lies in
    no package of a part, as 'str'.
    """
    if isinstance(held, type) and issubclass(held, CuteMixin):
      return held._getPartName()
    root = __package__.rpartition('.')[0]
    names = getattr(held, '__module__', '').split('.')
    if len(names) > 2 and names[0] == root and names[1][:2] == 'Qt':
      return names[1]
    return None

  @classmethod
  def _createUgly(cls) -> Any:
    """Gives a new Ugly for an object of the class, told the part of
    Qt of the class when it has one, so that it runs each ritual as
    that part sees it; see '_getPartName' and 'Ugly.setPartName'."""
    ugly = Ugly()
    partName = cls._getPartName()
    if partName is not None:
      ugly.setPartName(partName)
    return ugly

  @classmethod
  def _getTakenCall(
      cls,
      key: str,
      name: str,
      gives: Tuple[str, str, str],
      takes: Tuple[Tuple[str, str, str], ...],
  ) -> Any:
    """
    Gives the function of C that C++ calls in the place of one function
    of Qt this class of a program wrote anew, making it at the first
    asking and keeping it on the class; see '_createTakenCall'.
    """
    kept = cls.__dict__.get('__taken_calls__', None)
    if kept is None:
      kept = dict()
      type.__setattr__(cls, '__taken_calls__', kept)
    try:
      return kept[key]
    except KeyError:
      kept[key] = cls._createTakenCall(name, gives, takes)
      return kept[key]

  @classmethod
  def _createTakenCall(
      cls,
      name: str,
      gives: Tuple[str, str, str],
      takes: Tuple[Tuple[str, str, str], ...],
  ) -> Any:
    """
    Makes the function C++ calls in the place of one function of Qt
    that this class of a program wrote anew, as 'paintEvent'.

    What the function does when Qt calls it
    ---------------------------------------

    1. While an exception is kept that is still to be raised, it takes
       nothing: Qt runs its own function.
    2. It finds the cute object by the address C++ hands it. When
       Python has let go of that object, a 'RuntimeError' is kept: the
       function the program wrote went with the object, and running
       Qt's own in its place would hide that.
    3. It turns each thing handed over into what the cute function of
       that name takes, calls the function of the object by its name,
       and turns what that gives into what C++ takes back; see
       '_turnHanded', '_writeReferences' and '_handBack'.
    4. Memory Qt lent the function to fill is taken back as the
       function returns or raises, and what it holds is written into
       Qt's memory when it returned; see '_settleLent'.
    5. Whatever is raised on the way is kept by
       'Rituals.keepException', which has it raised where Python was.

    Qt may call the function from a thread of its own: 'ctypes' takes
    Python's lock for the call, and nothing of one call is shared with
    another.

    Parameters
    ----------

    name : str
      The name of the function, as 'paintEvent'.

    gives : Tuple[str, str, str]
      What Qt's function gives: the word of it as a sigil has it, what
      it is ('nothing', 'number', 'text', 'enum', 'flags', 'address',
      'value', 'list', 'map' or 'memory'), and for a class, an enum or
      a specialization where it is found, as 'QtCore:QSize'.

    takes : Tuple[Tuple[str, str, str], ...]
      The same for each thing Qt's function takes, which may also be
      'text reference', 'number reference', 'chars', and memory with
      its length after it, 'bytes' or 'buffer', whose third place is
      the place of the length among them, as '1'; and, for what the
      cute function of the name takes no argument for, 'length' and
      'number given back'. The Python function has the shape of that
      cute function; see '_turnHanded'.

    Returns
    -------

    Any
      The function of C, as 'Rituals.createCall' makes it.
    """
    nothing = None if gives[1] == 'nothing' else 0
    className = cls.__name__

    def called(selfAddress: int, *handed: Any) -> Any:
      """Called by C++ with the address of the object, what Qt's
      function takes, and the place to write 1 into for a call taken."""
      wasTaken = handed[-1]
      if Rituals.hasKeptException():
        return nothing
      try:
        cuteSide = Ugly.at(selfAddress).getCuteSide()
      except (LookupError, RuntimeError) as gone:
        infoSpec = """Qt called '%s' of a '%s' that Python has let go
        of. Its C++ object is still there and Qt still uses it, but the
        object the program made is gone, and the '%s' the program wrote
        with it. Keep the object for as long as Qt has it, as an
        attribute of the window it is in."""
        info = infoSpec % (name, className, name)
        error = RuntimeError(' '.join(info.split()))
        error.__cause__ = gone
        Rituals.keepException(error)
        return nothing
      lent = []  # type: List[Any]
      try:
        try:
          turned = CuteMixin._turnHanded(name, takes, handed[:-1], lent)
          given = getattr(cuteSide, name)(*turned)
        except BaseException:
          CuteMixin._settleLent(name, lent, False)
          raise
        CuteMixin._settleLent(name, lent, True)
        given = CuteMixin._writeReferences(name, gives, takes, handed[:-1],
                                           given)
        back = CuteMixin._handBack(name, gives, given)
      except BaseException as exception:
        Rituals.keepException(exception)
        return nothing
      wasTaken[0] = 1
      return back

    words = (*(word for word, _, _ in takes),)
    return Rituals.createCall(gives[0], words, called)

  @classmethod
  def _findRealClass(cls, address: int) -> Any:
    """
    Gives the cute class of the C++ class a QObject at an address
    really is, when there is one and it is built on the class this is
    called on. When there is none, the classes that C++ class is built
    on are asked in turn, the nearest first, and the first that has a
    cute class gives it. It ends at the class this is called on.

    Qt hands an object over as the class a function names, as
    'QAbstractItemModel *' for 'QListWidget::model()', while the object
    is of a class built on that one, as 'QListModel'. Every QObject
    says which class it is, through its 'metaObject()', and which class
    that one is built on, through 'superClass()'. So a child of a
    QCalendarWidget that Qt hands out as a QObject, and that is of a
    class Qt writes inside its own code on top of QTableView, is a
    QTableView here.
    """
    meta = Rituals.callFrom(
        'QtCore', 'ritual_ZNK7QObject10metaObjectEv', address)
    while meta:
      #  'const char *QMetaObject::className() const', which Qt never
      #  gives as null, comes as the address of its first character.
      chars = Rituals.callFrom(
          'QtCore', 'ritual_ZNK11QMetaObject9classNameEv', meta)
      name = ctypes.string_at(chars).decode('ascii', 'replace')
      if name == cls.__name__:
        return cls
      for partName in Rituals.getComponents():
        part = importlib.import_module('..%s' % partName, __package__)
        try:
          found = getattr(part, name)
        except AttributeError:
          continue
        if isinstance(found, type) and issubclass(found, cls):
          return found
      meta = Rituals.callFrom(
          'QtCore', 'ritual_ZNK11QMetaObject10superClassEv', meta)
    return cls

  @classmethod
  def _cuteAnew(cls, address: int) -> Any:
    """
    Gives a new object of the class this is called on, made around the
    address of a C++ object that C++ made itself, whatever cute object
    stood at that address before. No C++ object is created for it, and
    its '__init__' does not run. In a class that is a QObject, Qt
    watches the C++ object from here on; see 'Ugly.watch'. A QObject is
    made of the cute class of what it really is, by its meta object, see
    '_findRealClass', and so is an event, by its type, see
    'EventClasses'.

    '_cuteAt' ends with this when no cute object stands for the C++
    object yet.

    Parameters
    ----------

    address : int
      Where the C++ object is.
    """
    if cls.__watched_by_qt__:
      cls = cls._findRealClass(address)
    elif any(part.__dict__.get('__qt_class__', None) == 'QEvent'
             for part in cls.__mro__):
      cls = EventClasses.findRealClass(cls, address)
    cuteSide = cls.__new__(cls)
    ugly = cls._createUgly()
    ugly.setAddress(address)
    if cls.__watched_by_qt__:
      ugly.watch()
    ugly.setCuteSide(cuteSide)
    cuteSide.__ugly_side__ = ugly
    cuteSide._notePartAddresses(ugly)
    return cuteSide

  @classmethod
  def _cuteAt(cls, address: Optional[int]) -> Optional[Any]:
    """
    Gives the cute object standing for the C++ object at an address
    that a ritual gave back. A cute function giving an object back ends
    with this:

      address = self.uglySide.call('ritual_ZNK7QObject6threadEv')
      return QThread._cuteAt(address)

    What comes back
    ---------------

    - None, when the address is None: C++ answered with no object.
    - The cute object that stands for that C++ object already, when
      there is one. It is given as it is, whatever class it has.
    - Otherwise a new object of the class this is called on, made
      around the address. No C++ object is created for it, and its
      '__init__' does not run: it stands for an object C++ made itself,
      as the thread Python runs in. In a class that is a QObject, Qt
      watches the C++ object from here on; see 'Ugly.watch'.

    Nothing keeps a cute object made here alive but the one who asked
    for it. Asked again after it is gone, a new one is made.

    Parameters
    ----------

    address : Optional[int]
      What the ritual gave back: an address, or None.

    Returns
    -------

    Optional[Any]
      A cute object, or None.
    """
    if address is None:
      return None
    try:
      return Ugly.at(address).getCuteSide()
    except LookupError:
      pass
    return cls._cuteAnew(address)

  @classmethod
  def _cuteOwning(cls, address: int) -> Any:
    """
    Gives a new cute object around a C++ object that a ritual has just
    made as a copy for Python. A cute function giving a value back ends
    with this:

      address = self.uglySide.call('ritual_ZNK5QSize10transposedEv')
      return QSize._cuteOwning(address)

    What comes back
    ---------------

    A new object of the class this is called on, made around the
    address. Its '__init__' does not run. Python owns the C++ object:
    it is removed when the cute object goes, by the ritual the class
    names in '__delete_ritual__', and it is not removed as the program
    ends.

    Parameters
    ----------

    address : int
      What the ritual gave back: where the copy is.

    Returns
    -------

    Any
      The cute object.

    Raises
    ------

    TypeError
      The class names no '__delete_ritual__': its C++ objects are no
      values, and Python owns none of them.
    """
    if cls.__delete_ritual__ is None or cls.__watched_by_qt__:
      infoSpec = """'%s' names no '__delete_ritual__' of its own, or is
      a QObject, which Qt alone removes, so Python owns no C++ object of
      it. An object Qt hands out by its address is given to
      '_cuteAt'."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    cuteSide = cls.__new__(cls)
    ugly = cls._createUgly()
    ugly.setAddress(address)
    ugly.setDeleteRitual(cls.__delete_ritual__)
    ugly.setCuteSide(cuteSide)
    cuteSide.__ugly_side__ = ugly
    cuteSide._notePartAddresses(ugly)
    return cuteSide

  def _holdShared(self, partName: str, tag: str, held: int) -> int:
    """
    Keeps a copy of a shared pointer of C++ to the C++ object, so that
    the object lives as long as this cute object, and gives the address
    of the copy to pass on. One copy for each kind of pointer, by the
    tag of its rituals, is enough: a second is removed at once, and the
    one kept goes when this cute object goes, by 'ritual_drop_<tag>'.
    """
    holds = self.__smart_holds__
    if holds is None:
      holds = self.__smart_holds__ = dict()
    dropRitual = 'ritual_drop_%s' % tag
    if tag in holds:
      Rituals.callFrom(partName, dropRitual, held)
      return holds[tag]
    holds[tag] = held
    dropping = weakref.finalize(
        self, Rituals.callFrom, partName, dropRitual, held)
    dropping.atexit = False
    return held

  @staticmethod
  def _sharedOf(
      cuteSide: Optional[Any],
      partName: str,
      tag: str,
  ) -> Optional[int]:
    """
    Gives what a ritual takes in the place of a cute object that Qt
    takes as a shared pointer, as 'QSharedPointer<QFileDialogOptions>':
    the address of the copy of such a pointer the object holds, or None
    for None, a pointer to no object. See 'SmartPointerExpert'.

    An object that holds none gets a first one, made by the ritual
    'ritual_share_<tag>' of 'partName'; the tag names the class whose
    ritual file has it and the pointer, as
    'QPlatformFileDialogHelper__qsp_QFileDialogOptions'. The pointer
    takes the C++ object over, and removes it when its last copy goes,
    the one this object holds among them. So Python must own the object
    alone until then: a value Python made, or a QObject with no parent.

    Raises
    ------

    TypeError
      The object is not Python's alone: Qt or another object holds it,
      and a shared pointer would remove it a second time.
    """
    if cuteSide is None:
      return None
    holds = cuteSide.__smart_holds__ or dict()
    if tag in holds:
      return holds[tag]
    ugly = cuteSide.uglySide
    alone = ugly.isOwned() or (ugly.isWatched() and not ugly.hasParent())
    if not alone:
      infoSpec = """A shared pointer cannot be made to this %s: Python
      does not own it alone, and the pointer would remove it a second
      time. Pass one Qt gave as a shared pointer, or one Python made."""
      info = infoSpec % type(cuteSide).__name__
      raise TypeError(' '.join(info.split()))
    address = ugly.getAddress()
    ugly.disown()
    held = Rituals.callFrom(partName, 'ritual_share_%s' % tag, address)
    return cuteSide._holdShared(partName, tag, held)

  @classmethod
  def _cuteShared(
      cls,
      held: Optional[int],
      partName: str,
      tag: str,
  ) -> Optional[Any]:
    """
    Gives the cute object standing for the C++ object a shared pointer
    points at, of which a ritual just gave a copy made for Python, as a
    cute function giving a 'QSharedPointer<QFileDialogOptions>' ends:

      address = Rituals.callFrom('QtGui', 'ritual_...create...')
      return QFileDialogOptions._cuteShared(
          address, 'QtGui', 'QFileDialogOptions__qsp_QFileDialogOptions')

    The object is read through the copy by 'ritual_get_<tag>', and holds
    the copy, so the C++ object lives as long as the cute object; see
    '_holdShared'. Python does not own the object
    itself: the pointer removes it when its last copy goes.

    Returns
    -------

    Optional[Any]
      The cute object, or None where the pointer points at none.
    """
    if held is None:
      return None
    address = Rituals.callFrom(partName, 'ritual_get_%s' % tag, held)
    if not address:
      Rituals.callFrom(partName, 'ritual_drop_%s' % tag, held)
      return None
    cuteSide = cls._cuteAt(address)
    cuteSide._holdShared(partName, tag, held)
    return cuteSide

  @classmethod
  def _cuteTaken(cls, address: Optional[int]) -> Optional[Any]:
    """
    Gives the cute object standing for a C++ object that a ritual took
    out of a 'std::unique_ptr' Qt gave back, which Python owns from here
    on: a value is removed when the cute object goes, by the class's
    '__delete_ritual__'; a QObject with no parent is removed by Qt's
    'deleteLater' when the program lets go of it, as one Python made;
    see 'Ugly.letGo'. A class naming no '__delete_ritual__' cannot be
    removed, and its object stays. None for no object.
    """
    if address is None:
      return None
    if cls.__watched_by_qt__:
      cuteSide = cls._cuteAt(address)
      ugly = cuteSide.uglySide
      if not ugly.hasParent():
        letting = weakref.finalize(cuteSide, ugly.letGo)
        letting.atexit = False
      return cuteSide
    if cls.__delete_ritual__ is None:
      return cls._cuteAt(address)
    return cls._cuteOwning(address)

  @classmethod
  def _cuteInside(cls, address: int, holder: Any) -> Any:
    """
    Gives a new cute object standing for a C++ object that lives inside
    another, as a data member of a struct that is a value of a class: a
    cute function reading such a member in place ends with this:

      address = self.uglySide.call(
          'ritual_get_9QTextEdit14ExtraSelection6cursor')
      return QTextCursor._cuteInside(address, self)

    What comes back
    ---------------

    A new object of the class this is called on, standing for the member
    itself: a change made through it is a change of the member, as in
    C++. Its '__init__' does not run. Python does not own the C++ object,
    which is part of the one it lives inside, and never removes it. The
    new object holds 'holder', so the C++ object holding the member lives
    as long as it is held. 'Ugly.at' does not find it by its address,
    which may be the address of the holder itself.

    Parameters
    ----------

    address : int
      What the ritual gave back: where the member is.

    holder : Any
      The cute object the member is of.

    Returns
    -------

    Any
      The cute object.
    """
    cuteSide = cls.__new__(cls)
    ugly = cls._createUgly()
    ugly.setInnerAddress(address)
    ugly.setCuteSide(cuteSide)
    cuteSide.__ugly_side__ = ugly
    cuteSide.__held_inside__ = holder
    return cuteSide

  def _standOn(self, *others: Any) -> None:
    """
    Tells that the C++ object of this cute object reads the C++ object
    of each of 'others' for as long as it lives, its removal included,
    as Qt's iterator reads its iterable: its destructor asks the
    iterable how to remove what it holds. A function giving an iterator
    of an iterable ends with it, and so does a copy of an iterator,
    which stands on what the iterator copied stands on:

      iterator = self._ownIterator(address)
      iterator._standOn(self)
      return iterator

      self._standOn(*(it.__stands_on__ or ()))

    Each of 'others' is from here on

    - held by this cute object, so that it lives as long as this one,
      and a use of this one never reads a C++ object that is gone; and
    - removed after it: its C++ object waits for the C++ object of this
      one to be removed, whichever cute object goes first, and in
      whatever order Python's collector takes them; see 'Ugly.standOn'.

    It may be called before the C++ object is made, in an '__init__':
    'Ugly.standOn' is then told as it is made. Nothing else in a
    class is needed: the rule lives in 'Ugly'.

    Raises
    ------

    TypeException
      One of 'others' is no cute object.

    RuntimeError
      Python does not own the C++ object of this one; see
      'Ugly.standOn'. Raised where the C++ object is made, when it is
      not yet.
    """
    for other in others:
      if not isinstance(other, CuteMixin):
        raise TypeException('other', other, CuteMixin)
    self.__stands_on__ = (*(self.__stands_on__ or ()), *others)
    ugly = self.__ugly_side__
    if ugly is None:
      return
    for other in others:
      ugly.standOn(other.uglySide)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
