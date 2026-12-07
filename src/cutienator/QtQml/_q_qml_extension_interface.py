"""
QQmlExtensionInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlextensioninterface.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlTypesExtensionInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlEngine = WAIT['QQmlEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlExtensionInterface(QQmlTypesExtensionInterface):
  """
  The cute side of Qt's QQmlExtensionInterface: a plain Python object
  standing in front of one C++ QQmlExtensionInterface.

  It is built on the cute 'QQmlTypesExtensionInterface', as Qt's
  QQmlExtensionInterface is built on Qt's QQmlTypesExtensionInterface, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlExtensionInterface that has a ritual and that
  Python can call so far, 1 name in all: 'initializeEngine'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlExtensionInterface::~QQmlExtensionInterface()': the destructor:
    Python never removes a C++ QQmlExtensionInterface.

  What to expect
  --------------

  - The C++ QQmlExtensionInterface is created at the first use, not by
    'QQmlExtensionInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlExtensionInterface.
  - A class of a program built on QQmlExtensionInterface writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlExtensionInterface'

  #  A C++ QQmlExtensionInterface Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlExtensionInterface'

  #  The functions Qt calls itself that QQmlExtensionInterface is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'initializeEngine': (
          ('_ZN22QQmlExtensionInterface16initializeEngineEP10QQmlEnginePKc',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlEngine'),
               ('address', 'chars', ''),
           )),
      ),
  }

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlExtensionInterface::QQmlExtensionInterface()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlextensioninterface.html#QQmlExtensionInterface
    """
    #  QQmlExtensionInterface::QQmlExtensionInterface()
    self._noteCreation(QQmlExtensionInterface, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN22QQmlExtensionInterfaceC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(QQmlEngine, str)
  @overload(QQmlEngine, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def initializeEngine(
      self,
      engine: Optional[QQmlEngine],
      uri: Optional[str],
  ) -> None:
    """
    Calls Qt's 'void QQmlExtensionInterface::initializeEngine(QQmlEngine
    *engine, const char *uri)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlextensioninterface.html#initializeEngine

    In Qt it is an abstract method: a class built on QQmlExtensionInterface
    writes it, and Qt calls what it wrote, in the shape of this function. It
    is no worktoy '@abstract': 'QQmlExtensionPlugin', built on
    QQmlExtensionInterface, writes it anew taking other signatures, or none,
    which that would leave abstract. So a class of a program leaving it
    unwritten is made, and its C++ object answers Qt with what the type of
    the answer is made of from nothing.

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    uri : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QQmlExtensionInterface, as 'super().initializeEngine(engine, uri)': Qt
      has no 'initializeEngine' of its own to run.
    """
    #  void QQmlExtensionInterface::initializeEngine(QQmlEngine *engine,
    #      const char *uri)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QQmlExtensionInterface has no 'initializeEngine'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._callAs(
        'QQmlExtensionInterface',
        'ritual_ZN22QQmlExtensionInterface16initializeEngineEP10QQmlEngineP'
        'Kc',
        self._addressOf(engine), self._bytesOf(uri),
    )
