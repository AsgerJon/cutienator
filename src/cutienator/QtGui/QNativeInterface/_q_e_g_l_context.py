"""
QNativeInterface::QEGLContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qopenglcontext_platform.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ...occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from .. import QOpenGLContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QEGLContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeInterface::QEGLContext: a plain Python object
  standing in front of one C++ QNativeInterface::QEGLContext.

  What exists
  -----------

  Every function of Qt's QNativeInterface::QEGLContext that has a ritual and
  that Python can call so far, 5 names in all: 'fromNative', 'nativeContext',
  'config', 'display', 'invalidateContext'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeInterface::QEGLContext::~QEGLContext()': the destructor:
    Python never removes a C++ QNativeInterface::QEGLContext.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QNativeInterface::QEGLContext is created at the first use, not by
    'QNativeInterface::QEGLContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::QEGLContext.
  - A class of a program built on QNativeInterface::QEGLContext writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  #  The classes Qt writes inside QNativeInterface::QEGLContext, each a class
  #  in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QNativeInterface::QEGLContext::TypeInfo: a plain
    Python object standing in front of one C++
    QNativeInterface::QEGLContext::TypeInfo.

    C++ hands a QNativeInterface::QEGLContext::TypeInfo around as a copy, so
    every C++ QNativeInterface::QEGLContext::TypeInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::QEGLContext::TypeInfo yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QNativeInterface::QEGLContext::TypeInfo::~TypeInfo()': the
      destructor: Python removes its C++
      QNativeInterface::QEGLContext::TypeInfo by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QNativeInterface::QEGLContext::TypeInfo is created by
      'QNativeInterface::QEGLContext::TypeInfo(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QNativeInterface::QEGLContext::TypeInfo back gives
      a copy the ritual made for Python, in a new cute
      QNativeInterface::QEGLContext::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::QEGLContext::TypeInfo'

    #  Qt's '~QNativeInterface::QEGLContext::TypeInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QNativeInterface::QEGLContext::TypeInfo behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface11QEGLContext8TypeInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TypeInfo:
      """
      Gives a new QNativeInterface::QEGLContext::TypeInfo made by Qt's copy
      constructor: a C++ QNativeInterface::QEGLContext::TypeInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QEGLContext.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::QEGLContext::TypeInfo whole."""
      return QEGLContext.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::QEGLContext::TypeInfo::TypeInfo()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qeglcontext-typeinfo.html
      """
      #  QNativeInterface::QEGLContext::TypeInfo::TypeInfo()
      self._noteCreation(QEGLContext.TypeInfo, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN16QNativeInterface11QEGLContext8TypeInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QEGLContext.TypeInfo) -> None:
      """
      Calls Qt's 'QNativeInterface::QEGLContext::TypeInfo::TypeInfo(const
      QNativeInterface::QEGLContext::TypeInfo &other)' at once, as C++ does:
      Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qeglcontext-typeinfo.html

      Parameters
      ----------

      other : QEGLContext.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::QEGLContext::TypeInfo, which stays Python's own.
      """
      #  QNativeInterface::QEGLContext::TypeInfo::TypeInfo(const
      #      QNativeInterface::QEGLContext::TypeInfo &other)
      self._noteCreation(QEGLContext.TypeInfo, lambda: Rituals.callFrom(
          'QtGui',
          'ritual_ZN16QNativeInterface11QEGLContext8TypeInfoC1ERKS1_',
          self._valueOf(other),
      ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(object, object)
  @overload(object, object, QOpenGLContext)
  @overload(object, object, NoneType)
  def fromNative(
      context: object,
      display: object,
      shareContext: Optional[QOpenGLContext] = None,
  ) -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext
    *QNativeInterface::QEGLContext::fromNative(EGLContext context, EGLDisplay
    display, QOpenGLContext *shareContext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qeglcontext.html#fromNative

    Parameters
    ----------

    context : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    display : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    shareContext : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext *QNativeInterface::QEGLContext::fromNative(EGLContext
    #      context, EGLDisplay display, QOpenGLContext *shareContext)
    context = CuteMixin._memoryOf(context, None, True)
    display = CuteMixin._memoryOf(display, None, True)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QNativeInterface11QEGLContext10fromNativeEPvS1_P14QOpen'
        'GLContext',
        context[0], display[0], CuteMixin._addressOf(shareContext),
    )
    from .. import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeInterface::QEGLContext'

  #  A C++ QNativeInterface::QEGLContext Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNativeInterface_QEGLContext'

  #  The functions Qt calls itself that QNativeInterface::QEGLContext is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'nativeContext': (
          ('_ZNK16QNativeInterface11QEGLContext13nativeContextEv',
           ('address', 'memory', ''),
           ()),
      ),
      'config': (
          ('_ZNK16QNativeInterface11QEGLContext6configEv',
           ('address', 'memory', ''),
           ()),
      ),
      'display': (
          ('_ZNK16QNativeInterface11QEGLContext7displayEv',
           ('address', 'memory', ''),
           ()),
      ),
      'invalidateContext': (
          ('_ZN16QNativeInterface11QEGLContext17invalidateContextEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def nativeContext(self) -> Optional[int]:
    """
    Qt's 'EGLContext QNativeInterface::QEGLContext::nativeContext() const',
    an abstract method: a class built on QEGLContext writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qeglcontext.html#nativeContext

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QEGLContext, as
      'super().nativeContext()': Qt has no 'nativeContext' of its own to run.
    """
    #  EGLContext QNativeInterface::QEGLContext::nativeContext() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QEGLContext has no
      'nativeContext' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface11QEGLContext13nativeContextEv',
    )

  @AbstractCute
  def config(self) -> Optional[int]:
    """
    Qt's 'EGLConfig QNativeInterface::QEGLContext::config() const', an
    abstract method: a class built on QEGLContext writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qeglcontext.html#config

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QEGLContext, as
      'super().config()': Qt has no 'config' of its own to run.
    """
    #  EGLConfig QNativeInterface::QEGLContext::config() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QEGLContext has no 'config' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface11QEGLContext6configEv',
    )

  @AbstractCute
  def display(self) -> Optional[int]:
    """
    Qt's 'EGLDisplay QNativeInterface::QEGLContext::display() const', an
    abstract method: a class built on QEGLContext writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qeglcontext.html#display

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QEGLContext, as
      'super().display()': Qt has no 'display' of its own to run.
    """
    #  EGLDisplay QNativeInterface::QEGLContext::display() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QEGLContext has no 'display' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface11QEGLContext7displayEv',
    )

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
    'QNativeInterface::QEGLContext::QEGLContext()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qeglcontext.html#QEGLContext
    """
    #  QNativeInterface::QEGLContext::QEGLContext()
    self._noteCreation(QEGLContext, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QNativeInterface11QEGLContextC1Ev',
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

  @AbstractCute
  def invalidateContext(self) -> None:
    """
    Qt's 'void QNativeInterface::QEGLContext::invalidateContext()', an
    abstract method: a class built on QEGLContext writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qeglcontext.html

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QEGLContext, as
      'super().invalidateContext()': Qt has no 'invalidateContext' of its own
      to run.
    """
    #  void QNativeInterface::QEGLContext::invalidateContext()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QEGLContext has no
      'invalidateContext' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN16QNativeInterface11QEGLContext17invalidateContextEv',
    )
