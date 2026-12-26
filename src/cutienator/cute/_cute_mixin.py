"""
CuteMixin provides shape
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import atexit
import copy
import ctypes
import gc
import importlib
import math
import re
import sys
import threading
import weakref
from pathlib import Path
from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.dispatch import Dispatcher
from worktoy.mcls import BaseObject, BaseSpace
from worktoy.utilities import typeCast
from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException

from ..occult import HalfAddress, Rituals, Ugly
from ._bytes_like import BytesLike
from ._checked_properties import CheckedProperties
from ._cute_flags import CuteFlags
from ._cute_halves import CuteHalves
from ._cute_join import CuteJoin
from ._cute_num import CuteNum
from ._cute_space import CuteSpace
from ._event_classes import EventClasses
from ._plain_value import PlainValue
from ._posted_events import PostedEvents
from ._put_on_object import PutOnObject
from ._signal import Signal

#  A place for a value in a format of 'printf', as Qt reads it; see
#  '_checkPrintf'.
PRINTF_PLACE = re.compile(
    r"%(?:%|(?P<flags>[-+ #0']*)(?P<width>\*|\d*)(?:\.(?P<digits>\*|\d*))?"
    r'(?P<size>hh|h|ll|l|L|q|j|z|t)?(?P<kind>[a-zA-Z])?)')

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Any, Callable, Dict, Iterable, List, Tuple


#  For each thread, the cute objects whose C++ objects are being made, each
#  with its Ugly; see 'CuteMixin._makingNow'.
MAKING = threading.local()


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
    Of a QObject Qt tells more once the call has run: whether it has a
    parent now, and what it was handed to; see 'Ugly.handOver'. The one
    an object is made with as its parent is not kept by its child.

    An object of a class of Qt named in '__lent_classes__', as a
    QPainter or a QByteArray, is never removed by Qt, and read for the
    call alone: Python goes on owning it. What a QRhi makes, as a
    QRhiTexture, is named there too: Qt keeps its address and never
    removes it, and nor does Python. Handed to the ritual making a
    C++ object, as 'QDataStream(data, mode)', the object made holds it
    as well, as below. The few functions of Qt that keep the address of
    one give '_keptAddressOf' or '_giveAddress' in the place of this.

    A class of Qt named in '__borrowed_classes__', as 'QPaintDevice',
    is only borrowed: Qt never keeps nor removes it, as a QPainter
    paints on its device and lets go. Handed so to the ritual making a
    C++ object, as 'QPainter(device)', Python goes on owning it, and the
    object made holds it for as long as it lives; see
    '_createUglySide'. Handed anywhere else it is disowned as above, as
    nothing here knows who borrows it, nor for how long; a function
    that knows gives '_lentAddressOf' in its place.
    """
    if cuteSide is None:
      return None
    if cuteSide.__half_classes__:
      half = cuteSide._halfAs(qtClass)
      if half is None:
        return HalfAddress.of(cuteSide, CuteMixin._addressOf)
      cuteSide = half
    if cuteSide.__looks_first__:
      standIn = cuteSide._lookBeforeHanding()
      if standIn is not None:
        cuteSide = standIn
    uglySide = cuteSide.uglySide
    lent = (qtClass is None or cuteSide.__half_classes__) and (
        cuteSide._isLentClass())
    borrowed = lent or qtClass in CuteMixin.__borrowed_classes__
    keeper = CuteMixin.__borrow_keepers__.get(threading.get_ident(), None)
    if keeper is not None and borrowed:
      keeper.append(cuteSide)
    if qtClass is None:
      address = uglySide.getAddress()
    else:
      address = cuteSide._addressAs(qtClass)
    if not lent and (keeper is None or not borrowed):
      handed = None
      if keeper is not None:
        handed = CuteMixin.__handed_keepers__[threading.get_ident()]
      #  One object may be both, as in 'QPropertyAnimation(w, name, w)'.
      if handed is None or address not in handed:
        uglySide.handOver(address)
      if handed is not None:
        handed.append(address)
    return address

  @staticmethod
  def _refuseNameless(*members: Any) -> None:
    """
    Refuses a member of an enumerating class that has no name, as
    'Qt.DayOfWeek(300)' makes one: Qt looks into a table by its number, and
    reads past the end of it. Where Qt looks first, or takes numbers of the
    program, as 'QEvent.Type(1001)', nothing asks here. Written by hand on
    2026-12-23 (the ledger's P252).

    Parameters
    ----------

    *members : Any
      What the program handed over; None is let be.

    Raises
    ------

    ValueError
      One has no name.
    """
    for member in members:
      if member is None or not type(member).isNameless(member):
        continue
      infoSpec = """'%s' has no member with the number %d: Qt would read past
      the end of what it keeps for them."""
      info = infoSpec % (type(member).__qualname__, member.value)
      raise ValueError(' '.join(info.split()))

  @staticmethod
  def _anAddress(
      number: Optional[int],
      needed: bool = False,
  ) -> Optional[int]:
    """
    Gives a number that a program hands over as an address back as it is,
    where Qt takes the address of something no cute class stands for, as
    'QTextStream(FILE *fileHandle)'. None and 0 are no address.

    No system puts anything at the first 65,536 numbers, so one of them is
    no address but a slip, as the number of a file in 'QTextStream(1)' or a
    number to be told of in 'QMessageLogger().debug(5)', and reading there
    would end the program. OpenGL takes places in a buffer in this way, and
    its functions do not ask here; nor does '_memoryOf', where a number may
    be a note of the program for its own function ('cleanupInfo').

    Parameters
    ----------

    number : Optional[int]
      What was handed over.

    needed : bool
      Whether Qt reads there without a look, so that 0 is refused too.

    Raises
    ------

    ValueError
      It is one of them, or below 0.
    """
    if not number and not needed:
      return None
    number = number or 0
    if number >= 0x10000:
      return number
    infoSpec = """Qt takes the address of something in memory here, and %d
      is none"""
    raise ValueError(' '.join((infoSpec % number).split()))

  @staticmethod
  def _giveAddress(
      cuteSide: Optional[Any],
      qtClass: Optional[str] = None,
  ) -> Optional[int]:
    """
    Gives what a ritual takes in the place of a cute object that Qt
    goes on using after the call, whatever its class: its address, or
    None for None. Python owns it no more. So crosses what a function
    of a program gives Qt, as the QPainter of 'sharedPainter', and a
    text a QStringRef reads, which every QStringRef made of that one
    goes on reading. See '_addressOf'.
    """
    if cuteSide is None:
      return None
    if cuteSide.__half_classes__:
      half = cuteSide._halfAs(qtClass)
      if half is None:
        return HalfAddress.of(cuteSide, CuteMixin._giveAddress)
      cuteSide = half
    if cuteSide.__looks_first__:
      standIn = cuteSide._lookBeforeHanding()
      if standIn is not None:
        cuteSide = standIn
    cuteSide.uglySide.disown()
    if qtClass is None:
      return cuteSide.uglySide.getAddress()
    return cuteSide._addressAs(qtClass)

  @staticmethod
  def _madeOnAddress(
      cuteSide: Optional[Any],
      qtClass: Optional[str] = None,
  ) -> Optional[int]:
    """
    Gives what a ritual making a C++ object takes in the place of a cute
    object the one made only borrows, though Qt keeps others of its
    class, as the QWidget of 'QStylePainter(widget)': its address, or
    None for None. The object made holds it, as one of a class in
    '__borrowed_classes__'; see '_addressOf'.
    """
    if cuteSide is not None and cuteSide.__half_classes__:
      half = cuteSide._halfAs(qtClass)
      if half is None:
        return HalfAddress.of(cuteSide, CuteMixin._madeOnAddress)
      cuteSide = half
    if cuteSide is not None:
      CuteMixin.__borrow_keepers__[threading.get_ident()].append(cuteSide)
    return CuteMixin._lentAddressOf(cuteSide, qtClass)

  @staticmethod
  def _lentAddressOf(
      cuteSide: Optional[Any],
      qtClass: Optional[str] = None,
      holder: Optional[Any] = None,
  ) -> Optional[int]:
    """
    Gives what a ritual takes in the place of a cute object that Qt
    only borrows, as the device of 'QPainter::begin' or the target of
    'QWidget::render': the address as '_addressOf' gives it, or None
    for None. Qt never keeps nor removes such an object, so Python goes
    on owning it, as for '_valueOf'.

    Qt borrows it for the call alone when no holder is named, as
    'render' paints its target and lets go: the caller holds it through
    the call. A holder, as the painter whose 'begin' was handed the
    device, holds it for as long as Qt borrows it, until its
    '_endLending', as 'end' lets go of the device; or else for as long
    as the holder lives.

    Parameters
    ----------

    cuteSide : Optional[Any]
      The cute object, or None for no object.

    qtClass : Optional[str]
      The class of Qt the function takes, as for '_addressOf'.

    holder : Optional[Any]
      The cute object that borrows it until its '_endLending', or None
      for an object borrowed for the call alone.

    Raises
    ------

    TypeException
      'holder' is neither None nor a cute object.
    """
    if holder is not None and not isinstance(holder, CuteMixin):
      raise TypeException('holder', holder, CuteMixin)
    if cuteSide is None:
      return None
    if cuteSide.__half_classes__:
      half = cuteSide._halfAs(qtClass)
      if half is None:
        return HalfAddress.of(
            cuteSide, lambda side, named: CuteMixin._lentAddressOf(
                side, named, holder))
      cuteSide = half
    if cuteSide.__looks_first__:
      standIn = cuteSide._lookBeforeHanding()
      if standIn is not None:
        cuteSide = standIn
    if holder is not None:
      holder.__lent_objects__ = (*(holder.__lent_objects__ or ()), cuteSide)
      #  Removed after the holder, whichever of the two goes first.
      if holder.uglySide.isOwned():
        holder.uglySide.standOn(cuteSide.uglySide)
        holder._readDevice(holder.uglySide, cuteSide)
    if qtClass is None:
      address = cuteSide.uglySide.getAddress()
    else:
      address = cuteSide._addressAs(qtClass)
    #  A note of an earlier call, which had no object, is not this one's.
    Ugly.__handed_over__.pop(address, None)
    return address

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

    One that says so in '__looks_at_value__', as a QModelIndex, whose model
    Qt may read, looks first whether Qt can be handed it, by
    '_lookBeforeHanding'; '_bareValueOf' does without.
    """
    if cuteSide.__half_classes__:
      side = None if qtClass is None else cuteSide._halfAs(qtClass)
      if side is not None and side.__looks_at_value__:
        side._lookBeforeHanding()
    elif cuteSide.__looks_at_value__:
      cuteSide._lookBeforeHanding()
    found = CuteMixin._bareValueOf(cuteSide, qtClass)
    if type(found) is HalfAddress:
      #  Which half is meant shows as the ritual is run; so looks that then.
      found.__looks_at_value__ = True
    return found

  @staticmethod
  def _bareValueOf(cuteSide: Any, qtClass: Optional[str] = None) -> int:
    """Gives what a ritual takes in the place of a value, as '_valueOf',
    where Qt reads nothing but the object itself, as to compare or to copy
    it."""
    if qtClass is not None:
      return cuteSide._addressAs(qtClass)
    if cuteSide.__half_classes__:
      return HalfAddress.of(cuteSide)
    return cuteSide.uglySide.getAddress()

  @staticmethod
  def _filledOf(
      name: str,
      given: Optional[Any],
      listClass: type,
  ) -> Optional[int]:
    """
    Gives what a ritual takes in the place of a list Qt fills for the call
    alone, as the 'QList<QQmlError> *errors' of 'QQmlEngine::importPlugin':
    the address of the C++ list, or None for None.

    A list of Python is refused, though it is taken wherever Qt reads a
    list: what Qt puts into the C++ list made of it would be lost.

    Parameters
    ----------

    name : str
      The name of the argument, for the message.

    given : Optional[Any]
      What the program handed over.

    listClass : type
      The class of the list, as 'QList[QQmlError]'.

    Raises
    ------

    TypeException
      'given' is neither None nor a list of that class.
    """
    if given is None:
      return None
    if not isinstance(given, listClass):
      raise TypeException(name, given, listClass)
    return CuteMixin._valueOf(given)

  @staticmethod
  def _needEvent(event: Any) -> None:
    """
    Refuses None in the place of an event, in a class whose function of Qt
    reads through it. Most have nothing to do in 'resizeEvent' and its like,
    and take None there: programs call 'self.resizeEvent(None)' to lay out
    what they have. Written by hand on 2026-12-23 (the ledger's P244).

    Raises
    ------

    TypeException
      It is None.
    """
    if event is None:
      from ..QtCore import QEvent
      raise TypeException('event', event, QEvent)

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
  def _pathOf(text: str) -> Optional[Path]:
    """
    Gives the path of Python for what Qt gives as a
    'std::filesystem::path', of which a ritual hands on the text. An empty
    path of C++ names nothing, and Python has none: 'Path("")' is the folder
    the program runs in. So None stands for it.
    """
    return Path(text) if text else None

  @staticmethod
  def _memberOf(cuteClass: type, value: Any, name: str) -> Any:
    """
    Gives the member of an enumerating class that 'value' stands for, as
    worktoy's dispatch casts it where a signature names the class: a member
    as it is, or its name or its number. For a function of a class written
    inside another, as 'QTextOption.Tab(50.0, QTextOption.TabType.RightTab)':
    its body cannot name an enumerating class standing beside it, so its
    signature takes any object there, and the function asks this before C++.

    Parameters
    ----------

    cuteClass : type
      The enumerating class.

    value : Any
      What the function was given.

    name : str
      The name of the argument, for the words of the error.

    Raises
    ------

    TypeException
      'value' stands for no member of the class.
    """
    try:
      return typeCast(cuteClass, value)
    except TypeError as cause:
      raise TypeException(name, value, cuteClass) from cause

  @staticmethod
  def _namedNumber(name: str, member: Any) -> int:
    """
    Gives the number of a member of an enumerating class, or of a value of
    flags, a function of Qt is handed that does something undefined with a
    number it has no name for, as 'QRhi::newTexture' with a format: C++ takes
    any number there, and so does an enumerating class here, as
    'QRhiTexture.Format(999)'. Written by hand on 2026-12-22 (the ledger's
    P214).

    Parameters
    ----------

    name : str
      The name of the argument, for the words of the error.

    member : Any
      The member, or the value of flags.

    Raises
    ------

    ValueError
      Qt has no name for the number, or for one of the bits of the flags.
    """
    kind = type(member)
    number = member.value
    if isinstance(member, CuteFlags):
      for flags in kind:
        number &= ~flags.value
      if not number:
        return member.value
    elif not kind.isNameless(member):
      return number
    infoSpec = """'%s' takes what Qt has a name for in '%s', and it has none
    for %d."""
    info = infoSpec % (name, kind.__name__, number)
    raise ValueError(' '.join(info.split()))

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
      texts, each a str or bytes, and no text by itself, whose bytes Qt
      would take for the addresses of texts.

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
    if maker is ctypes.c_char_p and CuteMixin._isOneText(memory):
      infoSpec = """Qt reads a list of texts here, and one text was given,
      a '%s': hand it over in a list, as [text]."""
      raise TypeError(' '.join((infoSpec % type(memory).__name__).split()))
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
          for item in items:
            if isinstance(item, int):
              infoSpec = """Qt reads a text here, and an int, %d, was given
              in the list, which would be taken for the address of one."""
              raise TypeError(' '.join((infoSpec % item).split()))
        made = (maker * len(items))(*items)
        return ctypes.addressof(made), made
      infoSpec = """A '%s' is not taken for this memory: give an object
      with the buffer protocol, as bytes, a bytearray or an
      array.array. Most functions take an address, as an int, as well."""
      raise TypeError(' '.join((infoSpec % type(memory).__name__).split()))
    if BytesLike._isOf(type(memory), ('QByteArray',)):
      #  What 'read' gives (2026-12-24, the ledger's P257).
      if writable:
        return CuteMixin._memoryIn(memory)
      memory = bytes(memory)
    try:
      view = memoryview(memory)
    except TypeError:
      infoSpec = """A '%s' holds no memory to hand Qt: give an object
      with the buffer protocol, as bytes, a bytearray or an
      array.array. Most functions take an address, as an int, as well."""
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
  def _memoryIn(array: Any) -> Tuple[int, Any]:
    """
    Gives the memory of a QByteArray that Qt writes into, as '_memoryOf'
    does: the bytes themselves, as C++ is handed 'array.data()'. What is
    given holds the QByteArray. Written by hand on 2026-12-24 (the ledger's
    P257).
    """
    address = array.uglySide.call('ritual_ZN10QByteArray4dataEv')
    made = (ctypes.c_char * array.size()).from_address(address)
    made.held = array
    return address, made

  @staticmethod
  def _isOneText(memory: Any) -> bool:
    """
    Says whether something handed over for a list of texts is one text by
    itself: a str, or memory whose elements are smaller than the address of
    a text, as bytes, a memoryview of them or what
    'ctypes.create_string_buffer' gives. Written by hand on 2026-12-22 (the
    ledger's P207).
    """
    if isinstance(memory, str):
      return True
    if isinstance(memory, (list, tuple)):
      return False
    try:
      view = memoryview(memory)
    except TypeError:
      return False
    return view.itemsize < ctypes.sizeof(ctypes.c_void_p)

  @staticmethod
  def _memoryHolds(
      given: Tuple[Optional[int], Any],
      count: int,
      each: int,
      function: str,
      empty: bool = False,
      address: bool = True,
  ) -> None:
    """
    Looks whether the memory '_memoryOf' gave for a call holds what a
    function of Qt reads or writes there without a look: 'count' things of
    'each' bytes, from where it begins. A count of 0 or less reads and
    writes nothing. An address given as an int is the program's word, as
    in C++, and is not looked at, save that one below 4096, where no
    program has memory, is refused: 'QMatrix4x4(5)' ended the program. To
    OpenGL such a number is a place in a buffer it holds, and is passed on.
    Written by hand on 2026-12-18 (the ledger's P180): Qt read and wrote past
    the memory it was handed.

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave: the address, and what holds the memory.

    count : int
      How many things Qt reads or writes there.

    each : int
      How many bytes each of them has.

    function : str
      The function of Qt, as 'QIODevice::read', for the words of the
      error.

    empty : bool
      Whether Qt takes no memory, None, there and then reads and writes
      nothing; otherwise it reads or writes at an address of nothing.

    address : bool
      Whether an address given as an int is taken. A function a program
      hands a buffer of its own takes none, as those of a device: any number
      would do for one (the ledger's P217).

    Raises
    ------

    TypeError
      An int was given, and 'address' is False.

    ValueError
      The memory holds less than Qt reads or writes there, or None or a
      number that is no address was given where Qt reads or writes.
    """
    where, made = given
    if made is None and where is not None and not address:
      infoSpec = """Qt's '%s' writes into the memory it is handed, and an
      int, %d, was given, whose address may be anywhere: hand it a writable
      object with the buffer protocol, as a bytearray."""
      raise TypeError(' '.join((infoSpec % (function, where)).split()))
    if count <= 0:
      return
    if made is None:
      if where is None and empty:
        return
      if where is not None and (
          where >= 4096 or function.startswith(('gl', 'QOpenGL'))):
        return
      infoSpec = """Qt's '%s' reaches %d %s in the memory it is handed,
      without a look, and %s was given, which is the address of none: hand
      it memory."""
      need = count * each
      unit = 'byte' if need == 1 else 'bytes'
      info = infoSpec % (function, need, unit, where)
      raise ValueError(' '.join(info.split()))
    if isinstance(made, bytes):
      size = len(made)
    else:
      size = ctypes.sizeof(made)
    if count * each <= size:
      return
    infoSpec = """Qt's '%s' reaches %d %s into the memory it is handed,
    without a look, and the memory holds %d: hand it as much memory, or a
    smaller count."""
    need = count * each
    unit = 'byte' if need == 1 else 'bytes'
    info = infoSpec % (function, need, unit, size)
    raise ValueError(' '.join(info.split()))

  @staticmethod
  def _zeroWithin(
      given: Tuple[Optional[int], Any],
      each: int,
      function: str,
  ) -> None:
    """
    Looks whether the memory '_memoryOf' gave for a call holds a zero of
    'each' bytes, as a function of Qt that reads until it meets one does:
    a text of C, or a length of -1 that says 'until the zero'. Bytes of
    Python have a zero after their last byte, and so hold one where each
    is one byte. An address given as an int and None are left alone, as
    in '_memoryHolds'. Written by hand on 2026-12-18 (the ledger's P180).

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave: the address, and what holds the memory.

    each : int
      How many bytes each thing Qt reads there has; the zero is one of
      them.

    function : str
      The function of Qt, for the words of the error.

    Raises
    ------

    ValueError
      The memory holds no zero, and Qt would read past it looking for
      one.
    """
    address, made = given
    if made is None:
      return
    if isinstance(made, bytes):
      if each == 1:
        return
      data = made
    else:
      data = bytes(made)
    zero = bytes(each)
    found = data.find(zero)
    while found >= 0 and found % each:
      found = data.find(zero, found + 1)
    if found >= 0:
      return
    infoSpec = """Qt's '%s' reads the memory it is handed until it meets a
    zero of %d bytes, without a look, and the memory holds none: put one
    at its end, or hand over a length."""
    info = infoSpec % (function, each)
    raise ValueError(' '.join(info.split()))

  @staticmethod
  def _oneThere(
      thing: Any,
      count: int,
      function: str,
      empty: bool = False,
  ) -> None:
    """
    Looks at a count of things a function of Qt reads or writes from the
    address of one object on, as 'QPaintEngine::drawRects(const QRect *,
    int)': C++ hands it an array of them, and an object a program made is
    one. One that Qt gave by its address may stand in an array of Qt's, and
    the count is then the program's to know, as in C++. Written by hand on
    2026-12-18 (the ledger's P180): Qt read and wrote past the one object.

    Parameters
    ----------

    thing : Any
      The object, a cute object or None.

    count : int
      How many things Qt reads or writes from there on.

    function : str
      The function of Qt, for the words of the error.

    empty : bool
      Whether Qt takes None there and then reads nothing.

    Raises
    ------

    ValueError
      The count is more than one where one object a program made is
      given, or more than none where None is given and Qt reads at an
      address of nothing.
    """
    if count <= 0:
      return
    if thing is None:
      if empty:
        return
      infoSpec = """Qt's '%s' reads %d things from the address it is
      handed, without a look, and None was given."""
      raise ValueError(' '.join((infoSpec % (function, count)).split()))
    if count == 1 or not thing.uglySide.isOwned():
      return
    infoSpec = """Qt's '%s' reaches %d things from the address of the one
    it is handed, without a look, and one '%s' a program made is one:
    give a count of 1, or a list where a form takes one."""
    info = infoSpec % (function, count, type(thing).__name__)
    raise ValueError(' '.join(info.split()))

  def _placeAt(self, place: int, size: int) -> int:
    """
    Gives a place in this object as it is, where there is one: for a function
    of Qt that reads or writes what stands at a place without looking, as
    'QString::at'.

    Parameters
    ----------

    place : int
      The place, 0 for the first.

    size : int
      How many places there are.

    Raises
    ------

    IndexError
      There is no such place.
    """
    if not 0 <= place < size:
      infoSpec = """This '%s' holds %d and has no place %d."""
      raise IndexError(infoSpec % (type(self).__name__, size, place))
    return place

  def _placeFromEnd(self, place: int, size: int) -> int:
    """Gives a place in this object counted from its start, for '[]': a
    negative one is counted from the end, as in a list of Python, -1 for the
    last. See '_placeAt'."""
    if -size <= place < 0:
      return place + size
    return self._placeAt(place, size)

  def _checkPart(self, place: int, count: int, size: int) -> None:
    """
    Looks whether there are as many as a count says in this object, from a
    place on: for a function of Qt that reads or writes a piece without
    looking, as 'QString::sliced'. The place after the last is one for a
    count of 0.

    Parameters
    ----------

    place : int
      The place, 0 for the first.

    count : int
      How many of them are wanted.

    size : int
      How many there are.

    Raises
    ------

    IndexError
      They are not all there.
    """
    if not 0 <= place <= size or not 0 <= count <= size - place:
      infoSpec = """This '%s' holds %d, and has not %d from place %d on."""
      raise IndexError(
          infoSpec % (type(self).__name__, size, count, place))

  @staticmethod
  def _roomFor(count: int, each: int, function: str) -> int:
    """
    Gives a count of things Qt makes room for, where the system has room for
    so many: for a function of Qt that asks for memory and ends the program
    where there is none, as 'QString::resize'. Room for more than a
    megabyte is asked for first, and given back at once: as much as Qt may
    ask for, the next power of two, which it takes where a list grows
    ('qCalculateGrowingBlockSize'). Qt asks for less so often that a check
    of each would cost more than it finds. A count of 0 or less asks for
    nothing.

    Parameters
    ----------

    count : int
      How many.

    each : int
      How many bytes Qt takes for one of them.

    function : str
      The function of Qt, as 'QString::resize', for the words of the error.

    Returns
    -------

    int
      The count, as it was given.

    Raises
    ------

    MemoryError
      The system has no room for so many.
    """
    need = count * each
    if need <= 2 ** 20:
      return count
    #  With the 16 bytes or so of the header Qt puts in front.
    asked = 1 << (need + 32 - 1).bit_length()
    if asked < 2 ** 63 and Rituals.callFrom(
        'QtCore', 'ritual_cute_room', asked):
      return count
    infoSpec = """Qt's '%s' asks for room for %d bytes, and the system
    has not so many: C++ would end the program there."""
    raise MemoryError(' '.join((infoSpec % (function, need)).split()))

  @staticmethod
  def _digitsFor(precision: int, function: str) -> int:
    """
    Gives a number of digits Qt is to write a number with a fraction in,
    where Qt can count them and the system has room for them. Qt counts
    them in an int, adding as many as the whole part has, up to 309, and
    one in the form 'e', and the library it writes with ends the program
    where that overflows; four bytes of room are asked for each digit, for
    the digits and the text Qt makes of them (see '_roomFor').

    Parameters
    ----------

    precision : int
      The number of digits, as Qt's function takes it.

    function : str
      The function of Qt, as 'QString::number', for the words of the error.

    Returns
    -------

    int
      The precision, as it was given.

    Raises
    ------

    OverflowError
      'precision' is so near the largest int that Qt's count overflows.

    MemoryError
      The system has no room for so many digits.
    """
    if precision > 2 ** 31 - 1 - 400:
      infoSpec = """Qt's '%s' counts the %d digits of the precision in an
      int, with those of the whole part, and that overflows: C++ would end
      the program there."""
      raise OverflowError(
          ' '.join((infoSpec % (function, precision)).split()))
    return CuteMixin._roomFor(precision, 4, function)

  @staticmethod
  def _cellsFor(
      size: int,
      count: int,
      other: int,
      each: int,
      function: str,
  ) -> None:
    """
    Looks whether there may be as many more rows, or columns, as a count
    says, before a function of Qt that makes them: a model of Qt or a text
    table counts its cells in an int, and asks for room for them, without a
    look at either. A count of 0 or less makes none.

    Parameters
    ----------

    size : int
      How many rows there are, or columns.

    count : int
      How many more there are to be.

    other : int
      How many columns each row has, or rows each column; a row has at
      least one cell.

    each : int
      How many bytes Qt takes for a cell, at least.

    function : str
      The function of Qt, as 'QStandardItemModel::insertRows', for the
      words of the error.

    Raises
    ------

    OverflowError
      There would be more cells than an int holds.

    MemoryError
      The system has no room for so many: C++ would end the program.
    """
    if count <= 0:
      return
    other = max(other, 1)
    if (max(size, 0) + count) * other > 2 ** 31 - 1:
      infoSpec = """Qt's '%s' counts the cells in an int, and %d more rows
      or columns of %d cells are more than an int holds."""
      raise OverflowError(
          ' '.join((infoSpec % (function, count, other)).split()))
    CuteMixin._roomFor(count * other, each, function)

  @staticmethod
  def _partThere(first: int, count: int, size: int) -> bool:
    """
    Whether there are as many rows, or columns, as a count says, from a
    place on, and at least one: Qt's own look before 'removeRows' and its
    like, done without its 'first + count', which overflows an int where
    'first' or 'count' is large, and so passes, and C++ ends the program.

    Parameters
    ----------

    first : int
      The first place.

    count : int
      How many.

    size : int
      How many there are.
    """
    return 1 <= count and 0 <= first and first + count <= size

  @staticmethod
  def _baseOf(base: int, function: str) -> int:
    """
    Gives a base a function of Qt writes a whole number in, where it is one
    from 2 to 36, as Qt asks: Qt's functions do not look, and with 0 or 1
    their writing of the digits ends the program, with 37 and more it reads
    past its letters.

    Parameters
    ----------

    base : int
      The base.

    function : str
      The function of Qt, as 'QString::number', for the words of the error.

    Returns
    -------

    int
      The base, as it was given.

    Raises
    ------

    ValueError
      The base is not one from 2 to 36.
    """
    if 2 <= base <= 36:
      return base
    infoSpec = """Qt's '%s' writes a whole number in a base from 2 to 36,
    not %d."""
    raise ValueError(' '.join((infoSpec % (function, base)).split()))

  @staticmethod
  def _readBaseOf(base: int, function: str) -> int:
    """
    Gives a base a function of Qt reads a whole number in, where it is 0
    (the base the text itself says, as C does) or one from 2 to 36, as Qt
    asks: Qt's functions do not look, and with another its reading of the
    digits ends the program. Written by hand on 2026-12-18 (the ledger's
    P184).

    Parameters
    ----------

    base : int
      The base.

    function : str
      The function of Qt, as 'QString::toInt', for the words of the error.

    Returns
    -------

    int
      The base, as it was given.

    Raises
    ------

    ValueError
      The base is not 0 and not one from 2 to 36.
    """
    if base == 0 or 2 <= base <= 36:
      return base
    infoSpec = """Qt's '%s' reads digits in a base of 2 to 36, or in the
    base the text says with 0, not in %d."""
    raise ValueError(' '.join((infoSpec % (function, base)).split()))

  @staticmethod
  def _growTo(place: int, each: int, function: str) -> int:
    """
    Gives a place a function of Qt makes its lists grow to, where there may
    be one: Qt makes room for the place and the one before it without a
    look, counting them as 'place + 1' in an int, which overflows for the
    largest place, and with a place below 0 it writes before its list, as
    'QGridLayout::setRowStretch' does.

    Parameters
    ----------

    place : int
      The place, 0 for the first.

    each : int
      How many bytes Qt takes for one place, at least.

    function : str
      The function of Qt, as 'QGridLayout::setRowStretch', for the words of
      the error.

    Returns
    -------

    int
      The place, as it was given.

    Raises
    ------

    IndexError
      The place is below 0.

    OverflowError
      The place is the largest an int holds: Qt's count of the places up to
      it overflows.

    MemoryError
      The system has no room for so many: C++ would end the program.
    """
    if place < 0:
      infoSpec = """Qt's '%s' has no place %d: it would write before its
      first."""
      raise IndexError(' '.join((infoSpec % (function, place)).split()))
    if place >= 2 ** 31 - 1:
      infoSpec = """Qt's '%s' counts the places up to %d in an int, which
      cannot hold one more."""
      raise OverflowError(' '.join((infoSpec % (function, place)).split()))
    CuteMixin._roomFor(place + 1, each, function)
    return place

  @staticmethod
  def _oneMoreFits(place: int, function: str) -> int:
    """
    Gives a place, a row as a rule, where Qt can count one more past it in
    an int: at the largest int that overflows, and Qt goes on as if it had
    gone there, reading what is not there. Written by hand on 2026-12-18
    (the ledger's P184).

    Parameters
    ----------

    place : int
      The place.

    function : str
      The function of Qt, for the words of the error.

    Raises
    ------

    OverflowError
      The place is the largest an int holds, or past it.
    """
    if place >= 2 ** 31 - 1:
      infoSpec = """Qt's '%s' counts one more past %d in an int, which
      overflows: it would read what is not there."""
      raise OverflowError(' '.join((infoSpec % (function, place)).split()))
    return place

  def _callFilled(self, owner: type, name: str, *args) -> Any:
    """
    Calls an abstract method of Qt for its shorter form, the one that
    takes what Qt's header fills in as left out: 'model.rowCount()' is
    'model.rowCount(QModelIndex())'.

    The object is asked by the name, so what a class of a program wrote
    answers, as it does Qt. A class that wrote it as a plain function
    hides the shorter form: 'super().rowCount()' alone leads here then,
    and asking the object again would lead back without an end. There is
    nothing of Qt's to run in that case, as the longest form of the
    class declaring the method says.

    Parameters
    ----------

    owner : type
      The cute class that declares the method.

    name : str
      The name of the method.

    args : Any
      Every argument, Qt's own values in the place of those left out.

    Returns
    -------

    Any
      What the method gives.

    Raises
    ------

    NotImplementedError
      Reached by 'super()' from a class of a program that wrote the
      method.
    """
    for cls in type(self).__mro__:
      if name not in cls.__dict__:
        continue
      if isinstance(cls.__dict__[name], Dispatcher):
        return getattr(self, name)(*args)
      break
    return getattr(owner, name)(self, *args)

  @staticmethod
  def _boundTo(context: Optional[Any], function: Callable) -> Callable:
    """
    Gives a function of the class of an object, read through the class as
    C++ writes '&Receiver::slot', read through the object, 'receiver.slot'
    for 'Receiver.slot'; and any other function as it is. Qt's templates
    taking a 'const QObject *context' call such a function on the context.

    Parameters
    ----------

    context : Optional[QObject]
      The object, or None for none.

    function : Callable
      The function.
    """
    name = getattr(function, '__name__', None)
    if isinstance(name, str) and getattr(
        type(context), name, None) is function:
      return getattr(context, name)
    return function

  @staticmethod
  def _connectIn(
      signal: Any,
      context: Any,
      slot: Any,
      type_: Any = None,
  ) -> Any:
    """
    Connects a function to the signal of an object in the context of
    another one, as Qt's templates taking a 'const QObject *context' do:
    Qt calls the function in the thread of the context, and ends the
    connection when it removes the context or the sender. The rest is as
    'signal.connect(slot, type_)' has it, whose steps these are.

    A function of the class of the context, read through the class as
    C++ writes '&Receiver::slot', is called on the context: with
    'Receiver.slot' it is 'receiver.slot'.

    Parameters
    ----------

    signal : Signal
      The signal read through its object, as 'button.clicked'.

    context : QObject
      The object the connection goes with.

    slot : Callable
      The function. Python holds it as 'connect' does.

    type_ : Union[Qt.ConnectionType, CuteJoin]
      How Qt calls the function; Qt.ConnectionType.AutoConnection when
      left out.

    Returns
    -------

    QMetaObject.Connection
      The connection Qt made, of the first form connected now; an empty
      one, false, when 'UniqueConnection' found the function connected
      to every form already, as Qt gives.

    Raises
    ------

    TypeException
      'type_' is a join of members of another class, or by '&' or '^';
      see 'Signal._readConnectionType'. Nothing is connected then.

    ValueError
      'type_' joins two ways of calling. Nothing is connected then.

    RuntimeError
      Qt refused the connection. Nothing is connected then.
    """
    from ..QtCore import QObject, Qt
    if type_ is None:
      type_ = Qt.ConnectionType.AutoConnection
    slot = CuteMixin._boundTo(context, slot)
    sender = signal._getTiedObject()
    signal._readConnectionType(type_)
    methods = signal._chooseMethods(
        signal._findMethods(sender), slot, sender)
    made = []  # type: List[Any]
    try:
      for method in methods:
        made.append(
            signal._connectMethod(sender, method, slot, context, type_))
    except BaseException:
      #  A form refused after another was connected: none stays.
      for connection in made:
        QObject.disconnect(connection)
      raise
    #  With 'UniqueConnection', a form connected already gives an empty
    #  connection: the one of a form connected now is given.
    for connection in made:
      if connection:
        return connection
    return made[0]

  @staticmethod
  def _keepForQt(
      function: Callable,
      failing: Any,
      shape: Tuple[Any, ...],
      run: Callable,
  ) -> Any:
    """
    Hands Qt a function of Python to keep, through a ritual written by
    hand that 'run' calls, and gives what 'run' gives.

    'run' is called with three numbers, which it hands its ritual: the
    address of a function of C that calls 'function', the address of one
    that lets go of it, and a key. The ritual puts them into a functor of
    C++, which Qt keeps and copies as it sees fit. Qt calling a copy calls
    'function' with what the functor hands over after the key. When the
    last copy goes, 'function' is let go: Python holds it exactly as long
    as Qt may call it. What it raises is kept by 'Rituals.keepException',
    which raises it where Python was, and Qt is told 'failing'. While an
    exception is kept that is still to be raised, 'function' is not
    called, and Qt is told 'failing' at once.

    Parameters
    ----------

    function : Callable
      What Qt is to call, with the numbers and addresses the functor
      hands over, which it turns into what the function of the program
      takes.

    failing : Any
      What Qt is told where the function raised: False, or None for a
      functor giving nothing.

    shape : Tuple[Any, ...]
      The types of C of the function, as ctypes names them: what it gives,
      None for nothing, then what the functor hands it after the key.

    run : Callable
      Calls the ritual with the three numbers.

    Raises
    ------

    NotImplementedError
      This machine has no such ritual. Nothing is kept then.
    """
    import itertools
    state = globals().get('__kept_for_qt__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  each function by its key, with what Qt is told where it raises;
      #  the function of Python every functor calls; the function of C
      #  every functor lets go by; a function of C around the first for
      #  each shape; and the next key.
      waiting = dict()

      def call(key: int, *handed: Any) -> Any:
        """Calls the function kept under a key, for Qt."""
        kept, told = waiting[key]
        if Rituals.hasKeptException():
          return told
        try:
          return kept(*handed)
        except BaseException as exception:
          Rituals.keepException(exception)
          return told

      def drop(key: int) -> None:
        """Lets go of the function kept under a key, for Qt."""
        waiting.pop(key, None)

      state = (
          waiting, call, ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop),
          dict(), itertools.count(1),
      )
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__kept_for_qt__', state)
    waiting, call, drop, shapes, keys = state
    if shape not in shapes:
      shapes.setdefault(shape, ctypes.CFUNCTYPE(
          shape[0], ctypes.c_void_p, *shape[1:])(call))
    key = next(keys)
    waiting[key] = (function, failing)
    try:
      return run(
          ctypes.cast(shapes[shape], ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it. Such a
      #  ritual calls no function of Python while it runs, so nothing else
      #  raises this. Anything else raised once the ritual ran leaves the
      #  function kept: Qt holds the functor.
      waiting.pop(key, None)
      raise

  @staticmethod
  def _takeNumber(address: int, shape: Any, part: str, drop: str) -> int:
    """
    Gives the number a ritual left in memory of C++ made for Python, and
    has the memory removed: what Qt names by another name, as the
    'QFile::Permissions' of 'QFileInfo::permissions', comes by its
    address and not as the number it is.

    Parameters
    ----------

    address : int
      Where the number is, as the ritual gave it.

    shape : Any
      The type of C it has, as 'ctypes.c_int'.

    part : str
      The part of Qt whose ritual removes it.

    drop : str
      The name of that ritual.
    """
    try:
      return shape.from_address(address).value
    finally:
      Rituals.callFrom(part, drop, address)

  @staticmethod
  def _madeMemoryOf(creationCall: Callable) -> Tuple[Any, ...]:
    """
    Gives what '_memoryOf' made or wrapped for the call making a C++
    object, as the memory of 'QImage(data, width, height, format)':
    the second of each pair '_memoryOf' gave that the call holds. Qt
    may keep the address of that memory for as long as the object
    lives, as a QImage reads its pixels there, so '_createUglySide'
    keeps it on the cute object as long. The call is an '__init__'
    function's own, so what it holds are the names of that function.

    Parameters
    ----------

    creationCall : Callable
      The call making the C++ object, as '_noteCreation' noted it.

    Returns
    -------

    Tuple[Any, ...]
      The 'ctypes' arrays and the bytes the call holds as the second of
      a pair, empty where it holds none.
    """
    made = []  # type: List[Any]
    for cell in getattr(creationCall, '__closure__', None) or ():
      try:
        held = cell.cell_contents
      except ValueError:
        #  A name the function has not set, as one of another branch.
        continue
      if not isinstance(held, tuple) or len(held) != 2:
        continue
      if isinstance(held[1], (ctypes.Array, bytes)):
        made.append(held[1])
    return (*made,)

  @staticmethod
  def _startTextsOf(texts: list) -> Tuple[int, int]:
    """
    Gives what a ritual takes in the place of the texts a program was
    started with, as 'sys.argv': where their count is kept, and where
    the first of them is. Qt reads both for as long as its application
    lives, so 'Rituals' keeps them for as long as Python runs.

    In C++ the first text is always the name of the program, and Qt counts
    on one: Qt WebEngine ends a program that hands on none. So an empty
    list, as in 'QApplication([])', stands for that name alone.
    """
    return Rituals.keepStartTexts(texts or [sys.argv[0] or 'python'])

  @staticmethod
  def _findNamed(where: str) -> Any:
    """
    Gives the cute class or enum found at a place written as
    'QtGui:QPaintEvent' or 'QtCore:Qt.FocusPolicy': the part of Qt,
    and then the names leading to it; see 'CuteSpace.findInPart'. The
    part is brought in if it is not yet. The tables
    '__virtual_functions__' name classes that way, since a class file
    cannot bring in every class its functions are handed.
    """
    partName, _, dotted = where.partition(':')
    return CuteSpace.findInPart(partName, dotted)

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
  def _cuteOfHanded(
      how: str,
      where: str,
      handed: Any,
      lentSides: Optional[List[Any]] = None,
  ) -> Any:
    """
    Turns one thing C++ hands a Python function into what the cute
    function takes in that place.

    Parameters
    ----------

    how : str
      What it is: 'number', 'text', 'enum', 'flags', 'address',
      'value', 'list' or 'map'; or 'pair' for a pair of numbers Qt
      hands by its address, as the 'const QPair<int, int> &' of
      'QDesignerLayoutDecorationExtension::insertWidget'. Or 'text
      reference', 'number reference', 'enum reference' or 'list
      reference' for a 'QString &', a number, a member of an enum or a
      list or set by reference, as 'int &' or 'QList<QGeoSatelliteInfo>
      &', that Qt hands the function to change: the function is given
      what it holds, a list as the cute list standing for Qt's own, and
      gives back what it is to hold, see '_writeReferences'. Or
      'memory' for raw memory, as 'void *', or a handle of the system;
      or 'chars' for text as C has it alone, 'const char *'. Memory
      with its length after it, 'bytes' and 'buffer', is turned by
      '_turnMemory'; a number or an object Qt takes back through its
      address, 'number given back' and 'address given back', and the
      length of 'bytes', 'length', are handed to no argument; see
      '_turnHanded'.

    where : str
      Where its cute class or enum is found, as '_findNamed' reads it.
      Empty for a number, for text, for memory and for 'chars'. For a
      number by reference: its type of C, as 'int'. For a pair: the
      types of C of its two numbers, as 'int|int'. For a member of an
      enum by reference: the type of C C++ keeps it in, then where the
      enum is found, as 'int|QtPositioning:QGeoSatelliteInfo.
      SatelliteSystem'. For a list or set, by reference or not: as
      '_findListSpecialization' reads it; for a map, as
      '_findMapSpecialization' does.

    handed : Any
      What C++ handed over: the number, the address of Qt's text, the
      number of the member or of the flags, the address of the C++
      object, of the pair, of what Qt hands by reference, or of the
      memory, None for no address.

    lentSides : Optional[List[Any]]
      Where a cute object made here around a C++ object that is C++'s
      own and lives for the call alone is noted, for '_settleSides': a
      value, a list, a map or an event. None where nothing settles them.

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
      and over. For a pair: a tuple of its two numbers, as the cute
      function of the name takes it, or None for no address. For memory:
      its address as a whole number, or None for no address, as the cute
      function of the name takes it. For 'chars': the text up to the zero
      byte C ends it with, read as UTF-8, as a 'str', or None for no
      text, as the cute function of the name takes it, whose 'str' is
      passed on in UTF-8.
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
    if how == 'pair':
      if handed is None:
        return None
      pair = CuteMixin._findPairShape(where).from_address(handed)
      return pair.first, pair.second
    if how == 'enum reference':
      kindName, _, place = where.partition('|')
      kind = CuteMixin.__reference_numbers__[kindName]
      return CuteMixin._findNamed(place)(kind.from_address(handed).value)
    if how in ('list', 'list reference'):
      wanted = CuteMixin._findListSpecialization(where)
    elif how == 'map':
      wanted = CuteMixin._findMapSpecialization(where)
    else:
      wanted = CuteMixin._findNamed(where)
    if how in ('enum', 'flags'):
      return wanted(handed)
    return CuteMixin._cuteOfLent(how, wanted, handed, lentSides)

  @staticmethod
  def _cuteOfLent(
      how: str,
      wanted: type,
      handed: Any,
      lentSides: Optional[List[Any]] = None,
  ) -> Any:
    """
    Gives the cute object standing for a C++ object Qt hands a function of
    Python, and notes one that lives for the call alone; see
    '_cuteOfHanded', which tells what comes back. A signal hands over what
    Qt passes by a plain reference this way too, as the 'QSqlRecord &' of
    'QSqlTableModel.beforeInsert'; see 'Signal._makeLender'.

    Parameters
    ----------

    how : str
      'address' for an object handed by its address, of which an event
      lives for the call, as one of a class in '__call_classes__' does, and
      an object of the scene graph nothing tells the end of (see
      'SceneUgly.isLoose') is known for it alone; anything else for a value,
      a list or a map, which does.

    wanted : type
      The cute class C++ says the object is of.

    handed : Any
      The address of the C++ object, None for no address.

    lentSides : Optional[List[Any]]
      As for '_cuteOfHanded'.

    An event the program posted is given as the very object it posted, in
    the place of the copy Qt was handed; see 'PostedEvents'. An object of a
    class with '__checked_class__' is given as what it is.
    """
    if PostedEvents.__standing__ and how == 'address':
      if CuteMixin._isEventClass(wanted):
        posted = PostedEvents.lend(handed, wanted, lentSides)
        if posted is not None:
          return posted
    before = None
    if lentSides is not None:
      before = Ugly.sideAt(handed)
    found = wanted._cuteAt(handed)
    if found is not None and not isinstance(found, wanted):
      if not wanted.__checked_class__:
        found = wanted._cuteAnew(handed)
    if lentSides is None or found is None or found is before:
      return found
    if how != 'address' or CuteMixin._isEventClass(wanted) or (
        wanted._isCallClass() or found.uglySide.isLoose()):
      object.__setattr__(found, '__members_read__', [])
      lentSides.append(weakref.ref(found))
    return found

  @staticmethod
  def _isEventClass(cuteClass: type) -> bool:
    """Says whether a cute class is 'QEvent' or built on it."""
    for one in cuteClass.__mro__:
      if one.__dict__.get('__qt_class__', None) == 'QEvent':
        return True
    return False

  @staticmethod
  def _settleSides(name: str, lentSides: List[Any]) -> None:
    """
    Lets go of the C++ objects Qt lent a Python function for the call, as
    the function has returned or raised and before C++ goes on. Where the
    program keeps the cute object of one, as a delegate keeps the index
    'createEditor' is handed, or a model the value of 'setData':

    - a value, a list or a map becomes the program's own: the cute object
      stands from here on for a copy of the C++ object that Python owns;
      see '_standAlone'. It is made where one is kept alone, as most are
      read and let go of.
    - an event is copied by nobody, and Qt removes it after it was
      delivered: every use of it raises 'RuntimeError' from here on. So does
      every use of a painter, which Qt copies for nobody either; see
      '__call_classes__'.

    A cute object that stood for the C++ object before the call, as the
    index a program made and handed Qt, is left as it is.

    Parameters
    ----------

    name : str
      The name of the function, for the message.

    lentSides : List[Any]
      A weak reference to each cute object '_cuteOfHanded' made. It is
      empty after. Or a call that settles an event of the program itself,
      and gives None; see 'PostedEvents.lend'.

    Raises
    ------

    BaseException
      What making a copy raised, the first where several did. The use of
      each object not copied has ended.
    """
    failure = None  # type: Optional[BaseException]
    #  Each is settled once, also where one raises and this runs again.
    references = [*lentSides]
    del lentSides[:]
    for reference in references:
      cuteSide = reference()
      if cuteSide is None:
        continue
      if CuteMixin._isEventClass(type(cuteSide)):
        #  Ended already where Qt deleted it meanwhile, in 'compressEvent'.
        if not cuteSide.uglySide.isEmptied():
          cuteSide._endLoan("Qt lent it to '%s' for that call alone" % name)
        continue
      try:
        cuteSide._standAlone(name)
      except BaseException as exception:
        #  The others are settled all the same.
        failure = exception if failure is None else failure
    if failure is not None:
      raise failure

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

    A number or an object Qt takes back through its address, 'number
    given back' or 'address given back', as the 'qintptr *result' of
    'nativeEventFilter' or the 'QXmlInputSource *&ret' of
    'QXmlEntityResolver::resolveEntity', is no argument of the
    function, as it is none of the cute function of the name: the
    function gives it back all the same, in its place among the things
    given back, '(stopped, result)'. Where Qt handed no place, a null
    'bool *ok', it is written nowhere, as C++ writes 'if (ok) *ok =
    true;'. A whole number too large for its type of C is refused, as
    is a number where Qt holds a 'bool'. Where Qt holds a 'double' or a
    'float', a whole number is taken as well, as '_handBack' takes one.
    What each thing given back may be, and what is written for it, is
    in '_checkGivenBack' and '_writeGivenBack'. Every thing given back
    for what Qt handed by reference is checked before any is written,
    so Qt's are left as they were when one of them is refused. The
    result of the function itself is checked after, by '_handBack',
    which is handed what this gives.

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

    ValueError
      The function gave back another list for a list Qt handed it with
      elements in it; see '_checkGivenBack'.
    """
    places = [(index, how, where) for index, (_, how, where) in enumerate(
        takes) if how in CuteMixin.__reference_kinds__]
    if not places:
      return given
    count = len(places) + (0 if gives[1] == 'nothing' else 1)
    if count == 1:
      given = (given,)
    if not isinstance(given, tuple) or len(given) != count:
      infoSpec = """'%s' has to give back %d things, %s, as Qt hands it
      what it may change, but gave %r."""
      backs = {'number given back': 'the number Qt takes back',
               'address given back': 'the object Qt takes back'}
      said = ', '.join(['its result'] * (count - len(places)) + [
          '%s for its argument %d' % (backs[how], index + 1)
          if how in backs else
          'what it leaves in its argument %d' % (index + 1)
          for index, how, _ in places])
      info = infoSpec % (name, count, said, given)
      raise TypeError(' '.join(info.split()))
    checked = [
        (place, CuteMixin._checkGivenBack(
            name, place, handed[place[0]], value))
        for place, value in zip(places, given[count - len(places):])]
    for (index, how, where), value in checked:
      CuteMixin._writeGivenBack(how, where, handed[index], value)
    return None if gives[1] == 'nothing' else given[0]

  @staticmethod
  def _checkGivenBack(
      name: str,
      place: Tuple[int, str, str],
      address: Optional[int],
      value: Any,
  ) -> Any:
    """
    Checks what a Python function called by Qt gave back for one thing
    Qt handed it by reference or takes back through its address, before
    anything is written, and gives what '_writeGivenBack' writes; see
    '_writeReferences'.

    - 'text reference': a 'str'.
    - 'number reference' and 'number given back': a number of the type
      Qt holds there, which fits its type of C; a whole number for a
      'double' or a 'float' too, and a 'bool' for a 'bool' alone.
    - 'enum reference': a member of the enum, whose number fits the type
      of C C++ keeps it in.
    - 'address given back': an object of the class that Python owns
      alone, or None for no object. Qt takes it as its own and removes
      it, so one Qt holds already, as one given back before, is refused:
      it would be removed twice. Where Qt handed no place, nothing is
      written and nothing is asked of the object.
    - 'list reference': the cute list the function was handed, standing
      for Qt's own and filled in place, which leaves nothing to write,
      given as None. Or another list of the specialization, or a list or
      tuple of Python, or a set or frozenset for a set, made one of the
      specialization, whose elements are then added to Qt's list: Qt's
      list has to hold none, as no ritual of a list clears it.

    Parameters
    ----------

    name : str
      The name of the function, for the messages.

    place : Tuple[int, str, str]
      The place of the argument among what Qt's function takes, what it
      is and where its type is found, as '_cuteOfHanded' reads them.

    address : Optional[int]
      The address C++ handed for it, None where Qt handed no place.

    value : Any
      What the function gave back for it.

    Returns
    -------

    Any
      What '_writeGivenBack' writes: the value as it was given, a list
      made of a list of Python, or None for Qt's own list.

    Raises
    ------

    TypeError
      The thing is of another type than Qt holds there, or an object
      given back for Qt to take is not Python's alone.

    OverflowError
      A whole number does not fit the type of C of its place.

    ValueError
      Another list was given back for a list Qt handed with elements.
    """
    index, how, where = place
    what = "'%s' gives back for its argument %d" % (name, index + 1)
    label = '%s, argument %d given back' % (name, index + 1)
    if how == 'text reference':
      if not isinstance(value, str):
        raise TypeException(label, value, str)
      return value
    if how == 'address given back':
      wanted = CuteMixin._findNamed(where)
      if value is not None and not isinstance(value, wanted):
        raise TypeException(label, value, wanted, type(None))
      if value is not None and address is not None:
        #  Qt takes the object as its own and removes it: one Qt holds
        #  already, as one given back before, would be removed twice.
        ugly = value.uglySide
        if not (ugly.isOwned() or (
            ugly.isWatched() and not ugly.hasParent())):
          infoSpec = """%s a %s Python does not own alone: Qt takes the
          object given back as its own and removes it, and this one is
          Qt's already, as one given back before is, so it would be
          removed a second time. Give back one Python made and still
          owns."""
          info = infoSpec % (what, type(value).__name__)
          raise TypeError(' '.join(info.split()))
      return value
    if how == 'enum reference':
      kindName, _, enumPlace = where.partition('|')
      wanted = CuteMixin._findNamed(enumPlace)
      if not isinstance(value, wanted):
        raise TypeException(label, value, wanted)
      CuteMixin._checkWhole(
          CuteMixin.__reference_numbers__[kindName], value.value, what,
          kindName)
      return value
    if how == 'list reference':
      return CuteMixin._checkListGivenBack(label, where, address, value)
    kind = CuteMixin.__reference_numbers__[where]
    wanted = float if kind in (ctypes.c_float, ctypes.c_double) else int
    if kind is ctypes.c_bool:
      wanted = bool
    #  A whole number is a number with a fraction too, as for a
    #  function giving a 'double'; see '_handBack'.
    taken = (int, float) if wanted is float else wanted
    if not isinstance(value, taken) or isinstance(value, bool) and (
        kind is not ctypes.c_bool):
      infoSpec = """'%s' has to give back a '%s' for its argument %d,
      but gave %r."""
      info = infoSpec % (name, wanted.__name__, index + 1, value)
      raise TypeError(' '.join(info.split()))
    CuteMixin._checkWhole(kind, value, what, where)
    return value

  @staticmethod
  def _checkListGivenBack(
      label: str,
      where: str,
      address: int,
      value: Any,
  ) -> Any:
    """
    Checks the list a Python function called by Qt gave back for a list
    Qt handed it by reference, 'list reference'; see '_checkGivenBack'.

    Parameters
    ----------

    label : str
      Names the function and the argument, for the messages.

    where : str
      Where the specialization is found, as '_findListSpecialization'
      reads it.

    address : int
      The address of Qt's list.

    value : Any
      What the function gave back for it.

    Returns
    -------

    Any
      None for Qt's own list, filled in place; else the list of the
      specialization whose elements go into Qt's.

    Raises
    ------

    TypeError
      'value' is no list the specialization takes.

    ValueError
      'value' is another list, and Qt's list holds elements.
    """
    held = value.__ugly_side__ if isinstance(value, CuteMixin) else None
    if held is not None and held.getAddress() == address:
      return None
    wanted = CuteMixin._findListSpecialization(where)
    if not isinstance(value, wanted):
      cast = wanted.__cast_as__(value)
      if cast is NotImplemented:
        cast = wanted.__convert_as__(value)
      if cast is NotImplemented:
        taken = (list, tuple)
        if not where.startswith('QList|'):
          taken = (set, frozenset, list, tuple)
        raise TypeException(label, value, wanted, *taken)
      value = cast
    size = CuteMixin._cuteOfHanded('list reference', where, address).size()
    if size:
      infoSpec = """%s is another list than the one Qt handed it, which
      holds %d elements, and no ritual of a list clears Qt's: add to the
      list handed over, and give that back."""
      info = infoSpec % (label, size)
      raise ValueError(' '.join(info.split()))
    return value

  @staticmethod
  def _writeGivenBack(
      how: str,
      where: str,
      address: Optional[int],
      value: Any,
  ) -> None:
    """
    Writes what '_checkGivenBack' gave for one thing a Python function
    called by Qt gave back into the place Qt handed for it.

    - Text is written into Qt's text, and a number or the number of a
      member into the place, each as its type of C has it.
    - For a list, the elements of the list given back are added to Qt's
      own, the cute list standing for it; nothing for Qt's own list.
    - For an object Qt takes back, 'address given back', as the
      'QXmlInputSource *&ret' of 'QXmlEntityResolver::resolveEntity':
      the address of the object, as '_addressOf' gives it, or no
      address for None. Qt removes the object once it has read it, as
      QXmlSimpleReader does after 'resolveEntity' (qxml.cpp), so Python
      lets go of it as its own: Python never removes it. Its cute
      object is held as a value given back is, until the next thing
      given back in the same thread, so that a function a class of a
      program wrote on it is there while Qt reads it right after; see
      'Rituals.keepGiven'.
    - Nothing is written where Qt handed no place, as for a null 'bool
      *ok'.

    Parameters
    ----------

    how : str
      What it is, as '_cuteOfHanded' reads it.

    where : str
      Where its type is found, as '_cuteOfHanded' reads it.

    address : Optional[int]
      The address C++ handed for it, None where Qt handed no place.

    value : Any
      What '_checkGivenBack' gave.
    """
    if address is None:
      return
    if how == 'text reference':
      Rituals.writeText(address, value)
      return
    if how == 'list reference':
      if value is None:
        return
      view = CuteMixin._cuteOfHanded(how, where, address)
      adding = view.append if where.startswith('QList|') else view.insert
      for element in value:
        adding(element)
      return
    if how == 'address given back':
      written = None
      if value is not None:
        qtClass = CuteMixin._findNamed(where).__dict__.get(
            '__qt_class__', None)
        Rituals.keepGiven(value)
        written = CuteMixin._giveAddress(value, qtClass)
      ctypes.c_void_p.from_address(address).value = written
      return
    if how == 'enum reference':
      kind = CuteMixin.__reference_numbers__[where.partition('|')[0]]
      kind.from_address(address).value = value.value
      return
    CuteMixin.__reference_numbers__[where].from_address(
        address).value = value

  @staticmethod
  def _findPairShape(where: str) -> Any:
    """
    Gives the 'ctypes.Structure' standing for a pair of numbers as C++
    lays it out, as 'std::pair<int, int>', Qt's 'QPair<int, int>', for
    'int|int': 'first' and then 'second', each of the type of C that
    '__reference_numbers__' names, in the places C gives them on every
    system. Made at the first asking and kept in '__pair_shapes__', one
    for each pair of types.

    Parameters
    ----------

    where : str
      The types of C of the two numbers, as 'int|int'.

    Returns
    -------

    Any
      The subclass of 'ctypes.Structure'.

    Raises
    ------

    ValueError
      'where' names other than two types.

    KeyError
      A type is not one of '__reference_numbers__'.
    """
    shapes = CuteMixin.__pair_shapes__
    if where in shapes:
      return shapes[where]
    words = where.split('|')
    if len(words) != 2:
      infoSpec = """A pair is written as the types of C of its two
      numbers, as 'int|int', not as '%s'."""
      raise ValueError(' '.join((infoSpec % where).split()))
    numbers = CuteMixin.__reference_numbers__
    fields = [(side, numbers[word]) for side, word in zip(
        ('first', 'second'), words)]
    shape = type('Pair', (ctypes.Structure,), {'_fields_': fields})
    shapes[where] = shape
    return shape

  @staticmethod
  def _checkPrintf(name: str, text: str, isReal: bool = False) -> str:
    """
    Looks at a format as 'printf' of C has it before Qt hands it there with
    one number: it holds one place for a number at the most, and nothing
    that reads another value. 'printf' takes what lies in memory for each
    further one, and '%n' writes there. Written by hand on 2026-12-24 (the
    ledger's P300).

    Parameters
    ----------

    name : str
      What it is for, for the message, as "'QValueAxis.setLabelFormat'".

    text : str
      The format.

    isReal : bool
      Qt hands over a float whatever the place is for, as the axes of
      QtGraphs do: one for a whole number is made one for a float with no
      decimals, which prints the same.

    Returns
    -------

    str
      The format to hand to Qt.

    Raises
    ------

    ValueError
      It reads more than that number, or is wider than a line.
    """
    if len(text) < 2:
      return text
    places = [found for found in PRINTF_PLACE.finditer(text)
              if found['kind'] and found['kind'] in 'diouxXeEfFgGaAcCsSpn']
    whole = [found for found in places if found['kind'] in 'diu']
    said = None
    if len(places) > 1:
      said = 'has %d places for a number, and there is one' % len(places)
    elif any('*' in found[0] or found['size'] == 'L' for found in places):
      said = 'takes a width or a kind of number that is not handed over'
    elif any(found['kind'] in 'sSpn' for found in places):
      said = 'has a place for something that is no number'
    elif any(len(found[word] or '') > 3 for found in places
             for word in ('width', 'digits')):
      said = 'is wider than a line can be'
    elif isReal and any(found['kind'] in 'oxXcC' for found in places):
      said = 'has a place for a whole number, and Qt hands over a float'
    if said is not None:
      infoSpec = """%s was handed %r, which %s. A percent sign itself is
      written twice."""
      raise ValueError(' '.join((infoSpec % (name, text, said)).split()))
    if isReal and whole:
      one = whole[0]
      new = '%' + one['flags'] + (one['width'] or '') + '.0f'
      return text[:one.start()] + new + text[one.end():]
    return text

  @staticmethod
  def _checkFinite(name: str, *values: float) -> None:
    """
    Refuses a number that is none, 'nan' or 'inf', where Qt goes round for
    ever with it, as a dash that never ends. Written by hand on 2026-12-24
    (the ledger's P297).

    Parameters
    ----------

    name : str
      What they are for, for the message, as "'QPen.setDashOffset'".

    values : float
      The numbers.

    Raises
    ------

    ValueError
      One of them is not finite.
    """
    for value in values:
      if not math.isfinite(value):
        infoSpec = """%s was handed %r, and takes a number that is finite: Qt
        would go round for ever with it."""
        raise ValueError(' '.join((infoSpec % (name, value)).split()))

  @staticmethod
  def _checkWhole(
      kind: Any,
      value: Any,
      what: str,
      named: Optional[str] = None,
  ) -> None:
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

    named : Optional[str]
      The name C++ has for the type, as 'long long', for the message.
      Without one the message names the type by its bits, as 'qint64',
      since 'ctypes' has one type for 'long' and 'long long' where they
      are as long, and names both 'c_long'; 'void *' for an address.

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
    if named is None:
      named = '%s%d' % ('qint' if low else 'quint', bits)
      if kind is ctypes.c_void_p:
        named = 'void *'
    infoSpec = """%s %d, which C++ cannot hold in the %d bits of its
    '%s': the number has to be from %d to %d."""
    info = infoSpec % (what, value, bits, named, low, high)
    raise OverflowError(' '.join(info.split()))

  @staticmethod
  def _turnHanded(
      name: str,
      takes: Tuple[Tuple[str, str, str], ...],
      handed: Tuple[Any, ...],
      lent: List[Any],
      lentSides: Optional[List[Any]] = None,
  ) -> List[Any]:
    """
    Turns what C++ hands a Python function it calls into the arguments
    of the Python function, in Qt's order, with the very shape of the
    cute function of the name, which a program calls: each as
    '_cuteOfHanded' turns it, and memory with its length after it as
    '_turnMemory' does. What the cute function takes no argument for is
    left out: the length of 'bytes', 'length', which the bytes hold, as
    'writeData(data)' takes them; and a number or an object Qt takes
    back through its address, 'number given back' or 'address given
    back', which the function gives back after its result; see
    '_writeReferences'.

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

    lentSides : Optional[List[Any]]
      Where the cute objects made for the call are noted, for
      '_settleSides'; see '_cuteOfHanded'.
    """
    turned = []  # type: List[Any]
    for index, ((_, how, where), one) in enumerate(zip(takes, handed)):
      if how == 'length' or how in CuteMixin.__given_back_kinds__:
        continue
      if how in ('bytes', 'buffer'):
        size = handed[int(where)]
        turned.append(CuteMixin._turnMemory(
            name, how, index, one, size, lent))
        continue
      turned.append(CuteMixin._cuteOfHanded(how, where, one, lentSides))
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
      'value', 'list', 'map', 'shared' or 'memory'), and where its cute
      class or enum is found. A list or set may be given as a list,
      tuple, set or frozenset of Python as well, and a map as a dict,
      which the kind takes, as a call of Qt does. Memory, as 'void *' or
      a handle of the system, is given as its address, a whole number,
      or None for no address.

      'shared' is a smart pointer of C++ that shares the object, as the
      'QSharedPointer<QTextureImageDataGenerator>' of
      'Qt3DRender::QAbstractTextureImage::dataGenerator' or the
      'std::shared_ptr<QAbstractGrpcChannel>' of
      'QQmlAbstractGrpcChannel::channel'. Its word is 'address', and its
      third place is where its cute class is found, then, after a '|',
      the part of Qt whose ritual file has the rituals of the pointer
      and their tag, as 'QtGrpc:QAbstractGrpcChannel|QtGrpcQuick:
      QQmlAbstractGrpcChannel__ssp_QAbstractGrpcChannel' (one word). The
      object, or None for a pointer to none, is handed as '_sharedOf'
      hands it: the address of the copy of the pointer it holds, which
      C++ copies.

    given : Any
      What the Python function gave back.

    Returns
    -------

    Any
      None for a function giving nothing, whatever the Python function
      gave. Else the number, the address of a text of Qt made from the
      'str', the number of the member or of the flags, the address of
      the C++ object, the address of the copy of a shared pointer, or
      the address of the memory.

    Raises
    ------

    TypeError
      The Python function gave something else than Qt's function
      gives, as None where Qt's gives a 'bool'. Or it gave an object
      for a shared pointer that Python does not own alone; see
      '_sharedOf'.

    OverflowError
      The Python function gave a whole number that the type of C of
      Qt's function cannot hold.

    ValueError
      The third place of 'shared' names no part and tag after its '|'.

    None where Qt wants a QVariant, as from the 'data' of a model, is an
    empty QVariant, and nothing is raised for it.
    """
    word, how, where = gives
    if how == 'nothing':
      return None
    if how == 'shared':
      return CuteMixin._handShared(name, where, given)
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
      #  One number of numpy, as 'left.data() < right.data()' gives for the
      #  numbers of an array: its 'bool' and 'int' are none of Python's
      #  (2026-12-23, the ledger's P233).
      given = PlainValue.ofNumber(given)
      if word == 'bool':
        wanted = bool
      elif word in ('float', 'double'):
        wanted = float
      else:
        wanted = int
        if isinstance(given, (CuteNum, CuteFlags, CuteJoin)):
          #  As in C++: 'int type() const override { return Type; }'.
          given = given.value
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
        if cast is NotImplemented:
          cast = wanted.__convert_as__(given)
        given = given if cast is NotImplemented else cast
      fits = isinstance(given, wanted)
    else:
      wanted = CuteMixin._findNamed(where)
      if how == 'value':
        given = BytesLike.fit(wanted, given)
      if how == 'value' and given is None and (
          wanted.__dict__.get('__qt_class__', None) == 'QVariant'):
        #  None where Qt wants a QVariant is an empty one, as a model's
        #  'data' gives for a role it has nothing for (his word of
        #  2026-12-20, the ledger's P103). A forgotten 'return' is not
        #  told there.
        given = wanted()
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
      if not fits and how == 'value':
        #  What C++ makes one of by itself: 'return QColor(Qt::red);' of a
        #  function giving a QBrush.
        fitting = CuteSpace._fitImplicit(wanted, given)
        if fitting is not None:
          given, fits = fitting[0], True
    if not fits:
      infoSpec = """'%s' has to give '%s', as Qt's own does, but gave
      '%s'."""
      info = infoSpec % (name, wanted.__name__, type(given).__name__)
      raise TypeError(' '.join(info.split()))
    if how == 'number':
      if wanted is int:
        CuteMixin._checkWhole(
            Rituals.__sigil_words__.get(word, None), given,
            "'%s' gave" % name, word)
      return given
    if how == 'text':
      return Rituals.giveText(given)
    if how in ('enum', 'flags'):
      return given.value
    #  Qt's function gives the part of the object belonging to its class
    #  of Qt, as a 'QLayoutItem *' of a QLayout, whose QLayoutItem part
    #  begins inside the object; see '_addressAs'.
    qtClass = None
    if how in ('value', 'address'):
      qtClass = wanted.__dict__.get('__qt_class__', None)
    if how in ('value', 'list', 'map'):
      #  Kept for its thread alone, under the number of the thread, also
      #  a thread Qt started itself; see 'Rituals.keepGiven'.
      Rituals.keepGiven(given)
      if qtClass is None:
        #  A list or a map, which C++ names in several ways: that of an
        #  object with several halves is the half of the class found above.
        return int(CuteMixin._valueOf(given._halfOn(wanted)))
      return CuteMixin._valueOf(given, qtClass)
    return CuteMixin._giveAddress(given, qtClass)

  @staticmethod
  def _handShared(name: str, where: str, given: Any) -> Optional[int]:
    """
    Turns what a Python function called by Qt gave back where Qt's gives
    a shared pointer, 'shared', into what C++ takes back: the address of
    the copy of the pointer the cute object holds, as '_sharedOf' gives
    it, which C++ copies, or None for a pointer to no object; see
    '_handBack'. The cute object is kept as a value given back is, see
    'Rituals.keepGiven', so the copy it holds is there until C++ has
    copied it.

    Parameters
    ----------

    name : str
      The name of the function, for the message.

    where : str
      Where the cute class is found, then, after a '|', the part and the
      tag of the rituals of the pointer, as '_handBack' says.

    given : Any
      What the Python function gave back.

    Returns
    -------

    Optional[int]
      The address of the copy of the pointer, or None.

    Raises
    ------

    TypeError
      'given' is neither None nor an object of the class, or Python does
      not own it alone; see '_sharedOf'.

    ValueError
      'where' names no part and tag after its '|'.
    """
    place, _, pointer = where.partition('|')
    partName, _, tag = pointer.partition(':')
    if not partName or not tag:
      infoSpec = """A shared pointer given back is written as where its
      cute class is found, a '|', the part of Qt whose ritual file has
      the rituals of the pointer, a ':' and the tag of those rituals,
      not as '%s'."""
      raise ValueError(' '.join((infoSpec % where).split()))
    wanted = CuteMixin._findNamed(place)
    if given is None:
      return None
    if not isinstance(given, wanted):
      infoSpec = """'%s' has to give '%s', as Qt's own does, but gave
      '%s'."""
      info = infoSpec % (name, wanted.__name__, type(given).__name__)
      raise TypeError(' '.join(info.split()))
    held = CuteMixin._sharedOf(given, partName, tag)
    Rituals.keepGiven(given)
    return held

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
  #  Whether Qt may hand an object over as one of this class that is one of
  #  another, cast without a look, as a reading to the filter of a sensor: it
  #  is then given as what its meta object says. See '_findRealClass'.
  __checked_class__: bool = False
  #  What Qt removes an object of this class together with, in words, as
  #  'its QVideoSink', for a QObject Qt hands out and goes on using without
  #  looking whether it is still there: 'QObject.deleteLater' and
  #  'QObject.setParent' are refused on it. None for every other class.
  __removed_with__: Optional[str] = None
  #  For a class of Qt that is no QObject and whose objects are in one: the
  #  part and the ritual of Qt's function giving that QObject, as
  #  'QGraphicsItem.scene'. See '_findHolderAt'. By hand on 2026-12-23 (the
  #  ledger's P234).
  __holder_ritual__: Optional[Tuple[str, str]] = None
  #  Whether an object of such a class may be given another parent all the
  #  same, as the gradient of a QAreaSeries, which then outlives the series
  #  it was made in: whatever has it lets go of it as it goes.
  __takes_other_parent__: bool = False
  #  The classes of Qt that go on reading an object of this one for as long
  #  as it is their child, each with what gives it back for the message, or
  #  nothing: it takes no other parent there; see 'QObject._refuseLeaving'
  #  (by hand on 2026-12-24, the ledger's P280).
  __stays_in__: Dict[str, str] = {}
  #  The ritual of Qt's QCoreApplication that gives the application, or
  #  nothing; the ritual written by hand that runs the events posted to
  #  objects and gives how many it ran, and Qt's own, which gives nothing,
  #  for a target file that has not the first yet; and the number of the
  #  event 'deleteLater' posts. See '_finishDeletes'.
  __application_ritual__ = 'ritual_ZN16QCoreApplication8instanceEv'
  __posted_ritual__ = 'ritual_cute_send_posted_events'
  __posted_plain_ritual__ = (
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
  #  What Qt hands a function it calls by reference to change, or by
  #  address to take back, which the function gives back after its
  #  result; see '_writeReferences'. And of those, what is handed to no
  #  argument of the function; see '_turnHanded'.
  __reference_kinds__ = (
      'text reference', 'number reference', 'enum reference',
      'list reference', 'number given back', 'address given back',
  )
  __given_back_kinds__ = ('number given back', 'address given back')
  #  The 'ctypes.Structure' of each pair of numbers Qt hands a function
  #  it calls, by the types of C of its numbers, as 'int|int', made at
  #  the first need; see '_findPairShape'.
  __pair_shapes__: Dict[str, Any] = dict()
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
  #  How many removals of QObjects may have been posted: one for each
  #  QObject Python alone held that the program let go of, see
  #  '_letGoOf', and one for each 'deleteLater' a program called; see
  #  '_notePostedRemoval'. And the margin of rounds of the removals
  #  posted '_finishDeletes' runs above the QObjects alive as the rounds
  #  begin: every round but the last lets go of one of those, so a long
  #  chain of them ends too.
  __let_go_count__: int = 0
  __finish_rounds__: int = 64
  #  The classes of Qt that Qt only borrows when it is handed one by its
  #  address: it never keeps one nor removes it. See '_addressOf'.
  __borrowed_classes__ = ('QPaintDevice',)
  #  The classes of Qt whose objects go on reading what they were made
  #  on until their 'end': a QFontMetrics made for a QWidget reads it
  #  once, and a QPainter until it ends. See 'Ugly.readFrom'.
  __reading_classes__ = ('QPainter',)
  #  The classes of Qt whose objects Qt never removes, and reads or
  #  writes for the call alone where it is handed one by its address:
  #  no header of Qt's public API shows one kept, but for what
  #  '_keptAddressOf' and '_giveAddress' are called for. A QEvent is one
  #  (2026-12-22, the ledger's P193): what Qt deletes, it is handed by
  #  'PostedEvents.hand', a copy, by 'postEvent' and its like and in a
  #  'QStateMachine.WrappedEvent'. A class built on
  #  one of them, as QStyleOptionButton, is one too. So are what a QRhi
  #  makes and its batches (the same day, P202): Qt keeps the address of
  #  one, and who made it alone removes it, so there is nothing to hand
  #  over, nor to hold it by. Not in here, as Qt
  #  keeps one or removes it: the items, the events, QPointF
  #  ('QGlyphRun::setRawData'), QMatrix4x4
  #  ('QSGBasicGeometryNode::setRendererMatrix') and QXmlStreamReader
  #  ('QScxmlCompiler'). See '_addressOf'.
  __lent_classes__ = (
      'QPainter', 'QStyleOption', 'QStyleHintReturn', 'QDataStream',
      'QTextStream', 'QCborStreamReader', 'QCborStreamWriter',
      'QCborParserError', 'QJsonParseError', 'QRegularExpressionMatch',
      'QOpenGLPixelTransferOptions', 'QOpenGLFramebufferObject',
      'QByteArray', 'QString', 'QImage', 'QRegion', 'QPalette', 'QRect',
      'QRectF', 'QPoint', 'QSize', 'QTransform', 'QEvent',
      'QRhiResource', 'QRhiResourceUpdateBatch',
      #  Since 2026-12-26 (the ledger's P340): a QDebug writes what it was
      #  told as it is removed, so one given away never wrote anything.
      'QDebug', 'QSqlRecord', 'QSslConfiguration',
  )
  #  Whether the class is one of those, as '_isLentClass' found at the
  #  first object of it handed to Qt. None until then.
  __lent_by_address__: Optional[bool] = None
  #  The classes of Qt, beside the QObjects, whose constructor reads what may
  #  be another by the first use, or does something itself: the clock
  #  (QDeadlineTimer), a file (QImage, QIcon), a folder (QDirIterator), the
  #  language, the font, the colors a program set (QLocale, QFont, QPalette,
  #  QStyleOption), the current context of OpenGL; a QTemporaryDir makes its
  #  folder, a QEventLoopLocker keeps the loop running, a
  #  QDBusUnixFileDescriptor opens its file once more. Python makes the C++
  #  object of one at once, as C++ does, and of any other at the first use.
  #  Beside each stands the application it needs, as 'AppGuard' counts them:
  #  where that is not there yet, C++ could make none, and it waits. Written
  #  by hand on 2026-12-26 (the ledger's P346).
  __prompt_classes__ = {
      'QDeadlineTimer': 0, 'QLocale': 0, 'QTemporaryDir': 0,
      'QSystemSemaphore': 0, 'QDirIterator': 0, 'QStorageInfo': 0,
      'QEventLoopLocker': 0, 'QScopedPropertyUpdateGroup': 0, 'QFont': 0,
      'QPalette': 0, 'QImage': 0, 'QPixmap': 2, 'QIcon': 0, 'QRawFont': 2,
      'QStyleOption': 0, 'QScrollerProperties': 0, 'QPrinter': 2,
      'QDBusConnection': 0, 'QDBusUnixFileDescriptor': 0,
      'QSerialPortInfo': 0, 'QQmlDebuggingEnabler': 0,
      'QQmlTriviallyDestructibleDebuggingEnabler': 0,
      'QQmlModuleRegistration': 0, 'QOpenGLFramebufferObject': 0,
      'QOpenGLFramebufferObjectFormat': 0, 'QOpenGLPaintDevice': 0,
      'QTextCodec': 0, 'QtProtobuf::ProtoTypeRegistrar': 0,
  }
  #  Which application the class needs where it is one of those, -1 where it
  #  is none, as '_isPrompt' found at the first object. None until then.
  __prompt_need__: Optional[int] = None
  #  Whether an object of the class is looked at before Qt is handed it by
  #  its address: '_addressOf' and its like call '_lookBeforeHanding' then.
  #  An event says so until it was looked at.
  __looks_first__: bool = False
  #  The functions of C made for the classes of a program that are no
  #  QObjects, by the class of Qt, the name of the class and the function;
  #  see '_getTakenCall'.
  __lasting_calls__: Dict[Tuple[Any, ...], Any] = dict()
  #  The same for '_valueOf', before Qt is handed the object as a value.
  __looks_at_value__: bool = False
  #  The classes of Qt whose objects Qt makes for the length of one call, on
  #  its stack most of the time, and hands a function of the program by their
  #  address: the painter of 'paint', the option of 'initStyleOption', the
  #  matrix of 'QGraphicsTransform.applyTo'. One the program keeps is its own
  #  after the call, a copy, or cannot be used any more where Qt copies none,
  #  as a QPainter. Until 2026-12-24 (the ledger's P268) that was so for an
  #  event alone: a painter kept from 'paint' read and wrote the memory it
  #  had been in. Not in here, as they live on: items, nodes, commands and
  #  the handlers a program hands an XML reader. See '_cuteOfLent'.
  __call_classes__ = (
      'QPainter', 'QStyleOption', 'QStyleHintReturn', 'QDataStream',
      'QTextStream', 'QMatrix4x4', 'QImage', 'QPalette', 'QPoint', 'QPointF',
      'QSize', 'QLine', 'QLineF', 'QRect', 'QRectF', 'QChar', 'QString',
      'QByteArray', 'QRegularExpressionMatch', 'QSslConfiguration',
      'QNetworkRequest', 'QGeoPositionInfo', 'QModbusDataUnit',
      'QAccessibleEvent', 'QWebEngineUrlRequestInfo',
  )
  #  Whether the class is one of those, as '_isCallClass' found at the first
  #  object of it handed over. None until then.
  __lives_for_call__: Optional[bool] = None
  #  The classes of which an object only views memory of others: a copy of
  #  one views the same memory, which C++ lets go of after the call it was
  #  lent for. See '_standAlone'.
  __viewing_classes__ = ('QByteArrayView', 'QModelRoleDataSpan')
  #  While '_createUglySide' runs the ritual making a C++ object, under
  #  the thread it runs in: the list each cute object handed to it as a
  #  class Qt only borrows goes into. Nothing for a thread at any other
  #  time. See '_addressOf'.
  __borrow_keepers__: Dict[int, List[Any]] = dict()
  #  The addresses of the QObjects the ritual making a C++ object in each
  #  thread is handed, its parent among them; see '_createUglySide'.
  __handed_keepers__: Dict[int, List[int]] = dict()
  #  While a 'paintEvent' of a program runs, under the thread it runs in:
  #  a weak reference to each QPainter begun since. Nothing for a thread
  #  at any other time. See '_readDevice'.
  __painters_begun__: Dict[int, List[Any]] = dict()
  #  In a class whose class of Qt is built on more than one class: for
  #  each class of Qt after the first, the ritual that gives where the
  #  part of an object belonging to it is. None in every other class.
  #  See '_addressAs'.
  __cast_rituals__: Optional[Dict[str, str]] = None
  #  In a class of a program: the names at which what is no function may be
  #  set on an object without a further look; see 'PutOnObject'. Each class
  #  has its own, as one built on it may be built on more of Qt.
  __free_names__ = frozenset()  # type: Any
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
  #  For a function Qt calls itself whose result 'CuteMixin' has no kind
  #  to turn into what C++ takes back: the name of a function of the
  #  class that calls the one the program wrote and turns what it gave,
  #  as "{'relations': '_handRelationsToQt'}" of QAccessibleInterface,
  #  whose Qt takes back a QList of std::pair. C++ calls that one in the
  #  place; what is said of the call names the function of the program.
  #  A key C++ knows one function by, as in '__virtual_functions__', may
  #  name one for that function alone, before its name. A class built on
  #  the class has the table too; see '_createTakenCall'. None for a
  #  class with no such function.
  __virtual_turns__: Optional[Dict[str, str]] = None
  #  The class of what stands for the C++ object of each object of the
  #  class: 'GlUgly' in a class whose functions call OpenGL.
  __ugly_class__: type = Ugly
  #  The properties of Qt whose functions here look first, asked too where
  #  a program or Qt reads or writes one by its name, '*' for every one the
  #  class declares; see 'CheckedProperties'. None in most classes.
  __checked_reads__: Tuple[str, ...] = ()
  __checked_writes__: Tuple[str, ...] = ()
  #  In a class of a program built on several classes of Qt of which none is
  #  built on another, as 'class Worker(QObject, QRunnable)': those classes,
  #  that of the first half first; the classes of its MRO but those of the
  #  other halves; and by the name of each class of Qt asked for so far the
  #  class of its half. Nothing in every other class. See 'CuteHalves'.
  __half_classes__: Tuple[type, ...] = ()
  __main_order__: Optional[Tuple[type, ...]] = None
  __half_names__: Optional[Dict[Optional[str], Optional[type]]] = None

  #  Fallback Variables

  #  Private Variables
  __ugly_side__: Optional[object] = None
  #  What stands for each C++ object but the first of an object with several
  #  halves, by the class of Qt; and, in such a one, the object of the
  #  program, held weakly. See '_halfOn'.
  __other_halves__: Optional[Dict[type, Any]] = None
  __half_of__: Optional[Any] = None
  #  Whether the C++ object asks about such a property itself, wherever Qt
  #  gets to it; see 'CheckedProperties.settleObject'.
  __asks_itself__: bool = False
  #  What makes the C++ object, noted by the '__init__' that was called
  #  and kept until the first use. None when nothing was noted.
  __creation_call__: Optional[Callable] = None
  #  For an object QML makes of a class of a program that is a type of
  #  QML, until its C++ object is there: the address of the memory QML
  #  reserved for that, and of the function of Qt it calls as it goes. See
  #  '_placeUglySide'.
  __placed_at__: Optional[Tuple[int, int]] = None
  #  The bytes the rituals making the C++ object were handed, and the
  #  memory '_memoryOf' made or wrapped for them, kept as long as this
  #  object lives: Qt may keep their address, as a QLatin1String does,
  #  and a QImage made on memory. See 'Rituals.keepBytesIn' and
  #  '_madeMemoryOf'. A function of a class may add bytes of its own
  #  that Qt keeps the address of, as 'QByteArrayMatcher' does, before or
  #  after the C++ object is made: nothing here replaces them.
  __kept_bytes__: Optional[Tuple[Any, ...]] = None
  #  The cute objects the ritual making the C++ object was handed as a
  #  class Qt only borrows, as the device of a QPainter: held so that
  #  they live as long as this one. See '_addressOf'.
  __borrowed_objects__: Optional[Tuple[Any, ...]] = None
  #  The cute objects Qt borrows while this one uses them, as the device
  #  a QPainter's 'begin' was handed: held until '_endLending'. See
  #  '_lentAddressOf'.
  __lent_objects__: Optional[Tuple[Any, ...]] = None
  #  The QIODevice Qt goes on reading or writing through the C++ object
  #  of this one, as a QImageReader reads the one it was made with, alone
  #  in a list; two while a ritual hands over another one, an empty list
  #  for none any more, and None for none so far. See '_holdDevice'.
  __held_device__: Optional[List[Any]] = None
  #  Whether an object of the class, a QObject, writes a device as long as
  #  it lives, and Qt has no way to take that from it: QPdfWriter.
  __lost_without_device__: bool = False
  #  The copies of smart pointers of C++ to the C++ object that Python
  #  holds, by the tag of their rituals; see '_cuteShared'.
  __smart_holds__: Optional[Dict[str, int]] = None
  #  What lets go of each of them; see '_letGoShared'.
  __smart_drops__: Tuple[Any, ...] = ()
  #  For an object that lives inside another, as a data member of a
  #  struct read in place: the object it lives inside, held so that the
  #  C++ object holding the member lives as long as this one. See
  #  '_cuteInside'.
  __held_inside__: Optional[Any] = None
  #  What this one has though it is no child of it; see '_keepsPart'.
  __kept_parts__: Optional[list] = None
  #  For an object standing for what C++ lent a Python function for a
  #  call: a weak reference to each cute object '_cuteInside' made for a
  #  member of it since, as the 'rect' of a style option. A QRhi and what
  #  it makes have it too, as what they give ends with them. None for every
  #  other object. See '_settleSides' and '_noteMember'.
  __members_read__: Optional[List[Any]] = None
  #  At how many of those '_noteMember' looks for the ones that are gone.
  __members_room__: int = 64
  #  The cute objects a program handed this one whose address Qt keeps and
  #  gives back, by a name, as the texture of a QRhiColorAttachment, None
  #  among them; see '_noteHanded'.
  __handed_in__: Optional[Dict[str, Any]] = None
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

  @classmethod
  def _mainOrder(cls) -> Tuple[type, ...]:
    """Gives the MRO of the class, without the classes of Qt of the halves
    after the first where it has several; see 'CuteHalves'."""
    if cls.__main_order__ is None:
      return cls.__mro__
    return cls.__main_order__

  def _lookBeforeReading(self, name: str) -> None:
    """Raises RuntimeError where Qt cannot read a property of the object
    yet, though the cute function for it gives something then. A cute class
    with such a property writes this anew; see
    'CheckedProperties.noteTarget' (2026-12-23, the ledger's P253)."""

  @classmethod
  def _mainClass(cls) -> type:
    """Gives the cute class of Qt the class is, or is built on: that of the
    first half where it has several.

    Raises
    ------

    TypeError
      The class is built on no class of Qt."""
    for one in cls._mainOrder():
      if '__qt_class__' in vars(one):
        return one
    raise TypeError('%s is built on no class of Qt' % cls.__name__)

  @classmethod
  def _halfClasses(cls) -> Tuple[type, ...]:
    """Gives the class of Qt of each C++ object an object of the class
    stands for."""
    return cls.__half_classes__ or (cls._mainClass(),)

  def _halfAs(self, qtClass: Optional[str]) -> Optional[Any]:
    """
    Gives the cute side of the C++ object that is of a class of Qt: the
    object itself, but for an object with several halves; see 'CuteHalves'.

    Parameters
    ----------

    qtClass : Optional[str]
      The class, as Qt names it: 'QGraphicsItem'. None where it is not
      known.

    Returns
    -------

    Optional[Any]
      The object itself for the first half, what stands for the other, see
      '_halfOn', or None where the class is not known, or of neither.
    """
    halves = self.__half_classes__
    if not halves:
      return self
    known = type(self).__half_names__
    try:
      found = known[qtClass]
    except KeyError:
      found = None
      for one in halves:
        if qtClass is not None and any(
            vars(each).get('__qt_class__', None) == qtClass
            for each in one.__mro__):
          found = one
          break
      else:
        #  C++ names a QStringList 'QList<QString>', and a QList[quint32]
        #  'QList<unsigned int>': no two halves are lists.
        template = (qtClass or '').partition('<')
        for one in halves if template[1] else ():
          if any(each.__name__ == template[0] for each in one.__mro__):
            found = one
      known[qtClass] = found
    return None if found is None else self._halfOn(found)

  def _halfOn(self, cuteClass: type) -> Any:
    """
    Gives the cute side of the half of an object with several that is of a
    cute class of Qt; see 'CuteHalves'. For the first it is the object
    itself. For another it is a cute object of that very class, which has
    the C++ object and is made as it is first asked for; to Qt this object
    stands behind it.
    """
    halves = self.__half_classes__
    if not halves or issubclass(halves[0], cuteClass):
      return self
    if self.__other_halves__ is None:
      self.__other_halves__ = dict()
    for one in halves[1:]:
      if not issubclass(one, cuteClass):
        continue
      if one not in self.__other_halves__:
        half = one.__new__(one)
        half.__half_of__ = weakref.ref(self)
        self.__other_halves__[one] = half
      return self.__other_halves__[one]
    return self

  def _frontSide(self) -> Any:
    """Gives the object of the program a half is of, and any other object
    itself; see '_halfOn'."""
    if self.__half_of__ is None:
      return self
    front = self.__half_of__()
    return self if front is None else front

  def _makeOfNothing(self) -> None:
    """
    Makes a half whose '__init__' the program did not call, as C++ does, of
    nothing.

    Raises
    ------

    TypeError
      Its class has no constructor that takes nothing.
    """
    main = self._mainClass()
    try:
      main.__init__(self)
    except DispatchException as error:
      infoSpec = """A '%s' stands for a C++ %s as well, and that cannot be
      made of nothing: call '%s.__init__(self, ...)' in its '__init__'."""
      info = infoSpec % (
          type(self._frontSide()).__name__, main.__name__, main.__name__)
      raise TypeError(' '.join(info.split())) from error

  def _noteCreation(self, cuteClass: type, creationCall: Callable) -> None:
    """
    Notes what makes the C++ object, until the first use. Every
    '__init__' that a program wrote for a constructor of Qt ends with
    this. An object Qt watches, a QObject, is made at once, as C++ and
    PySide make it: its constructor may tie it to other objects, as a
    'QSyntaxHighlighter' to its document or a widget to its parent,
    which has to happen whether or not Python uses it again. So is one of
    the few other classes whose constructor reads what may be another later,
    or does something: 'QDeadlineTimer(1000)' counts from here on; see
    '__prompt_classes__'. And so is whatever is made of another cute object,
    of a list or of memory: that may be another by the first use, and
    'QPointF(point)' is a copy of what the point is now; see '_readsOthers'.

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
    for cls in self._mainOrder():
      if '__qt_class__' in cls.__dict__:
        break
    else:
      cls = cuteClass
    if cls is not cuteClass:
      infoSpec = """A '%s' cannot be made with what a '%s' is made
      with: Qt's %s has no such constructor that Python can call."""
      info = infoSpec % (cls.__name__, cuteClass.__name__, cls.__name__)
      raise TypeError(' '.join(info.split()))
    object.__setattr__(self, '__creation_call__', creationCall)
    if self.__watched_by_qt__:
      self._getUglySide()
    elif self._isPrompt() or self._readsOthers(creationCall):
      #  Made alone: a class whose object stands somewhere, as an iterator in
      #  its list, looks for the place at each use, and is told it later.
      if self.__ugly_side__ is None:
        self._createUglySide()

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
    for cuteClass in self._mainOrder():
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
      class the object is built on first, all the way up. Of an object with
      several halves it is that of the half of the class; see 'CuteHalves'.
    """
    if self.__half_classes__:
      half = self._halfAs(qtClass)
      if half is not None and half is not self:
        return half._addressAs(qtClass)
      #  The first half: a plain number, which nobody has to settle.
      address = int(self.uglySide.getAddress())
    else:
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
    address = int(ugly.getAddress())
    for cuteClass in self._mainOrder():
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
    front = self._frontSide()
    if front is not self:
      #  A half of an object of the program: what stands before the class of
      #  Qt in its classes, and is none of Qt.
      order, generated = type(front).__mro__, type(self)
      return (*(one for one in order[:order.index(generated)]
                if not CuteHalves.isOurs(one)),), generated
    order = self._mainOrder()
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

    The same goes for every function Qt calls itself that a class of
    the program wrote, when the class of Qt it is built on has no
    Cute++ class, no '__take_ritual__' of its own, as QStringListModel:
    the C++ object made is of the class of Qt itself, which takes no
    Python function at all, though a class it is built on, as
    QAbstractListModel, may have one.

    Python would call the function the program wrote, and Qt would go
    on calling its own. So it is refused, loudly, where it would
    otherwise be wrong quietly.

    Raises
    ------

    NotImplementedError
      A class of the program wrote such a function. The message names
      the class and the function, as Qt declares it, or the class of Qt
      with no Cute++ class.
    """
    written, generated = self._findWritten()
    if not written or generated is None:
      return
    taking = generated.__dict__.get('__take_ritual__', None) is not None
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
      if taking:
        continue
      table = holder.__dict__.get('__virtual_functions__', None)
      for name in table or dict():
        for programClass in written:
          if not self._wroteItself(programClass, name):
            continue
          infoSpec = """'%s' writes '%s' anew, a function Qt calls
          itself. cutienator has no Cute++ class for Qt's %s, the class
          '%s' is built on, to hand it to Python, so Qt would never call
          what '%s' wrote."""
          info = infoSpec % (
              programClass.__name__, name, generated.__name__,
              programClass.__name__, programClass.__name__,
          )
          raise NotImplementedError(' '.join(info.split()))

  def _takeOver(self, ugly: Any, put: Optional[str] = None) -> None:
    """
    Hands C++ a Python function for each function of Qt that a class
    of the program wrote anew, as 'paintEvent' in a class built on
    QWidget. '_createUglySide' calls this when the C++ object is made.

    Qt calls such a function itself, from C++. The C++ object Python
    made is of a Cute++ class, in which each such function asks
    the Python function handed over for it, and runs Qt's own when
    none was. Only the functions a class of the program really wrote
    are handed over, and those a program put on the object itself, so
    every other one costs nothing. It is settled
    here, once, until Python lets go of the object: the Ugly is told of
    each, and takes them back then; see 'Ugly.letGo'.

    Parameters
    ----------

    ugly : Any
      The Ugly of the C++ object just made.

    put : Optional[str]
      The one name to hand over, where a program puts a function on an
      object made before; see '_handToQt'.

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
      #  Nothing to hand over: a function written anew was refused by
      #  '_refuseLeftOut' before the C++ object was made.
      return
    ugly.setOurs()
    front = self._frontSide()
    puts = {put} if put is not None else PutOnObject.namesOn(front)
    names = {*puts, *(name for one in written for name in vars(one))}
    if not names:
      return
    address, partName = int(ugly.getAddress()), generated._getPartName()
    #  The names of which C++ took a function already. A class may declare
    #  one again, with a key of its own, and hide the one below it, which
    #  its Cute++ class then does not know, as QHeaderView hides the
    #  'initStyleOption' of QFrame (2026-12-26, the ledger's P344).
    nearer = set()  # type: Set[str]
    for holder in generated.__mro__:
      table = holder.__dict__.get('__virtual_functions__', None) or {}
      before = {*nearer}
      for name in table.keys() & names:
        if name not in puts and not any(
            self._wroteItself(one, name) for one in written):
          continue
        for key, gives, takes in table[name]:
          asked = key.encode()
          if ugly.hasTaken(asked):
            nearer.add(name)
            continue
          call = self._getTakenCall(key, name, gives, takes)
          handed = ctypes.cast(call, ctypes.c_void_p).value
          if Rituals.callFrom(partName, takeRitual, address, asked, handed):
            ugly.noteTaken(partName, takeRitual, asked)
            nearer.add(name)
            continue
          if name in before:
            continue
          infoSpec = """'%s' writes '%s' anew, a function Qt calls
          itself, and the C++ class behind '%s' takes no Python
          function for it, so Qt would never call what was written."""
          info = infoSpec % (type(front).__name__, name, generated.__name__)
          raise TypeError(' '.join(info.split()))

  def _handToQt(self, name: str) -> None:
    """
    Hands C++ a function a program puts on this one object, as in
    'label.mousePressEvent = f', where Qt calls the name itself; see
    'PutOnObject', which calls this before it puts it there. A name Qt does
    not call itself is nothing to C++. For an object whose C++ object is not
    made yet '_takeOver' hands it over at the making. Written by hand on
    2026-12-23 (the ledger's P232).

    Parameters
    ----------

    name : str
      The name.

    Raises
    ------

    RuntimeError
      Qt made the C++ object, which can call no Python, or has removed it.

    NotImplementedError
      cutienator cannot hand the function to Python yet, or has no Cute++
      class for the class of Qt; as '_refuseLeftOut' says of a class.
    """
    for one in self._halfClasses():
      side = self._halfOn(one)
      generated = side._findWritten()[1]
      called, leftOut = False, []  # type: bool, List[str]
      for holder in generated.__mro__:
        called = called or name in (
            holder.__dict__.get('__virtual_functions__', None) or ())
        leftOut.extend((holder.__dict__.get(
            '__virtual_left_out__', None) or {}).get(name, ()))
      if not called and not leftOut:
        continue
      shown = generated.__name__
      if leftOut:
        infoSpec = """Qt calls '%s' of a %s itself: %s. cutienator cannot
        hand that one to Python yet, so Qt would never call what is put on
        the object."""
        info = infoSpec % (name, shown, '; '.join(leftOut))
        raise NotImplementedError(' '.join(info.split()))
      ugly = side.__ugly_side__
      if ugly is not None and not ugly.isOurs() and (
          generated.__dict__.get('__take_ritual__', None) is not None):
        ugly.getAddress()
        hint = """'installEventFilter' hears the events of a QObject.
        """ if self.__watched_by_qt__ else ''
        infoSpec = """Qt calls '%s' itself, and Python did not make this %s:
        Qt did, or the object that Python made of it is gone. So Qt would
        never call what is put on it. %sOr make one of your own and give Qt
        that."""
        info = infoSpec % (name, shown, hint)
        raise RuntimeError(' '.join(info.split()))
      if generated.__dict__.get('__take_ritual__', None) is None:
        infoSpec = """Qt calls '%s' itself, and cutienator has no Cute++
        class for Qt's %s to hand it to Python, so Qt would never call what
        is put on the object."""
        info = infoSpec % (name, shown)
        raise NotImplementedError(' '.join(info.split()))
      if ugly is not None:
        side._takeOver(ugly, name)

  def _askVirtual(self, name: str, *args: Any) -> Any:
    """
    Calls the function of a name that Qt calls itself as C++ would: the one
    the program put on the object, or the one its class has, Qt's or its own.
    An attribute of the program at that name, 'self.rowCount = 3', hides the
    function from the program alone. Written by hand on 2026-12-23 (the
    ledger's P232).
    """
    function = getattr(self, name)
    if not PutOnObject.isFunction(function):
      function = getattr(type(self), name).__get__(self)
    return function(*args)

  def _isAskedNow(self, name: str) -> bool:
    """
    Says whether Qt is calling the function of a name of this object right
    now, in this thread, by a look at the calls that have not returned: what
    the program then hands on to Qt with 'super()' is what Qt itself asked
    for. Written by hand on 2026-12-26 (the ledger's P350).
    """
    frame, asking = sys._getframe(), CuteMixin._askVirtual.__code__
    while frame is not None:
      if frame.f_code is asking and frame.f_locals.get('self') is self:
        return True if frame.f_locals.get('name') == name else False
      frame = frame.f_back
    return False

  def _takeFromQt(self, name: str) -> None:
    """
    Takes a function a program put on this one object back from C++, so that
    Qt's own runs again; see 'PutOnObject'. One a class of the program wrote
    stays with Qt, which calls that one again. Written by hand on 2026-12-23
    (the ledger's P232).
    """
    for one in self._halfClasses():
      side = self._halfOn(one)
      ugly = side.__ugly_side__
      if ugly is None or not ugly.isOurs() or ugly.isGone():
        continue
      written, generated = side._findWritten()
      if any(self._wroteItself(each, name) for each in written):
        continue
      for holder in generated.__mro__:
        table = holder.__dict__.get('__virtual_functions__', None) or {}
        for key, _, _ in table.get(name, ()):
          ugly.dropOneTaken(key.encode())

  @staticmethod
  def _letGoOf(ugly: Any) -> None:
    """
    Lets go of the C++ object of a QObject Python alone held, as the
    program let go of its cute object: 'Ugly.letGo' has Qt's
    'deleteLater' remove it, when no parent holds it, and takes back
    from C++ what the program wrote anew. Counted by
    '_notePostedRemoval', so '_finishDeletes' knows a removal may have
    been posted. The cute object's finalizer calls this.

    Parameters
    ----------

    ugly : Any
      The Ugly of the cute object that went.
    """
    CuteMixin._notePostedRemoval()
    ugly.letGo()

  @staticmethod
  def _notePostedRemoval() -> None:
    """
    Counts a removal of a QObject that may have been posted, in
    '__let_go_count__', so that '_finishDeletes' runs one more round of
    Qt's removals after the round it was posted in. '_letGoOf' counts
    each QObject Python let go of, and the cute 'QObject.deleteLater'
    counts each removal a program asks for, as a function connected to
    'destroyed' does while the rounds run: Qt runs it in no round that
    began before it was posted.
    """
    count = CuteMixin.__let_go_count__ + 1
    type.__setattr__(CuteMixin, '__let_go_count__', count)

  @staticmethod
  def _finishDeletes() -> None:
    """
    Removes, as Python ends, each QObject whose removal Qt was asked
    for by 'deleteLater' and has not got to. Qt would otherwise remove
    them after Python, as the program itself ends: a widget removed
    then ends the program in a crash, the windows of the system being
    gone already, and so does an object that holds a Python function,
    as one connected to its signal, which Qt then lets go of through a
    Python that is gone. Set to run at the end by the first QObject
    made; it does nothing when there is no application.

    One round of Qt's removals runs only those posted before it began.
    A removal may let go of what Python held only through the object
    removed, as the function a connection held, and so of a QObject
    Python alone held, whose removal is posted in that round; see
    '_letGoOf'. It may also run a function connected to 'destroyed'
    that asks for the removal of another QObject by the cute
    'deleteLater'. Each of those is counted, see '_notePostedRemoval',
    so the rounds go on, Python's collector after each, until one in
    which no removal was posted. What a round raises, as a function
    connected to 'destroyed', is raised once the rounds are done.

    Qt posts removals itself as it removes an object: a Qt3DWindow
    removed has the removal of its render aspect posted. Left to Qt,
    that one runs as the program itself ends, after what the aspect
    needs is gone, which ended one such program in five badly (the
    ledger's P6). So a round in which Qt ran any removal is followed by
    another as well, until Qt has none left; see '_runPostedRemovals'.

    Raises
    ------

    RuntimeError
      '__finish_rounds__' rounds more than there were QObjects alive as
      the rounds began each posted a removal: what each removes posts
      another removal, without end. Each removal posted after the last
      round runs after Python is gone.
    """
    if not Rituals.callFrom('QtCore', CuteMixin.__application_ritual__):
      return
    raised = None  # type: Optional[BaseException]
    gc.collect()
    rounds = CuteMixin.__finish_rounds__ + len(Ugly.__by_address__)
    for _ in range(rounds):
      before = CuteMixin.__let_go_count__
      ran = 0
      try:
        ran = CuteMixin._runPostedRemovals()
      except Exception as exception:
        raised = exception if raised is None else raised
      gc.collect()
      if CuteMixin.__let_go_count__ == before and not ran:
        break
    else:
      infoSpec = """Python ends, and Qt's removals posted by
      'deleteLater' were run %d times, each letting go of more QObjects
      whose removals are posted in turn. The removals still posted run
      after Python is gone, which may crash the program."""
      info = infoSpec % rounds
      raise RuntimeError(' '.join(info.split())) from raised
    if raised is not None:
      raise raised

  @staticmethod
  def _runPostedRemovals() -> int:
    """
    Has Qt run the removals 'deleteLater' posted, once, and gives how
    many it ran: those Python asked for and those Qt posted itself. A
    target file of QtCore made before the ritual that counts them was
    written has Qt's own run, which tells nothing: 0 is given then, and
    the removals Qt posts itself are left to Qt, as before.
    """
    try:
      ran = Rituals.callFrom(
          'QtCore', CuteMixin.__posted_ritual__, None,
          CuteMixin.__deferred_delete__)
    except NotImplementedError:
      Rituals.callFrom(
          'QtCore', CuteMixin.__posted_plain_ritual__, None,
          CuteMixin.__deferred_delete__)
      return 0
    return ran or 0

  @classmethod
  def _findPlacing(cls) -> Optional[Tuple[str, str]]:
    """
    Gives the package and the class of Qt whose C++ object an object of
    the class has, where a class of a program built on it may be a type of
    QML, as ('QtQuick', 'QQuickItem'): the nearest cute class there is a
    ritual 'ritual_cute_place_...' of, which makes a C++ object in memory
    QML reserved. None for every other class.
    """
    for cuteClass in cls._mainOrder():
      if '__qt_class__' in vars(cuteClass):
        break
    else:
      return None
    partName = cuteClass._getPartName()
    name = cuteClass.__qt_class__.replace('::', '_')
    if 'ritual_cute_place_%s' % name in Rituals.getSigils(partName):
      return partName, name
    return None

  def _placeUglySide(self) -> int:
    """
    Makes the C++ object of an object of a class of a program in the
    memory QML reserved for it, '__placed_at__', in the place of what the
    '__init__' of the cute class it called would make, and gives its
    address. QML gives it its parent.
    """
    (memory, end), self.__placed_at__ = self.__placed_at__, None
    partName, name = self._findPlacing()
    return Rituals.callFrom(
        partName, 'ritual_cute_place_%s' % name, memory, end)

  def _createUglySide(self, ) -> None:
    """
    Creates the C++ object and the Ugly standing for it, by what the
    '__init__' that was called noted.

    'uglySide' calls this at its first read. In a value class the Ugly
    removes the C++ object when it goes itself. In a class that is a
    QObject, Qt watches the C++ object from here on. For an object of
    a class of a program, each function Qt calls itself that the
    program wrote anew is handed to C++; see '_takeOver'. What the
    ritual making it was handed and Qt may go on reading, the bytes,
    the memory '_memoryOf' gave and the objects Qt only borrows, lives
    as long as the object; see '__kept_bytes__' and
    '__borrowed_objects__'. A QObject made with other QObjects beside its
    parent uses them until Qt removes it; see 'Ugly.settleMade'.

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
    if creationCall is None and (
        self.__half_classes__ or self.__half_of__ is not None):
      self._makeOfNothing()
      if self.__ugly_side__ is not None:
        return
      creationCall = self.__creation_call__
    if creationCall is None:
      infoSpec = """A '%s' cannot be made from Python: no ritual makes
      one. One is given by a function of another class."""
      info = infoSpec % type(self).__name__
      raise TypeError(' '.join(info.split()))
    self._refuseLeftOut()
    ugly = self._createUgly()
    kept = []  # type: List[Any]
    borrowed = []  # type: List[Any]
    handed = []  # type: List[int]
    before = Rituals.keepBytesIn(kept)
    here, keepers = threading.get_ident(), CuteMixin.__borrow_keepers__
    handedKeepers = CuteMixin.__handed_keepers__
    borrowedBefore = keepers.get(here, None)
    handedBefore = handedKeepers.get(here, None)
    keepers[here], handedKeepers[here] = borrowed, handed
    placed = self.__placed_at__ is not None
    making = vars(MAKING).setdefault('sides', [])
    making.append((self, ugly))
    try:
      address = self._placeUglySide() if placed else creationCall()
    finally:
      making.pop()
      Rituals.keepBytesIn(before)
      if borrowedBefore is None:
        del keepers[here], handedKeepers[here]
      else:
        keepers[here], handedKeepers[here] = borrowedBefore, handedBefore
    kept.extend(self._madeMemoryOf(creationCall))
    if kept:
      #  Added to the bytes a function of the class may have kept there
      #  before the first use, which Qt keeps the address of as well.
      self.__kept_bytes__ = (*(self.__kept_bytes__ or ()), *kept)
    if self.__half_classes__:
      #  Of which half it is has to be said wherever it is used.
      address = HalfAddress.of(self, None, address)
    if ugly.__cpp_address__ is None:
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
    #  What it borrows is removed after it, where Python removes it.
    if ugly.isOwned():
      reading = self._standsForOne(self.__reading_classes__)
      for other in borrowed:
        ugly.standOn(other.uglySide)
        if reading:
          self._readDevice(ugly, other)
    taken = []  # type: List[Any]
    if self.__watched_by_qt__:
      if not ugly.isWatched():
        ugly.watch()
      #  A child does not keep its parent, which Python may hold alone.
      #  What else it was handed is settled once it can hold that.
      for other in Ugly.takeHanded(*handed):
        if other.isGone():
          continue
        if other._outlives(address):
          other.keepFor()
        else:
          taken.append(other)
    ugly.setCuteSide(self._frontSide())
    self._notePartAddresses(ugly)
    self._takeOver(ugly)
    #  Only now is the object made: when a function the program wrote
    #  was refused above, the next use raises the same once more.
    object.__setattr__(self, '__ugly_side__', ugly)
    object.__setattr__(self, '__creation_call__', None)
    if borrowed:
      #  After the Ugly, as Python lets go of what an object holds in the
      #  order it came to hold it: a QPainter that goes writes the end of
      #  a PDF file through its QPdfWriter, which has to be whole then.
      self.__borrowed_objects__ = (*borrowed,)
    if self.__watched_by_qt__:
      if not CuteMixin.__finish_noted__:
        type.__setattr__(CuteMixin, '__finish_noted__', True)
        #  Run in the turned order: the removals first.
        atexit.register(Signal.endCalls)
        atexit.register(Ugly.endTaken)
        atexit.register(CuteMixin._finishDeletes)
      #  A QObject made with a parent is held by Qt from the start, and
      #  one made without is Python's alone until Qt takes it; see
      #  'Ugly.keepCuteSide' and '_letGoOf'. The application is kept
      #  as long as the program runs, as PySide6 keeps it, though no
      #  name of the program holds it: 'QCoreApplication(argv)' alone
      #  makes the one every later 'QCoreApplication.instance()' gives.
      #  One QML made is QML's, which removes it.
      if placed or ugly.hasParent() or self._isApplication():
        ugly.keepCuteSide()
      else:
        letting = weakref.finalize(self, CuteMixin._letGoOf, ugly)
        letting.atexit = False
        ugly.noteLetGo()
      #  The signals of the classes of a program, and the methods their
      #  bodies connect; see 'Signal.settleObject'.
      Signal.settleObject(self)
      if self.__checked_reads__ or self.__checked_writes__:
        CheckedProperties.settleObject(self, ugly)
      #  What it was made with beside its parent, as the model of
      #  'QCompleter(model)', once it can hold it; see 'Ugly.settleMade'.
      ugly.settleMade(taken)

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

  def __setattr__(self, name: str, value: Any) -> None:
    """
    Sets an attribute of this object. At a name its class of Qt has a
    function at, that is what the program puts on this one object:
    'label.mousePressEvent = f' has Qt call 'f'; see 'PutOnObject', which
    says what may be put there. QObject writes this anew, as QML has names of
    its own there. Written by hand on 2026-12-23 (the ledger's P232).

    What makes a cute object sets its private fields by 'object.__setattr__',
    so that a new QPoint costs no more for this; and 'ball.x += 1' in a game
    is quick by '__free_names__'.

    Raises
    ------

    AttributeError
      The value is no function, and the name is one of Qt's, on an object of
      a class of Qt itself.

    RuntimeError
      It is a function at a name Qt calls itself, and Qt made the object.
    """
    if (name not in self.__free_names__ or callable(value)) and (
        not name.startswith('_')):
      PutOnObject.prepare(self, name, value)
    super().__setattr__(name, value)

  def __delattr__(self, name: str) -> None:
    """Deletes an attribute of this object. Where it is a function put there
    at a name of Qt, Qt's own is back; see 'PutOnObject'."""
    if PutOnObject.findPut(self, name) is not None:
      self._takeFromQt(name)
    super().__delattr__(name)

  def __copy__(self) -> Any:
    """
    Refuses 'copy.copy'. Python's own copy of a cute object would stand
    for the very C++ object of this one, which no copy of Qt made, and
    share its Ugly: a change through either would change both. A class
    whose C++ objects C++ copies, a value, writes its own '__copy__', by
    Qt's copy constructor; see '_copyRefused' for one that does not yet.

    Raises
    ------

    TypeError
      Always, here.
    """
    raise self._copyRefused('copy.copy')

  def __deepcopy__(self, memo: Dict[int, Any]) -> Any:
    """
    Refuses 'copy.deepcopy', as '__copy__' refuses 'copy.copy': the
    copy would have an Ugly of its own at the very C++ object of this
    one, and at the watcher Qt tells its removal by, both of which this
    one removes as it goes; the copy would then use them after. A value
    writes its own '__deepcopy__'.

    Raises
    ------

    TypeError
      Always, here.
    """
    raise self._copyRefused('copy.deepcopy')

  def __repr__(self) -> str:
    """
    Shows a value as Qt's debug output writes it: 'QPoint(1,2)', 'QRect(0,0
    3x4)', 'QUrl("a:b")', and one of a class of the program with its name
    before that. Anything else, as a widget, or a value Qt has no such words
    for, is shown as Python shows an object. Written by hand on 2026-12-22
    (the ledger's P221); see 'QDebug.toString'.
    """
    cls = type(self)
    if cls.__delete_ritual__ is None or cls.__watched_by_qt__:
      return object.__repr__(self)
    try:
      from ..QtCore import QDebug, QMetaType
      kind = next(
          one for one in cls.__mro__ if '__qt_class__' in one.__dict__)
      if not QMetaType.fromType(kind).hasRegisteredDebugStreamOperator():
        return object.__repr__(self)
      text = QDebug.toString(self)
    except Exception:
      #  What shows an object never fails: as for one that is gone, or that
      #  needs an application.
      return object.__repr__(self)
    return text if cls is kind else '<%s: %s>' % (cls.__name__, text)

  def __reduce_ex__(self, protocol: int) -> tuple:
    """
    Says how 'pickle' stores a value and makes it anew: by the bytes Qt
    writes it as into a QDataStream, for each class whose values Qt can write
    so, as a QPoint, a QColor, a QFont or a QImage. What an object of a class
    of the program holds besides goes along. Written by hand on 2026-12-22
    (the ledger's P221).

    Raises
    ------

    TypeError
      It is no value, as a QObject or a widget, or Qt has no way to write it.
    """
    from ..QtCore import QByteArray, QDataStream, QIODeviceBase, QMetaType
    cls = type(self)
    kind = next(one for one in cls.__mro__ if '__qt_class__' in one.__dict__)
    infoSpec = """A '%s' cannot be pickled: %s."""
    if cls.__delete_ritual__ is None or cls.__watched_by_qt__:
      raise TypeError(infoSpec % (
          cls.__name__, 'it is no value, but stands for one object of Qt'))
    if kind.__name__.endswith(']'):
      #  A specialization has no name in a module, by which 'pickle' finds a
      #  class again.
      raise TypeError(infoSpec % (
          cls.__name__, "store a list, a set or a dict made of it"))
    try:
      metaType = QMetaType.fromType(kind)
    except TypeError:
      metaType = None
    if metaType is None or not metaType.hasRegisteredDataStreamOperators():
      raise TypeError(infoSpec % (
          cls.__name__, 'Qt has no way to write one into a QDataStream'))
    data = QByteArray()
    stream = QDataStream(data, QIODeviceBase.OpenModeFlag.WriteOnly)
    isWritten = metaType.uglySide.call(
        'ritual_ZNK9QMetaType4saveER11QDataStreamPKv',
        stream.uglySide.getAddress(), self._addressAs(kind.__qt_class__))
    if not isWritten or stream.status() is not QDataStream.Status.Ok:
      raise TypeError(infoSpec % (
          cls.__name__, 'Qt cannot write what this one holds'))
    own = {key: value for key, value in vars(self).items()
           if not (key.startswith('__') and key.endswith('__'))}
    return CuteMixin._cuteUnpickled, (cls, kind, bytes(data), own)

  @staticmethod
  def _cuteUnpickled(cls: Any, kind: Any, data: bytes, own: dict) -> Any:
    """
    Makes a value anew that 'pickle' stored; see '__reduce_ex__'.

    Parameters
    ----------

    cls : Any
      Its class, one of Qt or of the program.

    kind : Any
      The cute class of Qt it is built on, or the same.

    data : bytes
      What Qt wrote.

    own : dict
      What the object of the program held besides.

    Raises
    ------

    ValueError
      The bytes are not what Qt writes for such a value.
    """
    from ..QtCore import QDataStream, QMetaType
    metaType = QMetaType.fromType(kind)
    stream = QDataStream(data)
    address = metaType.uglySide.call(
        'ritual_ZNK9QMetaType6createEPKv', None)
    made = cls._cuteOwning(address)
    isRead = metaType.uglySide.call(
        'ritual_ZNK9QMetaType4loadER11QDataStreamPv',
        stream.uglySide.getAddress(), address)
    if not isRead or stream.status() is not QDataStream.Status.Ok:
      infoSpec = """These are no bytes Qt writes for a '%s'."""
      raise ValueError(infoSpec % kind.__name__)
    vars(made).update(own)
    return made

  def _copyRefused(self, copier: str) -> TypeError:
    """
    Gives the TypeError '__copy__' and '__deepcopy__' raise. A value, a
    class Python removes the C++ objects of by its '__delete_ritual__',
    that writes no copy of its own yet, as a class template's
    specialization or QString, is copied by making a new one of what it
    holds; any other object is handed on itself.

    Parameters
    ----------

    copier : str
      What was refused, 'copy.copy' or 'copy.deepcopy'.

    Returns
    -------

    TypeError
      The error to raise, its message naming the class.
    """
    infoSpec = """A '%s' has no copy of its own for '%s': Python's
    would stand for the very C++ object of this one, which Qt did not
    copy. %s"""
    if self.__delete_ritual__ is None or self.__watched_by_qt__:
      advice = 'Hand the object itself on.'
    else:
      advice = """Its class writes no copy of Qt's yet: make a new one
      of what it holds."""
    info = infoSpec % (type(self).__name__, copier, advice)
    return TypeError(' '.join(info.split()))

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
    for holder in cls._mainOrder():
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
    that part sees it; see '_getPartName' and 'Ugly.setPartName'. It is
    of the class the class names in '__ugly_class__'."""
    ugly = cls.__ugly_class__()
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

    An object that is no QObject, as an item, may live on in Qt's hands after
    its cute object and its very class, as one written inside a function, and
    C++ calls the function still. So it is never let go of there, and it is
    one for every class of the name on the class of Qt: it finds the object
    by its address, and holds no class of the program nor what that closes
    over. By hand on 2026-12-23 (the ledger's P227).
    """
    kept = cls.__dict__.get('__taken_calls__', None)
    if kept is None:
      kept = dict()
      type.__setattr__(cls, '__taken_calls__', kept)
    try:
      return kept[key]
    except KeyError:
      if cls.__watched_by_qt__:
        kept[key] = cls._createTakenCall(name, gives, takes, key)
        return kept[key]
    qtClass, lasting = cls._mainClass(), CuteMixin.__lasting_calls__
    place = qtClass, cls.__name__, key
    if place not in lasting:
      lasting[place] = qtClass._createTakenCall(
          name, gives, takes, key, cls.__name__)
    kept[key] = lasting[place]
    return kept[key]

  @classmethod
  def _createTakenCall(
      cls,
      name: str,
      gives: Tuple[str, str, str],
      takes: Tuple[Tuple[str, str, str], ...],
      key: Optional[str] = None,
      className: Optional[str] = None,
  ) -> Any:
    """
    Makes the function C++ calls in the place of one function of Qt
    that this class of a program wrote anew, as 'paintEvent'.

    What the function does when Qt calls it
    ---------------------------------------

    1. While an exception is kept that is still to be raised, it takes
       nothing: Qt runs its own function. Where Qt has none and reads the
       object it is given, it does what follows all the same; see
       '_isNeededByQt'.
    2. It finds the cute object by the address C++ hands it. When
       Python has let go of that object, a 'RuntimeError' is kept: the
       function the program wrote went with the object, and running
       Qt's own in its place would hide that. See '_findTaker'.
    3. It turns each thing handed over into what the cute function of
       that name takes, calls the function of the object by its name,
       and turns what that gives into what C++ takes back; see
       '_turnHanded', '_writeReferences' and '_handBack'.
    4. Memory Qt lent the function to fill is taken back as the
       function returns or raises, and what it holds is written into
       Qt's memory when it returned; see '_settleLent'. What the program
       keeps of the objects lent to it becomes its own; see
       '_settleSides'.
    5. Whatever is raised on the way is kept by
       'Rituals.keepException', which has it raised where Python was.

    Qt may call the function from a thread of its own: 'ctypes' takes
    Python's lock for the call, and nothing of one call is shared with
    a call in another thread; a value given back is kept for its thread
    alone, a thread Qt started itself among them, see
    'Rituals.keepGiven'.

    Parameters
    ----------

    name : str
      The name of the function, as 'paintEvent'.

    gives : Tuple[str, str, str]
      What Qt's function gives: the word of it as a sigil has it, what
      it is ('nothing', 'number', 'text', 'enum', 'flags', 'address',
      'value', 'list', 'map', 'shared' or 'memory'), and for a class,
      an enum or a specialization where it is found, as 'QtCore:QSize'.
      For 'shared', a smart pointer of C++ that shares the object, the
      part and the tag of the rituals of the pointer follow after a
      '|'; see '_handBack'.

    takes : Tuple[Tuple[str, str, str], ...]
      The same for each thing Qt's function takes, which may also be:

      - 'pair', a pair of numbers Qt hands by its address, as 'const
        QPair<int, int> &cell', whose third place is the types of C of
        its numbers, as 'int|int', and which the function is handed as
        a tuple of the two;
      - 'text reference', 'number reference', 'enum reference' or 'list
        reference', what Qt hands by reference for the function to
        change, as 'QString &', 'int &', 'QGeoSatelliteInfo::
        SatelliteSystem &' or 'QList<QGeoSatelliteInfo> &': the third
        place of a number is its type of C, as 'int'; of a member the
        type of C C++ keeps it in, a '|', and where the enum is found;
        of a list where its specialization is found. The function is
        handed what it holds, a list as the cute list standing for
        Qt's own, and gives back what it is to hold; see
        '_writeReferences';
      - 'chars', text as C has it;
      - memory with its length after it, 'bytes' or 'buffer', whose
        third place is the place of the length among them, as '1';
      - and, for what the cute function of the name takes no argument
        for, 'length', 'number given back' and 'address given back':
        a number or an object Qt takes back through its address, as
        the 'QXmlInputSource *&ret' of 'resolveEntity', whose third
        place is the type of C of the number, or where the class is
        found. The function gives it back after its result.

      The Python function has the shape of that cute function; see
      '_turnHanded'.

    key : Optional[str]
      The key C++ knows Qt's function by, as in '__virtual_functions__'.

    className : Optional[str]
      The name of the class of the program, for a message, where this is
      called on its class of Qt; see '_getTakenCall'.

    Where the class names another function for 'name' in
    '__virtual_turns__', that one is called on the object in the place
    of the one the program wrote, which it calls itself, to turn what
    that gives into what C++ takes back. A function named there for
    'key' goes before one named for 'name': Qt's six 'createDom' of
    QAbstractFormBuilder each want an object of another class back.
    What is raised and kept on the way still names 'name', the function
    of the program.

    Returns
    -------

    Any
      The function of C, as 'Rituals.createCall' makes it.
    """
    nothing = None if gives[1] == 'nothing' else 0
    turns = cls.__virtual_turns__ or {}
    calledName = turns.get(key, None) or turns.get(name, name)

    def called(selfAddress: int, *handed: Any) -> Any:
      """Called by C++ with the address of the object, what Qt's
      function takes, and the place to write 1 into for a call taken."""
      wasTaken = handed[-1]
      if Rituals.hasKeptException():
        return nothing
      try:
        cuteSide = cls._findTaker(selfAddress, name, className)
      except BaseException as exception:
        Rituals.keepException(exception)
        return nothing
      if cuteSide is None:
        #  What it is in goes, and it goes along: Qt's own runs.
        return nothing
      lent = []  # type: List[Any]
      lentSides = []  # type: List[Any]
      turned = given = None
      try:
        try:
          turned = CuteMixin._turnHanded(
              name, takes, handed[:-1], lent, lentSides)
          given = cuteSide._askVirtual(calledName, *turned)
        except BaseException:
          CuteMixin._settleLent(name, lent, False)
          raise
        CuteMixin._settleLent(name, lent, True)
        if given is NotImplemented:
          #  An operator of the program that does not know the other: Qt's
          #  own runs, as Python asks another one (2026-12-23, P225).
          turned = given = None
          CuteMixin._settleSides(name, lentSides)
          return nothing
        given = CuteMixin._writeReferences(name, gives, takes, handed[:-1],
                                           given)
        back = CuteMixin._handBack(name, gives, given)
        if isinstance(given, CuteMixin) and given.uglySide.isLoose():
          #  A shader of Qt's own, as 'super().createShader' gives.
          given._endLoan(
              "Qt took it from '%s', and does not tell when it removes it"
              % name)
        #  Nothing of this call holds them now: what still lives, the
        #  program keeps.
        turned = given = None
        if lentSides:
          CuteMixin._settleSides(name, lentSides)
        if Rituals.__kept_orders__ and name != '__lt__':
          #  The program may have changed how it sorts (the ledger's P227).
          Rituals.forgetOrders()
      except BaseException as exception:
        #  Before the exception is kept, which the next ritual raises.
        #  Its traceback holds what the function was handed.
        turned = given = None
        try:
          CuteMixin._settleSides(name, lentSides)
        except BaseException as another:
          another.__context__ = exception
          exception = another
        Rituals.keepException(exception)
        return nothing
      wasTaken[0] = 1
      return back

    def needed(selfAddress: int, *handed: Any) -> Any:
      """As 'called', while an exception is kept too."""
      isAside = Rituals.setAside()
      try:
        return called(selfAddress, *handed)
      finally:
        if isAside:
          Rituals.putBack()

    words = (*(word for word, _, _ in takes),)
    if cls._isNeededByQt(name, gives):
      return Rituals.createCall(gives[0], words, needed)
    return Rituals.createCall(gives[0], words, called)

  @classmethod
  def _isNeededByQt(cls, name: str, gives: Tuple[str, str, str]) -> bool:
    """
    Says whether Qt reads through what a function Qt calls itself gives, and
    has none of its own to run in its place: an abstract method that gives an
    object by its address, memory or a shared pointer. Written by hand on
    2026-12-26 (the ledger's P362).

    Parameters
    ----------

    name : str
      The name of the function, as 'editor'.

    gives : Tuple[str, str, str]
      What it gives, as '__virtual_functions__' has it.
    """
    if gives[1] not in ('address', 'memory', 'shared'):
      return False
    for base in cls.__mro__:
      if '__qt_class__' in vars(base) and name in vars(base):
        missing = type.__getattribute__(base, '__missing_implementations__')
        return any(one.partition('(')[0] == name for one in missing)
    return False

  @classmethod
  def _findTaker(cls, address: int, name: str,
                 className: Optional[str] = None) -> Any:
    """
    Gives the cute object of this class of a program whose function
    'name' Qt called, by the address of its C++ object, which C++ hands
    over; see '_createTakenCall'.

    Parameters
    ----------

    address : int
      The address of the C++ object, as C++ handed it.

    name : str
      The name of the function Qt called, as 'paintEvent', for the
      message.

    className : Optional[str]
      The name of the class of the program, where it is not this one.

    Returns
    -------

    Any
      The cute object the program made, an object of this class. None where
      it is gone and the C++ object is in a QObject that goes too; see
      '_isGoingWith'.

    Raises
    ------

    RuntimeError
      Python has let go of the object the program made: no Ugly stands
      for the address, its cute object is gone, or the one standing
      there now is of another class. That one was made anew around the
      C++ object Qt still holds, as 'children()' makes one, of a cute
      class of Qt: the function the program wrote is not on it, and its
      own would call C++ to call it again, without end. An object of a cute
      class of Qt that Python made, whose Ugly is told so, is one a program
      put the function on; see 'PutOnObject'. What told it,
      where something raised, is the '__cause__'. What else is raised
      on the way, as a RecursionError, goes on as it is.
    """
    gone = None  # type: Optional[BaseException]
    try:
      cuteSide = Ugly.at(address).getCuteSide()
    except (LookupError, RuntimeError) as error:
      #  Only the ones 'Ugly.at' raises for no Ugly there, and
      #  'Ugly.getCuteSide' for a cute object gone, not a KeyError or a
      #  RecursionError, which are such errors too.
      if type(error) not in (LookupError, RuntimeError):
        raise
      gone = error
    else:
      if isinstance(cuteSide, cls) and (
          '__qt_class__' not in vars(type(cuteSide))
          or cuteSide.uglySide.isOurs()):
        return cuteSide
    if cls._isGoingWith(address):
      return None
    infoSpec = """Qt called '%s' of a '%s' that Python has let go of.
    Its C++ object is still there and Qt still uses it, but the object
    the program made is gone, and the '%s' the program wrote with it.
    Keep the object for as long as Qt has it, as an attribute of the
    window it is in."""
    info = infoSpec % (name, className or cls.__name__, name)
    raise RuntimeError(' '.join(info.split())) from gone

  @classmethod
  def _isGoingWith(cls, address: int) -> bool:
    """
    Says whether an object that is no QObject is in a QObject that waits for
    its removal, as an item in a scene: a function of the program ended, and
    let go of the scene, the view and the item all at once. Qt removes them
    once its loop gets to it, and may still ask the item where it is, or
    paint it: Qt's own functions answer then, as they do for the scene
    itself; see 'Ugly.letGo'. Where the QObject stays, the program let go of
    an item Qt goes on using, and is told so. Written by hand on 2026-12-23
    (the ledger's P234).

    Parameters
    ----------

    address : int
      The address of the object, of the class of Qt this class is or is
      built on.
    """
    if cls.__watched_by_qt__:
      #  A QGraphicsObject is a QObject, whose cute side is kept.
      return False
    holder = cls._findHolderAt(address)
    return False if holder is None else Ugly.isGoingAt(holder)

  @classmethod
  def _findHolderAt(cls, address: int) -> Optional[int]:
    """
    Gives the address of the QObject an object that is no QObject is in, by
    the function of Qt '__holder_ritual__' names, or None where nothing can
    tell, or where it is in none; see '_isGoingWith'. QLayoutItem and
    QGraphicsLayoutItem write it anew. Written by hand on 2026-12-23 (the
    ledger's P234).
    """
    if cls.__holder_ritual__ is None:
      return None
    return Rituals.callFrom(*cls.__holder_ritual__, address)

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

    A name a part lists without its class file is no cute class; see
    '_findBound'. Nor does the bare name find a class Qt writes in a
    namespace: 'QAction' is the one of QtGui, and that of Qt3DInput has the
    name 'Qt3DInput::QAction'. A name two parts have, as the 'QAreaSeries' of
    QtCharts and that of QtGraphs, does not settle which class it is; see
    '_isClassOf'.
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
        found = CuteMixin._findBound(partName, name)
        if not isinstance(found, type) or not issubclass(found, cls):
          continue
        if vars(found).get('__qt_class__', None) != name:
          #  The package Qt3DInput stands for the namespace of that name, and
          #  its 'QAction' is 'Qt3DInput::QAction' (2026-12-26, P367).
          continue
        if CuteMixin._isClassOf(found, meta):
          return found
      meta = Rituals.callFrom(
          'QtCore', 'ritual_ZNK11QMetaObject10superClassEv', meta)
    if cls.__checked_class__:
      #  It is no 'cls' at all, whatever C++ was told; see there (the
      #  ledger's P388).
      from ..QtCore import QObject
      return QObject._findRealClass(address)
    return cls

  @staticmethod
  def _isClassOf(found: type, meta: int) -> bool:
    """
    Tells whether a cute class found by the name a meta object gives is
    the class of C++ that meta object is of. Written by hand on
    2026-12-16.

    It is, for a class whose name no other part of Qt has. Where two parts
    have one of that name, as QtCharts and QtGraphs both have a
    'QAreaSeries', each cute class says which part it is of, in its
    '__qt_part__', and the one whose own meta object this is, is the one:
    C++ has one meta object for each class. An object QML made of the
    'AreaSeries' of QtGraphs was taken for the one of QtCharts before, and
    the next call on it ran a function of another class on it, which ended
    the program.

    Parameters
    ----------

    found : type
      The cute class the name led to.

    meta : int
      Where the meta object is.

    Returns
    -------

    bool
      False as well for a part that is not installed here or has no target
      file: no object Python meets is of its class.
    """
    partName = found.__dict__.get('__qt_part__', None)
    if partName is None:
      return True
    if partName not in Rituals.getInstalledParts():
      return False
    qtClass = found.__qt_class__.replace('::', '_')
    try:
      own = Rituals.callFrom(partName, 'ritual_method_list_%s' % qtClass)
    except NotImplementedError:
      return False
    return True if own == meta else False

  @staticmethod
  def _findBound(partName: str, name: str) -> Any:
    """
    Gives what the package of a part of Qt holds under a name, as the
    cute class 'QTimer' of QtCore, or None where it holds nothing. A
    name Qt writes with '::', as 'Qt3DCore::QEntity', is read one name
    after the other; see 'CuteSpace.findInPart'.

    A part may list a name in its '__class_files__' whose class file it
    does not have, as QtQuickTemplates2 lists 'QQuickButton': that name
    holds nothing either. Whatever else bringing in a class file raises
    goes on as it is, a class file missing a file it brings in among it.

    Parameters
    ----------

    partName : str
      The part of Qt, as 'QtCore'.

    name : str
      The name of the class of C++, as its meta object gives it.

    Returns
    -------

    Any
      What the package holds under the name, or None.

    Raises
    ------

    ModuleNotFoundError
      A module is missing that is not the class file the part lists for
      the name, or the part lists no class file for it.
    """
    part = importlib.import_module('..%s' % partName, __package__)
    try:
      return CuteSpace.findInPart(partName, name.replace('::', '.'))
    except AttributeError:
      return None
    except ModuleNotFoundError as missing:
      classFiles = getattr(part, '__class_files__', None) or dict()
      fileName = classFiles.get(name, None)
      if fileName is None:
        raise
      if missing.name != '%s.%s' % (part.__name__, fileName):
        raise
      return None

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

    Where a QObject was, and is gone, the cute object of that one is given,
    which says so at its next use, or None where the program holds none: many
    a class of Qt hands out an address it kept, as 'styleObject' of a
    QStyleOption that of its widget. By hand since 2026-12-23 (the ledger's
    P245).

    Parameters
    ----------

    address : int
      Where the C++ object is.
    """
    if cls.__watched_by_qt__:
      if not Rituals.callFrom('QtCore', 'ritual_cute_is_object', address):
        return Ugly.endedAt(address)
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
    object.__setattr__(cuteSide, '__ugly_side__', ugly)
    cuteSide._notePartAddresses(ugly)
    cuteSide._startStanding()
    return cuteSide

  def _startStanding(self) -> None:
    """
    What is to be done as a new cute object stands in front of a C++ object
    that C++ made itself: nothing. A class whose C++ object goes unless the
    program holds more than its address writes it anew, as
    QQuickWebEngineJavaScriptDialogRequest does. Written by hand on
    2026-12-17.
    """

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
      cuteSide = Ugly.at(address)._liveSide()
    except LookupError:
      cuteSide = None
    #  An Ugly whose cute object is gone is one Python lets go of right now:
    #  'deleteLater' of an object with events waiting has Qt ask the
    #  'compressEvent' of a program about it.
    if cuteSide is None:
      return cls._cuteAnew(address)
    if cls.__watched_by_qt__ and not isinstance(cuteSide, cls):
      cuteSide._growInto(cls, address)
    return cuteSide

  def _growInto(self, cls: type, address: int) -> None:
    """
    Gives a cute object the class its C++ object has by now, where it was
    made while C++ was still at its constructor: a filter on the application
    sees a QMenuBar as Qt gives it its parent, when it is a QWidget and no
    more, and 'window.menuBar()' gave that QWidget from then on. Written by
    hand on 2026-12-23 (the ledger's P246).

    Parameters
    ----------

    cls : type
      The class a function of Qt says the object is of.

    address : int
      Where it is.
    """
    now = type(self)
    if not now.__watched_by_qt__ or not issubclass(cls, now):
      return
    real = cls._findRealClass(address)
    if issubclass(real, now):
      object.__setattr__(self, '__class__', real)

  @staticmethod
  def _makingNow() -> Optional[Tuple[Any, Any]]:
    """Gives the cute object this thread has C++ make right now and its Ugly,
    or None: its constructor may tell others of it, before its address comes
    back. Written by hand on 2026-12-23 (the ledger's P227)."""
    making = vars(MAKING).get('sides', None)
    return making[-1] if making else None

  @classmethod
  def _cuteGoing(cls, address: int) -> Any:
    """
    Gives the cute object of a C++ object that is being removed, and that Qt
    tells of once more: the object of the program, whose use has ended
    already, see 'Ugly.noteEnd'; or a new one that stands for nothing, where
    the program holds none. Written by hand on 2026-12-23 (the ledger's
    P223).

    Parameters
    ----------

    address : int
      Where it is.
    """
    ended = Ugly.endedAt(address)
    if ended is not None:
      return ended
    cuteSide = cls.__new__(cls)
    ugly = cls._createUgly()
    #  Not as the one standing there: another object may by now, which would
    #  not be told of its own end any more (2026-12-23, the ledger's P227).
    ugly.setInnerAddress(address)
    ugly.setCuteSide(cuteSide)
    object.__setattr__(cuteSide, '__ugly_side__', ugly)
    ugly.endByQt()
    return cuteSide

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
    object.__setattr__(cuteSide, '__ugly_side__', ugly)
    cuteSide._notePartAddresses(ugly)
    return cuteSide

  def _shareAnew(self, partName: str, tag: str) -> Optional[int]:
    """
    Gives the address of a new copy of a shared pointer of C++ to the C++
    object, made for one hand-over to Qt, where the class keeps no copy of
    its own: as a generator of Qt3DRender Python made, which Qt removes as
    its last copy goes, while Python holds a weak pointer alone; see
    'QTextureImageDataGenerator'. None here, for every other class: a copy
    this cute object holds is handed, or a first one made; see
    '_sharedOf'.

    Parameters
    ----------

    partName : str
      The part whose ritual file has the rituals of the pointer.

    tag : str
      The tag of those rituals.
    """
    return None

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
    self.__smart_drops__ = (*self.__smart_drops__, dropping)
    return held

  def _letGoShared(self, reason: str) -> bool:
    """
    Lets go of each shared pointer of C++ this object holds now, and not as
    it goes, and notes that there is no C++ object any more. Says whether
    there was one: a function that removes the object asks this first, as the
    pointer would remove it once more. Written by hand on 2026-12-26 (the
    ledger's P357).

    Parameters
    ----------

    reason : str
      Why there is no C++ object any more, as 'Ugly.setEmptied' takes it.
    """
    drops, self.__smart_drops__ = self.__smart_drops__, ()
    if not drops:
      return False
    self.__smart_holds__ = None
    self.uglySide.setEmptied(reason)
    for drop in drops:
      drop()
    return True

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

    An object Qt holds by a shared pointer of its own, which this does not
    keep, gives a new copy of it first; see '_shareAnew'.

    An object that holds none gets a first one, made by the ritual
    'ritual_share_<tag>' of 'partName'; the tag names the class whose
    ritual file has it and the pointer, as
    'QPlatformFileDialogHelper__qsp_QFileDialogOptions'. The pointer
    takes the C++ object over, and removes it when its last copy goes,
    the one this object holds among them. So Python must own the object
    alone until then: a value Python made, or a QObject with no parent.

    A copy held under another tag of the same pointer is handed as it
    is, as one Qt gave through a function of another class: the part of
    the tag after its last '__' names the pointer and the class it
    points at, as 'ssp_QAbstractProtobufSerializer', the same in the
    tags of every class, and C++ has one type for each such pointer.
    The rest of a tag never holds '__'; see 'SmartPointerExpert'.

    Raises
    ------

    TypeError
      The object is not Python's alone: Qt or another object holds it,
      and a shared pointer would remove it a second time.
    """
    if cuteSide is None:
      return None
    if cuteSide.__half_classes__:
      named = tag.partition('__')[0].replace('_', '::')
      cuteSide = cuteSide._halfAs(named) or cuteSide
    anew = cuteSide._shareAnew(partName, tag)
    if anew is not None:
      return anew
    holds = cuteSide.__smart_holds__ or dict()
    if tag in holds:
      return holds[tag]
    kind = tag.rpartition('__')[2]
    for heldTag, held in holds.items():
      if heldTag.rpartition('__')[2] == kind:
        return held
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

  @staticmethod
  def _takenOut(address: Optional[int], cuteClass: type) -> Optional[Any]:
    """
    Gives the cute object of an item Qt took out of a view, a model or
    another item, or made, and handed to the caller for good, as by
    'takeItem': Python owns it from here on, and it is removed as its cute
    object goes; see 'Ugly.takeBack'. Written by hand on 2026-12-23 (the
    ledger's P223).

    Parameters
    ----------

    address : Optional[int]
      What the ritual gave back, None for no item.

    cuteClass : type
      The cute class of Qt it is of, as QTreeWidgetItem.
    """
    cuteSide = cuteClass._cuteAt(address)
    if cuteSide is not None:
      side = cuteSide._halfOn(cuteClass)
      side.uglySide.takeBack(type(side).__delete_ritual__)
    return cuteSide

  @staticmethod
  def _takenList(address: int, listClass: type, cuteClass: type) -> Any:
    """
    Gives the cute list of the items a ritual took out, each Python's own as
    by '_takenOut'. The list holds their cute objects, so that they live as
    long as it does; see 'QList._takeBack'. Written by hand on
    2026-12-23 (the ledger's P223).
    """
    taken = listClass._cuteOwning(address)
    for given in taken._walk('element', True):
      item = taken._takeBack(given)
      if item is not None:
        side = item._halfOn(cuteClass)
        side.uglySide.takeBack(type(side).__delete_ritual__)
    return taken

  def _handedIn(self, items: Iterable[Any], cuteClass: type) -> None:
    """
    Tells of items Qt is about to be handed in a list: Qt holds each from
    here on, as one handed over alone; see 'Ugly.disown'. Called before Qt
    is: a slot of the program may have it remove some of them before the call
    has run. Written by hand on 2026-12-23 (the ledger's P223).
    """
    for item in items:
      if item is not None:
        item._halfOn(cuteClass).uglySide.disown()

  @classmethod
  def _cuteTaken(cls, address: Optional[int]) -> Optional[Any]:
    """
    Gives the cute object standing for a C++ object that a ritual took
    out of a 'std::unique_ptr' Qt gave back, which Python owns from here
    on: a value is removed when the cute object goes, by the class's
    '__delete_ritual__'; a QObject with no parent is removed by Qt's
    'deleteLater' when the program lets go of it, as one Python made;
    see '_letGoOf'. A class naming no '__delete_ritual__' cannot be
    removed, and its object stays. None for no object.
    """
    if address is None:
      return None
    if cls.__watched_by_qt__:
      cuteSide = cls._cuteAt(address)
      ugly = cuteSide.uglySide
      if not ugly.hasParent():
        letting = weakref.finalize(cuteSide, CuteMixin._letGoOf, ugly)
        letting.atexit = False
        ugly.noteLetGo()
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
    object.__setattr__(cuteSide, '__ugly_side__', ugly)
    cuteSide.__held_inside__ = holder
    if holder is not None and holder.__members_read__ is not None:
      cuteSide.__members_read__ = []
      holder._noteMember(cuteSide)
    return cuteSide

  def _noteMember(self, member: Any) -> None:
    """
    Notes a cute object that ends with this one: '_endLoan' of this one ends
    its use as well. It is held weakly. Those the program has let go of are
    taken out as there come to be many, since a command buffer may give one
    in each frame.
    """
    members = self.__members_read__
    if len(members) >= self.__members_room__:
      members[:] = [one for one in members if one() is not None]
      self.__members_room__ = max(64, 2 * len(members))
    members.append(weakref.ref(member))

  def _noteHanded(self, **handed: Any) -> None:
    """
    Holds what a program hands this object under a name, where Qt keeps the
    address of its C++ object and a function gives that back, as the texture
    of 'QRhiColorAttachment.setTexture': the very cute object is given back
    then, by '_giveHanded', which knows whether its C++ object is still
    there. A new one made around the address does not, and Qt tells nobody
    of the end of such an object. None is noted for None. Written by hand on
    2026-12-22 (the ledger's P214).
    """
    self.__handed_in__ = {**(self.__handed_in__ or {}), **handed}

  def _giveHanded(
      self, name: str, wanted: type, address: Optional[int]) -> Any:
    """Gives the cute object of an address Qt keeps: the very one a program
    handed over under a name, see '_noteHanded', or the one standing for what
    Qt has put there by itself, also since; None for no address."""
    if address is None:
      return None
    given = (self.__handed_in__ or {}).get(name, None)
    if given is None or given.uglySide.__cpp_address__ != address:
      return wanted._cuteAt(address)
    return given

  def _lookAtHanded(self) -> None:
    """
    Looks whether all a program handed this object is still there, before a
    function of Qt that reads it by its address without a look.

    Raises
    ------

    RuntimeError
      The C++ object of one is gone, or its use has ended.
    """
    waiting = [self.__handed_in__]
    while waiting:
      given = waiting.pop()
      if isinstance(given, dict):
        waiting.extend(given.values())
      elif isinstance(given, tuple):
        waiting.extend(given)
      elif given is not None:
        given.uglySide.getAddress()

  def _copyToKeep(self) -> Any:
    """
    Gives a copy of this object whose C++ object is Python's own, for
    '_standAlone': the one its class writes, by Qt's copy constructor. A
    class with another way to copy writes this anew, as a list does.
    """
    return copy.copy(self)

  def _endLoan(self, reason: str) -> None:
    """
    Ends the use of a C++ object Qt lent for a call and no copy can be
    made of, as an event: every use of this cute object, and of one read
    in place as a member of it, raises 'RuntimeError' from here on,
    giving 'reason'. One whose use ended before keeps the reason it had, so
    that the others end all the same. See 'Ugly.endLoan'.
    """
    members, self.__members_read__ = self.__members_read__, None
    for reference in members or ():
      member = reference()
      if member is not None:
        member._endLoan(reason)
    self.uglySide.endLoan(reason)

  def _standAlone(self, name: str) -> None:
    """
    Has this cute object stand for a copy of its C++ object that Python
    owns, in the place of the one Qt lent for a call, which goes after
    it. A cute object read in place as a member of it, as the 'rect' of
    a style option, which the program may keep alone, becomes one of its
    own likewise. Where Qt copies no such object, its use ends; see
    '_endLoan'.

    Parameters
    ----------

    name : str
      The name of the function Qt called, for the message.
    """
    for reference in self.__members_read__ or ():
      member = reference()
      if member is not None:
        member._standAlone(name)
    self.__members_read__ = None
    reason = "Qt lent it to '%s' for that call alone" % name
    if type(self).__name__ in CuteMixin.__viewing_classes__:
      self._endLoan(reason)
      return
    try:
      own = self._copyToKeep()
      ugly = own.uglySide
    except (TypeError, NotImplementedError):
      #  Qt writes no copy of it, or cutienator has none.
      self._endLoan('%s, and Qt copies none' % reason)
      return
    except BaseException:
      self._endLoan(reason)
      raise
    ugly.setCuteSide(self)
    self.__ugly_side__ = ugly
    self.__kept_bytes__ = own.__kept_bytes__
    self.__borrowed_objects__ = own.__borrowed_objects__
    self.__stands_on__ = own.__stands_on__
    self.__held_inside__ = None

  def _cuteOfOwn(self, cuteClass: type, ritualName: str) -> Any:
    """
    Gives the cute object of what a function of this one gives by its address
    and which goes with this one, with nobody told, as the 'settings' of a
    QWebEnginePage. This one is held by it, and asked again before each use:
    where it is gone, or gives another by then, the use of the cute object
    ends. One the program has a cute object of already, as a painter it made,
    goes as it did before.
    The class says '__ugly_class__ = SoughtUgly'. Written by hand on
    2026-12-24 (the ledger's P269).

    Parameters
    ----------

    cuteClass : type
      The class of what is given.

    ritualName : str
      The ritual of the function, which takes this object alone.
    """
    address = self.uglySide.call(ritualName)
    before = None if address is None else Ugly.sideAt(address)
    found = cuteClass._cuteAt(address)
    if found is not None and found is not before:
      found.uglySide.reachFrom(
          self, (self.uglySide.getPartName(), ritualName))
    return found

  #  Whether an object of a class Python never removes was handed over for
  #  good already; see '_refuseTaken'.
  __handed_over__ = False  # type: bool

  @staticmethod
  def _refuseTaken(given: Any, before: Any = None) -> None:
    """
    Looks whether something about to be handed to C++ for good, which removes
    it from then on, is Python's own still, as the QTableWidgetItem of
    'setHorizontalHeaderItem'. What something else had already was removed
    twice. One of a class whose objects Python never removes, which names no
    '__delete_ritual__', is noted here as handed over. Written by hand on
    2026-12-24 (the ledger's P272).

    Parameters
    ----------

    given : Any
      The cute object, or None, which is let through.

    before : Any
      What is in that very place now: to put it there again does nothing.

    Raises
    ------

    ValueError
      Something has it.
    """
    if given is None or given is before or given.uglySide.isOwned():
      return
    if type(given).__delete_ritual__ is None and not given.__handed_over__:
      given.__handed_over__ = True
      return
    infoSpec = """Something has this %s already, and removes it: what is
    handed over belongs to one alone. Hand over a new one."""
    raise ValueError(' '.join((infoSpec % type(given).__name__).split()))

  def _neededBy(self) -> Optional[str]:
    """
    Names what goes on using the C++ object of a cute QObject and removes it
    itself, as 'its QSvgWidget', or None where a program may remove it.
    'QObject.deleteLater' and 'QObject.setParent' ask, and refuse where there
    is something. The class says it, or a function notes it of one object,
    see '__removed_with__' and '_keptByQt'; a class whose objects are in use
    now and then writes this anew, as QStyle. One that C++ shares goes as the
    last that shares it lets go of it, and is removed twice otherwise.
    Written by hand on 2026-12-24 (the ledger's P272).
    """
    if self.__removed_with__ is None and self.__smart_holds__:
      return 'the last that shares it'
    return self.__removed_with__

  @staticmethod
  def _keptByQt(
      found: Any, owner: Optional[str], handed: bool = False) -> Any:
    """
    Notes of an object Qt made and hands out that Qt goes on using it without
    a look, and removes it itself, as the renderer of a QSvgWidget: a program
    that removed one ended with the next use of its owner. 'deleteLater' and
    'setParent' of it raise RuntimeError from then on; see
    '__removed_with__', which says the same of a whole class. Not of one the
    program made. Written by hand on 2026-12-24 (the ledger's P271).

    Parameters
    ----------

    found : Any
      The cute object, or None.

    owner : Optional[str]
      What it goes with, for the message, as 'its QSvgWidget'. None for one
      that was used until now, and is free again.

    handed : bool
      Whether the program handed it over, and it counts though the program
      made it, as the popup of a QCompleter.

    Returns
    -------

    Any
      The cute object itself.
    """
    if found is None:
      return None
    if owner is None:
      vars(found).pop('__removed_with__', None)
    elif found.__removed_with__ is None and (
        handed or not found.uglySide.isOurs()):
      object.__setattr__(found, '__removed_with__', owner)
    return found

  def _keepsPart(self, part: Any) -> Any:
    """
    Notes of a QObject that this one has, and removes as it goes, though it
    is no child of it, as the QIODevice of 'QAudioSource.start()': it cannot
    be the parent of this one; see 'QObject._refuseCircle'. Gives the part.
    Written by hand on 2026-12-24 (the ledger's P289).
    """
    if part is not None:
      kept = [ref for ref in self.__kept_parts__ or () if (
          ref() is not None and ref() is not part)]
      self.__kept_parts__ = [*kept, weakref.ref(part)]
    return part

  def _lookBeforeHanding(self) -> Optional[CuteMixin]:
    """
    Raises where Qt cannot be handed this object by its address, before
    anything else is done about it. Called where '__looks_first__' says
    so; an event looks here whether it is of the class its type says. Gives
    the object to hand over in its place, or None for itself, as nearly
    always; see 'QPainter._lookBeforeHanding'.
    """
    return None

  def _readsOthers(self, creationCall: Callable) -> bool:
    """
    Says whether the call that makes the C++ object reads what a program can
    change until then: another cute object, a list, a dict or memory, which
    the call holds on to. Numbers, texts and members stay what they are.
    Written by hand on 2026-12-26 (the ledger's P355): a dozen constructors
    noted a copy for later, 'QPointF(point)' among them, and it then copied
    what the point had become.
    """
    for cell in creationCall.__closure__ or ():
      try:
        held = cell.cell_contents
      except ValueError:
        #  A name the constructor sets after the call is noted.
        continue
      if held is not self and isinstance(held, (
          CuteMixin, list, dict, bytearray, memoryview)):
        return True
    return False

  @classmethod
  def _isPrompt(cls) -> bool:
    """
    Says whether the C++ object of a new cute object is made at once, though
    it is no QObject: whether the class, or one it is built on, stands for a
    class of Qt in '__prompt_classes__', and the application it needs is
    there. Looked up once for each class. Written by hand on 2026-12-26 (the
    ledger's P346).
    """
    need = cls.__dict__.get('__prompt_need__', None)
    if need is None:
      need = -1
      for base in cls._mainOrder():
        name = base.__dict__.get('__qt_class__', None)
        if name in CuteMixin.__prompt_classes__:
          need = CuteMixin.__prompt_classes__[name]
          break
      type.__setattr__(cls, '__prompt_need__', need)
    if need < 1:
      return True if need == 0 else False
    there = Rituals.callFrom('QtCore', 'ritual_cute_application_there')
    return True if there >= need else False

  @classmethod
  def _isLentClass(cls) -> bool:
    """
    Says whether Qt only borrows an object of this class where it is
    handed one by its address: whether the class, or one it is built
    on, stands for a class of Qt in '__lent_classes__'. Looked up once
    for each class.
    """
    known = cls.__dict__.get('__lent_by_address__', None)
    if known is None:
      known = cls._standsForOne(CuteMixin.__lent_classes__)
      type.__setattr__(cls, '__lent_by_address__', known)
    return known

  @classmethod
  def _isCallClass(cls) -> bool:
    """
    Says whether Qt hands a function of the program an object of this class
    for the length of the call alone: whether the class, or one it is built
    on, stands for a class of Qt in '__call_classes__'. Looked up once for
    each class. Written by hand on 2026-12-24 (the ledger's P268).
    """
    known = cls.__dict__.get('__lives_for_call__', None)
    if known is None:
      known = cls._standsForOne(CuteMixin.__call_classes__)
      type.__setattr__(cls, '__lives_for_call__', known)
    return known

  def _equalInQt(self, other: Any) -> Optional[bool]:
    """
    Says whether this object equals another of the same class by the
    'operator==' of the class in C++, which Qt's meta-types know
    ('QMetaType::equals'): for a class whose operator has no ritual of its
    own, as a list, which is one for each thing a list can hold. None where
    the two are of different classes, or Qt knows no such operator.
    """
    if type(self) is not type(other):
      return None
    from ..QtCore import QMetaType
    try:
      metaType = QMetaType.fromType(self._mainClass())
    except (TypeError, NotImplementedError):
      return None
    if not metaType.isEqualityComparable():
      return None
    return metaType.equals(
        int(self.uglySide.getAddress()), int(other.uglySide.getAddress()))

  @classmethod
  def _standsForOne(cls, qtClasses: Tuple[str, ...]) -> bool:
    """Says whether this class, or one it is built on, stands for one
    of the classes of Qt named."""
    for base in cls._mainOrder():
      if base.__dict__.get('__qt_class__', None) in qtClasses:
        return True
    return False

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

  def _keptAddressOf(
      self,
      cuteSide: Optional[Any],
      qtClass: Optional[str] = None,
  ) -> Optional[int]:
    """
    Gives what a ritual takes in the place of a cute object whose
    address Qt keeps in the C++ object of this one, as the text
    'QTextStream::setString' has the stream write into: its address, or
    None for None. It lives as long as the C++ object of this one does:

    - Python owns that: it stands on the other, see '_standOn', and Qt
      may write into it as late as in the removal.
    - Qt removes that, as a QBuffer: this cute object holds the other
      until '_endLending', and is itself kept until Qt removes its C++
      object, where Python did not make it.
    - Nobody tells when that goes: Python owns the other no more.
    """
    if cuteSide is None:
      return None
    ugly = self.uglySide
    if ugly.isOwned():
      self._standOn(cuteSide)
      return self._valueOf(cuteSide, qtClass)
    if not ugly.isWatched():
      return self._giveAddress(cuteSide, qtClass)
    if not ugly.isOurs():
      ugly.keepCuteSide()
    return self._lentAddressOf(cuteSide, qtClass, self)

  def _heldAddressOf(self, device: Optional[Any]) -> Optional[int]:
    """
    Gives what a ritual takes in the place of a QIODevice that Qt goes on
    reading or writing through the C++ object of this cute object, in
    the place of the one before, as 'QImageReader::setDevice' takes it:
    its address, or None for None.

    This one holds it from here on, beside the one before, into which Qt
    may write until the ritual has run; '_holdDevice' tells which of the
    two stays. Where the ritual raises what a function of the program
    raised inside of it, both stay, as nobody knows which of them Qt has.
    """
    self._holdDevice(*(self.__held_device__ or ()), device)
    return self._lentAddressOf(device)

  def _holdDevice(self, *devices: Any) -> None:
    """
    Tells which QIODevice Qt goes on reading or writing through the C++
    object of this cute object, as a QImageReader reads the one it was
    made with: this one holds it until it is told of another one or of
    None, or goes. Qt never removes such a device, so Python does, once
    nothing else holds it. A function handing one over ends with it:

      self.uglySide.call('ritual_...', self._heldAddressOf(device))
      self._holdDevice(device)

    - A C++ object Python owns is removed before the device, as a
      QTextStream writes the last of its text then: Python lets go of
      what an object holds in the order it came to hold it, and its Ugly,
      asked for here, comes first.
    - A QObject reads until Qt has removed it, which is after its cute
      object went, and a QMediaPlayer reads on a thread of Qt's: what is
      connected to 'destroyed' holds the list, and empties it then.
    - The cute object of a QObject Qt made, as one of QML, is kept until
      then too, so that the next device finds it; see
      'Ugly.keepCuteSide'.
    - A device goes with its parent, or by 'deleteLater', whoever holds it. A
      C++ object Python owns is of no use then, and says so; see
      'Ugly.readDevices'. So is a QObject whose class says it is lost without
      ('__lost_without_device__'); any other lets go of it in C++, as a
      QMovie does.
    """
    ugly, held = self.uglySide, self.__held_device__
    devices = [device for device in devices if device is not None]
    if ugly.isOwned() or self.__lost_without_device__:
      ugly.readDevices(*[device.uglySide for device in devices])
    if held is None:
      if not devices:
        return
      self.__held_device__ = held = []
      if ugly.isWatched():
        self.destroyed._connectForGood(lambda *_: held.clear())
        if not ugly.isOurs():
          ugly.keepCuteSide()
    held[:] = devices

  def _tellEnd(self, call: Callable[[int], None], address: int) -> None:
    """Has 'call' run with 'address' as Qt removes the C++ object of this
    QObject. What is connected holds neither side; see 'Ugly.endUses'.
    Nothing for the application, which lives as long as the program."""
    if not self._isApplication():
      self.destroyed._connectForGood(lambda *_: call(address))

  def _readDevice(self, ugly: Any, device: Any) -> None:
    """
    Tells that the C++ object of this cute object, whose Ugly is 'ugly',
    goes on reading 'device' until its 'end', as a QPainter does; see
    'Ugly.readFrom'. Noted for a 'paintEvent' running in this thread,
    which ends what it leaves open; see 'QWidget._paintToTheEnd'.
    """
    ugly.readFrom(device.uglySide)
    begun = CuteMixin.__painters_begun__.get(threading.get_ident(), None)
    if begun is not None:
      begun.append(weakref.ref(self))

  def _readObjects(self) -> Tuple[Any, ...]:
    """Gives the cute objects whose C++ objects the C++ object of this
    one goes on reading: those it was made with and those handed to it
    since."""
    return (
        *(self.__borrowed_objects__ or ()),
        *(self.__stands_on__ or ()),
        *(self.__lent_objects__ or ()),
        *(self.__held_device__ or ()),
    )

  def _readAlike(self, other: Any) -> None:
    """
    Tells that the C++ objects of this cute object and of 'other' have
    exchanged what they read, as 'swap' does: from here on what either
    read lives as long as both; see '_keptAddressOf'.
    """
    mine, others = self._readObjects(), other._readObjects()
    for side, held, more in ((self, mine, others), (other, others, mine)):
      for cuteSide in more:
        if not any(cuteSide is each for each in held):
          side._keptAddressOf(cuteSide)

  def _endLending(self) -> None:
    """
    Lets go of the cute objects this one held while Qt borrowed them,
    as 'QPainter.end' lets go of the device it was made with or 'begin'
    was handed; see '_lentAddressOf'. Python removes each, where it owns
    it, when nothing else holds it.
    """
    self.__lent_objects__ = None
    self.__borrowed_objects__ = None
    if self.__ugly_side__ is not None:
      self.__ugly_side__.stepOff()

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
