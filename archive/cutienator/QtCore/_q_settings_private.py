"""
QSettingsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsettings_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSettingsPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QList, QObjectPrivate, QSettings, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QByteArrayView, QSettingsGroup, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QSettingsGroup = WAIT['QSettingsGroup']
  QVariant = WAIT['QVariant']


class QSettingsPrivate(QObjectPrivate):
  """
  The cute side of Qt's QSettingsPrivate: a plain Python object standing in
  front of one C++ QSettingsPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QSettingsPrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSettingsPrivate that has a ritual and that Python
  can call so far, 21 names in all: 'q_func', 'remove', 'set', 'get',
  'children', 'clear', 'sync', 'flush', 'isWritable', 'fileName',
  'beginGroupOrArray', 'setStatus', 'requestUpdate', 'update',
  'processChild', 'variantListToStringList', 'stringListToVariantList',
  'variantToString', 'stringToVariant', 'iniUnescapedKey', 'splitArgs'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QSettingsPrivate that Python can
  read are attributes, 9 in all: 'format', 'scope', 'organizationName',
  'applicationName', 'groupPrefix', 'fallbacks', 'pendingChanges',
  'atomicSyncOnly', 'status'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSettings *QSettingsPrivate::q_func() const': takes in Python
    what 'QSettings *QSettingsPrivate::q_func()' takes.
  - Qt's 'QSettingsPrivate::~QSettingsPrivate()': the destructor: Python
    never removes a C++ QSettingsPrivate.

  What has no ritual
  ------------------

  11 of the 34 functions Qt declares: 4 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 3 leans on
  'QSettingsPrivate; 2 the class is abstract, so C++ cannot make one, and the
  Cute++ class does not fill in every function it leaves open; 2 cannot be
  called and cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QSettingsPrivate is created at the first use, not by
    'QSettingsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSettingsPrivate.
  - Each name of Qt's QSettingsPrivate that has no cute function yet,
    '__init__', 'actualKey', 'create', 'iniEscapedKey', 'iniEscapedString',
    'iniEscapedStringList', 'iniUnescapedStringList', 'normalizedKey',
    'value', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QSettingsPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ChildSpec(CuteNum):
    """
    The enum 'QSettingsPrivate::ChildSpec' of Qt, with the 3 names Qt gives
    in it.
    """

    AllKeys = Kee[int](0)
    ChildKeys = Kee[int](1)
    ChildGroups = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str, ChildSpec, QStringList)
  def processChild(
      key: str,
      spec: ChildSpec,
      result: QStringList,
  ) -> QStringList:
    """
    Calls Qt's 'void QSettingsPrivate::processChild(QStringView key,
    ChildSpec spec, QStringList &result)'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#processChild

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    spec : ChildSpec
      Passed on as its number.

    result : QStringList
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QStringList
      What Qt left in 'result', in that order.
    """
    #  void QSettingsPrivate::processChild(QStringView key, ChildSpec spec,
    #      QStringList &result)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QSettingsPrivate12processChildE11QStringViewNS_9ChildSp'
        'ecER5QListI7QStringE',
        key, spec.value, CuteMixin._valueOf(result),
    )
    return result

  @staticmethod
  @overload(QList[QVariant])
  def variantListToStringList(l: QList[QVariant]) -> QStringList:
    """
    Calls Qt's 'QStringList QSettingsPrivate::variantListToStringList(const
    QVariantList &l)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsettingsprivate.html#variantListToStringList

    Parameters
    ----------

    l : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QSettingsPrivate::variantListToStringList(const
    #      QVariantList &l)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QSettingsPrivate23variantListToStringListERK5QListI8QVa'
        'riantE',
        CuteMixin._valueOf(l),
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(QStringList)
  def stringListToVariantList(l: QStringList) -> QVariant:
    """
    Calls Qt's 'QVariant QSettingsPrivate::stringListToVariantList(const
    QStringList &l)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsettingsprivate.html#stringListToVariantList

    Parameters
    ----------

    l : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QSettingsPrivate::stringListToVariantList(const QStringList
    #      &l)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QSettingsPrivate23stringListToVariantListERK5QListI7QSt'
        'ringE',
        CuteMixin._valueOf(l),
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  @staticmethod
  @overload(QVariant)
  def variantToString(v: QVariant) -> str:
    """
    Calls Qt's 'QString QSettingsPrivate::variantToString(const QVariant
    &v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsettingsprivate.html#variantToString

    Parameters
    ----------

    v : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSettingsPrivate::variantToString(const QVariant &v)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QSettingsPrivate15variantToStringERK8QVariant',
        CuteMixin._valueOf(v),
    )

  @staticmethod
  @overload(str)
  def stringToVariant(s: str) -> QVariant:
    """
    Calls Qt's 'QVariant QSettingsPrivate::stringToVariant(const QString
    &s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsettingsprivate.html#stringToVariant

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QSettingsPrivate::stringToVariant(const QString &s)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QSettingsPrivate15stringToVariantERK7QString',
        s,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  @staticmethod
  @overload(QByteArrayView, str)
  def iniUnescapedKey(key: QByteArrayView, result: str) -> Tuple[bool, str]:
    """
    Calls Qt's 'bool QSettingsPrivate::iniUnescapedKey(QByteArrayView key,
    QString &result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsettingsprivate.html#iniUnescapedKey

    Parameters
    ----------

    key : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    result : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    Tuple[bool, str]
      What Qt gave back. Then what Qt left in 'result'.
    """
    #  bool QSettingsPrivate::iniUnescapedKey(QByteArrayView key, QString
    #      &result)
    result = Rituals.holdText(result)
    given = Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QSettingsPrivate15iniUnescapedKeyE14QByteArrayViewR7QSt'
        'ring',
        CuteMixin._valueOf(key), result,
    )
    return given, Rituals.releaseText(result)

  @staticmethod
  @overload(str, int)
  def splitArgs(s: str, idx: int) -> QStringList:
    """
    Calls Qt's 'QStringList QSettingsPrivate::splitArgs(const QString &s,
    qsizetype idx)'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#splitArgs

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    idx : int
      Passed on as it is.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QSettingsPrivate::splitArgs(const QString &s, qsizetype
    #      idx)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN16QSettingsPrivate9splitArgsERK7QStringx',
        s, idx,
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSettingsPrivate'

  #  A C++ QSettingsPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSettingsPrivate'

  #  The functions Qt calls itself that QSettingsPrivate is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'get': (
          'std::optional<QVariant> QSettingsPrivate::get(const QString &) '
          'const',
      ),
  }

  #  The functions Qt calls itself that QSettingsPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'remove': (
          ('_ZN16QSettingsPrivate6removeERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'set': (
          ('_ZN16QSettingsPrivate3setERK7QStringRK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'children': (
          ('_ZNK16QSettingsPrivate8childrenERK7QStringNS_9ChildSpecE',
           ('address', 'list', 'QList|text'),
           (
               ('address', 'text', ''),
               ('int', 'enum', 'QtCore:QSettingsPrivate.ChildSpec'),
           )),
      ),
      'clear': (
          ('_ZN16QSettingsPrivate5clearEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'sync': (
          ('_ZN16QSettingsPrivate4syncEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'flush': (
          ('_ZN16QSettingsPrivate5flushEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'isWritable': (
          ('_ZNK16QSettingsPrivate10isWritableEv',
           ('bool', 'number', ''),
           ()),
      ),
      'fileName': (
          ('_ZNK16QSettingsPrivate8fileNameEv',
           ('address', 'text', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSettingsPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  format = Field()
  scope = Field()
  organizationName = Field()
  applicationName = Field()
  groupPrefix = Field()
  fallbacks = Field()
  pendingChanges = Field()
  atomicSyncOnly = Field()
  status = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.GET
  def _getFormat(self) -> QSettings.Format:
    """
    Reads Qt's data member 'QSettings::Format QSettingsPrivate::format'.
    """
    #  reads the data member QSettings::Format QSettingsPrivate::format
    return QSettings.Format(self.uglySide.call(
        'ritual_get_16QSettingsPrivate6format',
    ))

  @scope.GET
  def _getScope(self) -> QSettings.Scope:
    """
    Reads Qt's data member 'QSettings::Scope QSettingsPrivate::scope'.
    """
    #  reads the data member QSettings::Scope QSettingsPrivate::scope
    return QSettings.Scope(self.uglySide.call(
        'ritual_get_16QSettingsPrivate5scope',
    ))

  @organizationName.GET
  def _getOrganizationName(self) -> str:
    """
    Reads Qt's data member 'QString QSettingsPrivate::organizationName'.
    """
    #  reads the data member QString QSettingsPrivate::organizationName
    return self.uglySide.call(
        'ritual_get_16QSettingsPrivate16organizationName',
    )

  @applicationName.GET
  def _getApplicationName(self) -> str:
    """
    Reads Qt's data member 'QString QSettingsPrivate::applicationName'.
    """
    #  reads the data member QString QSettingsPrivate::applicationName
    return self.uglySide.call(
        'ritual_get_16QSettingsPrivate15applicationName',
    )

  @groupPrefix.GET
  def _getGroupPrefix(self) -> str:
    """
    Reads Qt's data member 'QString QSettingsPrivate::groupPrefix'.
    """
    #  reads the data member QString QSettingsPrivate::groupPrefix
    return self.uglySide.call('ritual_get_16QSettingsPrivate11groupPrefix')

  @fallbacks.GET
  def _getFallbacks(self) -> bool:
    """
    Reads Qt's data member 'bool QSettingsPrivate::fallbacks'.
    """
    #  reads the data member bool QSettingsPrivate::fallbacks
    return self.uglySide.call('ritual_get_16QSettingsPrivate9fallbacks')

  @pendingChanges.GET
  def _getPendingChanges(self) -> bool:
    """
    Reads Qt's data member 'bool QSettingsPrivate::pendingChanges'.
    """
    #  reads the data member bool QSettingsPrivate::pendingChanges
    return self.uglySide.call(
        'ritual_get_16QSettingsPrivate14pendingChanges',
    )

  @atomicSyncOnly.GET
  def _getAtomicSyncOnly(self) -> bool:
    """
    Reads Qt's data member 'bool QSettingsPrivate::atomicSyncOnly'.
    """
    #  reads the data member bool QSettingsPrivate::atomicSyncOnly
    return self.uglySide.call(
        'ritual_get_16QSettingsPrivate14atomicSyncOnly',
    )

  @status.GET
  def _getStatus(self) -> QSettings.Status:
    """
    Reads Qt's data member 'QSettings::Status QSettingsPrivate::status'.
    """
    #  reads the data member QSettings::Status QSettingsPrivate::status
    return QSettings.Status(self.uglySide.call(
        'ritual_get_16QSettingsPrivate6status',
    ))

  @overload(str)
  def get(self, key: str) -> Optional[QVariant]:
    """
    Calls Qt's 'std::optional<QVariant> QSettingsPrivate::get(const QString
    &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#get

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QVariant]
      A new cute QVariant around the copy Qt gave back. Python owns it. None
      where Qt gave back none.
    """
    #  std::optional<QVariant> QSettingsPrivate::get(const QString &key)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QSettingsPrivate3getERK7QString', key,
    )
    if address is None:
      return None
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(str, ChildSpec)
  @abstract
  def children(self, prefix: str, spec: ChildSpec) -> QStringList:
    """
    Qt's 'QStringList QSettingsPrivate::children(const QString &prefix,
    ChildSpec spec) const', an abstract method: a class built on
    QSettingsPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#children

    Parameters
    ----------

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    spec : ChildSpec
      Passed on as its number.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def isWritable(self) -> bool:
    """
    Qt's 'bool QSettingsPrivate::isWritable() const', an abstract method: a
    class built on QSettingsPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#isWritable
    """

  @abstract
  def fileName(self) -> str:
    """
    Qt's 'QString QSettingsPrivate::fileName() const', an abstract method: a
    class built on QSettingsPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.SET
  def _setFormat(self, value: QSettings.Format) -> None:
    """
    Writes Qt's data member 'QSettings::Format QSettingsPrivate::format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSettings.Format):
      raise TypeException('format', value, QSettings.Format)
    #  writes the data member QSettings::Format QSettingsPrivate::format
    self.uglySide.call('ritual_set_16QSettingsPrivate6format', value.value)

  @scope.SET
  def _setScope(self, value: QSettings.Scope) -> None:
    """
    Writes Qt's data member 'QSettings::Scope QSettingsPrivate::scope'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSettings.Scope):
      raise TypeException('scope', value, QSettings.Scope)
    #  writes the data member QSettings::Scope QSettingsPrivate::scope
    self.uglySide.call('ritual_set_16QSettingsPrivate5scope', value.value)

  @organizationName.SET
  def _setOrganizationName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSettingsPrivate::organizationName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('organizationName', value, str)
    #  writes the data member QString QSettingsPrivate::organizationName
    self.uglySide.call(
        'ritual_set_16QSettingsPrivate16organizationName', value,
    )

  @applicationName.SET
  def _setApplicationName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSettingsPrivate::applicationName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('applicationName', value, str)
    #  writes the data member QString QSettingsPrivate::applicationName
    self.uglySide.call(
        'ritual_set_16QSettingsPrivate15applicationName', value,
    )

  @groupPrefix.SET
  def _setGroupPrefix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSettingsPrivate::groupPrefix'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('groupPrefix', value, str)
    #  writes the data member QString QSettingsPrivate::groupPrefix
    self.uglySide.call('ritual_set_16QSettingsPrivate11groupPrefix', value)

  @fallbacks.SET
  def _setFallbacks(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSettingsPrivate::fallbacks'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fallbacks', value, bool)
    #  writes the data member bool QSettingsPrivate::fallbacks
    self.uglySide.call('ritual_set_16QSettingsPrivate9fallbacks', value)

  @pendingChanges.SET
  def _setPendingChanges(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSettingsPrivate::pendingChanges'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pendingChanges', value, bool)
    #  writes the data member bool QSettingsPrivate::pendingChanges
    self.uglySide.call(
        'ritual_set_16QSettingsPrivate14pendingChanges', value,
    )

  @atomicSyncOnly.SET
  def _setAtomicSyncOnly(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSettingsPrivate::atomicSyncOnly'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('atomicSyncOnly', value, bool)
    #  writes the data member bool QSettingsPrivate::atomicSyncOnly
    self.uglySide.call(
        'ritual_set_16QSettingsPrivate14atomicSyncOnly', value,
    )

  @status.SET
  def _setStatus(self, value: QSettings.Status) -> None:
    """
    Writes Qt's data member 'QSettings::Status QSettingsPrivate::status'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSettings.Status):
      raise TypeException('status', value, QSettings.Status)
    #  writes the data member QSettings::Status QSettingsPrivate::status
    self.uglySide.call('ritual_set_16QSettingsPrivate6status', value.value)

  @overload(QSettings.Status)
  def setStatus(self, status: QSettings.Status) -> None:
    """
    Calls Qt's 'void QSettingsPrivate::setStatus(QSettings::Status status)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#setStatus

    Parameters
    ----------

    status : QSettings.Status
      Passed on as its number.
    """
    #  void QSettingsPrivate::setStatus(QSettings::Status status) const
    self.uglySide.call(
        'ritual_ZNK16QSettingsPrivate9setStatusEN9QSettings6StatusE',
        status.value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QSettingsPrivate::QSettingsPrivate(QSettings::Format format)':
      the class is abstract, so C++ cannot make one, and the Cute++ class
      does not fill in every function it leaves open.
    - Qt's 'QSettingsPrivate::QSettingsPrivate(QSettings::Format format,
      QSettings::Scope scope, const QString &organization, const QString
      &application)': the class is abstract, so C++ cannot make one, and the
      Cute++ class does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QSettingsPrivate.__init__' has no cute function yet. Qt's "
        "'QSettingsPrivate::QSettingsPrivate(QSettings::Format format)': "
        "the class is abstract, so C++ cannot make one, and the Cute++ "
        "class does not fill in every function it leaves open. Qt's "
        "'QSettingsPrivate::QSettingsPrivate(QSettings::Format format, "
        "QSettings::Scope scope, const QString &organization, const QString "
        "&application)': the class is abstract, so C++ cannot make one, and "
        "the Cute++ class does not fill in every function it leaves open.")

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

  def q_func(self) -> Optional[QSettings]:
    """
    Calls Qt's 'QSettings *QSettingsPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#q_func

    Returns
    -------

    Optional[QSettings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSettings *QSettingsPrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QSettingsPrivate6q_funcEv')
    return QSettings._cuteAt(address)

  @overload(str)
  @abstract
  def remove(self, key: str) -> None:
    """
    Qt's 'void QSettingsPrivate::remove(const QString &key)', an abstract
    method: a class built on QSettingsPrivate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#remove

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str, QVariant)
  @abstract
  def set(self, key: str, value: QVariant) -> None:
    """
    Qt's 'void QSettingsPrivate::set(const QString &key, const QVariant
    &value)', an abstract method: a class built on QSettingsPrivate writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#set

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """

  @abstract
  def clear(self) -> None:
    """
    Qt's 'void QSettingsPrivate::clear()', an abstract method: a class built
    on QSettingsPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#clear
    """

  @abstract
  def sync(self) -> None:
    """
    Qt's 'void QSettingsPrivate::sync()', an abstract method: a class built
    on QSettingsPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#sync
    """

  @abstract
  def flush(self) -> None:
    """
    Qt's 'void QSettingsPrivate::flush()', an abstract method: a class built
    on QSettingsPrivate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#flush
    """

  @overload(QSettingsGroup)
  def beginGroupOrArray(self, group: QSettingsGroup) -> None:
    """
    Calls Qt's 'void QSettingsPrivate::beginGroupOrArray(const QSettingsGroup
    &group)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsettingsprivate.html#beginGroupOrArray

    Parameters
    ----------

    group : QSettingsGroup
      Passed on as a value: Qt reads the C++ QSettingsGroup, which stays
      Python's own.
    """
    #  void QSettingsPrivate::beginGroupOrArray(const QSettingsGroup &group)
    self.uglySide.call(
        'ritual_ZN16QSettingsPrivate17beginGroupOrArrayERK14QSettingsGroup',
        self._valueOf(group),
    )

  def requestUpdate(self) -> None:
    """
    Calls Qt's 'void QSettingsPrivate::requestUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsettingsprivate.html#requestUpdate
    """
    #  void QSettingsPrivate::requestUpdate()
    self.uglySide.call('ritual_ZN16QSettingsPrivate13requestUpdateEv')

  def update(self) -> None:
    """
    Calls Qt's 'void QSettingsPrivate::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qsettingsprivate.html#update
    """
    #  void QSettingsPrivate::update()
    self.uglySide.call('ritual_ZN16QSettingsPrivate6updateEv')

  @staticmethod
  def actualKey(*__, **_) -> Never:
    """
    Qt's 'QString QSettingsPrivate::actualKey(QAnyStringView key) const':
    leans on 'QSettingsPrivate::normalizedKey(QAnyStringView)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QSettingsPrivate.actualKey' has no cute function yet. Qt's "
        "'QString QSettingsPrivate::actualKey(QAnyStringView key) const': "
        "leans on 'QSettingsPrivate::normalizedKey(QAnyStringView)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def create(*__, **_) -> Never:
    """
    - Qt's 'QSettingsPrivate *QSettingsPrivate::create(QSettings::Format
      format, QSettings::Scope scope, const QString &organization, const
      QString &application)': cannot be called and cannot be called through
      the meta-object and cannot be copied: no header file has its code, Qt's
      source does not mark it or its class for use from outside Qt or writes
      it 'inline' or nowhere, and it is no signal, slot or invokable function
      giving back nothing, of a class built on QObject, and Qt's source has
      no code for it that could be told from the rest.
    - Qt's 'QSettingsPrivate *QSettingsPrivate::create(const QString
      &fileName, QSettings::Format format)': cannot be called and cannot be
      called through the meta-object and cannot be copied: no header file has
      its code, Qt's source does not mark it or its class for use from
      outside Qt or writes it 'inline' or nowhere, and it is no signal, slot
      or invokable function giving back nothing, of a class built on QObject,
      and Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSettingsPrivate.create' has no cute function yet. Qt's "
        "'QSettingsPrivate *QSettingsPrivate::create(QSettings::Format "
        "format, QSettings::Scope scope, const QString &organization, const "
        "QString &application)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest. Qt's 'QSettingsPrivate "
        "*QSettingsPrivate::create(const QString &fileName, "
        "QSettings::Format format)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def iniEscapedKey(*__, **_) -> Never:
    """
    Qt's 'void QSettingsPrivate::iniEscapedKey(const QString &key, QByteArray
    &result)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'isAsciiLetterOrNumber'; did you mean
    'QtMiscUtils::isAsciiLetterOrNumber'?.
    """
    raise NotImplementedError(
        "'QSettingsPrivate.iniEscapedKey' has no cute function yet. Qt's "
        "'void QSettingsPrivate::iniEscapedKey(const QString &key, "
        "QByteArray &result)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'isAsciiLetterOrNumber'; did you mean "
        "'QtMiscUtils::isAsciiLetterOrNumber'?.")

  @staticmethod
  def iniEscapedString(*__, **_) -> Never:
    """
    Qt's 'void QSettingsPrivate::iniEscapedString(const QString &str,
    QByteArray &result)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'isHexDigit'; did you mean 'QtMiscUtils::isHexDigit'?.
    """
    raise NotImplementedError(
        "'QSettingsPrivate.iniEscapedString' has no cute function yet. Qt's "
        "'void QSettingsPrivate::iniEscapedString(const QString &str, "
        "QByteArray &result)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'isHexDigit'; did you mean "
        "'QtMiscUtils::isHexDigit'?.")

  @staticmethod
  def iniEscapedStringList(*__, **_) -> Never:
    """
    Qt's 'void QSettingsPrivate::iniEscapedStringList(const QStringList
    &strs, QByteArray &result)': leans on
    'QSettingsPrivate::iniEscapedString(QString const&, QByteArray&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QSettingsPrivate.iniEscapedStringList' has no cute function yet. "
        "Qt's 'void QSettingsPrivate::iniEscapedStringList(const "
        "QStringList &strs, QByteArray &result)': leans on "
        "'QSettingsPrivate::iniEscapedString(QString const&, QByteArray&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def iniUnescapedStringList(*__, **_) -> Never:
    """
    Qt's 'bool QSettingsPrivate::iniUnescapedStringList(QByteArrayView str,
    QString &stringResult, QStringList &stringListResult)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'isHexDigit'; did you mean
    'QtMiscUtils::isHexDigit'?.
    """
    raise NotImplementedError(
        "'QSettingsPrivate.iniUnescapedStringList' has no cute function "
        "yet. Qt's 'bool "
        "QSettingsPrivate::iniUnescapedStringList(QByteArrayView str, "
        "QString &stringResult, QStringList &stringListResult)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'isHexDigit'; did you mean 'QtMiscUtils::isHexDigit'?.")

  @staticmethod
  def normalizedKey(*__, **_) -> Never:
    """
    Qt's 'QString QSettingsPrivate::normalizedKey(QAnyStringView key)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: no matching function for call to 'write'.
    """
    raise NotImplementedError(
        "'QSettingsPrivate.normalizedKey' has no cute function yet. Qt's "
        "'QString QSettingsPrivate::normalizedKey(QAnyStringView key)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: no matching function for call to "
        "'write'.")

  @staticmethod
  def value(*__, **_) -> Never:
    """
    Qt's 'QVariant QSettingsPrivate::value(QAnyStringView key, const QVariant
    *defaultValue) const': leans on
    'QSettingsPrivate::normalizedKey(QAnyStringView)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSettingsPrivate.value' has no cute function yet. Qt's 'QVariant "
        "QSettingsPrivate::value(QAnyStringView key, const QVariant "
        "*defaultValue) const': leans on "
        "'QSettingsPrivate::normalizedKey(QAnyStringView)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
