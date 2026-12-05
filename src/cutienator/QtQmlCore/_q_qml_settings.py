"""
QQmlSettings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCore/6.12.0/QtQmlCore/private/qqmlsettings_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlSettings to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QTimerEvent, QUrl, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTimerEvent = WAIT['QTimerEvent']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlSettings(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QQmlSettings: a plain Python object standing in front
  of one C++ QQmlSettings.

  It is built on the cute 'QObject', as Qt's QQmlSettings is built on Qt's
  QObject, and has everything that class has. It is built on the cute
  'QQmlParserStatus' as well, as Qt's QQmlSettings is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlSettings that has a ritual and that Python can
  call so far, 15 names in all: 'metaObject', 'tr', 'd_func', 'category',
  'setCategory', 'location', 'setLocation', 'value', 'setValue', 'sync',
  'categoryChanged', 'locationChanged', 'timerEvent', 'classBegin',
  'componentComplete'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlSettings::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QQmlSettings::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QQmlSettingsPrivate *QQmlSettings::d_func() const': takes in
    Python what 'QQmlSettingsPrivate *QQmlSettings::d_func()' takes.
  - Qt's 'QQmlSettings::~QQmlSettings()': the destructor: Python never
    removes a C++ QQmlSettings.

  What has no ritual
  ------------------

  2 of the 22 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQmlSettings is created at the first use, not by
    'QQmlSettings(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlSettings.
  - Qt tells when it has removed the C++ QQmlSettings. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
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
    Calls Qt's 'QString QQmlSettings::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#tr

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
    #  QString QQmlSettings::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQmlCore', 'ritual_ZN12QQmlSettings2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSettings'
  #  The signals Qt declares in QQmlSettings, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('categoryChanged', 'locationChanged')

  #  Qt's QQmlSettings is built on more than one class. The part of a C++
  #  QQmlSettings that belongs to a class after the first begins somewhere
  #  inside the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus': 'ritual_cast_QQmlSettings_QQmlParserStatus',
  }

  #  A C++ QQmlSettings Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlSettings'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlSettings::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlSettings::metaObject() const
    address = self.uglySide.call('ritual_ZNK12QQmlSettings10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def category(self) -> str:
    """
    Calls Qt's 'QString QQmlSettings::category() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#category

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlSettings::category() const
    return self.uglySide.call('ritual_ZNK12QQmlSettings8categoryEv')

  def location(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlSettings::location() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#location

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlSettings::location() const
    address = self.uglySide.call('ritual_ZNK12QQmlSettings8locationEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload(str)
  @overload(str, QVariant)
  def value(
      self,
      key: str,
      defaultValue: Optional[QVariant] = None,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlSettings::value(const QString &key, const
    QVariant &defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#value

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    defaultValue : Optional[QVariant]
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own. May be left out, as in Qt: a new 'QVariant()' is then passed on.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlSettings::value(const QString &key, const QVariant
    #      &defaultValue) const
    if defaultValue is None:
      from ..QtCore import QVariant
      defaultValue = QVariant()
    address = self.uglySide.call(
        'ritual_ZNK12QQmlSettings5valueERK7QStringRK8QVariant',
        key, self._valueOf(defaultValue),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setCategory(self, category: str) -> None:
    """
    Calls Qt's 'void QQmlSettings::setCategory(const QString &category)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#setCategory

    Parameters
    ----------

    category : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlSettings::setCategory(const QString &category)
    self.uglySide.call(
        'ritual_ZN12QQmlSettings11setCategoryERK7QString', category,
    )

  @overload(QUrl)
  def setLocation(self, location: QUrl) -> None:
    """
    Calls Qt's 'void QQmlSettings::setLocation(const QUrl &location)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#setLocation

    Parameters
    ----------

    location : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQmlSettings::setLocation(const QUrl &location)
    self.uglySide.call(
        'ritual_ZN12QQmlSettings11setLocationERK4QUrl',
        self._valueOf(location),
    )

  @overload(str, QVariant)
  def setValue(self, key: str, value: QVariant) -> None:
    """
    Calls Qt's 'void QQmlSettings::setValue(const QString &key, const
    QVariant &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#setValue

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQmlSettings::setValue(const QString &key, const QVariant &value)
    self.uglySide.call(
        'ritual_ZN12QQmlSettings8setValueERK7QStringRK8QVariant',
        key, self._valueOf(value),
    )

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
    Notes what was given, for Qt's 'QQmlSettings::QQmlSettings(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#QQmlSettings

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlSettings::QQmlSettings(QObject *parent)
    self._noteCreation(QQmlSettings, lambda: Rituals.callFrom(
        'QtQmlCore', 'ritual_ZN12QQmlSettingsC1EP7QObject',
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QQmlSettingsPrivate *QQmlSettings::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQmlSettingsPrivate *', as a number; None
      when Qt gave back no address.
    """
    #  QQmlSettingsPrivate *QQmlSettings::d_func()
    return self.uglySide.call('ritual_ZN12QQmlSettings6d_funcEv')

  def sync(self) -> None:
    """
    Calls Qt's 'void QQmlSettings::sync()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#sync
    """
    #  void QQmlSettings::sync()
    self.uglySide.call('ritual_ZN12QQmlSettings4syncEv')

  @overload(str)
  def categoryChanged(self, arg: str) -> None:
    """
    Calls Qt's 'void QQmlSettings::categoryChanged(const QString &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#categoryChanged

    Parameters
    ----------

    arg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlSettings::categoryChanged(const QString &arg)
    self.uglySide.call(
        'ritual_ZN12QQmlSettings15categoryChangedERK7QString', arg,
    )

  @overload(QUrl)
  def locationChanged(self, arg: QUrl) -> None:
    """
    Calls Qt's 'void QQmlSettings::locationChanged(const QUrl &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#locationChanged

    Parameters
    ----------

    arg : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQmlSettings::locationChanged(const QUrl &arg)
    self.uglySide.call(
        'ritual_ZN12QQmlSettings15locationChangedERK4QUrl',
        self._valueOf(arg),
    )

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QQmlSettings::timerEvent(QTimerEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlSettings::timerEvent(QTimerEvent *event)
    ritual = 'ritual_ZN12QQmlSettings10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QQmlSettings10timerEventEP11QTimerEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQmlSettings::classBegin()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsettings.html#classBegin
    """
    #  void QQmlSettings::classBegin()
    ritual = 'ritual_ZN12QQmlSettings10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QQmlSettings10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQmlSettings::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsettings.html#componentComplete
    """
    #  void QQmlSettings::componentComplete()
    ritual = 'ritual_ZN12QQmlSettings17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QQmlSettings17componentCompleteEv'
    self.uglySide.call(ritual)
