"""
QMessageLogContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qlogging.h, Qt 6.12.0. Changes made here are lost.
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


class QMessageLogContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMessageLogContext: a plain Python object standing in
  front of one C++ QMessageLogContext.

  What exists
  -----------

  Every function of Qt's QMessageLogContext that has a ritual and that Python
  can call so far, 1 name in all: 'copyContextFrom'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QMessageLogContext that Python can read are attributes, 5 in all:
  'version', 'line', 'file', 'function', 'category'; see the section
  'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QMessageLogContext is created at the first use, not by
    'QMessageLogContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMessageLogContext.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMessageLogContext'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMessageLogContext, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  version = Field()
  line = Field()
  file = Field()
  function = Field()
  category = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'int QMessageLogContext::version'.
    """
    #  reads the data member int QMessageLogContext::version
    return self.uglySide.call('ritual_get_18QMessageLogContext7version')

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'int QMessageLogContext::line'.
    """
    #  reads the data member int QMessageLogContext::line
    return self.uglySide.call('ritual_get_18QMessageLogContext4line')

  @file.GET
  def _getFile(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QMessageLogContext::file'.
    """
    #  reads the data member const char * QMessageLogContext::file
    chars = self.uglySide.call('ritual_get_18QMessageLogContext4file')
    return None if not chars else ctypes.string_at(chars).decode()

  @function.GET
  def _getFunction(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QMessageLogContext::function'.
    """
    #  reads the data member const char * QMessageLogContext::function
    chars = self.uglySide.call('ritual_get_18QMessageLogContext8function')
    return None if not chars else ctypes.string_at(chars).decode()

  @category.GET
  def _getCategory(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QMessageLogContext::category'.
    """
    #  reads the data member const char * QMessageLogContext::category
    chars = self.uglySide.call('ritual_get_18QMessageLogContext8category')
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMessageLogContext::version'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member int QMessageLogContext::version
    self.uglySide.call('ritual_set_18QMessageLogContext7version', value)

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMessageLogContext::line'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member int QMessageLogContext::line
    self.uglySide.call('ritual_set_18QMessageLogContext4line', value)

  @file.SET
  def _setFile(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QMessageLogContext::file'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('file', value, str)
    #  writes the data member const char * QMessageLogContext::file
    self.uglySide.call(
        'ritual_set_18QMessageLogContext4file', self._bytesOf(value),
    )

  @function.SET
  def _setFunction(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QMessageLogContext::function'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('function', value, str)
    #  writes the data member const char * QMessageLogContext::function
    self.uglySide.call(
        'ritual_set_18QMessageLogContext8function', self._bytesOf(value),
    )

  @category.SET
  def _setCategory(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QMessageLogContext::category'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('category', value, str)
    #  writes the data member const char * QMessageLogContext::category
    self.uglySide.call(
        'ritual_set_18QMessageLogContext8category', self._bytesOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMessageLogContext::QMessageLogContext()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagelogcontext.html#QMessageLogContext
    """
    #  QMessageLogContext::QMessageLogContext()
    self._noteCreation(QMessageLogContext, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QMessageLogContextC1Ev',
    ))

  @overload(str, int, str, str)
  @overload(str, int, str, NoneType)
  @overload(str, int, NoneType, str)
  @overload(str, int, NoneType, NoneType)
  @overload(NoneType, int, str, str)
  @overload(NoneType, int, str, NoneType)
  @overload(NoneType, int, NoneType, str)
  @overload(NoneType, int, NoneType, NoneType)
  def __init__(
      self,
      fileName: Optional[str],
      lineNumber: int,
      functionName: Optional[str],
      categoryName: Optional[str],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QMessageLogContext::QMessageLogContext(const char *fileName, int
    lineNumber, const char *functionName, const char *categoryName)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagelogcontext.html#QMessageLogContext

    Parameters
    ----------

    fileName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    lineNumber : int
      Passed on as it is.

    functionName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    categoryName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  QMessageLogContext::QMessageLogContext(const char *fileName, int
    #      lineNumber, const char *functionName, const char *categoryName)
    self._noteCreation(QMessageLogContext, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QMessageLogContextC1EPKciS1_S1_',
        self._bytesOf(fileName), lineNumber, self._bytesOf(functionName),
        self._bytesOf(categoryName),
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

  @overload(THIS)
  def copyContextFrom(
      self,
      logContext: QMessageLogContext,
  ) -> Optional[QMessageLogContext]:
    """
    Calls Qt's 'QMessageLogContext &QMessageLogContext::copyContextFrom(const
    QMessageLogContext &logContext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmessagelogcontext.html#copyContextFrom

    Parameters
    ----------

    logContext : QMessageLogContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QMessageLogContext]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QMessageLogContext &QMessageLogContext::copyContextFrom(const
    #      QMessageLogContext &logContext)
    address = self.uglySide.call(
        'ritual_ZN18QMessageLogContext15copyContextFromERKS_',
        self._addressOf(logContext),
    )
    return QMessageLogContext._cuteAt(address)
