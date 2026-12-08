"""
QQuickDesignerCustomObjectData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickdesignercustomobjectdata_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickDesignerCustomObjectData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QObject, QVariant
  from ..QtQml import QQmlAnyBinding, QQmlContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QQmlContext = WAIT['QQmlContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickDesignerCustomObjectData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickDesignerCustomObjectData: a plain Python object
  standing in front of one C++ QQuickDesignerCustomObjectData.

  C++ hands a QQuickDesignerCustomObjectData around as a copy, so every C++
  QQuickDesignerCustomObjectData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickDesignerCustomObjectData that has a ritual and
  that Python can call so far, 9 names in all: 'populateResetHashes',
  'object', 'getResetValue', 'doResetProperty', 'hasValidResetBinding',
  'getResetBinding', 'hasBindingForProperty', 'setPropertyBinding',
  'keepBindingFromGettingDeleted'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickDesignerCustomObjectData that
  Python can read are attributes, 4 in all: 'm_object', 'm_resetValueHash',
  'm_resetBindingHash', 'm_hasBindingHash'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickDesignerCustomObjectData::~QQuickDesignerCustomObjectData()':
    the destructor: Python removes its C++ QQuickDesignerCustomObjectData by
    it, and has no other use for it.

  What has no ritual
  ------------------

  10 of the 21 functions Qt declares: 7 leans on
  'QQuickDesignerCustomObjectData; 3 Qt's library has no name for it, and its
  code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickDesignerCustomObjectData is created at the first use, not
    by 'QQuickDesignerCustomObjectData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickDesignerCustomObjectData back gives a copy the
    ritual made for Python, in a new cute QQuickDesignerCustomObjectData.
  - Each name of Qt's QQuickDesignerCustomObjectData that has no cute
    function yet, 'get', 'handleDestroyed', 'registerData', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickDesignerCustomObjectData'

  #  Qt's '~QQuickDesignerCustomObjectData()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickDesignerCustomObjectData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QQuickDesignerCustomObjectDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickDesignerCustomObjectData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_object = Field()
  m_resetValueHash = Field()
  m_resetBindingHash = Field()
  m_hasBindingHash = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_object.GET
  def _getM_object(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    QQuickDesignerCustomObjectData::m_object'.
    """
    #  reads the data member QObject *
    #      QQuickDesignerCustomObjectData::m_object
    address = self.uglySide.call(
        'ritual_get_30QQuickDesignerCustomObjectData8m_object',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_resetValueHash.GET
  def _getM_resetValueHash(self) -> QHash[QByteArray, QVariant]:
    """
    Reads Qt's data member 'QHash<QQuickDesignerSupport::PropertyName,
    QVariant> QQuickDesignerCustomObjectData::m_resetValueHash' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickDesignerCustomObjectData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHash<QQuickDesignerSupport::PropertyName,
    #      QVariant> QQuickDesignerCustomObjectData::m_resetValueHash
    address = self.uglySide.call(
        'ritual_get_30QQuickDesignerCustomObjectData16m_resetValueHash',
    )
    from ..QtCore import QVariant
    return QHash[QByteArray, QVariant]._cuteInside(address, self)

  @m_resetBindingHash.GET
  def _getM_resetBindingHash(self) -> QHash[QByteArray, QQmlAnyBinding]:
    """
    Reads Qt's data member 'QHash<QQuickDesignerSupport::PropertyName,
    QQmlAnyBinding> QQuickDesignerCustomObjectData::m_resetBindingHash' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickDesignerCustomObjectData. It keeps this
    object alive while it is held.
    """
    #  reads the data member QHash<QQuickDesignerSupport::PropertyName,
    #      QQmlAnyBinding> QQuickDesignerCustomObjectData::m_resetBindingHash
    address = self.uglySide.call(
        'ritual_get_30QQuickDesignerCustomObjectData18m_resetBindingHash',
    )
    from ..QtQml import QQmlAnyBinding
    return QHash[QByteArray, QQmlAnyBinding]._cuteInside(address, self)

  @m_hasBindingHash.GET
  def _getM_hasBindingHash(self) -> QHash[QByteArray, 'bool']:
    """
    Reads Qt's data member 'QHash<QQuickDesignerSupport::PropertyName, bool>
    QQuickDesignerCustomObjectData::m_hasBindingHash' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickDesignerCustomObjectData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<QQuickDesignerSupport::PropertyName, bool>
    #      QQuickDesignerCustomObjectData::m_hasBindingHash
    address = self.uglySide.call(
        'ritual_get_30QQuickDesignerCustomObjectData16m_hasBindingHash',
    )
    from ..QtCore import QByteArray
    return QHash[QByteArray, 'bool']._cuteInside(address, self)

  def object(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQuickDesignerCustomObjectData::object() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignercustomobjectdata.html#object

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickDesignerCustomObjectData::object() const
    address = self.uglySide.call(
        'ritual_ZNK30QQuickDesignerCustomObjectData6objectEv',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(QByteArray)
  def getResetValue(self, propertyName: QByteArray) -> QVariant:
    """
    Calls Qt's 'QVariant QQuickDesignerCustomObjectData::getResetValue(const
    QQuickDesignerSupport::PropertyName &propertyName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignercustomobjectdata.html#getResetValue

    Parameters
    ----------

    propertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQuickDesignerCustomObjectData::getResetValue(const
    #      QQuickDesignerSupport::PropertyName &propertyName) const
    address = self.uglySide.call(
        'ritual_ZNK30QQuickDesignerCustomObjectData13getResetValueERK10QByt'
        'eArray',
        self._valueOf(propertyName),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QByteArray)
  def hasValidResetBinding(self, propertyName: QByteArray) -> bool:
    """
    Calls Qt's 'bool
    QQuickDesignerCustomObjectData::hasValidResetBinding(const
    QQuickDesignerSupport::PropertyName &propertyName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignercustomobjectdata.html

    Parameters
    ----------

    propertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QQuickDesignerCustomObjectData::hasValidResetBinding(const
    #      QQuickDesignerSupport::PropertyName &propertyName) const
    return self.uglySide.call(
        'ritual_ZNK30QQuickDesignerCustomObjectData20hasValidResetBindingER'
        'K10QByteArray',
        self._valueOf(propertyName),
    )

  @overload(QByteArray)
  def getResetBinding(self, propertyName: QByteArray) -> QQmlAnyBinding:
    """
    Calls Qt's 'QQmlAnyBinding
    QQuickDesignerCustomObjectData::getResetBinding(const
    QQuickDesignerSupport::PropertyName &propertyName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignercustomobjectdata.html

    Parameters
    ----------

    propertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QQmlAnyBinding
      A new cute QQmlAnyBinding around the copy Qt gave back. Python owns it.
    """
    #  QQmlAnyBinding QQuickDesignerCustomObjectData::getResetBinding(const
    #      QQuickDesignerSupport::PropertyName &propertyName) const
    address = self.uglySide.call(
        'ritual_ZNK30QQuickDesignerCustomObjectData15getResetBindingERK10QB'
        'yteArray',
        self._valueOf(propertyName),
    )
    from ..QtQml import QQmlAnyBinding
    return QQmlAnyBinding._cuteOwning(address)

  @overload(QQmlContext, QByteArray)
  @overload(NoneType, QByteArray)
  def hasBindingForProperty(
      self,
      context: Optional[QQmlContext],
      propertyName: QByteArray,
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool
    QQuickDesignerCustomObjectData::hasBindingForProperty(QQmlContext
    *context, const QQuickDesignerSupport::PropertyName &propertyName, bool
    *hasChanged) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignercustomobjectdata.html

    Parameters
    ----------

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'hasChanged'.
    """
    #  bool QQuickDesignerCustomObjectData::hasBindingForProperty(QQmlContext
    #      *context, const QQuickDesignerSupport::PropertyName &propertyName,
    #      bool *hasChanged) const
    hasChanged = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK30QQuickDesignerCustomObjectData21hasBindingForPropertyE'
        'P11QQmlContextRK10QByteArrayPb',
        self._addressOf(context), self._valueOf(propertyName),
        ctypes.addressof(hasChanged),
    )
    return given, hasChanged.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_object.SET
  def _setM_object(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    QQuickDesignerCustomObjectData::m_object'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_object', value, QObject, NoneType)
    #  writes the data member QObject *
    #      QQuickDesignerCustomObjectData::m_object
    self.uglySide.call(
        'ritual_set_30QQuickDesignerCustomObjectData8m_object',
        self._addressOf(value, 'QObject'),
    )

  @m_resetValueHash.SET
  def _setM_resetValueHash(self, value: QHash[QByteArray, QVariant]) -> None:
    """
    Writes Qt's data member 'QHash<QQuickDesignerSupport::PropertyName,
    QVariant> QQuickDesignerCustomObjectData::m_resetValueHash'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, QVariant](value)
    if not isinstance(value, QHash[QByteArray, QVariant]):
      raise TypeException(
          'm_resetValueHash', value, QHash[QByteArray, QVariant])
    #  writes the data member QHash<QQuickDesignerSupport::PropertyName,
    #      QVariant> QQuickDesignerCustomObjectData::m_resetValueHash
    self.uglySide.call(
        'ritual_set_30QQuickDesignerCustomObjectData16m_resetValueHash',
        self._valueOf(value),
    )

  @m_resetBindingHash.SET
  def _setM_resetBindingHash(
      self,
      value: QHash[QByteArray, QQmlAnyBinding],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QQuickDesignerSupport::PropertyName,
    QQmlAnyBinding> QQuickDesignerCustomObjectData::m_resetBindingHash'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlAnyBinding
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, QQmlAnyBinding](value)
    if not isinstance(value, QHash[QByteArray, QQmlAnyBinding]):
      raise TypeException(
          'm_resetBindingHash', value, QHash[QByteArray, QQmlAnyBinding])
    #  writes the data member QHash<QQuickDesignerSupport::PropertyName,
    #      QQmlAnyBinding> QQuickDesignerCustomObjectData::m_resetBindingHash
    self.uglySide.call(
        'ritual_set_30QQuickDesignerCustomObjectData18m_resetBindingHash',
        self._valueOf(value),
    )

  @m_hasBindingHash.SET
  def _setM_hasBindingHash(self, value: QHash[QByteArray, 'bool']) -> None:
    """
    Writes Qt's data member 'QHash<QQuickDesignerSupport::PropertyName, bool>
    QQuickDesignerCustomObjectData::m_hasBindingHash'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, 'bool'](value)
    if not isinstance(value, QHash[QByteArray, 'bool']):
      raise TypeException(
          'm_hasBindingHash', value, QHash[QByteArray, 'bool'])
    #  writes the data member QHash<QQuickDesignerSupport::PropertyName,
    #      bool> QQuickDesignerCustomObjectData::m_hasBindingHash
    self.uglySide.call(
        'ritual_set_30QQuickDesignerCustomObjectData16m_hasBindingHash',
        self._valueOf(value),
    )

  @overload(QQmlContext, QByteArray, str)
  @overload(NoneType, QByteArray, str)
  def setPropertyBinding(
      self,
      context: Optional[QQmlContext],
      propertyName: QByteArray,
      expression: str,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDesignerCustomObjectData::setPropertyBinding(QQmlContext *context,
    const QQuickDesignerSupport::PropertyName &propertyName, const QString
    &expression)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignercustomobjectdata.html

    Parameters
    ----------

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    expression : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickDesignerCustomObjectData::setPropertyBinding(QQmlContext
    #      *context, const QQuickDesignerSupport::PropertyName &propertyName,
    #      const QString &expression)
    self.uglySide.call(
        'ritual_ZN30QQuickDesignerCustomObjectData18setPropertyBindingEP11Q'
        'QmlContextRK10QByteArrayRK7QString',
        self._addressOf(context), self._valueOf(propertyName), expression,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickDesignerCustomObjectData:
    """
    Gives a new QQuickDesignerCustomObjectData made by Qt's copy constructor:
    a C++ QQuickDesignerCustomObjectData of its own, which Python owns,
    holding what this one holds.
    """
    return QQuickDesignerCustomObjectData(self)

  def __deepcopy__(self, memo: dict) -> QQuickDesignerCustomObjectData:
    """As '__copy__': C++ copies a QQuickDesignerCustomObjectData whole."""
    return QQuickDesignerCustomObjectData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QQuickDesignerCustomObjectData) -> None:
    """
    Notes what was given, for Qt's
    'QQuickDesignerCustomObjectData::QQuickDesignerCustomObjectData(const
    QQuickDesignerCustomObjectData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignercustomobjectdata.html

    Parameters
    ----------

    other : QQuickDesignerCustomObjectData
      Passed on as a value: Qt reads the C++ QQuickDesignerCustomObjectData,
      which stays Python's own.
    """
    #  QQuickDesignerCustomObjectData::QQuickDesignerCustomObjectData(const
    #      QQuickDesignerCustomObjectData &other)
    self._noteCreation(
        QQuickDesignerCustomObjectData, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN30QQuickDesignerCustomObjectDataC1ERKS_',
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

  def populateResetHashes(self) -> None:
    """
    Calls Qt's 'void QQuickDesignerCustomObjectData::populateResetHashes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignercustomobjectdata.html
    """
    #  void QQuickDesignerCustomObjectData::populateResetHashes()
    self.uglySide.call(
        'ritual_ZN30QQuickDesignerCustomObjectData19populateResetHashesEv',
    )

  @overload(QQmlContext, QByteArray)
  @overload(NoneType, QByteArray)
  def doResetProperty(
      self,
      context: Optional[QQmlContext],
      propertyName: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDesignerCustomObjectData::doResetProperty(QQmlContext *context,
    const QQuickDesignerSupport::PropertyName &propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignercustomobjectdata.html

    Parameters
    ----------

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QQuickDesignerCustomObjectData::doResetProperty(QQmlContext
    #      *context, const QQuickDesignerSupport::PropertyName &propertyName)
    self.uglySide.call(
        'ritual_ZN30QQuickDesignerCustomObjectData15doResetPropertyEP11QQml'
        'ContextRK10QByteArray',
        self._addressOf(context), self._valueOf(propertyName),
    )

  @overload(QQmlContext, QByteArray)
  @overload(NoneType, QByteArray)
  def keepBindingFromGettingDeleted(
      self,
      context: Optional[QQmlContext],
      propertyName: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDesignerCustomObjectData::keepBindingFromGettingDeleted(QQmlContext
    *context, const QQuickDesignerSupport::PropertyName &propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignercustomobjectdata.html

    Parameters
    ----------

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QQuickDesignerCustomObjectData::keepBindingFromGettingDeleted(
    #      QQmlContext *context, const QQuickDesignerSupport::PropertyName
    #      &propertyName)
    self.uglySide.call(
        'ritual_ZN30QQuickDesignerCustomObjectData29keepBindingFromGettingD'
        'eletedEP11QQmlContextRK10QByteArray',
        self._addressOf(context), self._valueOf(propertyName),
    )

  @staticmethod
  def get(*__, **_) -> Never:
    """
    Qt's 'QQuickDesignerCustomObjectData
    *QQuickDesignerCustomObjectData::get(QObject *object)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 's_designerObjectToDataHash'.
    """
    raise NotImplementedError(
        "'QQuickDesignerCustomObjectData.get' has no cute function yet. "
        "Qt's 'QQuickDesignerCustomObjectData "
        "*QQuickDesignerCustomObjectData::get(QObject *object)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'s_designerObjectToDataHash'.")

  @staticmethod
  def handleDestroyed(*__, **_) -> Never:
    """
    Qt's 'void QQuickDesignerCustomObjectData::handleDestroyed()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    's_designerObjectToDataHash'.
    """
    raise NotImplementedError(
        "'QQuickDesignerCustomObjectData.handleDestroyed' has no cute "
        "function yet. Qt's 'void "
        "QQuickDesignerCustomObjectData::handleDestroyed()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'s_designerObjectToDataHash'.")

  @staticmethod
  def registerData(*__, **_) -> Never:
    """
    Qt's 'void QQuickDesignerCustomObjectData::registerData(QObject
    *object)': leans on
    'QQuickDesignerCustomObjectData::QQuickDesignerCustomObjectData(
    QObject*)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickDesignerCustomObjectData.registerData' has no cute function "
        "yet. Qt's 'void "
        "QQuickDesignerCustomObjectData::registerData(QObject *object)': "
        "leans on "
        "'QQuickDesignerCustomObjectData::QQuickDesignerCustomObjectData(QOb"
        "ject*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
