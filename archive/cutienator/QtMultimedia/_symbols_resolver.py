"""
SymbolsResolver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qsymbolsresolveutils_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means SymbolsResolver to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SymbolsResolver(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's SymbolsResolver: a plain Python object standing in
  front of one C++ SymbolsResolver.

  What exists
  -----------

  Every function of Qt's SymbolsResolver that has a ritual and that Python
  can call so far, 5 names in all: 'isLazyLoadEnabled', 'isLoaded',
  'initOptionalFunction', 'initFunction', 'checkLibrariesLoaded'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  SymbolsResolver that Python can read are attributes, 1 in all:
  'm_libLoggingName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SymbolsResolver::~SymbolsResolver()': the destructor: Python never
    removes a C++ SymbolsResolver.

  What to expect
  --------------

  - The C++ SymbolsResolver is created at the first use, not by
    'SymbolsResolver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ SymbolsResolver.
  """

  #  The classes Qt writes inside SymbolsResolver, each a class in here as in
  #  C++.

  class SymbolsMarker(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's SymbolsResolver::SymbolsMarker: a plain Python
    object standing in front of one C++ SymbolsResolver::SymbolsMarker.

    C++ hands a SymbolsResolver::SymbolsMarker around as a copy, so every C++
    SymbolsResolver::SymbolsMarker behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's SymbolsResolver::SymbolsMarker yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'SymbolsResolver::SymbolsMarker::~SymbolsMarker()': the
      destructor: Python removes its C++ SymbolsResolver::SymbolsMarker by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ SymbolsResolver::SymbolsMarker is created at the first use, not
      by 'SymbolsResolver::SymbolsMarker(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a SymbolsResolver::SymbolsMarker back gives a copy
      the ritual made for Python, in a new cute
      SymbolsResolver::SymbolsMarker.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'SymbolsResolver::SymbolsMarker'

    #  Qt's '~SymbolsResolver::SymbolsMarker()'. Naming it makes this a value
    #  class: Python owns every C++ SymbolsResolver::SymbolsMarker behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15SymbolsResolver13SymbolsMarkerD1Ev'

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

    def __copy__(self) -> SymbolsMarker:
      """
      Gives a new SymbolsResolver::SymbolsMarker made by Qt's copy
      constructor: a C++ SymbolsResolver::SymbolsMarker of its own, which
      Python owns, holding what this one holds.
      """
      return SymbolsResolver.SymbolsMarker(self)

    def __deepcopy__(self, memo: dict) -> SymbolsMarker:
      """As '__copy__': C++ copies a SymbolsResolver::SymbolsMarker whole."""
      return SymbolsResolver.SymbolsMarker(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'SymbolsResolver::SymbolsMarker::SymbolsMarker()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/symbolsresolver-symbolsmarker.html#SymbolsMarker
      """
      #  SymbolsResolver::SymbolsMarker::SymbolsMarker()
      self._noteCreation(
          SymbolsResolver.SymbolsMarker, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN15SymbolsResolver13SymbolsMarkerC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: SymbolsResolver.SymbolsMarker) -> None:
      """
      Notes what was given, for Qt's
      'SymbolsResolver::SymbolsMarker::SymbolsMarker(const
      SymbolsResolver::SymbolsMarker &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/symbolsresolver-symbolsmarker.html#SymbolsMarker

      Parameters
      ----------

      other : SymbolsResolver.SymbolsMarker
        Passed on as a value: Qt reads the C++
        SymbolsResolver::SymbolsMarker, which stays Python's own.
      """
      #  SymbolsResolver::SymbolsMarker::SymbolsMarker(const
      #      SymbolsResolver::SymbolsMarker &other)
      self._noteCreation(
          SymbolsResolver.SymbolsMarker, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN15SymbolsResolver13SymbolsMarkerC1ERKS0_',
              self._valueOf(other),
          ))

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
  def isLazyLoadEnabled() -> bool:
    """
    Calls Qt's 'bool SymbolsResolver::isLazyLoadEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/symbolsresolver.html#isLazyLoadEnabled
    """
    #  bool SymbolsResolver::isLazyLoadEnabled()
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN15SymbolsResolver17isLazyLoadEnabledEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SymbolsResolver'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SymbolsResolver, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_libLoggingName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_libLoggingName.GET
  def _getM_libLoggingName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * SymbolsResolver::m_libLoggingName'.
    """
    #  reads the data member const char * SymbolsResolver::m_libLoggingName
    chars = self.uglySide.call(
        'ritual_get_15SymbolsResolver16m_libLoggingName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  def isLoaded(self) -> bool:
    """
    Calls Qt's 'bool SymbolsResolver::isLoaded() const'.

    Qt's own words: https://doc.qt.io/qt-6/symbolsresolver.html#isLoaded
    """
    #  bool SymbolsResolver::isLoaded() const
    return self.uglySide.call('ritual_ZNK15SymbolsResolver8isLoadedEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_libLoggingName.SET
  def _setM_libLoggingName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * SymbolsResolver::m_libLoggingName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_libLoggingName', value, str)
    #  writes the data member const char * SymbolsResolver::m_libLoggingName
    self.uglySide.call(
        'ritual_set_15SymbolsResolver16m_libLoggingName',
        self._bytesOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, str)
  @overload(str, str, NoneType)
  @overload(str, NoneType, str)
  @overload(str, NoneType, NoneType)
  @overload(NoneType, str, str)
  @overload(NoneType, str, NoneType)
  @overload(NoneType, NoneType, str)
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      libName: Optional[str],
      version: Optional[str] = '',
      libLoggingName: Optional[str] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'SymbolsResolver::SymbolsResolver(const
    char *libName, const char *version, const char *libLoggingName)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/symbolsresolver.html#SymbolsResolver

    Parameters
    ----------

    libName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    version : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then ''.

    libLoggingName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.
    """
    #  SymbolsResolver::SymbolsResolver(const char *libName, const char
    #      *version, const char *libLoggingName)
    self._noteCreation(SymbolsResolver, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN15SymbolsResolverC1EPKcS1_S1_',
        self._bytesOf(libName), self._bytesOf(version),
        self._bytesOf(libLoggingName),
    ))

  @overload(str, int)
  @overload(NoneType, int)
  def __init__(
      self,
      libLoggingName: Optional[str],
      loader: Optional[int],
  ) -> None:
    """
    Notes what was given, for Qt's 'SymbolsResolver::SymbolsResolver(const
    char *libLoggingName, LibraryLoader loader)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/symbolsresolver.html#SymbolsResolver

    Parameters
    ----------

    libLoggingName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    loader : Optional[int]
      The address of a 'std::unique_ptr<QLibrary> (*)()', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  SymbolsResolver::SymbolsResolver(const char *libLoggingName,
    #      LibraryLoader loader)
    self._noteCreation(SymbolsResolver, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN15SymbolsResolverC1EPKcPFSt10unique_ptrI8QLibrarySt14defa'
        'ult_deleteIS3_EEvE',
        self._bytesOf(libLoggingName), loader,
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

  @overload(str)
  @overload(NoneType)
  def initOptionalFunction(self, name: Optional[str]) -> Optional[int]:
    """
    Calls Qt's 'QFunctionPointer SymbolsResolver::initOptionalFunction(const
    char *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/symbolsresolver.html#initOptionalFunction

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)()', as a number; None when Qt
      gave back no address.
    """
    #  QFunctionPointer SymbolsResolver::initOptionalFunction(const char
    #      *name)
    return self.uglySide.call(
        'ritual_ZN15SymbolsResolver20initOptionalFunctionEPKc',
        self._bytesOf(name),
    )

  @overload(str)
  @overload(NoneType)
  def initFunction(self, name: Optional[str]) -> Optional[int]:
    """
    Calls Qt's 'QFunctionPointer SymbolsResolver::initFunction(const char
    *name)'.

    Qt's own words: https://doc.qt.io/qt-6/symbolsresolver.html#initFunction

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)()', as a number; None when Qt
      gave back no address.
    """
    #  QFunctionPointer SymbolsResolver::initFunction(const char *name)
    return self.uglySide.call(
        'ritual_ZN15SymbolsResolver12initFunctionEPKc', self._bytesOf(name),
    )

  @overload(SymbolsMarker, SymbolsMarker)
  @overload(SymbolsMarker, NoneType)
  @overload(NoneType, SymbolsMarker)
  @overload(NoneType, NoneType)
  def checkLibrariesLoaded(
      self,
      begin: Optional[SymbolsMarker],
      end: Optional[SymbolsMarker],
  ) -> None:
    """
    Calls Qt's 'void SymbolsResolver::checkLibrariesLoaded(SymbolsMarker
    *begin, SymbolsMarker *end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/symbolsresolver.html#checkLibrariesLoaded

    Parameters
    ----------

    begin : Optional[SymbolsMarker]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    end : Optional[SymbolsMarker]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void SymbolsResolver::checkLibrariesLoaded(SymbolsMarker *begin,
    #      SymbolsMarker *end)
    self.uglySide.call(
        'ritual_ZN15SymbolsResolver20checkLibrariesLoadedEPNS_13SymbolsMark'
        'erES1_',
        self._addressOf(begin), self._addressOf(end),
    )
