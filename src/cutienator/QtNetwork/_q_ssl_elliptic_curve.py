"""
QSslEllipticCurve binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qsslellipticcurve.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QSslEllipticCurve(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSslEllipticCurve: a plain Python object standing in
  front of one C++ QSslEllipticCurve.

  C++ hands a QSslEllipticCurve around as a copy, so every C++
  QSslEllipticCurve behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSslEllipticCurve that has a ritual and that Python
  can call so far, 8 names in all: 'fromShortName', 'fromLongName',
  'shortName', 'longName', 'isValid', 'isTlsNamedCurve', '__eq__', '__ne__'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QSslEllipticCurve that Python can read are attributes, 1 in all: 'id';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSslEllipticCurve::~QSslEllipticCurve()': the destructor: Python
    removes its C++ QSslEllipticCurve by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSslEllipticCurve is created at the first use, not by
    'QSslEllipticCurve(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSslEllipticCurve back gives a copy the ritual made
    for Python, in a new cute QSslEllipticCurve.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def fromShortName(name: str) -> QSslEllipticCurve:
    """
    Calls Qt's 'QSslEllipticCurve QSslEllipticCurve::fromShortName(const
    QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslellipticcurve.html#fromShortName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QSslEllipticCurve
      A new cute QSslEllipticCurve around the copy Qt gave back. Python owns
      it.
    """
    #  QSslEllipticCurve QSslEllipticCurve::fromShortName(const QString
    #      &name)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslEllipticCurve13fromShortNameERK7QString',
        name,
    )
    return QSslEllipticCurve._cuteOwning(address)

  @staticmethod
  @overload(str)
  def fromLongName(name: str) -> QSslEllipticCurve:
    """
    Calls Qt's 'QSslEllipticCurve QSslEllipticCurve::fromLongName(const
    QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslellipticcurve.html#fromLongName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QSslEllipticCurve
      A new cute QSslEllipticCurve around the copy Qt gave back. Python owns
      it.
    """
    #  QSslEllipticCurve QSslEllipticCurve::fromLongName(const QString &name)
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslEllipticCurve12fromLongNameERK7QString',
        name,
    )
    return QSslEllipticCurve._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSslEllipticCurve'

  #  Qt's '~QSslEllipticCurve()'. Naming it makes this a value class: Python
  #  owns every C++ QSslEllipticCurve behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSslEllipticCurveD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSslEllipticCurve, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QSslEllipticCurve::id'.
    """
    #  reads the data member int QSslEllipticCurve::id
    return self.uglySide.call('ritual_get_17QSslEllipticCurve2id')

  def shortName(self) -> str:
    """
    Calls Qt's 'QString QSslEllipticCurve::shortName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsslellipticcurve.html#shortName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSslEllipticCurve::shortName() const
    return self.uglySide.call('ritual_ZNK17QSslEllipticCurve9shortNameEv')

  def longName(self) -> str:
    """
    Calls Qt's 'QString QSslEllipticCurve::longName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsslellipticcurve.html#longName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSslEllipticCurve::longName() const
    return self.uglySide.call('ritual_ZNK17QSslEllipticCurve8longNameEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSslEllipticCurve::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsslellipticcurve.html#isValid
    """
    #  bool QSslEllipticCurve::isValid() const
    return self.uglySide.call('ritual_ZNK17QSslEllipticCurve7isValidEv')

  def isTlsNamedCurve(self) -> bool:
    """
    Calls Qt's 'bool QSslEllipticCurve::isTlsNamedCurve() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslellipticcurve.html#isTlsNamedCurve
    """
    #  bool QSslEllipticCurve::isTlsNamedCurve() const
    return self.uglySide.call(
        'ritual_ZNK17QSslEllipticCurve15isTlsNamedCurveEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSslEllipticCurve::id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QSslEllipticCurve::id
    self.uglySide.call('ritual_set_17QSslEllipticCurve2id', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSslEllipticCurve:
    """
    Gives a new QSslEllipticCurve made by Qt's copy constructor: a C++
    QSslEllipticCurve of its own, which Python owns, holding what this one
    holds.
    """
    return QSslEllipticCurve(self)

  def __deepcopy__(self, memo: dict) -> QSslEllipticCurve:
    """As '__copy__': C++ copies a QSslEllipticCurve whole."""
    return QSslEllipticCurve(self)

  @overload(THIS)
  def __eq__(self, rhs: QSslEllipticCurve) -> bool:
    """
    Calls Qt's 'bool operator==(QSslEllipticCurve lhs, QSslEllipticCurve
    rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsslellipticcurve.html#operator==

    Parameters
    ----------

    rhs : QSslEllipticCurve
      Passed on as a value: Qt reads the C++ QSslEllipticCurve, which stays
      Python's own.
    """
    #  bool operator==(QSslEllipticCurve lhs, QSslEllipticCurve rhs)
    return Rituals.callFrom(
        'QtNetwork', 'ritual_Zeq17QSslEllipticCurveS_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QSslEllipticCurve) -> bool:
    """
    Calls Qt's 'bool operator!=(QSslEllipticCurve lhs, QSslEllipticCurve
    rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsslellipticcurve.html#operator!=

    Parameters
    ----------

    rhs : QSslEllipticCurve
      Passed on as a value: Qt reads the C++ QSslEllipticCurve, which stays
      Python's own.
    """
    #  bool operator!=(QSslEllipticCurve lhs, QSslEllipticCurve rhs)
    return Rituals.callFrom(
        'QtNetwork', 'ritual_Zne17QSslEllipticCurveS_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSslEllipticCurve::QSslEllipticCurve()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslellipticcurve.html#QSslEllipticCurve
    """
    #  QSslEllipticCurve::QSslEllipticCurve()
    self._noteCreation(QSslEllipticCurve, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslEllipticCurveC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSslEllipticCurve) -> None:
    """
    Notes what was given, for Qt's
    'QSslEllipticCurve::QSslEllipticCurve(const QSslEllipticCurve &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslellipticcurve.html#QSslEllipticCurve

    Parameters
    ----------

    other : QSslEllipticCurve
      Passed on as a value: Qt reads the C++ QSslEllipticCurve, which stays
      Python's own.
    """
    #  QSslEllipticCurve::QSslEllipticCurve(const QSslEllipticCurve &other)
    self._noteCreation(QSslEllipticCurve, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslEllipticCurveC1ERKS_',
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


#  Qt's 'QList<QSslEllipticCurve>': the list of QSslEllipticCurve, which
#  'QList[QSslEllipticCurve]' gives. It is made here, so that there is one as
#  soon as there can be a QSslEllipticCurve.
QList.createSpecialization(
    QSslEllipticCurve, 'value',
    make='ritual_list_make_QSslEllipticCurve',
    add='ritual_list_add_QSslEllipticCurve',
    size='ritual_list_size_QSslEllipticCurve',
    at='ritual_list_at_QSslEllipticCurve',
    drop='ritual_list_drop_QSslEllipticCurve',
)
