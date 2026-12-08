"""
QQuickPathAttribute binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickPathAttribute to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject
from . import QQuickPathElement

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPathAttribute(QQuickPathElement):
  """
  The cute side of Qt's QQuickPathAttribute: a plain Python object standing
  in front of one C++ QQuickPathAttribute.

  It is built on the cute 'QQuickPathElement', as Qt's QQuickPathAttribute is
  built on Qt's QQuickPathElement, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPathAttribute that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'tr', 'name',
  'setName', 'value', 'setValue', 'nameChanged', 'valueChanged'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickPathAttribute that Python can read are attributes, 2 in all: '_name',
  '_value'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickPathAttribute::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickPathAttribute::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickPathAttribute is created at the first use, not by
    'QQuickPathAttribute(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPathAttribute.
  - Qt tells when it has removed the C++ QQuickPathAttribute. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString QQuickPathAttribute::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathattribute.html#tr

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
    #  QString QQuickPathAttribute::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QQuickPathAttribute2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPathAttribute'
  #  The signals Qt declares in QQuickPathAttribute, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('nameChanged', 'valueChanged')

  #  What C++ makes a QQuickPathAttribute of, unasked, where a
  #  QQuickPathAttribute is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickPathAttribute is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPathAttribute, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _name = Field()
  _value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QQuickPathAttribute::_name'.
    """
    #  reads the data member QString QQuickPathAttribute::_name
    return self.uglySide.call('ritual_get_19QQuickPathAttribute5_name')

  @_value.GET
  def _getValue(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAttribute::_value'.
    """
    #  reads the data member qreal QQuickPathAttribute::_value
    return self.uglySide.call('ritual_get_19QQuickPathAttribute6_value')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickPathAttribute::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathattribute.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickPathAttribute::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickPathAttribute10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def name(self) -> str:
    """
    Calls Qt's 'QString QQuickPathAttribute::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathattribute.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickPathAttribute::name() const
    return self.uglySide.call('ritual_ZNK19QQuickPathAttribute4nameEv')

  def value(self) -> float:
    """
    Calls Qt's 'qreal QQuickPathAttribute::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathattribute.html#value
    """
    #  qreal QQuickPathAttribute::value() const
    return self.uglySide.call('ritual_ZNK19QQuickPathAttribute5valueEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickPathAttribute::_name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('_name', value, str)
    #  writes the data member QString QQuickPathAttribute::_name
    self.uglySide.call('ritual_set_19QQuickPathAttribute5_name', value)

  @_value.SET
  def _setValue(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAttribute::_value'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('_value', value, int, float)
    #  writes the data member qreal QQuickPathAttribute::_value
    self.uglySide.call('ritual_set_19QQuickPathAttribute6_value', value)

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QQuickPathAttribute::setName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathattribute.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickPathAttribute::setName(const QString &name)
    self.uglySide.call(
        'ritual_ZN19QQuickPathAttribute7setNameERK7QString', name,
    )

  @overload(float)
  def setValue(self, value: float) -> None:
    """
    Calls Qt's 'void QQuickPathAttribute::setValue(qreal value)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickpathattribute.html#setValue

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QQuickPathAttribute::setValue(qreal value)
    self.uglySide.call('ritual_ZN19QQuickPathAttribute8setValueEd', value)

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
    Notes what was given, for Qt's
    'QQuickPathAttribute::QQuickPathAttribute(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathattribute.html#QQuickPathAttribute

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickPathAttribute::QQuickPathAttribute(QObject *parent)
    self._noteCreation(QQuickPathAttribute, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QQuickPathAttributeC1EP7QObject',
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

  def nameChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathAttribute::nameChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathattribute.html#nameChanged
    """
    #  void QQuickPathAttribute::nameChanged()
    self.uglySide.call('ritual_ZN19QQuickPathAttribute11nameChangedEv')

  def valueChanged(self) -> None:
    """
    Calls Qt's 'void QQuickPathAttribute::valueChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathattribute.html#valueChanged
    """
    #  void QQuickPathAttribute::valueChanged()
    self.uglySide.call('ritual_ZN19QQuickPathAttribute12valueChangedEv')
