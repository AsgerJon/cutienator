"""
QXmlErrorHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/qxml.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QXmlParseException
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlParseException = WAIT['QXmlParseException']


class QXmlErrorHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlErrorHandler: a plain Python object standing in
  front of one C++ QXmlErrorHandler.

  What exists
  -----------

  Every function of Qt's QXmlErrorHandler that has a ritual and that Python
  can call so far, 4 names in all: 'warning', 'error', 'fatalError',
  'errorString'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlErrorHandler::~QXmlErrorHandler()': the destructor: Python
    never removes a C++ QXmlErrorHandler.

  What to expect
  --------------

  - The C++ QXmlErrorHandler is created at the first use, not by
    'QXmlErrorHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXmlErrorHandler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlErrorHandler'

  #  A C++ QXmlErrorHandler Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QXmlErrorHandler'

  #  The functions Qt calls itself that QXmlErrorHandler is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'warning': (
          ('_ZN16QXmlErrorHandler7warningERK18QXmlParseException',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore5Compat:QXmlParseException'),
           )),
      ),
      'error': (
          ('_ZN16QXmlErrorHandler5errorERK18QXmlParseException',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore5Compat:QXmlParseException'),
           )),
      ),
      'fatalError': (
          ('_ZN16QXmlErrorHandler10fatalErrorERK18QXmlParseException',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore5Compat:QXmlParseException'),
           )),
      ),
      'errorString': (
          ('_ZNK16QXmlErrorHandler11errorStringEv',
           ('address', 'text', ''),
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
  def errorString(self) -> str:
    """
    Qt's 'QString QXmlErrorHandler::errorString() const', an abstract method:
    a class built on QXmlErrorHandler writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qxmlerrorhandler.html#errorString

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QXmlErrorHandler,
      as 'super().errorString()': Qt has no 'errorString' of its own to run.
    """
    #  QString QXmlErrorHandler::errorString() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QXmlErrorHandler has no 'errorString' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self._callAs(
        'QXmlErrorHandler', 'ritual_ZNK16QXmlErrorHandler11errorStringEv',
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
    Notes what was given, for Qt's 'QXmlErrorHandler::QXmlErrorHandler()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlerrorhandler.html#QXmlErrorHandler
    """
    #  QXmlErrorHandler::QXmlErrorHandler()
    self._noteCreation(QXmlErrorHandler, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN16QXmlErrorHandlerC1Ev',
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

  @overload(QXmlParseException)
  @AbstractCute
  def warning(self, exception: QXmlParseException) -> bool:
    """
    Qt's 'bool QXmlErrorHandler::warning(const QXmlParseException
    &exception)', an abstract method: a class built on QXmlErrorHandler
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words: https://doc.qt.io/qt-6/qxmlerrorhandler.html#warning

    Parameters
    ----------

    exception : QXmlParseException
      Passed on as a value: Qt reads the C++ QXmlParseException, which stays
      Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QXmlErrorHandler,
      as 'super().warning(exception)': Qt has no 'warning' of its own to run.
    """
    #  bool QXmlErrorHandler::warning(const QXmlParseException &exception)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QXmlErrorHandler has no 'warning' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self._callAs(
        'QXmlErrorHandler',
        'ritual_ZN16QXmlErrorHandler7warningERK18QXmlParseException',
        self._valueOf(exception),
    )

  @overload(QXmlParseException)
  @AbstractCute
  def error(self, exception: QXmlParseException) -> bool:
    """
    Qt's 'bool QXmlErrorHandler::error(const QXmlParseException &exception)',
    an abstract method: a class built on QXmlErrorHandler writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qxmlerrorhandler.html#error

    Parameters
    ----------

    exception : QXmlParseException
      Passed on as a value: Qt reads the C++ QXmlParseException, which stays
      Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QXmlErrorHandler,
      as 'super().error(exception)': Qt has no 'error' of its own to run.
    """
    #  bool QXmlErrorHandler::error(const QXmlParseException &exception)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QXmlErrorHandler has no 'error' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self._callAs(
        'QXmlErrorHandler',
        'ritual_ZN16QXmlErrorHandler5errorERK18QXmlParseException',
        self._valueOf(exception),
    )

  @overload(QXmlParseException)
  @AbstractCute
  def fatalError(self, exception: QXmlParseException) -> bool:
    """
    Qt's 'bool QXmlErrorHandler::fatalError(const QXmlParseException
    &exception)', an abstract method: a class built on QXmlErrorHandler
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words: https://doc.qt.io/qt-6/qxmlerrorhandler.html#fatalError

    Parameters
    ----------

    exception : QXmlParseException
      Passed on as a value: Qt reads the C++ QXmlParseException, which stays
      Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QXmlErrorHandler,
      as 'super().fatalError(exception)': Qt has no 'fatalError' of its own
      to run.
    """
    #  bool QXmlErrorHandler::fatalError(const QXmlParseException &exception)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QXmlErrorHandler has no 'fatalError' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self._callAs(
        'QXmlErrorHandler',
        'ritual_ZN16QXmlErrorHandler10fatalErrorERK18QXmlParseException',
        self._valueOf(exception),
    )
