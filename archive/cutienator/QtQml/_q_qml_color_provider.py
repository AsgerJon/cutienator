"""
QQmlColorProvider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlglobal_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlColorProvider to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QQmlColorProvider(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlColorProvider: a plain Python object standing in
  front of one C++ QQmlColorProvider.

  C++ hands a QQmlColorProvider around as a copy, so every C++
  QQmlColorProvider behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlColorProvider that has a ritual and that Python
  can call so far, 9 names in all: 'colorFromString', 'rgbaFromString',
  'fromRgbF', 'fromHslF', 'fromHsvF', 'lighter', 'darker', 'alpha', 'tint'.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlColorProvider::~QQmlColorProvider()': the destructor: Python
    removes its C++ QQmlColorProvider by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlColorProvider is created at the first use, not by
    'QQmlColorProvider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlColorProvider back gives a copy the ritual made
    for Python, in a new cute QQmlColorProvider.
  - A class of a program built on QQmlColorProvider writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlColorProvider'

  #  A C++ QQmlColorProvider Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlColorProvider'

  #  The functions Qt calls itself that QQmlColorProvider is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'colorFromString': (
          ('_ZN17QQmlColorProvider15colorFromStringERK7QStringPb',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'text', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'rgbaFromString': (
          ('_ZN17QQmlColorProvider14rgbaFromStringERK7QStringPb',
           ('unsigned int', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'fromRgbF': (
          ('_ZN17QQmlColorProvider8fromRgbFEdddd',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
      'fromHslF': (
          ('_ZN17QQmlColorProvider8fromHslFEdddd',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
      'fromHsvF': (
          ('_ZN17QQmlColorProvider8fromHsvFEdddd',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
      'lighter': (
          ('_ZN17QQmlColorProvider7lighterERK8QVariantd',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QVariant'),
               ('double', 'number', ''),
           )),
      ),
      'darker': (
          ('_ZN17QQmlColorProvider6darkerERK8QVariantd',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QVariant'),
               ('double', 'number', ''),
           )),
      ),
      'alpha': (
          ('_ZN17QQmlColorProvider5alphaERK8QVariantd',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QVariant'),
               ('double', 'number', ''),
           )),
      ),
      'tint': (
          ('_ZN17QQmlColorProvider4tintERK8QVariantS2_',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'value', 'QtCore:QVariant'),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
  }

  #  Qt's '~QQmlColorProvider()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlColorProvider behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QQmlColorProviderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlColorProvider:
    """
    Gives a new QQmlColorProvider made by Qt's copy constructor: a C++
    QQmlColorProvider of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlColorProvider(self)

  def __deepcopy__(self, memo: dict) -> QQmlColorProvider:
    """As '__copy__': C++ copies a QQmlColorProvider whole."""
    return QQmlColorProvider(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlColorProvider::QQmlColorProvider()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcolorprovider.html#QQmlColorProvider
    """
    #  QQmlColorProvider::QQmlColorProvider()
    self._noteCreation(QQmlColorProvider, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlColorProviderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlColorProvider) -> None:
    """
    Notes what was given, for Qt's
    'QQmlColorProvider::QQmlColorProvider(const QQmlColorProvider &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcolorprovider.html#QQmlColorProvider

    Parameters
    ----------

    other : QQmlColorProvider
      Passed on as a value: Qt reads the C++ QQmlColorProvider, which stays
      Python's own.
    """
    #  QQmlColorProvider::QQmlColorProvider(const QQmlColorProvider &other)
    self._noteCreation(QQmlColorProvider, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlColorProviderC1ERKS_', self._valueOf(other),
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
  def colorFromString(self, a0: str) -> Tuple[QVariant, bool]:
    """
    Calls Qt's 'QVariant QQmlColorProvider::colorFromString(const QString
    &a0, bool *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcolorprovider.html#colorFromString

    Parameters
    ----------

    a0 : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[QVariant, bool]
      A new cute QVariant around the copy Qt gave back. Python owns it. Then
      what Qt left in 'ok'.
    """
    #  QVariant QQmlColorProvider::colorFromString(const QString &a0, bool
    #      *a1)
    ok = ctypes.c_bool()
    ritual = 'ritual_ZN17QQmlColorProvider15colorFromStringERK7QStringPb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlColorProvider15colorFromStringERK7QStringPb')
    address = self.uglySide.call(ritual, a0, ctypes.addressof(ok))
    from ..QtCore import QVariant
    given = QVariant._cuteOwning(address)
    return given, ok.value

  @overload(str)
  def rgbaFromString(self, a0: str) -> Tuple[int, bool]:
    """
    Calls Qt's 'unsigned int QQmlColorProvider::rgbaFromString(const QString
    &a0, bool *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcolorprovider.html#rgbaFromString

    Parameters
    ----------

    a0 : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  unsigned int QQmlColorProvider::rgbaFromString(const QString &a0, bool
    #      *a1)
    ok = ctypes.c_bool()
    ritual = 'ritual_ZN17QQmlColorProvider14rgbaFromStringERK7QStringPb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlColorProvider14rgbaFromStringERK7QStringPb')
    given = self.uglySide.call(ritual, a0, ctypes.addressof(ok))
    return given, ok.value

  @overload(float, float, float, float)
  def fromRgbF(self, a0: float, a1: float, a2: float, a3: float) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlColorProvider::fromRgbF(double a0, double a1,
    double a2, double a3)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcolorprovider.html#fromRgbF

    Parameters
    ----------

    a0 : float
      Passed on as it is.

    a1 : float
      Passed on as it is.

    a2 : float
      Passed on as it is.

    a3 : float
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlColorProvider::fromRgbF(double a0, double a1, double a2,
    #      double a3)
    ritual = 'ritual_ZN17QQmlColorProvider8fromRgbFEdddd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlColorProvider8fromRgbFEdddd'
    address = self.uglySide.call(ritual, a0, a1, a2, a3)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(float, float, float, float)
  def fromHslF(self, a0: float, a1: float, a2: float, a3: float) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlColorProvider::fromHslF(double a0, double a1,
    double a2, double a3)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcolorprovider.html#fromHslF

    Parameters
    ----------

    a0 : float
      Passed on as it is.

    a1 : float
      Passed on as it is.

    a2 : float
      Passed on as it is.

    a3 : float
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlColorProvider::fromHslF(double a0, double a1, double a2,
    #      double a3)
    ritual = 'ritual_ZN17QQmlColorProvider8fromHslFEdddd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlColorProvider8fromHslFEdddd'
    address = self.uglySide.call(ritual, a0, a1, a2, a3)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(float, float, float, float)
  def fromHsvF(self, a0: float, a1: float, a2: float, a3: float) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlColorProvider::fromHsvF(double a0, double a1,
    double a2, double a3)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcolorprovider.html#fromHsvF

    Parameters
    ----------

    a0 : float
      Passed on as it is.

    a1 : float
      Passed on as it is.

    a2 : float
      Passed on as it is.

    a3 : float
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlColorProvider::fromHsvF(double a0, double a1, double a2,
    #      double a3)
    ritual = 'ritual_ZN17QQmlColorProvider8fromHsvFEdddd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlColorProvider8fromHsvFEdddd'
    address = self.uglySide.call(ritual, a0, a1, a2, a3)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant, float)
  def lighter(self, a0: QVariant, a1: float) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlColorProvider::lighter(const QVariant &a0, qreal
    a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcolorprovider.html#lighter

    Parameters
    ----------

    a0 : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    a1 : float
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlColorProvider::lighter(const QVariant &a0, qreal a1)
    ritual = 'ritual_ZN17QQmlColorProvider7lighterERK8QVariantd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlColorProvider7lighterERK8QVariantd'
    address = self.uglySide.call(ritual, self._valueOf(a0), a1)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant, float)
  def darker(self, a0: QVariant, a1: float) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlColorProvider::darker(const QVariant &a0, qreal
    a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcolorprovider.html#darker

    Parameters
    ----------

    a0 : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    a1 : float
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlColorProvider::darker(const QVariant &a0, qreal a1)
    ritual = 'ritual_ZN17QQmlColorProvider6darkerERK8QVariantd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlColorProvider6darkerERK8QVariantd'
    address = self.uglySide.call(ritual, self._valueOf(a0), a1)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant, float)
  def alpha(self, a0: QVariant, a1: float) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlColorProvider::alpha(const QVariant &a0, qreal
    a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcolorprovider.html#alpha

    Parameters
    ----------

    a0 : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    a1 : float
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlColorProvider::alpha(const QVariant &a0, qreal a1)
    ritual = 'ritual_ZN17QQmlColorProvider5alphaERK8QVariantd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlColorProvider5alphaERK8QVariantd'
    address = self.uglySide.call(ritual, self._valueOf(a0), a1)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant, QVariant)
  def tint(self, a0: QVariant, a1: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlColorProvider::tint(const QVariant &a0, const
    QVariant &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcolorprovider.html#tint

    Parameters
    ----------

    a0 : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    a1 : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlColorProvider::tint(const QVariant &a0, const QVariant
    #      &a1)
    ritual = 'ritual_ZN17QQmlColorProvider4tintERK8QVariantS2_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlColorProvider4tintERK8QVariantS2_'
    address = self.uglySide.call(
        ritual, self._valueOf(a0), self._valueOf(a1),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)
