"""
Qt3DRender::QTextureImageDataGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/qtextureimagedatagenerator.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', whose docstring and message were written by hand on
#  2026-12-12, and '__call__', '__init__', '_holdShared', '_shareAnew',
#  '_cuteLend', '_cuteWatchEnds', '_cuteGone', '_cuteEnd', written by hand on
#  2026-12-20, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import atexit
import ctypes
import threading
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import AbstractCute, WAIT
from ..occult import Rituals
from .. import Qt3DCore
from .. import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple


class QTextureImageDataGenerator(Qt3DCore.QAbstractFunctor):
  """
  The cute side of Qt's Qt3DRender::QTextureImageDataGenerator: a plain
  Python object standing in front of one C++
  Qt3DRender::QTextureImageDataGenerator.

  It is built on the cute 'Qt3DCore::QAbstractFunctor', as Qt's
  Qt3DRender::QTextureImageDataGenerator is built on Qt's
  Qt3DCore::QAbstractFunctor, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QTextureImageDataGenerator that has a
  ritual and that Python can call so far, 2 names in all: '__call__',
  '__eq__'. None can be made from Python: one comes out of a function of
  another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::QTextureImageDataGenerator::~QTextureImageDataGenerator()':
    the destructor: Python never removes a C++
    Qt3DRender::QTextureImageDataGenerator.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the Cute++ class does not fill in every function it leaves
  open.

  What to expect
  --------------

  - The C++ Qt3DRender::QTextureImageDataGenerator is created at the first
    use, not by 'Qt3DRender::QTextureImageDataGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QTextureImageDataGenerator.
  - Each name of Qt's Qt3DRender::QTextureImageDataGenerator that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QTextureImageDataGenerator'

  #  A C++ Qt3DRender::QTextureImageDataGenerator Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QTextureImageDataGenerator'

  #  Qt's '~QTextureImageDataGenerator()', named by hand on 2026-12-20:
  #  Python owns a generator it makes until it hands it to Qt, which shares
  #  it from then on; see '_holdShared'.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender26QTextureImageDataGeneratorD1Ev'

  #  The functions Qt calls itself that
  #  Qt3DRender::QTextureImageDataGenerator is the first to declare. A
  #  class of a program built on it writes
  #  '__call__', and may write '__eq__', and Qt then calls what it wrote.
  #  For each name: the key C++ knows the function by, what it gives, and
  #  what it takes. Written by hand on 2026-12-20.
  __virtual_functions__ = {
      '__call__': (
          ('_ZN10Qt3DRender26QTextureImageDataGeneratorclEv',
           ('address', 'value', 'Qt3DRender:Qt3DRender.QTextureImageData'),
           ()),
      ),
      '__eq__': (
          ('_ZNK10Qt3DRender26QTextureImageDataGeneratoreqERKS0_',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'Qt3DRender:Qt3DRender.QTextureImageDataGenerator'),
           )),
      ),
  }
  #  A generator of a class of a program Qt holds by a shared pointer,
  #  under the address of its C++ object: the cute object, which Qt goes
  #  on calling, and Python's weak pointer to it, until Qt removes it; see
  #  '_holdShared' and '_cuteGone'. Written by hand on 2026-12-20.
  __kept_generators__ = dict()  # type: Dict[int, Tuple[Any, int]]
  #  Under each thread: the copy of the shared pointer handed to C++ last,
  #  which C++ copies as the call returns, held until the next; see
  #  '_cuteLend'.
  __handed_copies__ = dict()  # type: Dict[int, Tuple[str, str, int]]
  #  The function of 'ctypes' C++ calls as a generator Python made goes,
  #  once one was handed to Qt; see '_cuteWatchEnds'.
  __gone_call__ = None  # type: Optional[Any]

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def __call__(self) -> Optional[Qt3DRender.QTextureImageData]:
    """
    Qt's 'QTextureImageDataPtr
    Qt3DRender::QTextureImageDataGenerator::operator()()', an abstract
    method: a class built on QTextureImageDataGenerator writes it, giving a
    QTextureImageData or None, and Qt calls what it wrote, on a thread of
    its own, to fill a texture. Qt takes a copy of what it gives. No object
    is made of a class that leaves it unwritten; see 'AbstractCute'. Called
    on an eldritch object, one Qt made of a class of its own, it calls Qt.
    Written by hand on 2026-12-20.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedatagenerator.html

    Returns
    -------

    Optional[Qt3DRender.QTextureImageData]
      The cute object the QSharedPointer<Qt3DRender::QTextureImageData> Qt
      gave back points at, which holds a copy of it, so the object lives as
      long as Python holds it; None when it points at none.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as 'super().__call__()':
      Qt has no '__call__' of its own to run.
    """
    #  QTextureImageDataPtr
    #      Qt3DRender::QTextureImageDataGenerator::operator()()
    if self.uglySide.isOurs():
      infoSpec = """Qt's Qt3DRender::QTextureImageDataGenerator has no
      'operator()' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender26QTextureImageDataGeneratorclEv',
    )
    return Qt3DRender.QTextureImageData._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QTextureImageDataGenerator__qsp_Qt3DRender_QTextur'
            'eImageData'))

  @overload(THIS)
  def __eq__(self, other: QTextureImageDataGenerator) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::QTextureImageDataGenerator::operator==(const
    QTextureImageDataGenerator &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedatagenerator.html

    Parameters
    ----------

    other : QTextureImageDataGenerator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Qt3DRender::QTextureImageDataGenerator::operator==(const
    #      QTextureImageDataGenerator &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender26QTextureImageDataGeneratoreqERKS0_',
        self._addressOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QTextureImageDataGenerator::QTextureImageDataGenerator()',
    which is called at the first use. Written by hand on 2026-12-20. The
    class is abstract: a class of a program built on it writes '__call__'
    and 'id', and may write '__eq__', else Qt counts only the generator
    itself equal. Qt takes a generator by a shared pointer, as
    'QAbstractTextureImage.dataGenerator' gives it: from then on the
    generator lives until Qt lets go of its last copy, whether the program
    holds it or not, and Qt calls it on a thread of its own. Once Qt has let
    go of it, it is gone, as in C++: hand Qt a new one.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedatagenerator.html
    """
    #  Qt3DRender::QTextureImageDataGenerator::QTextureImageDataGenerator()
    self._noteCreation(QTextureImageDataGenerator, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender26QTextureImageDataGeneratorC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _holdShared(self, partName: str, tag: str, held: int) -> int:
    """
    Holds what C++ shares this generator by, as 'CuteMixin._holdShared',
    for one of Qt's classes. Written by hand on 2026-12-20. For a generator
    of a class of a program the copy 'held' is handed to C++ once and let go
    of after; see '_cuteLend'. It is kept, with a weak pointer to it, until
    Qt lets go of its last copy, so that Qt finds the functions the program
    wrote on its own thread: a lasting copy here would keep the generator
    for good, as the cute object would keep its own C++ object.
    """
    ugly = self.uglySide
    if not ugly.isOurs():
      return super()._holdShared(partName, tag, held)
    kept, address = QTextureImageDataGenerator.__kept_generators__, (
        ugly.getAddress())
    if address not in kept:
      QTextureImageDataGenerator._cuteWatchEnds()
      weak = Rituals.callFrom(
          'Qt3DRender', 'ritual_cute_generator_weak', held)
      kept[address] = (self, weak)
    return QTextureImageDataGenerator._cuteLend(partName, tag, held)

  def _shareAnew(self, partName: str, tag: str) -> Optional[int]:
    """
    Gives a new copy of the shared pointer Qt holds this generator by, for
    one hand-over, where it is one of a class of a program Qt holds; else
    None, as 'CuteMixin._shareAnew'. Written by hand on 2026-12-20.

    Raises
    ------

    RuntimeError
      Qt has let go of its last copy, and so removed the generator.
    """
    entry = QTextureImageDataGenerator.__kept_generators__.get(
        self.uglySide.getAddress(), None)
    if entry is None:
      return None
    held = Rituals.callFrom(
        'Qt3DRender', 'ritual_cute_generator_strong', entry[1])
    if held is None:
      infoSpec = """Qt has let go of this %s and removed it: hand Qt a new
      one."""
      info = infoSpec % type(self).__name__
      raise RuntimeError(' '.join(info.split()))
    return QTextureImageDataGenerator._cuteLend(partName, tag, held)

  @staticmethod
  def _cuteLend(partName: str, tag: str, held: int) -> int:
    """Holds a copy of a shared pointer handed to C++, which C++ copies as
    the call returns, until the next one this thread hands, and lets go of
    the one before. Written by hand on 2026-12-20."""
    copies, here = QTextureImageDataGenerator.__handed_copies__, (
        threading.get_ident())
    before = copies.pop(here, None)
    copies[here] = (partName, 'ritual_drop_%s' % tag, held)
    if before is not None:
      Rituals.callFrom(*before)
    return held

  @staticmethod
  def _cuteWatchEnds() -> None:
    """Hands C++ the function it calls as a generator Python made goes,
    once, and has it taken back as Python ends. Written by hand on
    2026-12-20."""
    if QTextureImageDataGenerator.__gone_call__ is not None:
      return
    call = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(
        QTextureImageDataGenerator._cuteGone)
    QTextureImageDataGenerator.__gone_call__ = call
    Rituals.callFrom('Qt3DRender', 'ritual_cute_generator_set_gone',
                     ctypes.cast(call, ctypes.c_void_p).value)
    atexit.register(QTextureImageDataGenerator._cuteEnd)

  @staticmethod
  def _cuteGone(address: Optional[int]) -> None:
    """
    C++ removes a generator Python made: Qt let go of its last copy, or
    Python of one never handed to Qt. One Qt held is let go of here, with
    its weak pointer, and stands for nothing from here on. Called by C++,
    on whatever thread Qt removes it in. Written by hand on 2026-12-20.
    """
    entry = QTextureImageDataGenerator.__kept_generators__.pop(address, None)
    if entry is None:
      return
    cuteSide, weak = entry
    Rituals.callFrom('Qt3DRender', 'ritual_cute_generator_weak_drop', weak)
    ugly = cuteSide.uglySide
    if not ugly.isEmptied():
      ugly.setEmptied('Qt has let go of the generator and removed it')

  @staticmethod
  def _cuteEnd() -> None:
    """Python ends: C++ calls no function of Python from here on, as Qt's
    threads may still remove or call a generator. Written by hand on
    2026-12-20."""
    Rituals.callFrom('Qt3DRender', 'ritual_cute_generator_set_gone', None)
    for cuteSide, _ in list(
        QTextureImageDataGenerator.__kept_generators__.values()):
      cuteSide.uglySide._dropTaken()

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
