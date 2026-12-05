"""
QPlaceContentPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplacecontent_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPlaceContentPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QMap, QSharedData
from . import QPlaceContent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlaceContentPrivate(QSharedData):
  """
  The cute side of Qt's QPlaceContentPrivate: a plain Python object standing
  in front of one C++ QPlaceContentPrivate.

  It is built on the cute 'QSharedData', as Qt's QPlaceContentPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QPlaceContentPrivate around as a copy, so every C++
  QPlaceContentPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlaceContentPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'compare', 'type'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QPlaceContentPrivate that Python can read are attributes, 2 in all: 'data',
  'm_type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceContentPrivate::~QPlaceContentPrivate()': the destructor:
    Python removes its C++ QPlaceContentPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPlaceContentPrivate is created at the first use, not by
    'QPlaceContentPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceContentPrivate back gives a copy the ritual
    made for Python, in a new cute QPlaceContentPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceContentPrivate'

  #  What C++ makes a QPlaceContentPrivate of, unasked, where a
  #  QPlaceContentPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QPlaceContentPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QPlaceContent.Type',)

  #  Qt's '~QPlaceContentPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPlaceContentPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QPlaceContentPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceContentPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  data = Field()
  m_type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> QMap[QPlaceContent.DataTag, QVariant]:
    """
    Reads Qt's data member 'QMap<QPlaceContent::DataTag, QVariant>
    QPlaceContentPrivate::data' in place: what it gives stands for the member
    itself, and a change made through it changes this QPlaceContentPrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member QMap<QPlaceContent::DataTag, QVariant>
    #      QPlaceContentPrivate::data
    address = self.uglySide.call('ritual_get_20QPlaceContentPrivate4data')
    from ..QtCore import QVariant
    return QMap[QPlaceContent.DataTag, QVariant]._cuteInside(address, self)

  @m_type.GET
  def _getM_type(self) -> QPlaceContent.Type:
    """
    Reads Qt's data member 'QPlaceContent::Type
    QPlaceContentPrivate::m_type'.
    """
    #  reads the data member const QPlaceContent::Type
    #      QPlaceContentPrivate::m_type
    return QPlaceContent.Type(self.uglySide.call(
        'ritual_get_20QPlaceContentPrivate6m_type',
    ))

  @overload(THIS)
  @overload(NoneType)
  def compare(self, other: Optional[QPlaceContentPrivate]) -> bool:
    """
    Calls Qt's 'bool QPlaceContentPrivate::compare(const QPlaceContentPrivate
    *other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplacecontentprivate.html#compare

    Parameters
    ----------

    other : Optional[QPlaceContentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPlaceContentPrivate::compare(const QPlaceContentPrivate *other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK20QPlaceContentPrivate7compareEPKS_',
        self._addressOf(other),
    )

  def type(self) -> QPlaceContent.Type:
    """
    Calls Qt's 'QPlaceContent::Type QPlaceContentPrivate::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplacecontentprivate.html#type

    Returns
    -------

    QPlaceContent.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPlaceContent.Type(number)' gives.
    """
    #  QPlaceContent::Type QPlaceContentPrivate::type() const
    return QPlaceContent.Type(self.uglySide.call(
        'ritual_ZNK20QPlaceContentPrivate4typeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: QMap[QPlaceContent.DataTag, QVariant]) -> None:
    """
    Writes Qt's data member 'QMap<QPlaceContent::DataTag, QVariant>
    QPlaceContentPrivate::data'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[QPlaceContent.DataTag, QVariant](value)
    if not isinstance(value, QMap[QPlaceContent.DataTag, QVariant]):
      raise TypeException(
          'data', value, QMap[QPlaceContent.DataTag, QVariant])
    #  writes the data member QMap<QPlaceContent::DataTag, QVariant>
    #      QPlaceContentPrivate::data
    self.uglySide.call(
        'ritual_set_20QPlaceContentPrivate4data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceContentPrivate:
    """
    Gives a new QPlaceContentPrivate made by Qt's copy constructor: a C++
    QPlaceContentPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPlaceContentPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceContentPrivate:
    """As '__copy__': C++ copies a QPlaceContentPrivate whole."""
    return QPlaceContentPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPlaceContent.Type)
  def __init__(self, type: QPlaceContent.Type) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceContentPrivate::QPlaceContentPrivate(QPlaceContent::Type type)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecontentprivate.html#QPlaceContentPrivate

    Parameters
    ----------

    type : QPlaceContent.Type
      Passed on as its number.
    """
    #  QPlaceContentPrivate::QPlaceContentPrivate(QPlaceContent::Type type)
    self._noteCreation(QPlaceContentPrivate, lambda: Rituals.callFrom(
        'QtLocation',
        'ritual_ZN20QPlaceContentPrivateC1EN13QPlaceContent4TypeE',
        type.value,
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceContentPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceContentPrivate::QPlaceContentPrivate(const QPlaceContentPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecontentprivate.html#QPlaceContentPrivate

    Parameters
    ----------

    other : QPlaceContentPrivate
      Passed on as a value: Qt reads the C++ QPlaceContentPrivate, which
      stays Python's own.
    """
    #  QPlaceContentPrivate::QPlaceContentPrivate(const QPlaceContentPrivate
    #      &other)
    self._noteCreation(QPlaceContentPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN20QPlaceContentPrivateC1ERKS_',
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
