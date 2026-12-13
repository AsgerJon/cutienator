"""
QRemoteObjectAbstractPersistedStore binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qremoteobjectnode.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRemoteObjectAbstractPersistedStore(QObject):
  """
  The cute side of Qt's QRemoteObjectAbstractPersistedStore: a plain Python
  object standing in front of one C++ QRemoteObjectAbstractPersistedStore.

  It is built on the cute 'QObject', as Qt's
  QRemoteObjectAbstractPersistedStore is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QRemoteObjectAbstractPersistedStore that has a
  ritual and that Python can call so far, 4 names in all: 'metaObject', 'tr',
  'saveProperties', 'restoreProperties'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QRemoteObjectAbstractPersistedStore::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QRemoteObjectAbstractPersistedStore::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QRemoteObjectAbstractPersistedStore::
    ~QRemoteObjectAbstractPersistedStore()': the destructor: Python never
    removes a C++ QRemoteObjectAbstractPersistedStore.

  What has no ritual
  ------------------

  5 of the 13 functions Qt declares: 5 not a gap.

  What to expect
  --------------

  - The C++ QRemoteObjectAbstractPersistedStore is created by
    'QRemoteObjectAbstractPersistedStore(...)' at once, as Qt watches it from
    then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectAbstractPersistedStore.
  - Qt tells when it has removed the C++ QRemoteObjectAbstractPersistedStore.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QRemoteObjectAbstractPersistedStore::tr(const char
    *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectabstractpersistedstore.html#tr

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
    #  QString QRemoteObjectAbstractPersistedStore::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN35QRemoteObjectAbstractPersistedStore2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectAbstractPersistedStore'

  #  What C++ makes a QRemoteObjectAbstractPersistedStore of, unasked, where
  #  a QRemoteObjectAbstractPersistedStore is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QRemoteObjectAbstractPersistedStore is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QRemoteObjectAbstractPersistedStore Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRemoteObjectAbstractPersistedStore'

  #  The functions Qt calls itself that QRemoteObjectAbstractPersistedStore
  #  is the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'saveProperties': (
          ('_ZN35QRemoteObjectAbstractPersistedStore14savePropertiesERK7QSt'
           'ringRK10QByteArrayRK5QListI8QVariantE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'list', 'QList|QtCore:QVariant'),
           )),
      ),
      'restoreProperties': (
          ('_ZN35QRemoteObjectAbstractPersistedStore17restorePropertiesERK7'
           'QStringRK10QByteArray',
           ('address', 'list', 'QList|QtCore:QVariant'),
           (
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QRemoteObjectAbstractPersistedStore::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectabstractpersistedstore.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QRemoteObjectAbstractPersistedStore::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK35QRemoteObjectAbstractPersistedStore10metaObjectEv',
    )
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QRemoteObjectAbstractPersistedStore::
    QRemoteObjectAbstractPersistedStore(QObject *parent)' at once: Qt watches
    the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectabstractpersistedstore.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QRemoteObjectAbstractPersistedStore::
    #      QRemoteObjectAbstractPersistedStore(QObject *parent)
    self._noteCreation(
        QRemoteObjectAbstractPersistedStore, lambda: Rituals.callFrom(
            'QtRemoteObjects',
            'ritual_ZN35QRemoteObjectAbstractPersistedStoreC1EP7QObject',
            self._addressOf(parent),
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

  @overload(str, QByteArray, QList[QVariant])
  @AbstractCute
  def saveProperties(
      self,
      repName: str,
      repSig: QByteArray,
      values: QList[QVariant],
  ) -> None:
    """
    Qt's 'void QRemoteObjectAbstractPersistedStore::saveProperties(const
    QString &repName, const QByteArray &repSig, const QVariantList &values)',
    an abstract method: a class built on QRemoteObjectAbstractPersistedStore
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectabstractpersistedstore.html

    Parameters
    ----------

    repName : str
      Passed on as it is: a QString is made of it for the call.

    repSig : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    values : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QRemoteObjectAbstractPersistedStore, as
      'super().saveProperties(repName, repSig, values)': Qt has no
      'saveProperties' of its own to run.
    """
    #  void QRemoteObjectAbstractPersistedStore::saveProperties(const QString
    #      &repName, const QByteArray &repSig, const QVariantList &values)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QRemoteObjectAbstractPersistedStore has no
      'saveProperties' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN35QRemoteObjectAbstractPersistedStore14savePropertiesERK7'
        'QStringRK10QByteArrayRK5QListI8QVariantE',
        repName, self._valueOf(repSig), self._valueOf(values),
    )

  @overload(str, QByteArray)
  @AbstractCute
  def restoreProperties(
      self,
      repName: str,
      repSig: QByteArray,
  ) -> QList[QVariant]:
    """
    Qt's 'QVariantList
    QRemoteObjectAbstractPersistedStore::restoreProperties(const QString
    &repName, const QByteArray &repSig)', an abstract method: a class built
    on QRemoteObjectAbstractPersistedStore writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectabstractpersistedstore.html

    Parameters
    ----------

    repName : str
      Passed on as it is: a QString is made of it for the call.

    repSig : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QRemoteObjectAbstractPersistedStore, as
      'super().restoreProperties(repName, repSig)': Qt has no
      'restoreProperties' of its own to run.
    """
    #  QVariantList
    #      QRemoteObjectAbstractPersistedStore::restoreProperties(const
    #      QString &repName, const QByteArray &repSig)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QRemoteObjectAbstractPersistedStore has no
      'restoreProperties' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN35QRemoteObjectAbstractPersistedStore17restorePropertiesE'
        'RK7QStringRK10QByteArray',
        repName, self._valueOf(repSig),
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteOwning(address)
