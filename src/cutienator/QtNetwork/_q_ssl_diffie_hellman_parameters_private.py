"""
QSslDiffieHellmanParametersPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qssldiffiehellmanparameters_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSslDiffieHellmanParametersPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QSharedData
from . import QSslDiffieHellmanParameters

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QSslDiffieHellmanParametersPrivate(QSharedData):
  """
  The cute side of Qt's QSslDiffieHellmanParametersPrivate: a plain Python
  object standing in front of one C++ QSslDiffieHellmanParametersPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QSslDiffieHellmanParametersPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QSslDiffieHellmanParametersPrivate around as a copy, so every
  C++ QSslDiffieHellmanParametersPrivate behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QSslDiffieHellmanParametersPrivate that has a ritual
  and that Python can call so far, 2 names in all: 'initFromDer',
  'initFromPem'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QSslDiffieHellmanParametersPrivate that Python can
  read are attributes, 2 in all: 'error', 'derData'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QSslDiffieHellmanParametersPrivate::~QSslDiffieHellmanParametersPrivate(
    )': the destructor: Python removes its C++
    QSslDiffieHellmanParametersPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSslDiffieHellmanParametersPrivate is created at the first use,
    not by 'QSslDiffieHellmanParametersPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSslDiffieHellmanParametersPrivate back gives a copy
    the ritual made for Python, in a new cute
    QSslDiffieHellmanParametersPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSslDiffieHellmanParametersPrivate'

  #  Qt's '~QSslDiffieHellmanParametersPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QSslDiffieHellmanParametersPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN34QSslDiffieHellmanParametersPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSslDiffieHellmanParametersPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  error = Field()
  derData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.GET
  def _getError(self) -> QSslDiffieHellmanParameters.Error:
    """
    Reads Qt's data member 'QSslDiffieHellmanParameters::Error
    QSslDiffieHellmanParametersPrivate::error'.
    """
    #  reads the data member QSslDiffieHellmanParameters::Error
    #      QSslDiffieHellmanParametersPrivate::error
    return QSslDiffieHellmanParameters.Error(self.uglySide.call(
        'ritual_get_34QSslDiffieHellmanParametersPrivate5error',
    ))

  @derData.GET
  def _getDerData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSslDiffieHellmanParametersPrivate::derData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSslDiffieHellmanParametersPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QByteArray
    #      QSslDiffieHellmanParametersPrivate::derData
    address = self.uglySide.call(
        'ritual_get_34QSslDiffieHellmanParametersPrivate7derData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.SET
  def _setError(self, value: QSslDiffieHellmanParameters.Error) -> None:
    """
    Writes Qt's data member 'QSslDiffieHellmanParameters::Error
    QSslDiffieHellmanParametersPrivate::error'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSslDiffieHellmanParameters.Error):
      raise TypeException('error', value, QSslDiffieHellmanParameters.Error)
    #  writes the data member QSslDiffieHellmanParameters::Error
    #      QSslDiffieHellmanParametersPrivate::error
    self.uglySide.call(
        'ritual_set_34QSslDiffieHellmanParametersPrivate5error', value.value,
    )

  @derData.SET
  def _setDerData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSslDiffieHellmanParametersPrivate::derData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('derData', value, QByteArray)
    #  writes the data member QByteArray
    #      QSslDiffieHellmanParametersPrivate::derData
    self.uglySide.call(
        'ritual_set_34QSslDiffieHellmanParametersPrivate7derData',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSslDiffieHellmanParametersPrivate:
    """
    Gives a new QSslDiffieHellmanParametersPrivate made by Qt's copy
    constructor: a C++ QSslDiffieHellmanParametersPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QSslDiffieHellmanParametersPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSslDiffieHellmanParametersPrivate:
    """As '__copy__': C++ copies a QSslDiffieHellmanParametersPrivate whole."""
    return QSslDiffieHellmanParametersPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSslDiffieHellmanParametersPrivate::QSslDiffieHellmanParametersPrivate(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssldiffiehellmanparametersprivate.html
    """
    #  QSslDiffieHellmanParametersPrivate::
    #      QSslDiffieHellmanParametersPrivate()
    self._noteCreation(
        QSslDiffieHellmanParametersPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN34QSslDiffieHellmanParametersPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSslDiffieHellmanParametersPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSslDiffieHellmanParametersPrivate::QSslDiffieHellmanParametersPrivate(
    const QSslDiffieHellmanParametersPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssldiffiehellmanparametersprivate.html

    Parameters
    ----------

    other : QSslDiffieHellmanParametersPrivate
      Passed on as a value: Qt reads the C++
      QSslDiffieHellmanParametersPrivate, which stays Python's own.
    """
    #  QSslDiffieHellmanParametersPrivate::
    #      QSslDiffieHellmanParametersPrivate(const
    #      QSslDiffieHellmanParametersPrivate &other)
    self._noteCreation(
        QSslDiffieHellmanParametersPrivate, lambda: Rituals.callFrom(
            'QtNetwork',
            'ritual_ZN34QSslDiffieHellmanParametersPrivateC1ERKS_',
            self._valueOf(other),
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

  @overload(QByteArray)
  def initFromDer(self, der: QByteArray) -> None:
    """
    Calls Qt's 'void QSslDiffieHellmanParametersPrivate::initFromDer(const
    QByteArray &der)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssldiffiehellmanparametersprivate.html

    Parameters
    ----------

    der : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSslDiffieHellmanParametersPrivate::initFromDer(const QByteArray
    #      &der)
    self.uglySide.call(
        'ritual_ZN34QSslDiffieHellmanParametersPrivate11initFromDerERK10QBy'
        'teArray',
        self._valueOf(der),
    )

  @overload(QByteArray)
  def initFromPem(self, pem: QByteArray) -> None:
    """
    Calls Qt's 'void QSslDiffieHellmanParametersPrivate::initFromPem(const
    QByteArray &pem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssldiffiehellmanparametersprivate.html

    Parameters
    ----------

    pem : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSslDiffieHellmanParametersPrivate::initFromPem(const QByteArray
    #      &pem)
    self.uglySide.call(
        'ritual_ZN34QSslDiffieHellmanParametersPrivate11initFromPemERK10QBy'
        'teArray',
        self._valueOf(pem),
    )
