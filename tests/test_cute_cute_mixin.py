"""
TestCuteCuteMixin tests 'CuteMixin', which every cute class is built
on: how a cute object makes and finds its C++ object, what it hands a
ritual, and the functions of a program that Qt calls itself.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import sys
import threading
import types
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.dispatch import Dispatcher, overload
from worktoy.mcls import BaseObject
from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.cute import CuteMixin, CuteSpace, Signal
from cutienator.occult import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

#  Addresses no real object has, one for each object that needs one.
_FAKE = 0x7eae0000

#  The ritual each made-up class of Qt names, by what it does.
_CAST = 'ritual_cast_Device'
_DELETE = 'ritual_delete_Value'
_TAKE = 'ritual_take_Widget'
_META = 'ritual_ZNK7QObject10metaObjectEv'
_NAME = 'ritual_ZNK11QMetaObject9classNameEv'
_SUPER = 'ritual_ZNK11QMetaObject10superClassEv'


class _Calls:
  """
  Stands in for 'Rituals.callFrom', by the ritual alone: notes each
  ritual run, with what it was handed, and answers from a table by the
  name of the ritual. An answer
  that can be called is called with what the ritual was handed.
  """

  def __init__(self) -> None:
    """Nothing run yet, and no answers."""
    self.seen = []  # type: List[Tuple[Any, ...]]
    self.answers = dict()  # type: Dict[str, Any]

  def __call__(self, name: str, *args: Any) -> Any:
    """Notes the ritual and gives its answer, None when it has none."""
    self.seen.append((name, *args))
    answer = self.answers.get(name, None)
    return answer(*args) if callable(answer) else answer

  def names(self) -> List[str]:
    """The name of each ritual run, in order."""
    return [name for name, *_ in self.seen]


class _Mode:
  """Stands in for an enum or flags: made of a number, keeps it."""

  def __init__(self, value: int) -> None:
    """Keeps the number."""
    self.value = value


class _Root(CuteMixin):
  """A made-up class of Qt that another is built on."""
  __qt_class__ = 'Root'


class _Base(_Root):
  """A made-up class of Qt built on '_Root'."""
  __qt_class__ = 'Base'


class _DeviceRoot(CuteMixin):
  """A made-up class of Qt that '_Device' is built on."""
  __qt_class__ = 'DeviceRoot'


class _Device(_DeviceRoot):
  """A made-up class of Qt that others are built on beside another."""
  __qt_class__ = 'Device'


class _Widget(_Base, _Device):
  """A made-up class of Qt built on '_Base' and, beside it, '_Device',
  with functions Qt calls itself."""
  __qt_class__ = 'Widget'
  __cast_rituals__ = {'Device': _CAST, 'Elsewhere': 'ritual_cast_Away'}
  __take_ritual__ = _TAKE
  __virtual_functions__ = {
      'paintEvent': [('paint', ('void', 'nothing', ''),
                      (('address', 'address', 'QtFake:Base'),))],
      'sizeHint': [('size', ('int', 'number', ''), ())],
  }
  __virtual_left_out__ = {'setText': ['void setText(const QString &)']}


class _Plain(_Widget):
  """A made-up class of Qt built on '_Widget' that has no Cute++ class:
  no take ritual of its own."""
  __qt_class__ = 'Plain'


class _Value(CuteMixin):
  """A made-up class of Qt whose C++ objects are values."""
  __qt_class__ = 'Value'
  __delete_ritual__ = _DELETE


class _Watched(CuteMixin):
  """A made-up class of Qt whose C++ objects are QObjects."""
  __qt_class__ = 'Watched'
  __watched_by_qt__ = True


class _RealWatched(_Watched):
  """A made-up class of Qt built on '_Watched'."""
  __qt_class__ = 'RealWatched'


class _NoQt(CuteMixin):
  """A class of no class of Qt at all."""


class _Painter(_Widget):
  """A class of a program that writes a function Qt calls itself."""

  def paintEvent(self, event: object) -> None:
    """Painted."""
    self.painted = event


class _Listed(CuteMixin):
  """
  Stands in for a specialization of a list of whole numbers, which runs
  no ritual: the elements of each made-up C++ list are in '__lists__',
  under its address. A test puts a fresh dict there.
  """
  __qt_class__ = 'Listed'
  __lists__ = None  # type: Optional[Dict[int, List[int]]]
  __next_list__ = 0x7eaf0000

  def _held(self) -> List[int]:
    """The elements of the C++ list, by its address."""
    lists = _Listed.__lists__
    return lists.setdefault(self.uglySide.getAddress(), [])

  def size(self) -> int:
    """How many elements the C++ list holds."""
    return len(self._held())

  def append(self, element: Any) -> None:
    """Adds a whole number to the end of the C++ list."""
    if isinstance(element, bool) or not isinstance(element, int):
      raise TypeError('a whole number, not %r' % (element,))
    self._held().append(element)

  def __iter__(self) -> Any:
    """The elements, the first first."""
    return iter([*self._held()])

  @classmethod
  def __convert_as__(cls, value: Any) -> Any:
    """Converts nothing: takes what '__cast_as__' takes."""
    return cls.__cast_as__(value)

  @classmethod
  def __cast_as__(cls, value: Any) -> Any:
    """A new made-up list of the whole numbers of a list or tuple of
    Python; NotImplemented for anything else."""
    if not isinstance(value, (list, tuple)):
      return NotImplemented
    if any(isinstance(one, bool) or not isinstance(one, int)
           for one in value):
      return NotImplemented
    address = cls.__next_list__ + 64 * len(cls.__lists__)
    cls.__lists__[address] = [*value]
    return cls._cuteAnew(address)


#  The made-up classes of Qt lie in the made-up part 'QtFake', as a cute
#  class lies in the package of its part: an object runs its rituals as
#  its part sees them, and one of no part runs none. worktoy keeps a body
#  from binding '__module__', so it is put on each class once it is made.
for _made in (_Root, _Base, _DeviceRoot, _Device, _Widget, _Plain, _Value,
              _Watched, _RealWatched):
  type.__setattr__(_made, '__module__', 'cutienator.QtFake._made')


class TestCuteCuteMixin(BaseTest):
  """
  Tests 'CuteMixin' through made-up classes of Qt built on it: what is
  handed to a ritual for a cute object, text or a value, what a C++
  object hands back, making the C++ object at the first use, the parts
  of an object of a class built on two, and the functions of a program
  Qt calls itself.

  What to know before adding a test
  ---------------------------------

  - No ritual is run. 'Rituals.callFrom' is a '_Calls' for each test
    ('self.calls'), by the ritual alone, which notes each ritual and
    answers from 'self.calls.answers': a part of a '_Widget' is 8 and
    16 past its address, and the take ritual takes every function.
    Addresses are made up ('_address').
  - 'Rituals.createCall' keeps each Python function it is given in
    'self.kept', and gives a function of C that does nothing.
  - A class keeps the functions of C made for it. A test that counts
    them makes a class of its own.
  - An 'Ugly' made in a test holds the '_Calls' for what it runs when
    it goes, so it may outlive the test.
  - The record of Uglies by address is fresh for each test.
  - A part of Qt named 'QtFake' is found as the package
    'cutienator.QtFake', a module put in 'sys.modules' for the test.
  """

  __count__ = 0

  def setUp(self) -> None:
    """A '_Calls' for the rituals, a fresh record of Uglies, and the
    made-up part 'QtFake'."""
    super().setUp()
    self.calls = _Calls()
    calls = self.calls
    calls.answers[_CAST] = lambda at: at + 8
    calls.answers['ritual_cast_Away'] = lambda at: at + 16
    calls.answers[_TAKE] = True
    self.kept = []  # type: List[Tuple[str, tuple, Any]]
    kept = self.kept

    def callFrom(partName: str, name: str, *args: Any) -> Any:
      return calls(name, *args)

    fake = types.ModuleType('cutienator.QtFake')
    def createCall(gives: str, takes: tuple, function: Any) -> Any:
      kept.append((gives, takes, function))
      return ctypes.CFUNCTYPE(None)(lambda: None)

    fake = types.ModuleType('cutienator.QtFake')
    fake.Base, fake.Device, fake.Mode = _Base, _Device, _Mode
    fake.Value, fake.RealWatched, fake.helper = _Value, _RealWatched, len
    #  Where each class is, as the package of a part says it: the made-up
    #  classes are put on the module itself.
    fake.__class_files__ = dict()
    for patcher in (
        mock.patch.object(Rituals, 'callFrom', callFrom),
        mock.patch.object(Rituals, 'createCall', createCall),
        mock.patch.object(
            Ugly, '__by_address__', weakref.WeakValueDictionary()),
        mock.patch.dict(sys.modules, {'cutienator.QtFake': fake}),
    ):
      patcher.start()
      self.addCleanup(patcher.stop)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _address(cls) -> int:
    """A made-up address, another for each call."""
    cls.__count__ += 1
    return _FAKE + 64 * cls.__count__

  def _made(self, cls: type, cuteClass: type = None) -> Any:
    """An object of a class, with its C++ object made at a made-up
    address by the constructor of 'cuteClass', by default its class of
    Qt, or the class itself."""
    cute = cls()
    address = self._address()
    if cuteClass is None:
      cuteClass = cute._findWritten()[1] or cls
    cute._noteCreation(cuteClass, lambda: address)
    self.assertEqual(cute.uglySide.getAddress(), address)
    return cute

  @staticmethod
  def _onThreadOfC(function: Callable[[], None]) -> None:
    """
    Runs a function on a thread Python did not start, as Qt starts its
    own, and waits for it to end: by 'pthread_create' on Linux and
    macOS, by 'CreateThread' on Windows. 'ctypes' gives each call of
    Python from such a thread a state of Python of its own, and lets
    go of it as the call returns. What the function raises is raised
    here.
    """
    raised = []  # type: List[BaseException]

    def start(_: Optional[int]) -> int:
      try:
        function()
      except BaseException as exception:
        raised.append(exception)
      return 0

    if sys.platform == 'win32':  # pragma: no cover, Windows alone
      kernel = ctypes.WinDLL('kernel32')
      shape = ctypes.WINFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)
      call = shape(start)
      create = kernel.CreateThread
      create.restype = ctypes.c_void_p
      create.argtypes = [ctypes.c_void_p, ctypes.c_size_t, shape,
                         ctypes.c_void_p, ctypes.c_ulong, ctypes.c_void_p]
      handle = create(None, 0, call, None, 0, None)
      if not handle:
        raise ctypes.WinError()
      kernel.WaitForSingleObject.argtypes = [ctypes.c_void_p,
                                             ctypes.c_ulong]
      kernel.WaitForSingleObject(handle, 0xFFFFFFFF)
      kernel.CloseHandle.argtypes = [ctypes.c_void_p]
      kernel.CloseHandle(handle)
    else:
      system = ctypes.CDLL(None)
      shape = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_void_p)
      call = shape(start)
      thread = ctypes.c_void_p()
      create = system.pthread_create
      create.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_void_p,
                         shape, ctypes.c_void_p]
      failed = create(ctypes.byref(thread), None, call, None)
      if failed:
        raise OSError(failed, 'pthread_create failed')
      join = system.pthread_join
      join.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
      join(thread, None)
    if raised:
      raise raised[0]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT A RITUAL IS HANDED  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_object_by_its_address(self) -> None:
    """None for None; else the address, and Python owns the C++ object
    no more; for a class of Qt named, the address of its part."""
    self.assertIsNone(CuteMixin._addressOf(None))
    value = self._made(_Value)
    self.assertIs(value.uglySide.isOwned(), True)
    address = value.uglySide.getAddress()
    self.assertEqual(CuteMixin._addressOf(value), address)
    self.assertIs(value.uglySide.isOwned(), False)
    widget = self._made(_Widget)
    at = widget.uglySide.getAddress()
    self.assertEqual(CuteMixin._addressOf(widget, 'Device'), at + 8)
    self.assertEqual(CuteMixin._addressOf(widget, 'Base'), at)

  def test_an_object_as_a_value(self) -> None:
    """The address, still owned by Python; for a class of Qt named, the
    address of its part."""
    value = self._made(_Value)
    address = value.uglySide.getAddress()
    self.assertEqual(CuteMixin._valueOf(value), address)
    self.assertIs(value.uglySide.isOwned(), True)
    widget = self._made(_Widget)
    at = widget.uglySide.getAddress()
    self.assertEqual(CuteMixin._valueOf(widget, 'Device'), at + 8)

  def test_an_object_qt_borrows(self) -> None:
    """None for None; else the address, and Python goes on owning the
    C++ object. Borrowed for the call alone, nothing holds it; a holder
    holds each it was lent until its '_endLending', which lets go of
    them. A holder that is no cute object is refused."""
    self.assertIsNone(CuteMixin._lentAddressOf(None))
    painter = self._made(_Base)
    self.assertIsNone(CuteMixin._lentAddressOf(None, None, painter))
    self.assertIsNone(painter.__lent_objects__)
    target = self._made(_Value)
    address = target.uglySide.getAddress()
    self.assertEqual(CuteMixin._lentAddressOf(target), address)
    self.assertIs(target.uglySide.isOwned(), True)
    widget = self._made(_Widget)
    at = widget.uglySide.getAddress()
    self.assertEqual(
        CuteMixin._lentAddressOf(widget, 'Device', painter), at + 8)
    self.assertEqual(
        CuteMixin._lentAddressOf(target, None, painter), address)
    self.assertEqual(painter.__lent_objects__, (widget, target))
    self.assertIs(target.uglySide.isOwned(), True)
    held = weakref.ref(target)
    del target
    gc.collect()
    self.assertIsNotNone(held())
    painter._endLending()
    self.assertIsNone(painter.__lent_objects__)
    gc.collect()
    self.assertIsNone(held())
    with self.assertRaises(TypeException):
      CuteMixin._lentAddressOf(widget, None, 'painter')

  def test_text_and_the_start_texts(self) -> None:
    """Text as bytes, None for None; the start texts as 'Rituals' keeps
    them."""
    self.assertIsNone(CuteMixin._bytesOf(None))
    self.assertEqual(CuteMixin._bytesOf('blåbær'), 'blåbær'.encode())
    with mock.patch.object(Rituals, 'keepStartTexts',
                           return_value=(1, 2)) as keep:
      self.assertEqual(CuteMixin._startTextsOf(['run']), (1, 2))
    keep.assert_called_once_with(['run'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  FINDING CLASSES  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_finding_a_class_by_its_place(self) -> None:
    """A class or what is in it, in a part brought in by its name."""
    self.assertIs(CuteMixin._findNamed('cute:CuteMixin'), CuteMixin)
    self.assertIs(CuteMixin._findNamed('cute:CuteSpace.getHooks'),
                  CuteSpace.getHooks)
    self.assertIs(CuteMixin._findNamed('QtFake:Base'), _Base)

  def test_what_a_class_wrote_itself(self) -> None:
    """A name not held, held plainly, held as an overloaded name of its
    own, inherited, put together of two classes, or as a dispatcher with no
    namespace of worktoy."""

    class Overloading(BaseObject):
      @overload(int)
      def size(self, n: int) -> int:
        return n

    class Beside(BaseObject):
      @overload(str)
      def size(self, text: str) -> str:
        return text

    class Inheriting(Overloading):
      pass

    class Both(Overloading, Beside):
      pass

    class Bare:
      size = Dispatcher()

    wrote = CuteMixin._wroteItself
    self.assertIs(wrote(_Painter, 'sizeHint'), False)
    self.assertIs(wrote(_Painter, 'paintEvent'), True)
    self.assertIs(wrote(Overloading, 'size'), True)
    #  worktoy gave this one a dispatcher of its own until 1.3.0.dev7.
    self.assertIs(wrote(Inheriting, 'size'), False)
    self.assertIsInstance(Both.__dict__['size'], Dispatcher)
    self.assertIs(wrote(Both, 'size'), False)
    self.assertIs(wrote(Bare, 'size'), True)

  def test_the_classes_of_a_program_and_of_qt(self) -> None:
    """The classes of the program, the nearest first, and the class of
    Qt they are built on."""

    class Mine(_Painter):
      pass

    self.assertEqual(Mine()._findWritten(), ((Mine, _Painter), _Widget))
    self.assertEqual(_Widget()._findWritten(), ((), _Widget))
    written, generated = _NoQt()._findWritten()
    self.assertIsNone(generated)
    self.assertEqual(written, _NoQt.__mro__)

  def test_the_part_of_qt_of_a_class(self) -> None:
    """The part of the first class lying in a package named after one;
    None when none does. An Ugly is told it."""

    class Parted(_Base):
      pass

    class Mine(Parted):
      pass

    class Short(_Base):
      pass

    class Other(_Base):
      pass

    #  worktoy keeps a body from binding '__module__', so it is put on
    #  each class once it is made.
    for cls, module in ((Parted, 'cutienator.QtFake._parted'),
                        (Mine, 'program'), (Short, 'cutienator.QtFake'),
                        (Other, 'cutienator.cute._other')):
      type.__setattr__(cls, '__module__', module)
    self.assertEqual(Mine._getPartName(), 'QtFake')
    #  A module named only after the part, or of no part, is passed by:
    #  the part is found further up, at '_Base'.
    for cls in (Short, Other, _Base):
      with self.subTest(cls=cls):
        self.assertEqual(cls._getPartName(), 'QtFake')
    self.assertIsNone(_NoQt._getPartName())
    self.assertEqual(Mine._createUgly().getPartName(), 'QtFake')
    self.assertIsNone(_NoQt._createUgly().getPartName())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MAKING THE C++ OBJECT  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_made_at_the_first_use(self) -> None:
    """The C++ object is made at the first read of 'uglySide', once,
    and stands behind the object."""
    #  No list notes it, as what reads a list is made at once.
    make = mock.Mock(side_effect=self._address)
    cute = _Base()
    cute._noteCreation(_Base, lambda: make())
    self.assertEqual(make.call_count, 0)
    ugly = cute.uglySide
    self.assertIs(cute.uglySide, ugly)
    self.assertEqual(make.call_count, 1)
    self.assertIs(ugly.getCuteSide(), cute)
    self.assertIs(Ugly.at(ugly.getAddress()), ugly)
    self.assertIsNone(cute.__creation_call__)
    self.assertIs(ugly.isOwned(), False)
    self.assertIs(ugly.isWatched(), False)

  def test_bytes_of_the_creation_kept(self) -> None:
    """The bytes the rituals making the C++ object were handed live as
    long as the cute object, as Qt may keep their address, as a
    QLatin1String does; after the creation no keeper is set, also when
    the creation raised."""
    text = b'delta'
    address = self._address()

    def creation() -> int:
      Rituals.getBytesKeeper().append(text)
      return address

    cute = _Base()
    cute._noteCreation(_Base, creation)
    self.assertEqual(cute.uglySide.getAddress(), address)
    self.assertEqual(cute.__kept_bytes__, (text,))
    self.assertIs(cute.__kept_bytes__[0], text)
    self.assertIsNone(Rituals.getBytesKeeper())
    plain = self._made(_Base)
    self.assertIsNone(plain.__kept_bytes__)

    def failing() -> int:
      raise RuntimeError('refused')

    broken = _Base()
    broken._noteCreation(_Base, failing)
    with self.assertRaises(RuntimeError):
      _ = broken.uglySide
    self.assertIsNone(Rituals.getBytesKeeper())

  def test_bytes_kept_before_the_creation_stay(self) -> None:
    """Bytes a function of the class kept on the object before its C++
    object was made, as 'QByteArrayMatcher' may, stay beside those of the
    creation."""
    early, text = b'early', b'delta'
    address = self._address()

    def creation() -> int:
      Rituals.getBytesKeeper().append(text)
      return address

    cute = _Base()
    cute.__kept_bytes__ = (early,)
    cute._noteCreation(_Base, creation)
    self.assertEqual(cute.uglySide.getAddress(), address)
    self.assertEqual(cute.__kept_bytes__, (early, text))

  def test_memory_of_the_creation_kept(self) -> None:
    """What '_memoryOf' made or wrapped for the creation, held by the
    call, lives as long as the cute object: Qt may read it for as long,
    as a QImage made on memory does."""
    address = self._address()
    pixels = CuteMixin._memoryOf([1, 2, 3], ctypes.c_int)
    other = (1, 2)

    def creation() -> int:
      return (pixels, other) and address

    self.assertEqual(CuteMixin._madeMemoryOf(creation), (pixels[1],))
    cute = _Base()
    cute._noteCreation(_Base, creation)
    self.assertEqual(cute.uglySide.getAddress(), address)
    self.assertEqual(cute.__kept_bytes__, (pixels[1],))
    self.assertEqual(CuteMixin._madeMemoryOf(len), ())

  def test_a_device_borrowed_by_the_creation(self) -> None:
    """A cute object handed as a class Qt only borrows to the ritual
    making a C++ object stays Python's own, and the new object holds it
    for as long as it lives; handed anywhere else, it is disowned. No
    list is left for the thread after the creation, also when it
    raised."""
    device = self._made(_Value)
    address = self._address()
    here = threading.get_ident()
    keepers = CuteMixin.__dict__['__borrow_keepers__']
    with mock.patch.object(CuteMixin, '__borrowed_classes__', ('Value',)):
      cute = _Base()
      cute._noteCreation(_Base, lambda: CuteMixin._addressOf(
          device, 'Value') and address)
      self.assertEqual(cute.uglySide.getAddress(), address)
      self.assertEqual(cute.__borrowed_objects__, (device,))
      self.assertIs(device.uglySide.isOwned(), True)
      self.assertNotIn(here, keepers)

      def failing() -> int:
        CuteMixin._addressOf(device, 'Value')
        raise RuntimeError('refused')

      #  It is made at once, as it reads another cute object.
      with self.assertRaises(RuntimeError):
        _Base()._noteCreation(_Base, failing)
      self.assertNotIn(here, keepers)
      self.assertIs(device.uglySide.isOwned(), True)
      CuteMixin._addressOf(device, 'Value')
    self.assertIs(device.uglySide.isOwned(), False)

  def test_a_shared_pointer_given_is_held(self) -> None:
    """A shared pointer Qt gives is the cute object it points at, which
    holds the copy Python got: a second copy to the same object is
    removed at once, the one held when the object goes. A pointer to no
    object is None, and its copy removed."""
    address = self._address()
    self.calls.answers['ritual_get_X'] = lambda held: (
        address if held in (11, 12) else None)
    cute = _Value._cuteShared(11, 'QtFake', 'X')
    self.assertIsInstance(cute, _Value)
    self.assertEqual(cute.uglySide.getAddress(), address)
    self.assertIs(cute.uglySide.isOwned(), False)
    self.assertEqual(cute.__smart_holds__, {'X': 11})
    again = _Value._cuteShared(
        12, 'QtFake', 'X')
    self.assertIs(again, cute)
    self.assertIn(('ritual_drop_X', 12), self.calls.seen)
    self.assertIsNone(_Value._cuteShared(
        None, 'QtFake', 'X'))
    self.assertIsNone(_Value._cuteShared(
        13, 'QtFake', 'X'))
    self.assertIn(('ritual_drop_X', 13), self.calls.seen)
    del cute, again
    gc.collect()
    self.assertIn(('ritual_drop_X', 11), self.calls.seen)

  def test_a_shared_pointer_taken(self) -> None:
    """Handed where Qt takes a shared pointer, an object Python owns
    alone gets a first copy, which takes it over, and passes it on each
    time; one Qt holds is refused; None is no object."""
    self.calls.answers['ritual_share_X'] = lambda address: 21
    cute = self._made(_Value)
    self.assertIs(cute.uglySide.isOwned(), True)
    held = CuteMixin._sharedOf(
        cute, 'QtFake', 'X')
    self.assertEqual(held, 21)
    self.assertIs(cute.uglySide.isOwned(), False)
    self.assertEqual(CuteMixin._sharedOf(
        cute, 'QtFake', 'X'), 21)
    self.assertEqual(self.calls.names().count('ritual_share_X'), 1)
    self.assertIsNone(CuteMixin._sharedOf(
        None, 'QtFake', 'X'))
    foreign = _Value._cuteAt(self._address())
    with self.assertRaises(TypeError):
      CuteMixin._sharedOf(
          foreign, 'QtFake', 'X')

  def test_a_shared_pointer_held_under_another_tag(self) -> None:
    """A copy of the same pointer held under the tag of another class,
    as one Qt gave through a function of that class, is handed as it
    is, and no copy is made; a copy of another pointer to the same
    class is not, and an object Qt gave is then refused (finding 67 of
    the review of 2026-12-12, 'QGrpcSerializationFormat' handed the
    serializer of a 'QGrpcHttp2Channel')."""
    address = self._address()
    self.calls.answers['ritual_get_Channel__ssp_Serializer'] = (
        lambda held: address)
    cute = _Value._cuteShared(31, 'QtFake', 'Channel__ssp_Serializer')
    self.assertIs(cute.uglySide.isOwned(), False)
    self.assertEqual(CuteMixin._sharedOf(
        cute, 'QtFake', 'Format__ssp_Serializer'), 31)
    self.assertNotIn('ritual_share_Format__ssp_Serializer',
                     self.calls.names())
    self.assertEqual(cute.__smart_holds__,
                     {'Channel__ssp_Serializer': 31})
    with self.assertRaises(TypeError):
      CuteMixin._sharedOf(cute, 'QtFake', 'Format__qsp_Serializer')
    with self.assertRaises(TypeError):
      CuteMixin._sharedOf(cute, 'QtFake', 'Format__ssp_Other')

  def test_a_unique_pointer_given_is_owned(self) -> None:
    """The object Qt gives out of a unique pointer is Python's: a value
    is removed when its cute object goes. None is no object."""
    cute = _Value._cuteTaken(self._address())
    self.assertIs(cute.uglySide.isOwned(), True)
    self.assertIsNone(_Value._cuteTaken(None))

  def test_a_value_is_owned_and_a_qobject_watched(self) -> None:
    """The C++ object of a value is Python's; that of a QObject Qt
    watches."""
    self.assertEqual(self._made(_Value).uglySide.getDeleteRitual(),
                     _DELETE)
    self.calls.answers[Ugly.__watch_make_ritual__] = self._address()
    self.assertIs(self._made(_Watched).uglySide.isWatched(), True)

  def test_a_qobject_made_with_a_parent_is_kept(self) -> None:
    """A QObject made with a parent is held by Qt: its cute side lives
    until Qt removes the C++ object."""
    self.calls.answers[Ugly.__watch_make_ritual__] = self._address()
    self.calls.answers[Ugly.__parent_ritual__] = self._address()
    self.calls.answers['ritual_cute_is_object'] = True
    with mock.patch.object(Ugly, '__kept_uglies__', dict()):
      cute = self._made(_Watched)
      ugly = cute.uglySide
      self.assertIs(ugly.isKept(), True)
      held, gone = weakref.ref(cute), [ugly.getAddress()]
      del cute
      gc.collect()
      self.assertIsNotNone(held())
      self.calls.answers[Ugly.__watch_ask_ritual__] = True
      self.calls.answers[Ugly.__next_gone_ritual__] = (
          lambda: gone.pop() if gone else None)
      Ugly.releaseGone()
      gc.collect()
      self.assertIsNone(held())

  def test_a_qobject_python_alone_holds_goes_with_it(self) -> None:
    """A QObject made without a parent is removed by 'deleteLater' when
    the program lets go of it."""
    self.calls.answers[Ugly.__watch_make_ritual__] = self._address()
    cute = self._made(_Watched)
    watcher = cute.uglySide.__watcher_address__
    self.assertIs(cute.uglySide.isKept(), False)
    del cute
    gc.collect()
    self.assertIn((Ugly.__remove_ritual__, watcher), self.calls.seen)

  def test_the_first_qobject_sets_the_end(self) -> None:
    """The first QObject made sets the removals Qt has not got to, to
    run as Python ends, and after them, which is set before, that C++ is
    left no function of Python and asks for no slot and no property;
    later ones do not again."""
    self.calls.answers[Ugly.__watch_make_ritual__] = self._address()
    with mock.patch.object(CuteMixin, '__finish_noted__', False), \
        mock.patch('atexit.register') as register:
      first, second = self._made(_Watched), self._made(_Watched)
      self.assertEqual(register.call_args_list, [
          mock.call(Signal.endCalls), mock.call(Ugly.endTaken),
          mock.call(CuteMixin._finishDeletes)])
      self.assertIs(CuteMixin.__finish_noted__, True)

  def test_the_removals_left_as_python_ends(self) -> None:
    """With no application nothing is run; with one, Qt removes what
    'deleteLater' left."""
    application = CuteMixin.__application_ritual__
    posted = CuteMixin.__posted_ritual__
    CuteMixin._finishDeletes()
    self.assertEqual(self.calls.names(), [application])
    self.calls.answers[application] = self._address()
    CuteMixin._finishDeletes()
    self.assertEqual(self.calls.seen[-1], (posted, None, 52))

  def test_the_removals_go_on_while_they_let_go(self) -> None:
    """A round of removals that lets go of a QObject Python alone held,
    whose removal is posted then, is followed by another, until one
    lets go of none; what a round raised is raised after them."""
    application = CuteMixin.__application_ritual__
    posted = CuteMixin.__posted_ritual__
    self.calls.answers[application] = self._address()
    self.calls.answers[Ugly.__watch_make_ritual__] = (
        lambda *_: self._address())
    held = [self._made(_Watched), self._made(_Watched)]
    watchers = [cute.uglySide.__watcher_address__ for cute in held]

    def removeOne() -> None:
      if held:
        held.pop()

    self.calls.answers[posted] = lambda *_: removeOne()
    CuteMixin._finishDeletes()
    names = self.calls.names()
    self.assertEqual(names.count(posted), 3)
    for watcher in watchers:
      self.assertIn((Ugly.__remove_ritual__, watcher), self.calls.seen)
    #  The removal of each comes after the round that let go of it.
    self.assertLess(
        self.calls.seen.index((Ugly.__remove_ritual__, watchers[1])),
        self.calls.seen.index((posted, None, 52), names.index(posted) + 1))
    held.append(self._made(_Watched))
    rounds = []

    def raiseOnce() -> None:
      rounds.append(len(held))
      removeOne()
      if len(rounds) == 1:
        raise ValueError('a function connected to destroyed')

    self.calls.answers[posted] = lambda *_: raiseOnce()
    with self.assertRaises(ValueError):
      CuteMixin._finishDeletes()
    self.assertEqual(rounds, [1, 0])

  def test_the_removals_go_on_while_qt_runs_any(self) -> None:
    """A round in which Qt ran a removal, as one Qt posted itself while
    it removed an object, is followed by another, until Qt ran none
    (the ledger's P6)."""
    application = CuteMixin.__application_ritual__
    posted = CuteMixin.__posted_ritual__
    self.calls.answers[application] = self._address()
    ran = [2, 1, 0, 0]
    self.calls.answers[posted] = lambda *_: ran.pop(0)
    CuteMixin._finishDeletes()
    self.assertEqual(self.calls.names().count(posted), 3)
    self.assertEqual(ran, [0])
    self.assertEqual(self.calls.seen[-1], (posted, None, 52))

  def test_an_older_target_file_has_qts_own_run(self) -> None:
    """Where the target file of QtCore has not the ritual that counts
    the removals yet, Qt's own is run, which tells nothing, and the
    rounds end as they did."""
    application = CuteMixin.__application_ritual__
    posted = CuteMixin.__posted_ritual__
    plain = CuteMixin.__posted_plain_ritual__
    self.assertNotEqual(posted, plain)
    self.calls.answers[application] = self._address()

    def missing(*_: object) -> None:
      raise NotImplementedError('made before the ritual was written')

    self.calls.answers[posted] = missing
    self.assertEqual(CuteMixin._runPostedRemovals(), 0)
    self.assertEqual(self.calls.seen[-1], (plain, None, 52))
    CuteMixin._finishDeletes()
    self.assertEqual(self.calls.names().count(plain), 2)

  def test_removals_without_end_are_refused(self) -> None:
    """Rounds that each let go of a QObject, '__finish_rounds__' of
    them, raise RuntimeError, with what a round raised as its cause."""
    application = CuteMixin.__application_ritual__
    posted = CuteMixin.__posted_ritual__
    self.calls.answers[application] = self._address()
    letting = mock.Mock()
    rounds = []

    def letGoAgain() -> None:
      rounds.append(None)
      CuteMixin._letGoOf(letting)
      if len(rounds) == 2:
        raise ValueError('raised in a round')

    self.calls.answers[posted] = lambda *_: letGoAgain()
    with mock.patch.object(CuteMixin, '__finish_rounds__', 3):
      with self.assertRaises(RuntimeError) as caught:
        CuteMixin._finishDeletes()
    self.assertEqual(len(rounds), 3)
    self.assertEqual(letting.letGo.call_count, 3)
    self.assertIn('run 3 times', str(caught.exception))
    self.assertIsInstance(caught.exception.__cause__, ValueError)

  def test_rounds_grow_with_the_objects_alive(self) -> None:
    """The rounds of removals go on past '__finish_rounds__' while each
    lets go of one of the QObjects alive as they began, so a long chain
    of them ends (the verifier of the repair round, review of
    2026-12-12)."""
    application = CuteMixin.__application_ritual__
    posted = CuteMixin.__posted_ritual__
    self.calls.answers[application] = self._address()
    self.calls.answers[Ugly.__watch_make_ritual__] = self._address()
    held = [self._made(_Watched) for _ in range(3)]

    def removeOne() -> None:
      if held:
        held.pop()

    self.calls.answers[posted] = lambda *_: removeOne()
    with mock.patch.object(CuteMixin, '__finish_rounds__', 1):
      CuteMixin._finishDeletes()
    self.assertEqual(self.calls.names().count(posted), 4)
    self.assertEqual(held, [])

  def test_a_removal_asked_for_while_the_rounds_run(self) -> None:
    """A removal asked for while a round runs, as by 'deleteLater' in a
    function connected to 'destroyed', counts as one posted: another
    round runs it. Without it the rounds end after the first. Letting
    go of a QObject counts the same way (the 'later_in_slot' gap of the
    review of 2026-12-12)."""
    application = CuteMixin.__application_ritual__
    posted = CuteMixin.__posted_ritual__
    self.calls.answers[application] = self._address()
    for asked, wanted in ((False, 1), (True, 2)):
      with self.subTest(asked=asked):
        rounds = []

        def askOnce() -> None:
          rounds.append(None)
          if asked and len(rounds) == 1:
            CuteMixin._notePostedRemoval()

        self.calls.answers[posted] = lambda *_: askOnce()
        CuteMixin._finishDeletes()
        self.assertEqual(len(rounds), wanted)
    with mock.patch.object(CuteMixin, '__let_go_count__', 5):
      CuteMixin._notePostedRemoval()
      self.assertEqual(CuteMixin.__let_go_count__, 6)
      letting = mock.Mock()
      CuteMixin._letGoOf(letting)
      self.assertEqual(CuteMixin.__let_go_count__, 7)
      letting.letGo.assert_called_once_with()

  def test_made_with_the_constructor_of_another_class(self) -> None:
    """An object of a class of Qt made by the constructor of the class
    it is built on is refused; a class of a program, or one of no
    class of Qt, takes the constructor it is given."""
    with self.assertRaises(TypeError) as caught:
      _Base()._noteCreation(_Root, self._address)
    self.assertIn("A '_Base' cannot be made with what a '_Root'",
                  str(caught.exception))
    self._made(_Painter, _Widget)
    self._made(_NoQt, _Root)

  def test_nothing_makes_it(self) -> None:
    """With nothing noted, the object cannot be made."""
    with self.assertRaises(TypeError) as caught:
      _Base().uglySide
    self.assertIn('cannot be made from Python', str(caught.exception))

  def test_making_that_makes_nothing_does_not_loop(self) -> None:
    """When making the C++ object leaves none, reading raises."""
    with mock.patch.object(CuteMixin, '_createUglySide'):
      with self.assertRaises(RecursionError):
        _Base().uglySide

  def test_the_parts_of_an_object(self) -> None:
    """Each part beginning inside the object is noted, so its address
    leads back to the object."""
    widget = self._made(_Widget)
    at = widget.uglySide.getAddress()
    self.assertIs(Ugly.at(at + 8).getCuteSide(), widget)
    self.assertIs(Ugly.at(at + 16).getCuteSide(), widget)

  def test_the_cast_of_a_class_of_qt(self) -> None:
    """The ritual of a class beside the first, and of what that is built
    on; none for the first and what it is built on, nor for a class
    the object is not built on."""
    widget = _Widget()
    self.assertEqual(widget._findCast('Device'), _CAST)
    self.assertEqual(widget._findCast('DeviceRoot'), _CAST)
    for qtClass in ('Base', 'Root', 'Widget', 'Value'):
      with self.subTest(qtClass=qtClass):
        self.assertIsNone(widget._findCast(qtClass))
    self.assertIsNone(_Base()._findCast('Device'))

  def test_a_ritual_of_a_class_of_qt(self) -> None:
    """A ritual of a class beside the first is handed its part."""
    self.calls.answers['ritual_device'] = 'ran'
    widget = self._made(_Widget)
    at = widget.uglySide.getAddress()
    self.assertEqual(widget._callAs('Device', 'ritual_device', 3), 'ran')
    self.assertEqual(self.calls.seen[-1], ('ritual_device', at + 8, 3))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  FUNCTIONS QT CALLS ITSELF  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_function_written_anew_is_handed_over(self) -> None:
    """Each function of Qt a class of the program wrote is handed to
    C++ by the take ritual, and the C++ object is ours. Its Ugly is told
    what to take back as Python lets go of the object."""
    class Painter(_Painter):
      pass

    painter = self._made(Painter)
    self.assertIs(painter.uglySide.isOurs(), True)
    taken = [args for args in self.calls.seen if args[0] == _TAKE]
    self.assertEqual(len(taken), 1)
    self.assertEqual(taken[0][2], b'paint')
    self.assertEqual(painter.uglySide.__taken_keys__,
                     {b'paint': (Painter._getPartName(), _TAKE)})
    self.assertEqual([(g, t) for g, t, _ in self.kept],
                     [('void', ('address',))])
    self.assertIn('paint', Painter.__dict__['__taken_calls__'])

  def test_no_function_is_handed_over_without_need(self) -> None:
    """An object of the class of Qt itself, of a class with no take
    ritual, or of no class of Qt, hands nothing over."""
    for cls in (_Widget, _Base, _NoQt):
      with self.subTest(cls=cls):
        cute = self._made(cls, _Root if cls is _NoQt else None)
        self.assertIs(cute.uglySide.isOurs(), cls is _Widget)
        self.assertFalse(cute.uglySide.__taken_keys__)
    self.assertNotIn(_TAKE, self.calls.names())

  def test_a_function_the_cpp_class_does_not_take(self) -> None:
    """When the take ritual takes no Python function, making the object
    is refused, and the next use raises the same."""
    self.calls.answers[_TAKE] = False
    painter = _Painter()
    painter._noteCreation(_Widget, self._address)
    for _ in range(2):
      with self.assertRaises(TypeError) as caught:
        painter.uglySide
      self.assertIn("'_Painter' writes 'paintEvent' anew",
                    str(caught.exception))

  def test_a_function_that_cannot_be_handed_over(self) -> None:
    """A class of the program writing a function left out is refused
    before the C++ object is made."""

    class Writer(_Widget):
      def setText(self, text: str) -> None:
        """Written anew."""

    cute = Writer()
    cute._noteCreation(_Widget, self._address)
    with self.assertRaises(NotImplementedError) as caught:
      cute.uglySide
    said = str(caught.exception)
    self.assertIn("'Writer' writes 'setText' anew", said)
    self.assertIn('void setText(const QString &)', said)

  def test_a_function_of_a_class_with_no_cpp_class(self) -> None:
    """A class of the program writing a function Qt calls itself, built
    on a class of Qt with no Cute++ class of its own, is refused before
    the C++ object is made, though a class of Qt under it has one; one
    writing no such function is made."""

    class Writer(_Plain):
      def paintEvent(self, event: object) -> None:
        """Written anew."""

    class Quiet(_Plain):
      def other(self) -> None:
        """No function Qt calls."""

    cute = Writer()
    cute._noteCreation(_Plain, self._address)
    for _ in range(2):
      with self.assertRaises(NotImplementedError) as caught:
        cute.uglySide
      said = str(caught.exception)
      self.assertIn("'Writer' writes 'paintEvent' anew", said)
      self.assertIn("no Cute++ class for Qt's _Plain", said)
    self.assertEqual(self.calls.seen, [])
    quiet = self._made(Quiet)
    self.assertIs(quiet.uglySide.isOurs(), False)
    self.assertNotIn(_TAKE, self.calls.names())

  def test_the_function_of_c_is_kept_on_the_class(self) -> None:
    """Made at the first asking, kept by its key, on each class of its
    own."""
    kept = self.kept
    gives, takes = ('void', 'nothing', ''), ()
    first = _Painter._getTakenCall('k', 'paintEvent', gives, takes)
    self.assertIs(_Painter._getTakenCall('k', 'paintEvent', gives, takes),
                  first)
    self.assertEqual(len(kept), 1)

    class Again(_Painter):
      pass

    self.assertIsNot(Again._getTakenCall('k', 'paintEvent', gives, takes),
                     first)
    self.assertEqual(len(kept), 2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHEN QT CALLS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _called(self, gives: tuple, takes: tuple) -> Any:
    """The Python function C++ would call for '_Painter.sizeHint' giving
    and taking as told, and the list each exception kept goes to."""
    raised = []
    for name, new in (
        ('hasKeptException', lambda: bool(raised)),
        ('keepException', raised.append),
    ):
      patcher = mock.patch.object(Rituals, name, new)
      patcher.start()
      self.addCleanup(patcher.stop)
    _Painter._createTakenCall('sizeHint', gives, takes)
    return self.kept[-1][2], raised

  def test_qt_calls_a_function_written_anew(self) -> None:
    """What C++ hands over is turned, the function of the object is
    called, what it gives is turned back, and the call is taken."""
    called, raised = self._called(
        ('int', 'number', ''), (('int', 'number', ''),))

    class Sized(_Painter):
      def sizeHint(self, n: int) -> int:
        """Twice what it is handed."""
        return 2 * n

    sized = self._made(Sized)
    wasTaken = [0]
    at = sized.uglySide.getAddress()
    self.assertEqual(called(at, 21, wasTaken), 42)
    self.assertEqual(wasTaken, [1])
    self.assertEqual(raised, [])

  def test_a_function_named_to_turn_what_is_given(self) -> None:
    """Where the class names another function for one Qt calls
    ('__virtual_turns__'), C++ calls that one on the object, which
    calls the function of the program; what is kept of a call still
    names the function of the program (the ledger's P55)."""

    class Turning(_Painter):
      """Hands what 'sizeHint' gives to C++ as twice the number."""
      __virtual_turns__ = {'sizeHint': '_handSizeHint'}

      def sizeHint(self, n: int) -> Any:
        """What the program wrote."""
        return [n]

      def _handSizeHint(self, n: int) -> int:
        """Turns the list the program gave into a number."""
        return 2 * self.sizeHint(n)[0]

    raised = []
    for name, new in (
        ('hasKeptException', lambda: False),
        ('keepException', raised.append),
    ):
      patcher = mock.patch.object(Rituals, name, new)
      patcher.start()
      self.addCleanup(patcher.stop)
    Turning._createTakenCall(
        'sizeHint', ('int', 'number', ''), (('int', 'number', ''),))
    called = self.kept[-1][2]
    turning = self._made(Turning)
    wasTaken = [0]
    at = turning.uglySide.getAddress()
    self.assertEqual(called(at, 21, wasTaken), 42)
    self.assertEqual(wasTaken, [1])
    self.assertEqual(raised, [])
    #  Let go of, the object is missed under the name of the program's
    #  function, not that of the one turning.
    del turning
    gc.collect()
    self.assertEqual(called(at, 21, [0]), 0)
    self.assertEqual(len(raised), 1)
    self.assertIn("'sizeHint'", str(raised[0]))
    self.assertNotIn('_handSizeHint', str(raised[0]))
    #  A class with no such table calls the function of the name.
    self.assertIsNone(_Painter.__virtual_turns__)

  def test_while_an_exception_is_kept_nothing_is_taken(self) -> None:
    """With an exception still to be raised, the call is left to Qt:
    0 for a function giving something, None for one giving nothing."""
    for gives, nothing in ((('int', 'number', ''), 0),
                           (('void', 'nothing', ''), None)):
      with self.subTest(gives=gives):
        called, raised = self._called(gives, ())
        raised.append(ValueError('kept'))
        wasTaken = [0]
        self.assertEqual(called(self._address(), wasTaken), nothing)
        self.assertEqual(wasTaken, [0])

  def test_qt_calls_an_object_python_let_go_of(self) -> None:
    """An object no Ugly stands for, or whose cute object is gone,
    keeps a RuntimeError saying so, and leaves the call to Qt."""
    called, raised = self._called(('int', 'number', ''), ())
    sized = self._made(_Painter)
    ugly = sized.uglySide
    at = ugly.getAddress()
    del sized
    for address, cause in ((self._address(), LookupError),
                           (at, RuntimeError)):
      with self.subTest(cause=cause):
        raised.clear()
        wasTaken = [0]
        self.assertEqual(called(address, wasTaken), 0)
        self.assertEqual(wasTaken, [0])
        error, = raised
        self.assertIsInstance(error, RuntimeError)
        self.assertIn("Qt called 'sizeHint' of a '_Painter'", str(error))
        self.assertIsInstance(error.__cause__, cause)
    self.assertIs(Ugly.at(at), ugly)

  def test_qt_calls_an_object_made_anew(self) -> None:
    """An object made anew around the C++ object of a class of the
    program, of a class of Qt, as 'children()' makes one once the
    program let go of its own, keeps the RuntimeError saying Python let
    go, and leaves the call to Qt: its function of Qt would call C++,
    and C++ the function again, without end."""
    called, raised = self._called(('int', 'number', ''), ())
    at = self._address()
    anew = _Widget._cuteAnew(at)
    wasTaken = [0]
    self.assertEqual(called(at, wasTaken), 0)
    self.assertEqual(wasTaken, [0])
    error, = raised
    self.assertIs(type(error), RuntimeError)
    self.assertIn("Qt called 'sizeHint' of a '_Painter'", str(error))
    self.assertIsNone(error.__cause__)
    self.assertIs(Ugly.at(at).getCuteSide(), anew)

  def test_what_finding_the_object_raises_is_kept(self) -> None:
    """What finding the object raises, other than that Python let go of
    it, is kept as it is, as a RecursionError, which is a RuntimeError
    too."""
    called, raised = self._called(('int', 'number', ''), ())
    for error in (RecursionError('deep'), KeyError('odd')):
      with self.subTest(error=type(error).__name__):
        raised.clear()
        wasTaken = [0]
        with mock.patch.object(Ugly, 'at', side_effect=error):
          self.assertEqual(called(self._address(), wasTaken), 0)
        self.assertEqual(wasTaken, [0])
        self.assertEqual(raised, [error])

  def test_what_the_function_raises_is_kept(self) -> None:
    """What the function raises, or what it gives that Qt's would not,
    is kept, and the call is left to Qt."""
    called, raised = self._called(('int', 'number', ''), ())

    class Broken(_Painter):
      def sizeHint(self) -> int:
        """Gives no number."""
        return 'no number'

    broken = self._made(Broken)
    wasTaken = [0]
    self.assertEqual(called(broken.uglySide.getAddress(), wasTaken), 0)
    self.assertEqual(wasTaken, [0])
    error, = raised
    self.assertIsInstance(error, TypeError)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT C++ HANDS OVER  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_number_text_and_members_handed_over(self) -> None:
    """A number as it is, text as Qt's, a member or flags made from its
    number."""
    handed = CuteMixin._cuteOfHanded
    self.assertEqual(handed('number', '', 7), 7)
    with mock.patch.object(Rituals, 'takeText', return_value='text'):
      self.assertEqual(handed('text', '', 99), 'text')
    for how in ('enum', 'flags'):
      with self.subTest(how=how):
        self.assertEqual(handed(how, 'QtFake:Mode', 3).value, 3)

  def test_an_object_handed_over(self) -> None:
    """None for no object; the cute object at the address when it is of
    the class; else a new one of the class around it."""
    handed = CuteMixin._cuteOfHanded
    self.assertIsNone(handed('address', 'QtFake:Base', None))
    base = self._made(_Base)
    at = base.uglySide.getAddress()
    self.assertIs(handed('address', 'QtFake:Base', at), base)
    device = self._made(_Device)
    at = device.uglySide.getAddress()
    anew = handed('address', 'QtFake:Base', at)
    self.assertIsInstance(anew, _Base)
    self.assertEqual(anew.uglySide.getAddress(), at)

  def test_a_pair_handed_over(self) -> None:
    """A pair of numbers is read where C++ lays it out, as a tuple of
    the two, with the padding C puts between numbers of two sizes; None
    for no address. The shape of each pair of types is made once; a
    pair of other than two types, or of a type with no type of C, is
    refused."""

    class Cell(ctypes.Structure):
      """'std::pair<int, int>' as C++ lays it out."""
      _fields_ = [('row', ctypes.c_int), ('column', ctypes.c_int)]

    class Mixed(ctypes.Structure):
      """'std::pair<signed char, double>' as C++ lays it out."""
      _fields_ = [('small', ctypes.c_byte), ('large', ctypes.c_double)]

    handed = CuteMixin._cuteOfHanded
    cell, mixed = Cell(3, -4), Mixed(-7, 2.5)
    with mock.patch.object(CuteMixin, '__pair_shapes__', dict()):
      self.assertEqual(
          handed('pair', 'int|int', ctypes.addressof(cell)), (3, -4))
      self.assertIsNone(handed('pair', 'int|int', None))
      self.assertEqual(handed(
          'pair', 'signed char|double', ctypes.addressof(mixed)),
          (-7, 2.5))
      shape = CuteMixin._findPairShape('int|int')
      self.assertIs(CuteMixin._findPairShape('int|int'), shape)
      self.assertEqual(ctypes.sizeof(shape), 8)
      self.assertEqual(
          sorted(CuteMixin.__pair_shapes__),
          ['int|int', 'signed char|double'])
      for where in ('int', 'int|int|int'):
        with self.subTest(where=where):
          with self.assertRaises(ValueError):
            CuteMixin._findPairShape(where)
      with self.assertRaises(KeyError):
        CuteMixin._findPairShape('int|QWidget')

  def test_a_pair_handed_to_a_function_written_anew(self) -> None:
    """Qt's 'insertWidget(QWidget *, const QPair<int, int> &)' shape: the
    object and the pair, as a tuple, are handed to the function a class
    of a program wrote."""
    called, raised = self._called(
        ('nothing', 'nothing', ''),
        (('address', 'address', 'QtFake:Base'),
         ('address', 'pair', 'int|int')))

    class Placing(_Painter):
      def sizeHint(self, widget: Any, cell: Tuple[int, int]) -> None:
        """Notes what it was handed."""
        self.placed = (widget, cell)

    placing = self._made(Placing)
    widget = self._made(_Base)
    cell = (ctypes.c_int * 2)(2, 5)
    wasTaken = [0]
    self.assertIsNone(called(
        placing.uglySide.getAddress(), widget.uglySide.getAddress(),
        ctypes.addressof(cell), wasTaken))
    self.assertEqual(raised, [])
    self.assertEqual(wasTaken, [1])
    self.assertEqual(placing.placed, (widget, (2, 5)))

  def test_members_and_lists_by_reference_handed_over(self) -> None:
    """A member of an enum by reference is read in the type of C C++
    keeps it in; a list by reference is the cute list standing for
    Qt's own; an object Qt takes back is handed to no argument."""
    number = ctypes.c_ubyte(3)
    member = CuteMixin._cuteOfHanded(
        'enum reference', 'unsigned char|QtFake:Mode',
        ctypes.addressof(number))
    self.assertIsInstance(member, _Mode)
    self.assertEqual(member.value, 3)
    at = self._address()
    with mock.patch.object(_Listed, '__lists__', {at: [1, 2]}), \
        mock.patch.object(
            CuteMixin, '_findListSpecialization', return_value=_Listed):
      view = CuteMixin._cuteOfHanded(
          'list reference', 'QList|number:int', at)
      self.assertIsInstance(view, _Listed)
      self.assertEqual([*view], [1, 2])
    takes = (('int', 'number', ''),
             ('address', 'address given back', 'QtFake:Value'),
             ('qreal *', 'number given back', 'double'))
    self.assertEqual(CuteMixin._turnHanded('f', takes, (5, 64, 72), []),
                     [5])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IS HANDED BACK  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_numbers_handed_back(self) -> None:
    """A number of the kind Qt's gives; a whole number for a 'float';
    anything else is refused, naming what was wanted."""
    back = CuteMixin._handBack
    self.assertIsNone(back('f', ('void', 'nothing', ''), 'whatever'))
    self.assertIs(back('f', ('bool', 'number', ''), True), True)
    self.assertEqual(back('f', ('float', 'number', ''), 2), 2)
    self.assertEqual(back('f', ('double', 'number', ''), 2.5), 2.5)
    self.assertEqual(back('f', ('int', 'number', ''), 3), 3)
    for word, given, wanted in (('bool', None, 'bool'),
                                ('double', 'x', 'float'),
                                ('int', 2.5, 'int')):
      with self.subTest(word=word):
        with self.assertRaises(TypeError) as caught:
          back('sizeHint', (word, 'number', ''), given)
        self.assertIn("'sizeHint' has to give '%s'" % wanted,
                      str(caught.exception))

  def test_numbers_given_back_by_reference(self) -> None:
    """A number Qt takes back through its address is written there: a
    whole number for a 'double' too, as for a function giving one; text
    for a number, a bool for a whole number, and a number for a 'bool'
    are refused."""
    places = [ctypes.c_double(7.5) for _ in range(4)]
    handed = (*(ctypes.addressof(place) for place in places),)
    takes = (('qreal *', 'number given back', 'double'),) * 4
    nothing = ('void', 'nothing', '')
    self.assertIsNone(CuteMixin._writeReferences(
        'getContentsMargins', nothing, takes, handed, (0, 1, 2.5, -3)))
    self.assertEqual([place.value for place in places], [0, 1, 2.5, -3])
    whole = ctypes.c_int(0)
    flag = ctypes.c_bool(False)
    for where, place, given in (('double', places[0], 'x'),
                                ('int', whole, True),
                                ('bool', flag, 1)):
      with self.subTest(where=where):
        with self.assertRaises(TypeError):
          CuteMixin._writeReferences(
              'f', nothing, (('', 'number given back', where),),
              (ctypes.addressof(place),), given)

  def test_numbers_too_large_name_their_type_of_cpp(self) -> None:
    """A whole number too large for its place names the type as C++
    has it, not as 'ctypes' does, which names 'long long' 'c_long'
    where the two are as long: by the word of the table or the sigil,
    else by its bits (fix_rest review of 2026-12-12, values 5)."""
    nothing = ('void', 'nothing', '')
    place = ctypes.c_longlong(0)
    with self.assertRaises(OverflowError) as caught:
      CuteMixin._writeReferences(
          'f', nothing, (('', 'number given back', 'long long'),),
          (ctypes.addressof(place),), 1 << 70)
    self.assertIn("bits of its 'long long'", str(caught.exception))
    with self.assertRaises(OverflowError) as caught:
      CuteMixin._handBack('f', ('long long', 'number', ''), 1 << 70)
    self.assertIn("bits of its 'long long'", str(caught.exception))
    for kind, named in ((ctypes.c_longlong, 'qint64'),
                        (ctypes.c_ulonglong, 'quint64'),
                        (ctypes.c_byte, 'qint8'),
                        (ctypes.c_void_p, 'void *')):
      with self.subTest(named=named):
        with self.assertRaises(OverflowError) as caught:
          CuteMixin._checkWhole(kind, 1 << 70, 'x')
        self.assertIn("bits of its '%s'" % named, str(caught.exception))

  def test_members_given_back_by_reference(self) -> None:
    """A member Qt handed by reference is written back as its number,
    in the type of C of its place; a number for a member, or a member
    too large for its place, is refused."""
    nothing = ('void', 'nothing', '')
    number = ctypes.c_int(3)
    takes = (('address', 'enum reference', 'int|QtFake:Mode'),)
    handed = (ctypes.addressof(number),)
    self.assertIsNone(CuteMixin._writeReferences(
        'f', nothing, takes, handed, _Mode(-5)))
    self.assertEqual(number.value, -5)
    with self.assertRaises(TypeException):
      CuteMixin._writeReferences('f', nothing, takes, handed, 7)
    self.assertEqual(number.value, -5)
    small = ctypes.c_ubyte(1)
    with self.assertRaises(OverflowError) as caught:
      CuteMixin._writeReferences(
          'f', nothing,
          (('address', 'enum reference', 'unsigned char|QtFake:Mode'),),
          (ctypes.addressof(small),), _Mode(300))
    self.assertIn("bits of its 'unsigned char'", str(caught.exception))
    self.assertEqual(small.value, 1)

  def test_a_list_given_back_by_reference(self) -> None:
    """A list Qt handed by reference, filled in place and given back,
    leaves nothing to write; another list, or a list of Python, is
    added to Qt's while Qt's holds nothing; refused where Qt's holds
    elements, or for elements the list does not hold, with Qt's list
    left as it was."""
    gives = ('int', 'number', '')
    takes = (('address', 'list reference', 'QList|number:int'),)
    first, second, third, fourth = (self._address() for _ in range(4))
    lists = {first: [], second: [], third: [9], fourth: []}
    with mock.patch.object(_Listed, '__lists__', lists), \
        mock.patch.object(
            CuteMixin, '_findListSpecialization', return_value=_Listed):
      view, = CuteMixin._turnHanded('f', takes, (first,), [])
      view.append(1)
      view.append(2)
      self.assertEqual(CuteMixin._writeReferences(
          'f', gives, takes, (first,), (7, view)), 7)
      self.assertEqual(lists[first], [1, 2])
      self.assertEqual(CuteMixin._writeReferences(
          'f', gives, takes, (second,), (8, [3, 4])), 8)
      self.assertEqual(lists[second], [3, 4])
      made = _Listed.__cast_as__([5, 6])
      self.assertEqual(CuteMixin._writeReferences(
          'f', gives, takes, (fourth,), (8, made)), 8)
      self.assertEqual(lists[fourth], [5, 6])
      with self.assertRaises(ValueError) as caught:
        CuteMixin._writeReferences('f', gives, takes, (third,), (0, [5]))
      self.assertIn('holds 1 elements', str(caught.exception))
      self.assertEqual(lists[third], [9])
      for given in (['x'], 5, None, {1}):
        with self.subTest(given=given):
          with self.assertRaises(TypeException):
            CuteMixin._writeReferences(
                'f', gives, takes, (first,), (0, given))
      self.assertEqual(lists[first], [1, 2])

  def test_an_object_given_back_through_its_address(self) -> None:
    """An object Qt takes back through its address, as the
    'QXmlInputSource *&ret' of 'resolveEntity', is written there, its
    C++ object Python's no more, and is kept as a value given back is;
    None writes no address; an object of another class is refused,
    nothing written."""
    gives = ('bool', 'number', '')
    takes = (('address', 'text', ''),
             ('address', 'address given back', 'QtFake:Value'))
    place = ctypes.c_void_p(1234)
    handed = (None, ctypes.addressof(place))
    value = self._made(_Value)
    kept = []
    with mock.patch.object(Rituals, 'keepGiven', kept.append):
      self.assertIs(CuteMixin._writeReferences(
          'resolveEntity', gives, takes, handed, (True, value)), True)
      self.assertEqual(place.value, value.uglySide.getAddress())
      self.assertIs(value.uglySide.isOwned(), False)
      self.assertEqual(kept, [value])
      with self.assertRaises(TypeException):
        CuteMixin._writeReferences(
            'resolveEntity', gives, takes, handed,
            (False, self._made(_Base)))
      self.assertEqual(place.value, value.uglySide.getAddress())
      self.assertIs(CuteMixin._writeReferences(
          'resolveEntity', gives, takes, handed, (False, None)), False)
      self.assertIsNone(place.value)
      with self.assertRaises(TypeError) as caught:
        CuteMixin._writeReferences(
            'resolveEntity', gives, takes, handed, True)
      self.assertIn('the object Qt takes back for its argument 2',
                    str(caught.exception))
      self.assertIsNone(CuteMixin._writeReferences(
          'resolveEntity', gives, takes, (None, None), (None, value)))
    self.assertEqual(kept, [value])

  def test_an_object_given_back_twice_is_refused(self) -> None:
    """An object Qt took back once is Qt's: given back a second time it
    is refused, nothing written, since Qt would remove it twice (the
    ledger's P54). Where Qt hands no place, nothing is written, and the
    object is not asked whose it is."""
    gives = ('bool', 'number', '')
    takes = (('address', 'text', ''),
             ('address', 'address given back', 'QtFake:Value'))
    place = ctypes.c_void_p(1234)
    handed = (None, ctypes.addressof(place))
    value = self._made(_Value)
    with mock.patch.object(Rituals, 'keepGiven', lambda given: None):
      CuteMixin._writeReferences(
          'resolveEntity', gives, takes, handed, (True, value))
      self.assertIs(value.uglySide.isOwned(), False)
      place.value = 1234
      with self.assertRaises(TypeError) as caught:
        CuteMixin._writeReferences(
            'resolveEntity', gives, takes, handed, (True, value))
      self.assertIn('removed a second time', str(caught.exception))
      self.assertIn("'resolveEntity' gives back for its argument 2",
                    str(caught.exception))
      self.assertEqual(place.value, 1234)
      self.assertIsNone(CuteMixin._writeReferences(
          'resolveEntity', gives, takes, (None, None), (None, value)))

  def test_nothing_is_written_when_one_is_refused(self) -> None:
    """Every thing given back is checked before any is written: a
    refused number after a list leaves Qt's list as it was."""
    gives = ('void', 'nothing', '')
    takes = (('address', 'list reference', 'QList|number:int'),
             ('address', 'number reference', 'int'))
    at, number = self._address(), ctypes.c_int(0)
    with mock.patch.object(_Listed, '__lists__', {at: []}), \
        mock.patch.object(
            CuteMixin, '_findListSpecialization', return_value=_Listed):
      with self.assertRaises(TypeError):
        CuteMixin._writeReferences(
            'f', gives, takes, (at, ctypes.addressof(number)),
            ([1], 'no number'))
      self.assertEqual(_Listed.__lists__[at], [])
      CuteMixin._writeReferences(
          'f', gives, takes, (at, ctypes.addressof(number)), ([1], 4))
      self.assertEqual(_Listed.__lists__[at], [1])
    self.assertEqual(number.value, 4)

  def test_a_value_given_back_on_a_thread_of_c(self) -> None:
    """A value given back on a thread Python did not start, as one of
    Qt's own, is still kept, and its C++ object not removed, once the
    call has returned to C, where C++ copies it. Python lets go of all
    a 'threading.local' holds for such a thread as each call returns,
    so it is kept under the number of the thread; one given back in
    the thread of Python meanwhile does not let go of it."""
    value = self._made(_Value)
    address = value.uglySide.getAddress()
    gone = weakref.ref(value)
    handed = [value]
    del value
    gives = ('x', 'value', 'QtFake:Value')
    threads, back = [], []  # type: List[int], List[Any]

    def giveBack() -> None:
      threads.append(threading.get_ident())
      back.append(CuteMixin._handBack('f', gives, handed.pop()))

    with mock.patch.object(Rituals, '__kept_given__', dict()):
      self._onThreadOfC(giveBack)
      gc.collect()
      self.assertEqual(back, [address])
      self.assertIsNotNone(gone())
      self.assertNotIn((_DELETE, address), self.calls.seen)
      self.assertIs(Rituals.__kept_given__[threads[0]], gone())
      CuteMixin._handBack('f', gives, self._made(_Value))
      gc.collect()
      self.assertIsNotNone(gone())

  def test_text_and_members_handed_back(self) -> None:
    """Text as a text of Qt, a member or flags as their number."""
    back = CuteMixin._handBack
    with mock.patch.object(Rituals, 'giveText', return_value=77):
      self.assertEqual(back('f', ('text', 'text', ''), 'blå'), 77)
    with self.assertRaises(TypeError):
      back('f', ('text', 'text', ''), 1)
    for how in ('enum', 'flags'):
      with self.subTest(how=how):
        self.assertEqual(back('f', ('x', how, 'QtFake:Mode'), _Mode(5)), 5)
    with self.assertRaises(TypeError):
      back('f', ('x', 'enum', 'QtFake:Mode'), 5)

  def test_objects_handed_back(self) -> None:
    """A value is kept and handed by its address; an object by its
    address, Python owning it no more; None for no object. An object of
    another class is refused."""
    back = CuteMixin._handBack
    value = self._made(_Value)
    kept = []
    with mock.patch.object(Rituals, 'keepGiven', kept.append):
      self.assertEqual(back('f', ('x', 'value', 'QtFake:Value'), value),
                       value.uglySide.getAddress())
    self.assertEqual(kept, [value])
    kept.clear()
    base = self._made(_Base)
    self.assertEqual(back('f', ('x', 'address', 'QtFake:Base'), base),
                     base.uglySide.getAddress())
    self.assertIsNone(back('f', ('x', 'address', 'QtFake:Base'), None))
    with self.assertRaises(TypeError):
      back('f', ('x', 'value', 'QtFake:Base'), None)
    with self.assertRaises(TypeError):
      back('f', ('x', 'address', 'QtFake:Device'), base)

  def test_a_shared_pointer_handed_back(self) -> None:
    """Where Qt's function gives a shared pointer, an object Python owns
    alone gets a first copy, whose address is handed back, the object
    kept as a value given back is; a copy it holds is handed as it is;
    None for None. An object of another class, one Qt holds, or a third
    place naming no part and tag, is refused."""
    back = CuteMixin._handBack
    self.calls.answers['ritual_share_Texture__qsp_Value'] = (
        lambda address: 41)
    gives = ('address', 'shared', 'QtFake:Value|QtFake:Texture__qsp_Value')
    value = self._made(_Value)
    kept = []
    with mock.patch.object(Rituals, 'keepGiven', kept.append):
      self.assertEqual(back('dataGenerator', gives, value), 41)
      self.assertIs(value.uglySide.isOwned(), False)
      self.assertEqual(kept, [value])
      self.assertEqual(back('dataGenerator', gives, value), 41)
      self.assertEqual(
          self.calls.names().count('ritual_share_Texture__qsp_Value'), 1)
      self.assertIsNone(back('dataGenerator', gives, None))
      with self.assertRaises(TypeError) as caught:
        back('dataGenerator', gives, self._made(_Base))
      self.assertIn("'dataGenerator' has to give '_Value'",
                    str(caught.exception))
      with self.assertRaises(TypeError):
        back('dataGenerator', gives, _Value._cuteAt(self._address()))
      for where in ('QtFake:Value', 'QtFake:Value|Texture__qsp_Value',
                    'QtFake:Value|QtFake:'):
        with self.subTest(where=where):
          with self.assertRaises(ValueError):
            back('dataGenerator', ('address', 'shared', where), value)
    self.assertEqual(kept, [value, value])

  def test_values_handed_back_by_their_cast(self) -> None:
    """A value of another class where Qt's function gives a value is
    made one by the class's '__cast_as__', as a QColor where a QVariant
    is given; refused where the cast gives NotImplemented."""
    back = CuteMixin._handBack
    made = self._made(_Value)

    def castAs(cls: type, given: object) -> object:
      return made if given == 'fits' else NotImplemented

    kept = []
    with mock.patch.object(
        _Value, '__cast_as__', classmethod(castAs), create=True):
      with mock.patch.object(Rituals, 'keepGiven', kept.append):
        self.assertEqual(back('f', ('x', 'value', 'QtFake:Value'), 'fits'),
                         made.uglySide.getAddress())
        with self.assertRaises(TypeError):
          back('f', ('x', 'value', 'QtFake:Value'), 'refused')
    self.assertEqual(kept, [made])

  def test_lists_handed_over_and_back(self) -> None:
    """The kind of a list or set found by its container and what it
    holds; a list handed over as the cute list at the address; a cute
    list, or a list of Python the kind takes, handed back by its
    address, kept; anything else refused."""
    from cutienator.QtCore import QList, QSet, QStringList
    find = CuteMixin._findListSpecialization
    self.assertIs(find('QList|text'), QStringList)
    self.assertIs(find('QList|number:quint32'), QList['quint32'])
    self.assertIs(find('QList|number:int'), QList[int])
    self.assertIs(find('QSet|number:int'), QSet[int])
    self.assertIs(find('QSet|text'), QSet[str])
    numbers = QList[int]()
    with mock.patch.object(QList[int], '_cuteAt', return_value=numbers):
      self.assertIs(
          CuteMixin._cuteOfHanded('list', 'QList|number:int', 64), numbers)
    back = CuteMixin._handBack
    gives = ('address', 'list', 'QList|number:int')
    kept = []
    with mock.patch.object(Rituals, 'keepGiven', kept.append):
      with mock.patch.object(CuteMixin, '_valueOf', return_value=42):
        self.assertEqual(back('f', gives, numbers), 42)
        self.assertEqual(back('f', gives, [1, 2]), 42)
        self.assertEqual(back('f', gives, (3,)), 42)
    self.assertIs(kept[0], numbers)
    self.assertIsInstance(kept[1], QList[int])
    self.assertIsInstance(kept[2], QList[int])
    others = (['a'], 5, None, QList['quint32']())
    for place, given in enumerate(others):
      with self.subTest(place=place):
        with self.assertRaises(TypeError):
          back('f', gives, given)

  def test_maps_handed_over_and_back(self) -> None:
    """The kind of a map found by its pattern, keys and values, and one
    no file completes refused where it is first used; a map handed over
    as the cute map at the address; a cute map, or a dict the kind
    takes, handed back by its address; anything else refused."""
    from cutienator.QtCore import QHash, QMap
    patcher = mock.patch.object(QMap, '__map_specializations__', dict())
    patcher.start()
    self.addCleanup(patcher.stop)
    kind = QMap.createSpecialization(
        str, _Value, 'value',
        **{role: 'map_%s' % role for role in (
            'make', 'put', 'size', 'key', 'value', 'has', 'get', 'drop')})
    where = 'QMap|str|QtFake:Value'
    self.assertIs(CuteMixin._findMapSpecialization(where), kind)
    with self.assertRaises(TypeError):
      CuteMixin._findMapSpecialization('QHash|int|QtFake:Value')()
    self.assertIs(QHash, CuteMixin._findNamed('QtCore:QHash'))
    made = kind()
    with mock.patch.object(kind, '_cuteAt', return_value=made):
      self.assertIs(CuteMixin._cuteOfHanded('map', where, 64), made)
    gives = ('address', 'map', where)
    kept = []
    with mock.patch.object(Rituals, 'keepGiven', kept.append):
      with mock.patch.object(CuteMixin, '_valueOf', return_value=42):
        self.assertEqual(CuteMixin._handBack('f', gives, made), 42)
        self.assertEqual(CuteMixin._handBack('f', gives, {}), 42)
    self.assertIs(kept[0], made)
    self.assertIsInstance(kept[1], kind)
    for place, given in enumerate(({1: 2}, [1], None)):
      with self.subTest(place=place):
        with self.assertRaises(TypeError):
          CuteMixin._handBack('f', gives, given)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OBJECTS C++ MADE   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _metaChain(self, *names: str) -> None:
    """Has the made-up meta objects say the class names given, each
    built on the next, the last on none."""
    metas = [self._address() for _ in names]
    #  The ritual gives the address of the name as C has it.
    self.names = {meta: ctypes.create_string_buffer(name.encode())
                  for meta, name in zip(metas, names)}
    after = dict(zip(metas, [*metas[1:], 0]))
    self.calls.answers[_META] = lambda at: metas[0]
    self.calls.answers[_NAME] = lambda meta: ctypes.addressof(
        self.names[meta])
    self.calls.answers[_SUPER] = lambda meta: after[meta]

  def test_the_real_class_of_a_qobject(self) -> None:
    """The class of the C++ class itself when it is one built on the
    class asked; else the nearest it is built on that has one; else the
    class asked."""
    with mock.patch.object(Rituals, 'getComponents',
                           return_value=('QtFake',)):
      for names, found in (
          (('RealWatched',), _RealWatched),
          (('NoSuch', 'helper', 'Base', 'RealWatched'), _RealWatched),
          (('_Watched',), _Watched),
          (('NoSuch',), _Watched),
      ):
        with self.subTest(names=names):
          self._metaChain(*names)
          self.assertIs(_Watched._findRealClass(self._address()), found)

  def test_the_real_class_of_a_name_two_parts_have(self) -> None:
    """The class whose own meta object it is, and the class it is built on
    where it is none of them; a name one part alone has settles it."""
    asked = []

    def isOf(found: type, meta: int) -> bool:
      asked.append((found, meta))
      return False

    with mock.patch.object(Rituals, 'getComponents',
                           return_value=('QtFake',)):
      self._metaChain('RealWatched')
      with mock.patch.object(CuteMixin, '_isClassOf', isOf):
        self.assertIs(_Watched._findRealClass(self._address()), _Watched)
      meta = self.calls.answers[_META](None)
      self.assertEqual(asked, [(_RealWatched, meta)])
      self.assertTrue(CuteMixin._isClassOf(_RealWatched, meta))

  def test_the_real_class_past_names_with_no_class_file(self) -> None:
    """A name a part lists whose class file it does not have holds no
    cute class, and the class it is built on is asked; any other file
    missing is raised as it is."""
    fake = sys.modules['cutienator.QtFake']

    def lacking(name: str) -> Any:
      if name == 'Listed':
        raise ModuleNotFoundError('gone', name='cutienator.QtFake._listed')
      if name == 'Broken':
        raise ModuleNotFoundError('gone', name='cutienator.QtFake._other')
      raise AttributeError(name)

    fake.__getattr__ = lacking
    fake.__class_files__ = {'Listed': '_listed', 'Broken': '_broken'}
    self.assertIsNone(CuteMixin._findBound('QtFake', 'Listed'))
    self.assertIsNone(CuteMixin._findBound('QtFake', 'NoSuch'))
    self.assertIs(CuteMixin._findBound('QtFake', 'Base'), _Base)
    with mock.patch.object(Rituals, 'getComponents',
                           return_value=('QtFake',)):
      self._metaChain('Listed', 'RealWatched')
      self.assertIs(_Watched._findRealClass(self._address()), _RealWatched)
      self._metaChain('Broken', 'RealWatched')
      with self.assertRaises(ModuleNotFoundError):
        _Watched._findRealClass(self._address())

  def test_a_new_object_around_an_address(self) -> None:
    """A new object of the class, its '__init__' not run, standing for
    the address; a QObject is of its real class and watched, and None where
    there is none any more."""
    at = self._address()
    anew = _Base._cuteAnew(at)
    self.assertIs(type(anew), _Base)
    self.assertIs(Ugly.at(at).getCuteSide(), anew)
    self.assertIs(anew.uglySide.isWatched(), False)
    self._metaChain('RealWatched')
    self.calls.answers[Ugly.__watch_make_ritual__] = self._address()
    self.calls.answers['ritual_cute_is_object'] = False
    self.assertIsNone(_Watched._cuteAnew(self._address()))
    self.calls.answers['ritual_cute_is_object'] = True
    with mock.patch.object(Rituals, 'getComponents',
                           return_value=('QtFake',)):
      watched = _Watched._cuteAnew(self._address())
    self.assertIs(type(watched), _RealWatched)
    self.assertIs(watched.uglySide.isWatched(), True)

  def test_the_object_at_an_address(self) -> None:
    """None for None, the object standing there, or a new one."""
    self.assertIsNone(_Base._cuteAt(None))
    base = self._made(_Base)
    at = base.uglySide.getAddress()
    self.assertIs(_Base._cuteAt(at), base)
    self.assertIs(_Device._cuteAt(at), base)
    other = self._address()
    anew = _Base._cuteAt(other)
    self.assertEqual(anew.uglySide.getAddress(), other)

  def test_a_new_object_inside_another(self) -> None:
    """An object standing for a member of another, read in place: of
    the class it is called on, owning nothing, keeping the other alive,
    and not found by its address, which may be that of the other."""
    holder = self._made(_Value)
    at = holder.uglySide.getAddress()
    inner = _Base._cuteInside(at, holder)
    self.assertIs(type(inner), _Base)
    self.assertEqual(inner.uglySide.getAddress(), at)
    self.assertIs(inner.uglySide.isOwned(), False)
    self.assertIs(inner.__held_inside__, holder)
    self.assertIs(Ugly.at(at).getCuteSide(), holder)
    watching = weakref.ref(holder)
    del holder
    gc.collect()
    self.assertIsNotNone(watching())
    del inner
    gc.collect()
    self.assertIsNone(watching())

  def test_an_object_standing_on_another(self) -> None:
    """An object standing on another holds it, and its C++ object is
    removed first, also when the Ugly of the other goes first; told so
    before its C++ object is made, it is told as it is made."""
    under = self._made(_Value)
    underAt = under.uglySide.getAddress()
    over = self._made(_Value)
    overAt = over.uglySide.getAddress()
    over._standOn(under)
    self.assertEqual(over.__stands_on__, (under,))
    late = _Value()
    late._standOn(under)
    lateAt = self._address()
    late._noteCreation(_Value, lambda: lateAt)
    self.assertEqual(late.uglySide.getAddress(), lateAt)
    watching = weakref.ref(under)
    del under
    gc.collect()
    self.assertIsNotNone(watching())
    watching().uglySide.__delete_watch__()
    self.assertNotIn(_DELETE, self.calls.names())
    del over, late
    gc.collect()
    self.assertIsNone(watching())
    removed = [args for name, *args in self.calls.seen if name == _DELETE]
    self.assertEqual(sorted(removed[:2]), sorted([[overAt], [lateAt]]))
    self.assertEqual(removed[2:], [[underAt]])

  def test_standing_on_refused(self) -> None:
    """Only a cute object is stood on, and only by one Python owns."""
    value = self._made(_Value)
    with self.assertRaises(TypeException):
      value._standOn(value.uglySide)
    with self.assertRaises(RuntimeError):
      self._made(_Base)._standOn(value)

  def test_copies_refused(self) -> None:
    """'copy.copy' and 'copy.deepcopy' of a cute object are refused,
    as Python's copy would stand for the same C++ object; a class
    writing its own is copied by it."""
    import copy

    class Copied(_Value):
      def __copy__(self) -> str:
        """Its own copy."""
        return 'copied'

      def __deepcopy__(self, memo: Dict[int, Any]) -> str:
        """Its own deep copy."""
        return 'deep'

    advices = {_Base: 'Hand the object itself on.',
               _Value: 'make a new one of what it holds.',
               _Watched: 'Hand the object itself on.'}
    for cls, advice in advices.items():
      cute = cls()
      for copier in (copy.copy, copy.deepcopy):
        with self.subTest(cls=cls.__name__, copier=copier.__name__):
          with self.assertRaises(TypeError) as caught:
            copier(cute)
          said = str(caught.exception)
          self.assertIn("A '%s' has no copy of its own for '%s.%s'" % (
              cls.__name__, copier.__module__, copier.__name__), said)
          self.assertTrue(said.endswith(advice), said)
    self.assertEqual(copy.copy(Copied()), 'copied')
    self.assertEqual(copy.deepcopy(Copied()), 'deep')

  def test_a_new_object_owning_a_copy(self) -> None:
    """A value class owns the copy, removed by its delete ritual;
    another class is refused."""
    at = self._address()
    value = _Value._cuteOwning(at)
    self.assertEqual(value.uglySide.getAddress(), at)
    self.assertEqual(value.uglySide.getDeleteRitual(), _DELETE)
    self.assertIs(Ugly.at(at).getCuteSide(), value)
    with self.assertRaises(TypeError) as caught:
      _Base._cuteOwning(self._address())
    self.assertIn("'_Base' names no '__delete_ritual__'",
                  str(caught.exception))
