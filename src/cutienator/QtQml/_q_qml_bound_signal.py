"""
QQmlBoundSignal binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlboundsignal_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlBoundSignal to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlNotifierEndpoint

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QQmlBoundSignalExpression, QQmlEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlBoundSignalExpression = WAIT['QQmlBoundSignalExpression']
  QQmlEngine = WAIT['QQmlEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlBoundSignal(QQmlNotifierEndpoint):
  """
  The cute side of Qt's QQmlBoundSignal: a plain Python object standing in
  front of one C++ QQmlBoundSignal.

  It is built on the cute 'QQmlNotifierEndpoint', as Qt's QQmlBoundSignal is
  built on Qt's QQmlNotifierEndpoint, and has everything that class has.

  C++ hands a QQmlBoundSignal around as a copy, so every C++ QQmlBoundSignal
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlBoundSignal that has a ritual and that Python
  can call so far, 5 names in all: 'removeFromObject', 'expression',
  'takeExpression', 'setEnabled', 'addToObject'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QQmlBoundSignal that
  Python can read are attributes, 3 in all: 'm_prevSignal', 'm_nextSignal',
  'm_enabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlBoundSignal::~QQmlBoundSignal()': the destructor: Python
    removes its C++ QQmlBoundSignal by it, and has no other use for it.
  - Qt's 'writes the data member QQmlBoundSignal **
    QQmlBoundSignal::m_prevSignal': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QQmlBoundSignal is created at the first use, not by
    'QQmlBoundSignal(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlBoundSignal back gives a copy the ritual made for
    Python, in a new cute QQmlBoundSignal.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlBoundSignal'

  #  Qt's '~QQmlBoundSignal()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlBoundSignal behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QQmlBoundSignalD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlBoundSignal, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_prevSignal = Field()
  m_nextSignal = Field()
  m_enabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_prevSignal.GET
  def _getM_prevSignal(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlBoundSignal **
    QQmlBoundSignal::m_prevSignal'.
    """
    #  reads the data member QQmlBoundSignal ** QQmlBoundSignal::m_prevSignal
    return self.uglySide.call('ritual_get_15QQmlBoundSignal12m_prevSignal')

  @m_nextSignal.GET
  def _getM_nextSignal(self) -> Optional[QQmlBoundSignal]:
    """
    Reads Qt's data member 'QQmlBoundSignal * QQmlBoundSignal::m_nextSignal'.
    """
    #  reads the data member QQmlBoundSignal * QQmlBoundSignal::m_nextSignal
    address = self.uglySide.call(
        'ritual_get_15QQmlBoundSignal12m_nextSignal',
    )
    return QQmlBoundSignal._cuteAt(address)

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlBoundSignal::m_enabled'.
    """
    #  reads the data member bool QQmlBoundSignal::m_enabled
    return self.uglySide.call('ritual_get_15QQmlBoundSignal9m_enabled')

  def expression(self) -> Optional[QQmlBoundSignalExpression]:
    """
    Calls Qt's 'QQmlBoundSignalExpression *QQmlBoundSignal::expression()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlboundsignal.html#expression

    Returns
    -------

    Optional[QQmlBoundSignalExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlBoundSignalExpression *QQmlBoundSignal::expression() const
    address = self.uglySide.call('ritual_ZNK15QQmlBoundSignal10expressionEv')
    from . import QQmlBoundSignalExpression
    return QQmlBoundSignalExpression._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nextSignal.SET
  def _setM_nextSignal(self, value: QQmlBoundSignal) -> None:
    """
    Writes Qt's data member 'QQmlBoundSignal *
    QQmlBoundSignal::m_nextSignal'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlBoundSignal, NoneType)):
      raise TypeException('m_nextSignal', value, QQmlBoundSignal, NoneType)
    #  writes the data member QQmlBoundSignal * QQmlBoundSignal::m_nextSignal
    self.uglySide.call(
        'ritual_set_15QQmlBoundSignal12m_nextSignal', self._addressOf(value),
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlBoundSignal::m_enabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQmlBoundSignal::m_enabled
    self.uglySide.call('ritual_set_15QQmlBoundSignal9m_enabled', value)

  @overload(bool)
  def setEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQmlBoundSignal::setEnabled(bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlboundsignal.html#setEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQmlBoundSignal::setEnabled(bool enabled)
    self.uglySide.call('ritual_ZN15QQmlBoundSignal10setEnabledEb', enabled)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlBoundSignal:
    """
    Gives a new QQmlBoundSignal made by Qt's copy constructor: a C++
    QQmlBoundSignal of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlBoundSignal(self)

  def __deepcopy__(self, memo: dict) -> QQmlBoundSignal:
    """As '__copy__': C++ copies a QQmlBoundSignal whole."""
    return QQmlBoundSignal(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject, int, QObject, QQmlEngine)
  @overload(QObject, int, QObject, NoneType)
  @overload(QObject, int, NoneType, QQmlEngine)
  @overload(QObject, int, NoneType, NoneType)
  @overload(NoneType, int, QObject, QQmlEngine)
  @overload(NoneType, int, QObject, NoneType)
  @overload(NoneType, int, NoneType, QQmlEngine)
  @overload(NoneType, int, NoneType, NoneType)
  def __init__(
      self,
      target: Optional[QObject],
      signal: int,
      owner: Optional[QObject],
      engine: Optional[QQmlEngine],
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlBoundSignal::QQmlBoundSignal(QObject
    *target, int signal, QObject *owner, QQmlEngine *engine)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignal.html#QQmlBoundSignal

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : int
      Passed on as it is.

    owner : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlBoundSignal::QQmlBoundSignal(QObject *target, int signal, QObject
    #      *owner, QQmlEngine *engine)
    self._noteCreation(QQmlBoundSignal, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN15QQmlBoundSignalC1EP7QObjectiS1_P10QQmlEngine',
        self._addressOf(target, 'QObject'), signal, self._addressOf(owner,
        'QObject'), self._addressOf(engine),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlBoundSignal) -> None:
    """
    Notes what was given, for Qt's 'QQmlBoundSignal::QQmlBoundSignal(const
    QQmlBoundSignal &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignal.html#QQmlBoundSignal

    Parameters
    ----------

    other : QQmlBoundSignal
      Passed on as a value: Qt reads the C++ QQmlBoundSignal, which stays
      Python's own.
    """
    #  QQmlBoundSignal::QQmlBoundSignal(const QQmlBoundSignal &other)
    self._noteCreation(QQmlBoundSignal, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN15QQmlBoundSignalC1ERKS_', self._valueOf(other),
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

  def removeFromObject(self) -> None:
    """
    Calls Qt's 'void QQmlBoundSignal::removeFromObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignal.html#removeFromObject
    """
    #  void QQmlBoundSignal::removeFromObject()
    self.uglySide.call('ritual_ZN15QQmlBoundSignal16removeFromObjectEv')

  @overload(QQmlBoundSignalExpression)
  @overload(NoneType)
  def takeExpression(self, e: Optional[QQmlBoundSignalExpression]) -> None:
    """
    Calls Qt's 'void
    QQmlBoundSignal::takeExpression(QQmlBoundSignalExpression *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlboundsignal.html#takeExpression

    Parameters
    ----------

    e : Optional[QQmlBoundSignalExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlBoundSignal::takeExpression(QQmlBoundSignalExpression *a0)
    self.uglySide.call(
        'ritual_ZN15QQmlBoundSignal14takeExpressionEP25QQmlBoundSignalExpre'
        'ssion',
        self._addressOf(e),
    )

  @overload(QObject)
  @overload(NoneType)
  def addToObject(self, owner: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlBoundSignal::addToObject(QObject *owner)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlboundsignal.html#addToObject

    Parameters
    ----------

    owner : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlBoundSignal::addToObject(QObject *owner)
    self.uglySide.call(
        'ritual_ZN15QQmlBoundSignal11addToObjectEP7QObject',
        self._addressOf(owner, 'QObject'),
    )
