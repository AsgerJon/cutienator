"""
NeardHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNfc/6.12.0/QtNfc/private/neard_helper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means NeardHelper to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..QtCore import QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtDBus import QDBusObjectPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusObjectPath = WAIT['QDBusObjectPath']


class NeardHelper(QObject):
  """
  The cute side of Qt's NeardHelper: a plain Python object standing in front
  of one C++ NeardHelper.

  It is built on the cute 'QObject', as Qt's NeardHelper is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's NeardHelper that has a ritual and that Python can
  call so far, 6 names in all: 'metaObject', 'tagFound', 'tagRemoved',
  'recordFound', 'recordRemoved', 'interfacesRemoved'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's NeardHelper that Python can read are attributes, 1
  in all: 'm_dbusObjectManager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *NeardHelper::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int NeardHelper::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void NeardHelper::interfacesAdded(const QDBusObjectPath &a0,
    InterfaceList a1)': takes a type Python has no way to hand over yet.
  - Qt's 'writes the data member
    QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface *
    NeardHelper::m_dbusObjectManager': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  6 of the 15 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 not a gap;
  1 leans on 'NeardHelper.

  What to expect
  --------------

  - The C++ NeardHelper is created at the first use, not by
    'NeardHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ NeardHelper.
  - Qt tells when it has removed the C++ NeardHelper. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's NeardHelper that has no cute function yet, '__init__',
    'dbusObjectManager', 'instance', 'interfacesAdded', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'NeardHelper'
  #  The signals Qt declares in NeardHelper, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('tagFound', 'tagRemoved', 'recordFound', 'recordRemoved')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's NeardHelper, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_dbusObjectManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dbusObjectManager.GET
  def _getM_dbusObjectManager(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface *
    NeardHelper::m_dbusObjectManager'.
    """
    #  reads the data member
    #      QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface *
    #      NeardHelper::m_dbusObjectManager
    return self.uglySide.call(
        'ritual_get_11NeardHelper19m_dbusObjectManager',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *NeardHelper::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/neardhelper.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *NeardHelper::metaObject() const
    address = self.uglySide.call('ritual_ZNK11NeardHelper10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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
    Qt's 'NeardHelper::NeardHelper(QObject *parent)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: unknown type name 'OrgFreedesktopDBusObjectManagerInterface'; did
    you mean 'QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface'?.
    """
    raise NotImplementedError(
        "'NeardHelper.__init__' has no cute function yet. Qt's "
        "'NeardHelper::NeardHelper(QObject *parent)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name "
        "'OrgFreedesktopDBusObjectManagerInterface'; did you mean "
        "'QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface'?.")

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

  @overload(QDBusObjectPath)
  def tagFound(self, a0: QDBusObjectPath) -> None:
    """
    Calls Qt's 'void NeardHelper::tagFound(const QDBusObjectPath &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/neardhelper.html#tagFound

    Parameters
    ----------

    a0 : QDBusObjectPath
      Passed on as a value: Qt reads the C++ QDBusObjectPath, which stays
      Python's own.
    """
    #  void NeardHelper::tagFound(const QDBusObjectPath &a0)
    self.uglySide.call(
        'ritual_ZN11NeardHelper8tagFoundERK15QDBusObjectPath',
        self._valueOf(a0),
    )

  @overload(QDBusObjectPath)
  def tagRemoved(self, a0: QDBusObjectPath) -> None:
    """
    Calls Qt's 'void NeardHelper::tagRemoved(const QDBusObjectPath &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/neardhelper.html#tagRemoved

    Parameters
    ----------

    a0 : QDBusObjectPath
      Passed on as a value: Qt reads the C++ QDBusObjectPath, which stays
      Python's own.
    """
    #  void NeardHelper::tagRemoved(const QDBusObjectPath &a0)
    self.uglySide.call(
        'ritual_ZN11NeardHelper10tagRemovedERK15QDBusObjectPath',
        self._valueOf(a0),
    )

  @overload(QDBusObjectPath)
  def recordFound(self, a0: QDBusObjectPath) -> None:
    """
    Calls Qt's 'void NeardHelper::recordFound(const QDBusObjectPath &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/neardhelper.html#recordFound

    Parameters
    ----------

    a0 : QDBusObjectPath
      Passed on as a value: Qt reads the C++ QDBusObjectPath, which stays
      Python's own.
    """
    #  void NeardHelper::recordFound(const QDBusObjectPath &a0)
    self.uglySide.call(
        'ritual_ZN11NeardHelper11recordFoundERK15QDBusObjectPath',
        self._valueOf(a0),
    )

  @overload(QDBusObjectPath)
  def recordRemoved(self, a0: QDBusObjectPath) -> None:
    """
    Calls Qt's 'void NeardHelper::recordRemoved(const QDBusObjectPath &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/neardhelper.html#recordRemoved

    Parameters
    ----------

    a0 : QDBusObjectPath
      Passed on as a value: Qt reads the C++ QDBusObjectPath, which stays
      Python's own.
    """
    #  void NeardHelper::recordRemoved(const QDBusObjectPath &a0)
    self.uglySide.call(
        'ritual_ZN11NeardHelper13recordRemovedERK15QDBusObjectPath',
        self._valueOf(a0),
    )

  @overload(QDBusObjectPath, QStringList)
  def interfacesRemoved(
      self,
      path: QDBusObjectPath,
      list: QStringList,
  ) -> None:
    """
    Calls Qt's 'void NeardHelper::interfacesRemoved(const QDBusObjectPath
    &a0, const QStringList &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/neardhelper.html#interfacesRemoved

    Parameters
    ----------

    path : QDBusObjectPath
      Passed on as a value: Qt reads the C++ QDBusObjectPath, which stays
      Python's own.

    list : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void NeardHelper::interfacesRemoved(const QDBusObjectPath &a0, const
    #      QStringList &a1)
    self.uglySide.call(
        'ritual_ZN11NeardHelper17interfacesRemovedERK15QDBusObjectPathRK5QL'
        'istI7QStringE',
        self._valueOf(path), self._valueOf(list),
    )

  @staticmethod
  def dbusObjectManager(*__, **_) -> Never:
    """
    Qt's 'QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface
    *NeardHelper::dbusObjectManager()': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: unknown
    type name 'OrgFreedesktopDBusObjectManagerInterface'; did you mean
    'QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface'?.
    """
    raise NotImplementedError(
        "'NeardHelper.dbusObjectManager' has no cute function yet. Qt's "
        "'QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface "
        "*NeardHelper::dbusObjectManager()': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: unknown type name "
        "'OrgFreedesktopDBusObjectManagerInterface'; did you mean "
        "'QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface'?.")

  @staticmethod
  def instance(*__, **_) -> Never:
    """
    Qt's 'NeardHelper *NeardHelper::instance()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'neardHelper'; did you mean 'NeardHelper'?.
    """
    raise NotImplementedError(
        "'NeardHelper.instance' has no cute function yet. Qt's 'NeardHelper "
        "*NeardHelper::instance()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'neardHelper'; did you mean "
        "'NeardHelper'?.")

  @staticmethod
  def interfacesAdded(*__, **_) -> Never:
    """
    Qt's 'void NeardHelper::interfacesAdded(const QDBusObjectPath &a0,
    InterfaceList a1)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'NeardHelper.interfacesAdded' has no cute function yet. Qt's 'void "
        "NeardHelper::interfacesAdded(const QDBusObjectPath &a0, "
        "InterfaceList a1)': takes a type Python has no way to hand over "
        "yet.")
