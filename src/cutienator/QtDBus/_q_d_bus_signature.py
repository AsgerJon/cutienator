"""
QDBusSignature binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/qdbusextratypes.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QLatin1String
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLatin1String = WAIT['QLatin1String']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusSignature(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusSignature: a plain Python object standing in
  front of one C++ QDBusSignature.

  C++ hands a QDBusSignature around as a copy, so every C++ QDBusSignature
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusSignature that has a ritual and that Python can
  call so far, 4 names in all: 'swap', 'setSignature', 'signature',
  'doCheck'. It can be made from Python, in 4 ways; see '__init__'. The data
  members of Qt's QDBusSignature that Python can read are attributes, 1 in
  all: 'm_signature'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusSignature::QDBusSignature(const QString &signature)': takes in
    Python what 'QDBusSignature::QDBusSignature(const char *signature)'
    takes.
  - Qt's 'QDBusSignature::QDBusSignature(QString &&sig)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QDBusSignature::~QDBusSignature()': the destructor: Python removes
    its C++ QDBusSignature by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusSignature is created at the first use, not by
    'QDBusSignature(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusSignature back gives a copy the ritual made for
    Python, in a new cute QDBusSignature.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusSignature'

  #  Qt's '~QDBusSignature()'. Naming it makes this a value class: Python
  #  owns every C++ QDBusSignature behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QDBusSignatureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusSignature, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_signature = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_signature.GET
  def _getM_signature(self) -> str:
    """
    Reads Qt's data member 'QString QDBusSignature::m_signature'.
    """
    #  reads the data member QString QDBusSignature::m_signature
    return self.uglySide.call('ritual_get_14QDBusSignature11m_signature')

  def signature(self) -> str:
    """
    Calls Qt's 'QString QDBusSignature::signature() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbussignature.html#signature

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusSignature::signature() const
    return self.uglySide.call('ritual_ZNK14QDBusSignature9signatureEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_signature.SET
  def _setM_signature(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusSignature::m_signature'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_signature', value, str)
    #  writes the data member QString QDBusSignature::m_signature
    self.uglySide.call('ritual_set_14QDBusSignature11m_signature', value)

  @overload(str)
  def setSignature(self, signature: str) -> None:
    """
    Calls Qt's 'void QDBusSignature::setSignature(const QString &signature)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbussignature.html#setSignature

    Parameters
    ----------

    signature : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusSignature::setSignature(const QString &signature)
    self.uglySide.call(
        'ritual_ZN14QDBusSignature12setSignatureERK7QString', signature,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusSignature:
    """
    Gives a new QDBusSignature made by Qt's copy constructor: a C++
    QDBusSignature of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusSignature(self)

  def __deepcopy__(self, memo: dict) -> QDBusSignature:
    """As '__copy__': C++ copies a QDBusSignature whole."""
    return QDBusSignature(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusSignature::QDBusSignature()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbussignature.html#QDBusSignature
    """
    #  QDBusSignature::QDBusSignature()
    self._noteCreation(QDBusSignature, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN14QDBusSignatureC1Ev',
    ))

  @overload(str)
  @overload(NoneType)
  def __init__(self, signature: Optional[str]) -> None:
    """
    Notes what was given, for Qt's 'QDBusSignature::QDBusSignature(const char
    *signature)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbussignature.html#QDBusSignature

    Parameters
    ----------

    signature : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  QDBusSignature::QDBusSignature(const char *signature)
    self._noteCreation(QDBusSignature, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN14QDBusSignatureC1EPKc',
        self._bytesOf(signature),
    ))

  @overload(QLatin1String)
  def __init__(self, signature: QLatin1String) -> None:
    """
    Notes what was given, for Qt's
    'QDBusSignature::QDBusSignature(QLatin1StringView signature)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbussignature.html#QDBusSignature

    Parameters
    ----------

    signature : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  QDBusSignature::QDBusSignature(QLatin1StringView signature)
    self._noteCreation(QDBusSignature, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN14QDBusSignatureC1E13QLatin1String',
        self._valueOf(signature),
    ))

  @overload(THIS)
  def __init__(self, other: QDBusSignature) -> None:
    """
    Notes what was given, for Qt's 'QDBusSignature::QDBusSignature(const
    QDBusSignature &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbussignature.html#QDBusSignature

    Parameters
    ----------

    other : QDBusSignature
      Passed on as a value: Qt reads the C++ QDBusSignature, which stays
      Python's own.
    """
    #  QDBusSignature::QDBusSignature(const QDBusSignature &other)
    self._noteCreation(QDBusSignature, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN14QDBusSignatureC1ERKS_', self._valueOf(other),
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
  def swap(self, other: QDBusSignature) -> None:
    """
    Calls Qt's 'void QDBusSignature::swap(QDBusSignature &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbussignature.html#swap

    Parameters
    ----------

    other : QDBusSignature
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDBusSignature::swap(QDBusSignature &other)
    self.uglySide.call(
        'ritual_ZN14QDBusSignature4swapERS_', self._addressOf(other),
    )

  def doCheck(self) -> None:
    """
    Calls Qt's 'void QDBusSignature::doCheck()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbussignature.html#doCheck
    """
    #  void QDBusSignature::doCheck()
    self.uglySide.call('ritual_ZN14QDBusSignature7doCheckEv')
