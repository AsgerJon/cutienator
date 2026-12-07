"""
QMessageLogger binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qlogging.h, Qt 6.12.0. Changes made here are lost, save
#  'noDebug', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QDebug, QLoggingCategory
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLoggingCategory = WAIT['QLoggingCategory']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMessageLogger(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMessageLogger: a plain Python object standing in
  front of one C++ QMessageLogger.

  What exists
  -----------

  Every function of Qt's QMessageLogger that has a ritual and that Python can
  call so far, 6 names in all: 'debug', 'info', 'warning', 'critical',
  'fatal', 'noDebug'. It can be made from Python, in 3 ways; see '__init__'.

  What has no ritual
  ------------------

  17 of the 37 functions Qt declares: 15 takes any number of arguments; 2
  forbidden.

  What to expect
  --------------

  - The C++ QMessageLogger is created at the first use, not by
    'QMessageLogger(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMessageLogger.
  - Qt's two forms of 'noDebug', which take any number of arguments, are
    written by hand as one function: 'logger.noDebug("text", ...)', with
    None or text first, writes nothing and gives None, on the ritual of
    2026-11-25; 'logger.noDebug()', or with anything else first, gives a
    QNoDebug, on the hand ritual 'ritual_cute_logger_no_debug'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMessageLogger'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def debug(self) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::debug() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#debug

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::debug() const
    address = self.uglySide.call('ritual_ZNK14QMessageLogger5debugEv')
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(QLoggingCategory)
  def debug(self, cat: QLoggingCategory) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::debug(const QLoggingCategory &cat)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#debug

    Parameters
    ----------

    cat : QLoggingCategory
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::debug(const QLoggingCategory &cat) const
    address = self.uglySide.call(
        'ritual_ZNK14QMessageLogger5debugERK16QLoggingCategory',
        self._addressOf(cat),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(int)
  @overload(NoneType)
  def debug(self, catFunc: Optional[int]) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::debug(CategoryFunction catFunc)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#debug

    Parameters
    ----------

    catFunc : Optional[int]
      The address of a 'const QLoggingCategory &(*)()', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::debug(CategoryFunction catFunc) const
    address = self.uglySide.call(
        'ritual_ZNK14QMessageLogger5debugEPFRK16QLoggingCategoryvE', catFunc,
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload()
  def info(self) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::info() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#info

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::info() const
    address = self.uglySide.call('ritual_ZNK14QMessageLogger4infoEv')
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(QLoggingCategory)
  def info(self, cat: QLoggingCategory) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::info(const QLoggingCategory &cat)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#info

    Parameters
    ----------

    cat : QLoggingCategory
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::info(const QLoggingCategory &cat) const
    address = self.uglySide.call(
        'ritual_ZNK14QMessageLogger4infoERK16QLoggingCategory',
        self._addressOf(cat),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(int)
  @overload(NoneType)
  def info(self, catFunc: Optional[int]) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::info(CategoryFunction catFunc) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#info

    Parameters
    ----------

    catFunc : Optional[int]
      The address of a 'const QLoggingCategory &(*)()', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::info(CategoryFunction catFunc) const
    address = self.uglySide.call(
        'ritual_ZNK14QMessageLogger4infoEPFRK16QLoggingCategoryvE', catFunc,
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload()
  def warning(self) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::warning() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#warning

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::warning() const
    address = self.uglySide.call('ritual_ZNK14QMessageLogger7warningEv')
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(QLoggingCategory)
  def warning(self, cat: QLoggingCategory) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::warning(const QLoggingCategory &cat)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#warning

    Parameters
    ----------

    cat : QLoggingCategory
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::warning(const QLoggingCategory &cat) const
    address = self.uglySide.call(
        'ritual_ZNK14QMessageLogger7warningERK16QLoggingCategory',
        self._addressOf(cat),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(int)
  @overload(NoneType)
  def warning(self, catFunc: Optional[int]) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::warning(CategoryFunction catFunc)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#warning

    Parameters
    ----------

    catFunc : Optional[int]
      The address of a 'const QLoggingCategory &(*)()', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::warning(CategoryFunction catFunc) const
    address = self.uglySide.call(
        'ritual_ZNK14QMessageLogger7warningEPFRK16QLoggingCategoryvE',
        catFunc,
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload()
  def critical(self) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::critical() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#critical

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::critical() const
    address = self.uglySide.call('ritual_ZNK14QMessageLogger8criticalEv')
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(QLoggingCategory)
  def critical(self, cat: QLoggingCategory) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::critical(const QLoggingCategory &cat)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#critical

    Parameters
    ----------

    cat : QLoggingCategory
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::critical(const QLoggingCategory &cat) const
    address = self.uglySide.call(
        'ritual_ZNK14QMessageLogger8criticalERK16QLoggingCategory',
        self._addressOf(cat),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(int)
  @overload(NoneType)
  def critical(self, catFunc: Optional[int]) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::critical(CategoryFunction catFunc)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#critical

    Parameters
    ----------

    catFunc : Optional[int]
      The address of a 'const QLoggingCategory &(*)()', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::critical(CategoryFunction catFunc) const
    address = self.uglySide.call(
        'ritual_ZNK14QMessageLogger8criticalEPFRK16QLoggingCategoryvE',
        catFunc,
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload()
  def fatal(self) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::fatal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#fatal

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::fatal() const
    address = self.uglySide.call('ritual_ZNK14QMessageLogger5fatalEv')
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(QLoggingCategory)
  def fatal(self, cat: QLoggingCategory) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::fatal(const QLoggingCategory &cat)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#fatal

    Parameters
    ----------

    cat : QLoggingCategory
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::fatal(const QLoggingCategory &cat) const
    address = self.uglySide.call(
        'ritual_ZNK14QMessageLogger5fatalERK16QLoggingCategory',
        self._addressOf(cat),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(int)
  @overload(NoneType)
  def fatal(self, catFunc: Optional[int]) -> QDebug:
    """
    Calls Qt's 'QDebug QMessageLogger::fatal(CategoryFunction catFunc)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#fatal

    Parameters
    ----------

    catFunc : Optional[int]
      The address of a 'const QLoggingCategory &(*)()', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QMessageLogger::fatal(CategoryFunction catFunc) const
    address = self.uglySide.call(
        'ritual_ZNK14QMessageLogger5fatalEPFRK16QLoggingCategoryvE', catFunc,
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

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
    Notes what was given, for Qt's 'QMessageLogger::QMessageLogger()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#QMessageLogger
    """
    #  QMessageLogger::QMessageLogger()
    self._noteCreation(QMessageLogger, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMessageLoggerC1Ev',
    ))

  @overload(str, int, str)
  @overload(str, int, NoneType)
  @overload(NoneType, int, str)
  @overload(NoneType, int, NoneType)
  def __init__(
      self,
      file: Optional[str],
      line: int,
      function: Optional[str],
  ) -> None:
    """
    Notes what was given, for Qt's 'QMessageLogger::QMessageLogger(const char
    *file, int line, const char *function)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#QMessageLogger

    Parameters
    ----------

    file : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    line : int
      Passed on as it is.

    function : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  QMessageLogger::QMessageLogger(const char *file, int line, const char
    #      *function)
    self._noteCreation(QMessageLogger, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMessageLoggerC1EPKciS1_',
        self._bytesOf(file), line, self._bytesOf(function),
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
      file: Optional[str],
      line: int,
      function: Optional[str],
      category: Optional[str],
  ) -> None:
    """
    Notes what was given, for Qt's 'QMessageLogger::QMessageLogger(const char
    *file, int line, const char *function, const char *category)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#QMessageLogger

    Parameters
    ----------

    file : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    line : int
      Passed on as it is.

    function : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    category : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  QMessageLogger::QMessageLogger(const char *file, int line, const char
    #      *function, const char *category)
    self._noteCreation(QMessageLogger, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMessageLoggerC1EPKciS1_S1_',
        self._bytesOf(file), line, self._bytesOf(function),
        self._bytesOf(category),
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

  def noDebug(self, *args: object) -> Optional[QNoDebug]:
    """
    Writes nothing, as Qt's 'void QMessageLogger::noDebug(const char *,
    ...) const' and 'QNoDebug QMessageLogger::noDebug(...) const', what
    Qt's 'qDebug' stands for where debugging output is turned off: so
    'logger.noDebug("%d items", 3)' gives None, and 'logger.noDebug()'
    a QNoDebug, into which anything can be written with '<<', to no
    effect. Written by hand, as C++ picks between the two: the form of
    text where the first argument is text, the other for anything else.

    Qt's own words: https://doc.qt.io/qt-6/qmessagelogger.html#noDebug

    How it reaches Qt
    -----------------

    Both of Qt's forms take any number of arguments, as C's '...', which
    worktoy's overload declares with a name this file does not bring in;
    so one function of Python takes them all and looks at the first:

    - None, or text: a str, which goes as its bytes in UTF-8, bytes or a
      bytearray. C++ takes these as 'const char *', so the form of text:
      on the ritual of 2026-11-25, which hands Qt the text under "%s".
      Qt formats nothing and writes nothing, so the arguments after the
      text are read by no one, as in C++.
    - Nothing, or anything else: Qt's form of '...', on the hand ritual
      'ritual_cute_logger_no_debug', which gives Python the QNoDebug Qt
      gives back. The arguments are read by no one, as in C++.

    Parameters
    ----------

    *args : object
      What Qt's '...' takes; see 'How it reaches Qt'.

    Returns
    -------

    Optional[QNoDebug]
      None for the form of text; else a new cute QNoDebug around the copy
      Qt gave back. Python owns it.
    """
    if args and (args[0] is None or isinstance(
        args[0], (str, bytes, bytearray))):
      text = args[0]
      if isinstance(text, str):
        text = text.encode()
      elif isinstance(text, bytearray):
        text = bytes(text)
      #  void QMessageLogger::noDebug(const char *, ...) const
      self.uglySide.call('ritual_ZNK14QMessageLogger7noDebugEPKcz', text)
      return None
    #  QNoDebug QMessageLogger::noDebug(...) const
    address = self.uglySide.call('ritual_cute_logger_no_debug')
    from . import QNoDebug
    return QNoDebug._cuteOwning(address)
