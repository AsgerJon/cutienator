"""
QVoicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTextToSpeech/6.12.0/QtTextToSpeech/private/qvoice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QVoicePrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QSharedData
from . import QVoice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QLocale, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLocale = WAIT['QLocale']
  QVariant = WAIT['QVariant']


class QVoicePrivate(QSharedData):
  """
  The cute side of Qt's QVoicePrivate: a plain Python object standing in
  front of one C++ QVoicePrivate.

  It is built on the cute 'QSharedData', as Qt's QVoicePrivate is built on
  Qt's QSharedData, and has everything that class has.

  C++ hands a QVoicePrivate around as a copy, so every C++ QVoicePrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QVoicePrivate yet. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QVoicePrivate that Python
  can read are attributes, 5 in all: 'name', 'locale', 'gender', 'age',
  'data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVoicePrivate::~QVoicePrivate()': the destructor: Python removes
    its C++ QVoicePrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QVoicePrivate is created at the first use, not by
    'QVoicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVoicePrivate back gives a copy the ritual made for
    Python, in a new cute QVoicePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVoicePrivate'

  #  Qt's '~QVoicePrivate()'. Naming it makes this a value class: Python owns
  #  every C++ QVoicePrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QVoicePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVoicePrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  name = Field()
  locale = Field()
  gender = Field()
  age = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QVoicePrivate::name'.
    """
    #  reads the data member QString QVoicePrivate::name
    return self.uglySide.call('ritual_get_13QVoicePrivate4name')

  @locale.GET
  def _getLocale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QVoicePrivate::locale' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QVoicePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QLocale QVoicePrivate::locale
    address = self.uglySide.call('ritual_get_13QVoicePrivate6locale')
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @gender.GET
  def _getGender(self) -> QVoice.Gender:
    """
    Reads Qt's data member 'QVoice::Gender QVoicePrivate::gender'.
    """
    #  reads the data member QVoice::Gender QVoicePrivate::gender
    return QVoice.Gender(self.uglySide.call(
        'ritual_get_13QVoicePrivate6gender',
    ))

  @age.GET
  def _getAge(self) -> QVoice.Age:
    """
    Reads Qt's data member 'QVoice::Age QVoicePrivate::age'.
    """
    #  reads the data member QVoice::Age QVoicePrivate::age
    return QVoice.Age(self.uglySide.call('ritual_get_13QVoicePrivate3age'))

  @data.GET
  def _getData(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QVoicePrivate::data' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QVoicePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant QVoicePrivate::data
    address = self.uglySide.call('ritual_get_13QVoicePrivate4data')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QVoicePrivate::name'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QVoicePrivate::name
    self.uglySide.call('ritual_set_13QVoicePrivate4name', value)

  @locale.SET
  def _setLocale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QVoicePrivate::locale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('locale', value, QLocale)
    #  writes the data member QLocale QVoicePrivate::locale
    self.uglySide.call(
        'ritual_set_13QVoicePrivate6locale', self._valueOf(value),
    )

  @gender.SET
  def _setGender(self, value: QVoice.Gender) -> None:
    """
    Writes Qt's data member 'QVoice::Gender QVoicePrivate::gender'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QVoice.Gender):
      raise TypeException('gender', value, QVoice.Gender)
    #  writes the data member QVoice::Gender QVoicePrivate::gender
    self.uglySide.call('ritual_set_13QVoicePrivate6gender', value.value)

  @age.SET
  def _setAge(self, value: QVoice.Age) -> None:
    """
    Writes Qt's data member 'QVoice::Age QVoicePrivate::age'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QVoice.Age):
      raise TypeException('age', value, QVoice.Age)
    #  writes the data member QVoice::Age QVoicePrivate::age
    self.uglySide.call('ritual_set_13QVoicePrivate3age', value.value)

  @data.SET
  def _setData(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QVoicePrivate::data'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('data', value, QVariant)
    #  writes the data member QVariant QVoicePrivate::data
    self.uglySide.call(
        'ritual_set_13QVoicePrivate4data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVoicePrivate:
    """
    Gives a new QVoicePrivate made by Qt's copy constructor: a C++
    QVoicePrivate of its own, which Python owns, holding what this one holds.
    """
    return QVoicePrivate(self)

  def __deepcopy__(self, memo: dict) -> QVoicePrivate:
    """As '__copy__': C++ copies a QVoicePrivate whole."""
    return QVoicePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QVoicePrivate::QVoicePrivate()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvoiceprivate.html#QVoicePrivate
    """
    #  QVoicePrivate::QVoicePrivate()
    self._noteCreation(QVoicePrivate, lambda: Rituals.callFrom(
        'QtTextToSpeech', 'ritual_ZN13QVoicePrivateC1Ev',
    ))

  @overload(str, QLocale, QVoice.Gender, QVoice.Age, QVariant)
  def __init__(
      self,
      n: str,
      l: QLocale,
      g: QVoice.Gender,
      a: QVoice.Age,
      d: QVariant,
  ) -> None:
    """
    Notes what was given, for Qt's 'QVoicePrivate::QVoicePrivate(const
    QString &n, const QLocale &l, QVoice::Gender g, QVoice::Age a, const
    QVariant &d)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvoiceprivate.html#QVoicePrivate

    Parameters
    ----------

    n : str
      Passed on as it is: a QString is made of it for the call.

    l : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.

    g : QVoice.Gender
      Passed on as its number.

    a : QVoice.Age
      Passed on as its number.

    d : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  QVoicePrivate::QVoicePrivate(const QString &n, const QLocale &l,
    #      QVoice::Gender g, QVoice::Age a, const QVariant &d)
    self._noteCreation(QVoicePrivate, lambda: Rituals.callFrom(
        'QtTextToSpeech',
        'ritual_ZN13QVoicePrivateC1ERK7QStringRK7QLocaleN6QVoice6GenderENS6'
        '_3AgeERK8QVariant',
        n, self._valueOf(l), g.value, a.value, self._valueOf(d),
    ))

  @overload(THIS)
  def __init__(self, other: QVoicePrivate) -> None:
    """
    Notes what was given, for Qt's 'QVoicePrivate::QVoicePrivate(const
    QVoicePrivate &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvoiceprivate.html#QVoicePrivate

    Parameters
    ----------

    other : QVoicePrivate
      Passed on as a value: Qt reads the C++ QVoicePrivate, which stays
      Python's own.
    """
    #  QVoicePrivate::QVoicePrivate(const QVoicePrivate &other)
    self._noteCreation(QVoicePrivate, lambda: Rituals.callFrom(
        'QtTextToSpeech', 'ritual_ZN13QVoicePrivateC1ERKS_',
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
