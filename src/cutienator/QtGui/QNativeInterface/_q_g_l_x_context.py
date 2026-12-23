"""
QNativeInterface::QGLXContext binding of the Qt C++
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


class QGLXContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeInterface::QGLXContext: a plain Python object
  standing in front of one C++ QNativeInterface::QGLXContext.

  What exists
  -----------

  Every function of Qt's QNativeInterface::QGLXContext that has a ritual and
  that Python can call so far, 2 names in all: 'fromNative', 'nativeContext'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeInterface::QGLXContext::~QGLXContext()': the destructor:
    Python never removes a C++ QNativeInterface::QGLXContext.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QNativeInterface::QGLXContext is created at the first use, not by
    'QNativeInterface::QGLXContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::QGLXContext.
  - A class of a program built on QNativeInterface::QGLXContext writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  #  The classes Qt writes inside QNativeInterface::QGLXContext, each a class
  #  in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QNativeInterface::QGLXContext::TypeInfo: a plain
    Python object standing in front of one C++
    QNativeInterface::QGLXContext::TypeInfo.

    C++ hands a QNativeInterface::QGLXContext::TypeInfo around as a copy, so
    every C++ QNativeInterface::QGLXContext::TypeInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::QGLXContext::TypeInfo yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QNativeInterface::QGLXContext::TypeInfo::~TypeInfo()': the
      destructor: Python removes its C++
      QNativeInterface::QGLXContext::TypeInfo by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QNativeInterface::QGLXContext::TypeInfo is created by
      'QNativeInterface::QGLXContext::TypeInfo(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QNativeInterface::QGLXContext::TypeInfo back gives
      a copy the ritual made for Python, in a new cute
      QNativeInterface::QGLXContext::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::QGLXContext::TypeInfo'

    #  Qt's '~QNativeInterface::QGLXContext::TypeInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QNativeInterface::QGLXContext::TypeInfo behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface11QGLXContext8TypeInfoD1Ev')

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
      Gives a new QNativeInterface::QGLXContext::TypeInfo made by Qt's copy
      constructor: a C++ QNativeInterface::QGLXContext::TypeInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QGLXContext.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::QGLXContext::TypeInfo whole."""
      return QGLXContext.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::QGLXContext::TypeInfo::TypeInfo()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qglxcontext-typeinfo.html
      """
      #  QNativeInterface::QGLXContext::TypeInfo::TypeInfo()
      self._noteCreation(QGLXContext.TypeInfo, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN16QNativeInterface11QGLXContext8TypeInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QGLXContext.TypeInfo) -> None:
      """
      Calls Qt's 'QNativeInterface::QGLXContext::TypeInfo::TypeInfo(const
      QNativeInterface::QGLXContext::TypeInfo &other)' at once, as C++ does:
      Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qglxcontext-typeinfo.html

      Parameters
      ----------

      other : QGLXContext.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::QGLXContext::TypeInfo, which stays Python's own.
      """
      #  QNativeInterface::QGLXContext::TypeInfo::TypeInfo(const
      #      QNativeInterface::QGLXContext::TypeInfo &other)
      self._noteCreation(QGLXContext.TypeInfo, lambda: Rituals.callFrom(
          'QtGui',
          'ritual_ZN16QNativeInterface11QGLXContext8TypeInfoC1ERKS1_',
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
  @overload(int)
  @overload(NoneType)
  @overload(int, QOpenGLContext)
  @overload(int, NoneType)
  @overload(NoneType, QOpenGLContext)
  @overload(NoneType, NoneType)
  def fromNative(
      configBasedContext: Optional[int],
      shareContext: Optional[QOpenGLContext] = None,
  ) -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext
    *QNativeInterface::QGLXContext::fromNative(GLXContext configBasedContext,
    QOpenGLContext *shareContext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qglxcontext.html#fromNative

    Parameters
    ----------

    configBasedContext : Optional[int]
      The address of a 'struct __GLXcontextRec', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    shareContext : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLContext *QNativeInterface::QGLXContext::fromNative(GLXContext
    #      configBasedContext, QOpenGLContext *shareContext)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QNativeInterface11QGLXContext10fromNativeEP15__GLXconte'
        'xtRecP14QOpenGLContext',
        CuteMixin._anAddress(configBasedContext),
        CuteMixin._addressOf(shareContext),
    )
    from .. import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @staticmethod
  @overload(int, object)
  @overload(NoneType, object)
  @overload(int, object, QOpenGLContext)
  @overload(int, object, NoneType)
  @overload(NoneType, object, QOpenGLContext)
  @overload(NoneType, object, NoneType)
  def fromNative(
      visualBasedContext: Optional[int],
      visualInfo: object,
      shareContext: Optional[QOpenGLContext] = None,
  ) -> Optional[QOpenGLContext]:
    """
    Calls Qt's 'QOpenGLContext
    *QNativeInterface::QGLXContext::fromNative(GLXContext visualBasedContext,
    void *visualInfo, QOpenGLContext *shareContext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qglxcontext.html#fromNative

    Parameters
    ----------

    visualBasedContext : Optional[int]
      The address of a 'struct __GLXcontextRec', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    visualInfo : object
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
    #  QOpenGLContext *QNativeInterface::QGLXContext::fromNative(GLXContext
    #      visualBasedContext, void *visualInfo, QOpenGLContext
    #      *shareContext)
    visualInfo = CuteMixin._memoryOf(visualInfo, None, True)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN16QNativeInterface11QGLXContext10fromNativeEP15__GLXconte'
        'xtRecPvP14QOpenGLContext',
        CuteMixin._anAddress(visualBasedContext), visualInfo[0],
        CuteMixin._addressOf(shareContext),
    )
    from .. import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeInterface::QGLXContext'

  #  A C++ QNativeInterface::QGLXContext Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNativeInterface_QGLXContext'

  #  The functions Qt calls itself that QNativeInterface::QGLXContext is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'nativeContext': (
          ('_ZNK16QNativeInterface11QGLXContext13nativeContextEv',
           ('address', 'memory', ''),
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
    Qt's 'GLXContext QNativeInterface::QGLXContext::nativeContext() const',
    an abstract method: a class built on QGLXContext writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qglxcontext.html#nativeContext

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QGLXContext, as
      'super().nativeContext()': Qt has no 'nativeContext' of its own to run.
    """
    #  GLXContext QNativeInterface::QGLXContext::nativeContext() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QGLXContext has no
      'nativeContext' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface11QGLXContext13nativeContextEv',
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
    'QNativeInterface::QGLXContext::QGLXContext()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qglxcontext.html#QGLXContext
    """
    #  QNativeInterface::QGLXContext::QGLXContext()
    self._noteCreation(QGLXContext, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QNativeInterface11QGLXContextC1Ev',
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
