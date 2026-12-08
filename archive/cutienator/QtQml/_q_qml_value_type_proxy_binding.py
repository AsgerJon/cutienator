"""
QQmlValueTypeProxyBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlvaluetypeproxybinding_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlValueTypeProxyBinding to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlAbstractBinding, QQmlPropertyData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QQmlPropertyIndex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlPropertyIndex = WAIT['QQmlPropertyIndex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlValueTypeProxyBinding(QQmlAbstractBinding):
  """
  The cute side of Qt's QQmlValueTypeProxyBinding: a plain Python object
  standing in front of one C++ QQmlValueTypeProxyBinding.

  It is built on the cute 'QQmlAbstractBinding', as Qt's
  QQmlValueTypeProxyBinding is built on Qt's QQmlAbstractBinding, and has
  everything that class has.

  C++ hands a QQmlValueTypeProxyBinding around as a copy, so every C++
  QQmlValueTypeProxyBinding behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlValueTypeProxyBinding that has a ritual and that
  Python can call so far, 5 names in all: 'subBindings', 'binding',
  'removeBindings', 'setEnabled', 'kind'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlValueTypeProxyBinding::~QQmlValueTypeProxyBinding()': the
    destructor: Python removes its C++ QQmlValueTypeProxyBinding by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQmlValueTypeProxyBinding is created at the first use, not by
    'QQmlValueTypeProxyBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlValueTypeProxyBinding back gives a copy the
    ritual made for Python, in a new cute QQmlValueTypeProxyBinding.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlValueTypeProxyBinding'

  #  A C++ QQmlValueTypeProxyBinding Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlValueTypeProxyBinding'

  #  Qt's '~QQmlValueTypeProxyBinding()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlValueTypeProxyBinding behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QQmlValueTypeProxyBindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def subBindings(self) -> Optional[QQmlAbstractBinding]:
    """
    Calls Qt's 'QQmlAbstractBinding *QQmlValueTypeProxyBinding::subBindings()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeproxybinding.html#subBindings

    Returns
    -------

    Optional[QQmlAbstractBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlAbstractBinding *QQmlValueTypeProxyBinding::subBindings() const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlValueTypeProxyBinding11subBindingsEv',
    )
    return QQmlAbstractBinding._cuteAt(address)

  @overload(QQmlPropertyIndex)
  def binding(
      self,
      targetPropertyIndex: QQmlPropertyIndex,
  ) -> Optional[QQmlAbstractBinding]:
    """
    Calls Qt's 'QQmlAbstractBinding
    *QQmlValueTypeProxyBinding::binding(QQmlPropertyIndex
    targetPropertyIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeproxybinding.html#binding

    Parameters
    ----------

    targetPropertyIndex : QQmlPropertyIndex
      Passed on as a value: Qt reads the C++ QQmlPropertyIndex, which stays
      Python's own.

    Returns
    -------

    Optional[QQmlAbstractBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlAbstractBinding
    #      *QQmlValueTypeProxyBinding::binding(QQmlPropertyIndex
    #      targetPropertyIndex) const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlValueTypeProxyBinding7bindingE17QQmlPropertyIndex',
        self._valueOf(targetPropertyIndex),
    )
    return QQmlAbstractBinding._cuteAt(address)

  def kind(self) -> QQmlAbstractBinding.Kind:
    """
    Calls Qt's 'Kind QQmlValueTypeProxyBinding::kind() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeproxybinding.html#kind

    Returns
    -------

    QQmlAbstractBinding.Kind
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlAbstractBinding.Kind(number)' gives.
    """
    #  Kind QQmlValueTypeProxyBinding::kind() const
    return QQmlAbstractBinding.Kind(self.uglySide.call(
        'ritual_ZNK25QQmlValueTypeProxyBinding4kindEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool, QQmlPropertyData.WriteFlags)
  def setEnabled(self, e: bool, flags: QQmlPropertyData.WriteFlags) -> None:
    """
    Calls Qt's 'void QQmlValueTypeProxyBinding::setEnabled(bool a0,
    QQmlPropertyData::WriteFlags a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeproxybinding.html#setEnabled

    Parameters
    ----------

    e : bool
      Passed on as it is.

    flags : QQmlPropertyData.WriteFlags
      Passed on as its number.
    """
    #  void QQmlValueTypeProxyBinding::setEnabled(bool a0,
    #      QQmlPropertyData::WriteFlags a1)
    ritual = (
        'ritual_ZN25QQmlValueTypeProxyBinding10setEnabledEb6QFlagsIN16QQmlP'
        'ropertyData9WriteFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQmlValueTypeProxyBinding10setEnabledEb6QFlagsIN1'
          '6QQmlPropertyData9WriteFlagEE')
    self.uglySide.call(ritual, e, flags.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlValueTypeProxyBinding:
    """
    Gives a new QQmlValueTypeProxyBinding made by Qt's copy constructor: a
    C++ QQmlValueTypeProxyBinding of its own, which Python owns, holding what
    this one holds.
    """
    return QQmlValueTypeProxyBinding(self)

  def __deepcopy__(self, memo: dict) -> QQmlValueTypeProxyBinding:
    """As '__copy__': C++ copies a QQmlValueTypeProxyBinding whole."""
    return QQmlValueTypeProxyBinding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject, QQmlPropertyIndex)
  @overload(NoneType, QQmlPropertyIndex)
  def __init__(
      self,
      o: Optional[QObject],
      coreIndex: QQmlPropertyIndex,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlValueTypeProxyBinding::QQmlValueTypeProxyBinding(QObject *o,
    QQmlPropertyIndex coreIndex)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeproxybinding.html

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    coreIndex : QQmlPropertyIndex
      Passed on as a value: Qt reads the C++ QQmlPropertyIndex, which stays
      Python's own.
    """
    #  QQmlValueTypeProxyBinding::QQmlValueTypeProxyBinding(QObject *o,
    #      QQmlPropertyIndex coreIndex)
    self._noteCreation(QQmlValueTypeProxyBinding, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN25QQmlValueTypeProxyBindingC1EP7QObject17QQmlPropertyInde'
        'x',
        self._addressOf(o, 'QObject'), self._valueOf(coreIndex),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlValueTypeProxyBinding) -> None:
    """
    Notes what was given, for Qt's
    'QQmlValueTypeProxyBinding::QQmlValueTypeProxyBinding(const
    QQmlValueTypeProxyBinding &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeproxybinding.html

    Parameters
    ----------

    other : QQmlValueTypeProxyBinding
      Passed on as a value: Qt reads the C++ QQmlValueTypeProxyBinding, which
      stays Python's own.
    """
    #  QQmlValueTypeProxyBinding::QQmlValueTypeProxyBinding(const
    #      QQmlValueTypeProxyBinding &other)
    self._noteCreation(QQmlValueTypeProxyBinding, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN25QQmlValueTypeProxyBindingC1ERKS_',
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

  @overload(int)
  def removeBindings(self, mask: int) -> None:
    """
    Calls Qt's 'void QQmlValueTypeProxyBinding::removeBindings(quint32
    mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeproxybinding.html#removeBindings

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QQmlValueTypeProxyBinding::removeBindings(quint32 mask)
    self.uglySide.call(
        'ritual_ZN25QQmlValueTypeProxyBinding14removeBindingsEj', mask,
    )
