"""
QmlSensorRange binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlsensorrange_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QmlSensorRange to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QmlSensorRange(QObject):
  """
  The cute side of Qt's QmlSensorRange: a plain Python object standing in
  front of one C++ QmlSensorRange.

  It is built on the cute 'QObject', as Qt's QmlSensorRange is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QmlSensorRange that has a ritual and that Python can
  call so far, 6 names in all: 'metaObject', 'tr', 'minimum', 'setMinumum',
  'maximum', 'setMaximum'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QmlSensorRange that Python can read
  are attributes, 2 in all: 'min', 'max'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QmlSensorRange::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QmlSensorRange::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QmlSensorRange::qt_qmlMarker_uncreatable()': one of Qt's own
    inner workings.
  - Qt's 'QmlSensorRange::~QmlSensorRange()': the destructor: Python never
    removes a C++ QmlSensorRange.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QmlSensorRange is created at the first use, not by
    'QmlSensorRange(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QmlSensorRange.
  - Qt tells when it has removed the C++ QmlSensorRange. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QmlSensorRange, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QmlSensorRange::QmlIsUncreatable' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QmlSensorRange::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlsensorrange.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QmlSensorRange::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtSensorsQuick', 'ritual_ZN14QmlSensorRange2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlSensorRange'

  #  A C++ QmlSensorRange Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QmlSensorRange'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlSensorRange, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  min = Field()
  max = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @min.GET
  def _getMin(self) -> int:
    """
    Reads Qt's data member 'int QmlSensorRange::min'.
    """
    #  reads the data member int QmlSensorRange::min
    return self.uglySide.call('ritual_get_14QmlSensorRange3min')

  @max.GET
  def _getMax(self) -> int:
    """
    Reads Qt's data member 'int QmlSensorRange::max'.
    """
    #  reads the data member int QmlSensorRange::max
    return self.uglySide.call('ritual_get_14QmlSensorRange3max')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QmlSensorRange::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlsensorrange.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QmlSensorRange::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QmlSensorRange10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def minimum(self) -> int:
    """
    Calls Qt's 'int QmlSensorRange::minimum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlsensorrange.html#minimum
    """
    #  int QmlSensorRange::minimum() const
    return self.uglySide.call('ritual_ZNK14QmlSensorRange7minimumEv')

  def maximum(self) -> int:
    """
    Calls Qt's 'int QmlSensorRange::maximum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlsensorrange.html#maximum
    """
    #  int QmlSensorRange::maximum() const
    return self.uglySide.call('ritual_ZNK14QmlSensorRange7maximumEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @min.SET
  def _setMin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QmlSensorRange::min'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('min', value, int)
    #  writes the data member int QmlSensorRange::min
    self.uglySide.call('ritual_set_14QmlSensorRange3min', value)

  @max.SET
  def _setMax(self, value: int) -> None:
    """
    Writes Qt's data member 'int QmlSensorRange::max'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('max', value, int)
    #  writes the data member int QmlSensorRange::max
    self.uglySide.call('ritual_set_14QmlSensorRange3max', value)

  @overload(int)
  def setMinumum(self, mini: int) -> None:
    """
    Calls Qt's 'void QmlSensorRange::setMinumum(int mini)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlsensorrange.html#setMinumum

    Parameters
    ----------

    mini : int
      Passed on as it is.
    """
    #  void QmlSensorRange::setMinumum(int mini)
    self.uglySide.call('ritual_ZN14QmlSensorRange10setMinumumEi', mini)

  @overload(int)
  def setMaximum(self, maxi: int) -> None:
    """
    Calls Qt's 'void QmlSensorRange::setMaximum(int maxi)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlsensorrange.html#setMaximum

    Parameters
    ----------

    maxi : int
      Passed on as it is.
    """
    #  void QmlSensorRange::setMaximum(int maxi)
    self.uglySide.call('ritual_ZN14QmlSensorRange10setMaximumEi', maxi)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QmlSensorRange::QmlSensorRange(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlsensorrange.html#QmlSensorRange

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QmlSensorRange::QmlSensorRange(QObject *parent)
    self._noteCreation(QmlSensorRange, lambda: Rituals.callFrom(
        'QtSensorsQuick', 'ritual_ZN14QmlSensorRangeC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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
