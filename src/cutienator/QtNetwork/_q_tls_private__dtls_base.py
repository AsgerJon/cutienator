"""
QTlsPrivate::DtlsBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qtlsbackend_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTlsPrivate::DtlsBase to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QDtlsError, QDtlsClientVerifier

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QSslConfiguration
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSslConfiguration = WAIT['QSslConfiguration']


class DtlsBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTlsPrivate::DtlsBase: a plain Python object standing
  in front of one C++ QTlsPrivate::DtlsBase.

  What exists
  -----------

  Every function of Qt's QTlsPrivate::DtlsBase that has a ritual and that
  Python can call so far, 8 names in all: 'setDtlsError', 'error',
  'errorString', 'clearDtlsError', 'setConfiguration', 'configuration',
  'setCookieGeneratorParameters', 'cookieGeneratorParameters'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTlsPrivate::DtlsBase::~DtlsBase()': the destructor: Python never
    removes a C++ QTlsPrivate::DtlsBase.

  What to expect
  --------------

  - The C++ QTlsPrivate::DtlsBase is created at the first use, not by
    'QTlsPrivate::DtlsBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTlsPrivate::DtlsBase.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTlsPrivate::DtlsBase'

  #  A C++ QTlsPrivate::DtlsBase Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTlsPrivate_DtlsBase'

  #  The functions Qt calls itself that QTlsPrivate::DtlsBase is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setDtlsError': (
          ('_ZN11QTlsPrivate8DtlsBase12setDtlsErrorE10QDtlsErrorRK7QString',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtNetwork:QDtlsError'),
               ('address', 'text', ''),
           )),
      ),
      'error': (
          ('_ZNK11QTlsPrivate8DtlsBase5errorEv',
           ('int', 'enum', 'QtNetwork:QDtlsError'),
           ()),
      ),
      'errorString': (
          ('_ZNK11QTlsPrivate8DtlsBase11errorStringEv',
           ('address', 'text', ''),
           ()),
      ),
      'clearDtlsError': (
          ('_ZN11QTlsPrivate8DtlsBase14clearDtlsErrorEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'setConfiguration': (
          ('_ZN11QTlsPrivate8DtlsBase16setConfigurationERK17QSslConfigurati'
           'on',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtNetwork:QSslConfiguration'),
           )),
      ),
      'configuration': (
          ('_ZNK11QTlsPrivate8DtlsBase13configurationEv',
           ('address', 'value', 'QtNetwork:QSslConfiguration'),
           ()),
      ),
      'setCookieGeneratorParameters': (
          ('_ZN11QTlsPrivate8DtlsBase28setCookieGeneratorParametersERKN19QD'
           'tlsClientVerifier19GeneratorParametersE',
           ('bool', 'number', ''),
           (
               ('address', 'value',
                'QtNetwork:QDtlsClientVerifier.GeneratorParameters'),
           )),
      ),
      'cookieGeneratorParameters': (
          ('_ZNK11QTlsPrivate8DtlsBase25cookieGeneratorParametersEv',
           ('address', 'value',
            'QtNetwork:QDtlsClientVerifier.GeneratorParameters'),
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

  @abstract
  def error(self) -> QDtlsError:
    """
    Qt's 'QDtlsError QTlsPrivate::DtlsBase::error() const', an abstract
    method: a class built on DtlsBase writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qtlsprivate-dtlsbase.html#error

    Returns
    -------

    QDtlsError
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QDtlsError(number)'
      gives.
    """

  @abstract
  def errorString(self) -> str:
    """
    Qt's 'QString QTlsPrivate::DtlsBase::errorString() const', an abstract
    method: a class built on DtlsBase writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlsbase.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def configuration(self) -> QSslConfiguration:
    """
    Qt's 'QSslConfiguration QTlsPrivate::DtlsBase::configuration() const', an
    abstract method: a class built on DtlsBase writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlsbase.html#configuration

    Returns
    -------

    QSslConfiguration
      A new cute QSslConfiguration around the copy Qt gave back. Python owns
      it.
    """

  @abstract
  def cookieGeneratorParameters(
      self,
  ) -> QDtlsClientVerifier.GeneratorParameters:
    """
    Qt's 'GenParams QTlsPrivate::DtlsBase::cookieGeneratorParameters()
    const', an abstract method: a class built on DtlsBase writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlsbase.html

    Returns
    -------

    QDtlsClientVerifier.GeneratorParameters
      A new cute QDtlsClientVerifier::GeneratorParameters around the copy Qt
      gave back. Python owns it.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDtlsError, str)
  @abstract
  def setDtlsError(self, code: QDtlsError, description: str) -> None:
    """
    Qt's 'void QTlsPrivate::DtlsBase::setDtlsError(QDtlsError code, const
    QString &description)', an abstract method: a class built on DtlsBase
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlsbase.html#setDtlsError

    Parameters
    ----------

    code : QDtlsError
      Passed on as its number.

    description : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(QSslConfiguration)
  @abstract
  def setConfiguration(self, configuration: QSslConfiguration) -> None:
    """
    Qt's 'void QTlsPrivate::DtlsBase::setConfiguration(const
    QSslConfiguration &configuration)', an abstract method: a class built on
    DtlsBase writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlsbase.html#setConfiguration

    Parameters
    ----------

    configuration : QSslConfiguration
      Passed on as a value: Qt reads the C++ QSslConfiguration, which stays
      Python's own.
    """

  @overload(QDtlsClientVerifier.GeneratorParameters)
  @abstract
  def setCookieGeneratorParameters(
      self,
      params: QDtlsClientVerifier.GeneratorParameters,
  ) -> bool:
    """
    Qt's 'bool QTlsPrivate::DtlsBase::setCookieGeneratorParameters(const
    GenParams &params)', an abstract method: a class built on DtlsBase writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlsbase.html

    Parameters
    ----------

    params : QDtlsClientVerifier.GeneratorParameters
      Passed on as a value: Qt reads the C++
      QDtlsClientVerifier::GeneratorParameters, which stays Python's own.
    """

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
    Notes what was given, for Qt's 'QTlsPrivate::DtlsBase::DtlsBase()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtlsprivate-dtlsbase.html#DtlsBase
    """
    #  QTlsPrivate::DtlsBase::DtlsBase()
    self._noteCreation(DtlsBase, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN11QTlsPrivate8DtlsBaseC1Ev',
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

  @abstract
  def clearDtlsError(self) -> None:
    """
    Qt's 'void QTlsPrivate::DtlsBase::clearDtlsError()', an abstract method:
    a class built on DtlsBase writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlsbase.html#clearDtlsError
    """
