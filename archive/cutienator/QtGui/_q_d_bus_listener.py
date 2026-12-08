"""
QDBusListener binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdbuslistener_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QDBusListener to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QVariant
  from ..QtDBus import QDBusVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusVariant = WAIT['QDBusVariant']
  QVariant = WAIT['QVariant']


class QDBusListener(QObject):
  """
  The cute side of Qt's QDBusListener: a plain Python object standing in
  front of one C++ QDBusListener.

  It is built on the cute 'QObject', as Qt's QDBusListener is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDBusListener that has a ritual and that Python can
  call so far, 4 names in all: 'metaObject', 'onSettingChanged',
  'settingChanged', 'findSignal'. None can be made from Python: one comes out
  of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDBusListener::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QDBusListener::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  9 of the 15 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 not a gap;
  2 leans on 'QDBusListener; 2 leans on 'vtable for QDBusListener', which
  Qt's source does not mark for use from outside Qt and has no code for that
  could be taken.

  What to expect
  --------------

  - The C++ QDBusListener is created at the first use, not by
    'QDBusListener(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDBusListener.
  - Qt tells when it has removed the C++ QDBusListener. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QDBusListener that has no cute function yet,
    '__init__', 'init', 'loadJson', 'populateSignalMap', 'saveJson', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QDBusListener, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Provider(CuteNum, scoped=True):
    """
    The enum 'QDBusListener::Provider' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Kde = Kee[int](0)
    Gtk = Kee[int](1)
    Gnome = Kee[int](2)

  class Setting(CuteNum, scoped=True):
    """
    The enum 'QDBusListener::Setting' of Qt, with the 5 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    Theme = Kee[int](0)
    ApplicationStyle = Kee[int](1)
    ColorScheme = Kee[int](2)
    Contrast = Kee[int](3)
    Motion = Kee[int](4)

  #  The classes Qt writes inside QDBusListener, each a class in here as in
  #  C++.

  class ChangeSignal(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusListener::ChangeSignal: a plain Python object
    standing in front of one C++ QDBusListener::ChangeSignal.

    C++ hands a QDBusListener::ChangeSignal around as a copy, so every C++
    QDBusListener::ChangeSignal behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QDBusListener::ChangeSignal yet. It can be made from
    Python, in 1 way; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusListener::ChangeSignal::ChangeSignal(Provider p, Setting
      s)': names the enum 'QDBusListener::Provider', whose class cannot be
      named here.
    - Qt's 'QDBusListener::ChangeSignal::~ChangeSignal()': the destructor:
      Python removes its C++ QDBusListener::ChangeSignal by it, and has no
      other use for it.
    - Qt's 'reads the data member Provider
      QDBusListener::ChangeSignal::provider': gives the enum
      'QDBusListener::Provider', whose class cannot be named here.
    - Qt's 'reads the data member Setting
      QDBusListener::ChangeSignal::setting': gives the enum
      'QDBusListener::Setting', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QDBusListener::ChangeSignal is created at the first use, not by
      'QDBusListener::ChangeSignal(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusListener::ChangeSignal back gives a copy the
      ritual made for Python, in a new cute QDBusListener::ChangeSignal.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusListener::ChangeSignal'

    #  Qt's '~QDBusListener::ChangeSignal()'. Naming it makes this a value
    #  class: Python owns every C++ QDBusListener::ChangeSignal behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QDBusListener12ChangeSignalD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeSignal:
      """
      Gives a new QDBusListener::ChangeSignal made by Qt's copy constructor:
      a C++ QDBusListener::ChangeSignal of its own, which Python owns,
      holding what this one holds.
      """
      return QDBusListener.ChangeSignal(self)

    def __deepcopy__(self, memo: dict) -> ChangeSignal:
      """As '__copy__': C++ copies a QDBusListener::ChangeSignal whole."""
      return QDBusListener.ChangeSignal(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QDBusListener.ChangeSignal) -> None:
      """
      Notes what was given, for Qt's
      'QDBusListener::ChangeSignal::ChangeSignal(const
      QDBusListener::ChangeSignal &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbuslistener-changesignal.html#ChangeSignal

      Parameters
      ----------

      other : QDBusListener.ChangeSignal
        Passed on as a value: Qt reads the C++ QDBusListener::ChangeSignal,
        which stays Python's own.
      """
      #  QDBusListener::ChangeSignal::ChangeSignal(const
      #      QDBusListener::ChangeSignal &other)
      self._noteCreation(
          QDBusListener.ChangeSignal, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN13QDBusListener12ChangeSignalC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class DBusKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusListener::DBusKey: a plain Python object
    standing in front of one C++ QDBusListener::DBusKey.

    C++ hands a QDBusListener::DBusKey around as a copy, so every C++
    QDBusListener::DBusKey behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDBusListener::DBusKey that has a ritual and that
    Python can call so far, 1 name in all: '__lt__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusListener::DBusKey that Python can read are attributes, 2 in all:
    'location', 'key'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusListener::DBusKey::~DBusKey()': the destructor: Python
      removes its C++ QDBusListener::DBusKey by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QDBusListener::DBusKey is created at the first use, not by
      'QDBusListener::DBusKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusListener::DBusKey back gives a copy the ritual
      made for Python, in a new cute QDBusListener::DBusKey.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusListener::DBusKey'

    #  Qt's '~QDBusListener::DBusKey()'. Naming it makes this a value class:
    #  Python owns every C++ QDBusListener::DBusKey behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QDBusListener7DBusKeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusListener::DBusKey, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    location = Field()
    key = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @location.GET
    def _getLocation(self) -> str:
      """
      Reads Qt's data member 'QString QDBusListener::DBusKey::location'.
      """
      #  reads the data member QString QDBusListener::DBusKey::location
      return self.uglySide.call(
          'ritual_get_13QDBusListener7DBusKey8location',
      )

    @key.GET
    def _getKey(self) -> str:
      """
      Reads Qt's data member 'QString QDBusListener::DBusKey::key'.
      """
      #  reads the data member QString QDBusListener::DBusKey::key
      return self.uglySide.call('ritual_get_13QDBusListener7DBusKey3key')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @location.SET
    def _setLocation(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusListener::DBusKey::location'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('location', value, str)
      #  writes the data member QString QDBusListener::DBusKey::location
      self.uglySide.call(
          'ritual_set_13QDBusListener7DBusKey8location', value,
      )

    @key.SET
    def _setKey(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QDBusListener::DBusKey::key'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('key', value, str)
      #  writes the data member QString QDBusListener::DBusKey::key
      self.uglySide.call('ritual_set_13QDBusListener7DBusKey3key', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DBusKey:
      """
      Gives a new QDBusListener::DBusKey made by Qt's copy constructor: a C++
      QDBusListener::DBusKey of its own, which Python owns, holding what this
      one holds.
      """
      return QDBusListener.DBusKey(self)

    def __deepcopy__(self, memo: dict) -> DBusKey:
      """As '__copy__': C++ copies a QDBusListener::DBusKey whole."""
      return QDBusListener.DBusKey(self)

    @overload(THIS)
    def __lt__(self, other: QDBusListener.DBusKey) -> bool:
      """
      Calls Qt's 'bool QDBusListener::DBusKey::operator<(const DBusKey
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbuslistener-dbuskey.html#operator<

      Parameters
      ----------

      other : QDBusListener.DBusKey
        Passed on as a value: Qt reads the C++ QDBusListener::DBusKey, which
        stays Python's own.
      """
      #  bool QDBusListener::DBusKey::operator<(const DBusKey &other) const
      return self.uglySide.call(
          'ritual_ZNK13QDBusListener7DBusKeyltERKS0_', self._valueOf(other),
      )

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(str, str)
    def __init__(self, loc: str, k: str) -> None:
      """
      Notes what was given, for Qt's 'QDBusListener::DBusKey::DBusKey(const
      QString &loc, const QString &k)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbuslistener-dbuskey.html#DBusKey

      Parameters
      ----------

      loc : str
        Passed on as it is: a QString is made of it for the call.

      k : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QDBusListener::DBusKey::DBusKey(const QString &loc, const QString
      #      &k)
      self._noteCreation(QDBusListener.DBusKey, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN13QDBusListener7DBusKeyC1ERK7QStringS3_',
          loc, k,
      ))

    @overload(THIS)
    def __init__(self, other: QDBusListener.DBusKey) -> None:
      """
      Notes what was given, for Qt's 'QDBusListener::DBusKey::DBusKey(const
      QDBusListener::DBusKey &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbuslistener-dbuskey.html#DBusKey

      Parameters
      ----------

      other : QDBusListener.DBusKey
        Passed on as a value: Qt reads the C++ QDBusListener::DBusKey, which
        stays Python's own.
      """
      #  QDBusListener::DBusKey::DBusKey(const QDBusListener::DBusKey &other)
      self._noteCreation(QDBusListener.DBusKey, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN13QDBusListener7DBusKeyC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusListener'
  #  The signals Qt declares in QDBusListener, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('settingChanged',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDBusListener::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuslistener.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDBusListener::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QDBusListener10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(str, str)
  def findSignal(self, location: str, key: str) -> Optional[ChangeSignal]:
    """
    Calls Qt's 'std::optional<ChangeSignal> QDBusListener::findSignal(const
    QString &location, const QString &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuslistener.html#findSignal

    Parameters
    ----------

    location : str
      Passed on as it is: a QString is made of it for the call.

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[ChangeSignal]
      A new cute QDBusListener::ChangeSignal around the copy Qt gave back.
      Python owns it. None where Qt gave back none.
    """
    #  std::optional<ChangeSignal> QDBusListener::findSignal(const QString
    #      &location, const QString &key) const
    address = self.uglySide.call(
        'ritual_ZNK13QDBusListener10findSignalERK7QStringS2_', location, key,
    )
    if address is None:
      return None
    return QDBusListener.ChangeSignal._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QDBusListener::QDBusListener()': leans on 'vtable for
      QDBusListener', which Qt's source does not mark for use from outside Qt
      and has no code for that could be taken.
    - Qt's 'QDBusListener::QDBusListener(const QString &service, const
      QString &path, const QString &interface, const QString &signal)': leans
      on 'vtable for QDBusListener', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusListener.__init__' has no cute function yet. Qt's "
        "'QDBusListener::QDBusListener()': leans on 'vtable for "
        "QDBusListener', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken. Qt's "
        "'QDBusListener::QDBusListener(const QString &service, const "
        "QString &path, const QString &interface, const QString &signal)': "
        "leans on 'vtable for QDBusListener', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(str, str, QDBusVariant)
  def onSettingChanged(
      self,
      location: str,
      key: str,
      value: QDBusVariant,
  ) -> None:
    """
    Calls Qt's 'void QDBusListener::onSettingChanged(const QString &location,
    const QString &key, const QDBusVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbuslistener.html#onSettingChanged

    Parameters
    ----------

    location : str
      Passed on as it is: a QString is made of it for the call.

    key : str
      Passed on as it is: a QString is made of it for the call.

    value : QDBusVariant
      Passed on as a value: Qt reads the C++ QDBusVariant, which stays
      Python's own.
    """
    #  void QDBusListener::onSettingChanged(const QString &location, const
    #      QString &key, const QDBusVariant &value)
    self.uglySide.call(
        'ritual_ZN13QDBusListener16onSettingChangedERK7QStringS2_RK12QDBusV'
        'ariant',
        location, key, self._valueOf(value),
    )

  @overload(Provider, Setting, QVariant)
  def settingChanged(
      self,
      provider: Provider,
      setting: Setting,
      value: QVariant,
  ) -> None:
    """
    Calls Qt's 'void QDBusListener::settingChanged(QDBusListener::Provider
    provider, QDBusListener::Setting setting, const QVariant &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuslistener.html#settingChanged

    Parameters
    ----------

    provider : Provider
      Passed on as its number.

    setting : Setting
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QDBusListener::settingChanged(QDBusListener::Provider provider,
    #      QDBusListener::Setting setting, const QVariant &value)
    self.uglySide.call(
        'ritual_ZN13QDBusListener14settingChangedENS_8ProviderENS_7SettingE'
        'RK8QVariant',
        provider.value, setting.value, self._valueOf(value),
    )

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QDBusListener::init(const QString &service, const QString
    &path, const QString &interface, const QString &signal)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'lcQpaThemeDBus'.
    """
    raise NotImplementedError(
        "'QDBusListener.init' has no cute function yet. Qt's 'void "
        "QDBusListener::init(const QString &service, const QString &path, "
        "const QString &interface, const QString &signal)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'lcQpaThemeDBus'."
    )

  @staticmethod
  def loadJson(*__, **_) -> Never:
    """
    Qt's 'void QDBusListener::loadJson(const QString &fileName)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'lcQpaThemeDBus'.
    """
    raise NotImplementedError(
        "'QDBusListener.loadJson' has no cute function yet. Qt's 'void "
        "QDBusListener::loadJson(const QString &fileName)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'lcQpaThemeDBus'."
    )

  @staticmethod
  def populateSignalMap(*__, **_) -> Never:
    """
    Qt's 'void QDBusListener::populateSignalMap()': leans on
    'QDBusListener::loadJson(QString const&)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusListener.populateSignalMap' has no cute function yet. Qt's "
        "'void QDBusListener::populateSignalMap()': leans on "
        "'QDBusListener::loadJson(QString const&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def saveJson(*__, **_) -> Never:
    """
    Qt's 'void QDBusListener::saveJson(const QString &fileName) const': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'lcQpaThemeDBus'.
    """
    raise NotImplementedError(
        "'QDBusListener.saveJson' has no cute function yet. Qt's 'void "
        "QDBusListener::saveJson(const QString &fileName) const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'lcQpaThemeDBus'.")
