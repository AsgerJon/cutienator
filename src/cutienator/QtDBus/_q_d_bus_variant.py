"""
QDBusVariant binding of the Qt C++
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
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QDBusVariant(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusVariant: a plain Python object standing in front
  of one C++ QDBusVariant.

  C++ hands a QDBusVariant around as a copy, so every C++ QDBusVariant behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusVariant that has a ritual and that Python can
  call so far, 3 names in all: 'swap', 'setVariant', 'variant'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QDBusVariant that Python can read are attributes, 1 in all: 'm_variant';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusVariant::QDBusVariant(QVariant &&v)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QDBusVariant::~QDBusVariant()': the destructor: Python removes its
    C++ QDBusVariant by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusVariant is created at the first use, not by
    'QDBusVariant(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusVariant back gives a copy the ritual made for
    Python, in a new cute QDBusVariant.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusVariant'

  #  Qt's '~QDBusVariant()'. Naming it makes this a value class: Python owns
  #  every C++ QDBusVariant behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QDBusVariantD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusVariant, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_variant = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_variant.GET
  def _getM_variant(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QDBusVariant::m_variant' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QDBusVariant. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant QDBusVariant::m_variant
    address = self.uglySide.call('ritual_get_12QDBusVariant9m_variant')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  def variant(self) -> QVariant:
    """
    Calls Qt's 'QVariant QDBusVariant::variant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#variant

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QDBusVariant::variant() const
    address = self.uglySide.call('ritual_ZNK12QDBusVariant7variantEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_variant.SET
  def _setM_variant(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QDBusVariant::m_variant'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_variant', value, QVariant)
    #  writes the data member QVariant QDBusVariant::m_variant
    self.uglySide.call(
        'ritual_set_12QDBusVariant9m_variant', self._valueOf(value),
    )

  @overload(QVariant)
  def setVariant(self, variant: QVariant) -> None:
    """
    Calls Qt's 'void QDBusVariant::setVariant(const QVariant &variant)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#setVariant

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QDBusVariant::setVariant(const QVariant &variant)
    self.uglySide.call(
        'ritual_ZN12QDBusVariant10setVariantERK8QVariant',
        self._valueOf(variant),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusVariant:
    """
    Gives a new QDBusVariant made by Qt's copy constructor: a C++
    QDBusVariant of its own, which Python owns, holding what this one holds.
    """
    return QDBusVariant(self)

  def __deepcopy__(self, memo: dict) -> QDBusVariant:
    """As '__copy__': C++ copies a QDBusVariant whole."""
    return QDBusVariant(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusVariant::QDBusVariant()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#QDBusVariant
    """
    #  QDBusVariant::QDBusVariant()
    self._noteCreation(QDBusVariant, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN12QDBusVariantC1Ev',
    ))

  @overload(QVariant)
  def __init__(self, variant: QVariant) -> None:
    """
    Notes what was given, for Qt's 'QDBusVariant::QDBusVariant(const QVariant
    &variant)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#QDBusVariant

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  QDBusVariant::QDBusVariant(const QVariant &variant)
    self._noteCreation(QDBusVariant, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN12QDBusVariantC1ERK8QVariant',
        self._valueOf(variant),
    ))

  @overload(THIS)
  def __init__(self, other: QDBusVariant) -> None:
    """
    Notes what was given, for Qt's 'QDBusVariant::QDBusVariant(const
    QDBusVariant &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#QDBusVariant

    Parameters
    ----------

    other : QDBusVariant
      Passed on as a value: Qt reads the C++ QDBusVariant, which stays
      Python's own.
    """
    #  QDBusVariant::QDBusVariant(const QDBusVariant &other)
    self._noteCreation(QDBusVariant, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN12QDBusVariantC1ERKS_', self._valueOf(other),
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
  def swap(self, other: QDBusVariant) -> None:
    """
    Calls Qt's 'void QDBusVariant::swap(QDBusVariant &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#swap

    Parameters
    ----------

    other : QDBusVariant
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDBusVariant::swap(QDBusVariant &other)
    self.uglySide.call(
        'ritual_ZN12QDBusVariant4swapERS_', self._addressOf(other),
    )


#  Qt's 'QMap<unsigned short, QDBusVariant>', which 'QMap['quint16',
#  QDBusVariant]' gives. It is completed here, in the file of the class whose
#  rituals it has. Qt has a name of its own for it.
ManufacturerDataList = QMap.createSpecialization(
    'quint16', QDBusVariant, 'value',
    name='ManufacturerDataList',
    make='ritual_map_make_QMap_quint16_QDBusVariant',
    put='ritual_map_put_QMap_quint16_QDBusVariant',
    size='ritual_map_size_QMap_quint16_QDBusVariant',
    key='ritual_map_key_QMap_quint16_QDBusVariant',
    value='ritual_map_value_QMap_quint16_QDBusVariant',
    has='ritual_map_has_QMap_quint16_QDBusVariant',
    get='ritual_map_get_QMap_quint16_QDBusVariant',
    drop='ritual_map_drop_QMap_quint16_QDBusVariant',
)


#  Qt's 'QMap<QString, QDBusVariant>', which 'QMap[str, QDBusVariant]' gives.
#  It is completed here, in the file of the class whose rituals it has. Qt
#  has a name of its own for it.
ServiceDataList = QMap.createSpecialization(
    str, QDBusVariant, 'value',
    name='ServiceDataList',
    make='ritual_map_make_QMap_QString_QDBusVariant',
    put='ritual_map_put_QMap_QString_QDBusVariant',
    size='ritual_map_size_QMap_QString_QDBusVariant',
    key='ritual_map_key_QMap_QString_QDBusVariant',
    value='ritual_map_value_QMap_QString_QDBusVariant',
    has='ritual_map_has_QMap_QString_QDBusVariant',
    get='ritual_map_get_QMap_QString_QDBusVariant',
    drop='ritual_map_drop_QMap_QString_QDBusVariant',
)
