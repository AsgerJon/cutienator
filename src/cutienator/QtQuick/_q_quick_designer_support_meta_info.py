"""
QQuickDesignerSupportMetaInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickdesignersupportmetainfo_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickDesignerSupportMetaInfo to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickDesignerSupportMetaInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickDesignerSupportMetaInfo: a plain Python object
  standing in front of one C++ QQuickDesignerSupportMetaInfo.

  C++ hands a QQuickDesignerSupportMetaInfo around as a copy, so every C++
  QQuickDesignerSupportMetaInfo behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickDesignerSupportMetaInfo that has a ritual and
  that Python can call so far, 3 names in all: 'isSubclassOf',
  'registerNotifyPropertyChangeCallBack', 'registerMockupObject'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickDesignerSupportMetaInfo::~QQuickDesignerSupportMetaInfo()':
    the destructor: Python removes its C++ QQuickDesignerSupportMetaInfo by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickDesignerSupportMetaInfo is created at the first use, not by
    'QQuickDesignerSupportMetaInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickDesignerSupportMetaInfo back gives a copy the
    ritual made for Python, in a new cute QQuickDesignerSupportMetaInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QObject, QByteArray)
  @overload(NoneType, QByteArray)
  def isSubclassOf(
      object: Optional[QObject],
      superTypeName: QByteArray,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickDesignerSupportMetaInfo::isSubclassOf(QObject
    *object, const QByteArray &superTypeName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignersupportmetainfo.html#isSubclassOf

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    superTypeName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QQuickDesignerSupportMetaInfo::isSubclassOf(QObject *object,
    #      const QByteArray &superTypeName)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN29QQuickDesignerSupportMetaInfo12isSubclassOfEP7QObjectRK'
        '10QByteArray',
        CuteMixin._addressOf(object, 'QObject'),
        CuteMixin._valueOf(superTypeName),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def registerNotifyPropertyChangeCallBack(callback: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickDesignerSupportMetaInfo::registerNotifyPropertyChangeCallBack(void
    (*)(QObject *, const QQuickDesignerSupport::PropertyName &) callback)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignersupportmetainfo.html

    Parameters
    ----------

    callback : Optional[int]
      The address of a 'void (*)(QObject *, const
      QQuickDesignerSupport::PropertyName &)', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QQuickDesignerSupportMetaInfo::
    #      registerNotifyPropertyChangeCallBack(void (*)(QObject *, const
    #      QQuickDesignerSupport::PropertyName &) callback)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN29QQuickDesignerSupportMetaInfo36registerNotifyPropertyCh'
        'angeCallBackEPFvP7QObjectRK10QByteArrayE',
        callback,
    )

  @staticmethod
  @overload(str, int, int, str)
  @overload(str, int, int, NoneType)
  @overload(NoneType, int, int, str)
  @overload(NoneType, int, int, NoneType)
  def registerMockupObject(
      uri: Optional[str],
      versionMajor: int,
      versionMinor: int,
      qmlName: Optional[str],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDesignerSupportMetaInfo::registerMockupObject(const char *uri, int
    versionMajor, int versionMinor, const char *qmlName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignersupportmetainfo.html

    Parameters
    ----------

    uri : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    versionMajor : int
      Passed on as it is.

    versionMinor : int
      Passed on as it is.

    qmlName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QQuickDesignerSupportMetaInfo::registerMockupObject(const char
    #      *uri, int versionMajor, int versionMinor, const char *qmlName)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN29QQuickDesignerSupportMetaInfo20registerMockupObjectEPKc'
        'iiS1_',
        CuteMixin._bytesOf(uri), versionMajor, versionMinor,
        CuteMixin._bytesOf(qmlName),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickDesignerSupportMetaInfo'

  #  Qt's '~QQuickDesignerSupportMetaInfo()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickDesignerSupportMetaInfo behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QQuickDesignerSupportMetaInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickDesignerSupportMetaInfo:
    """
    Gives a new QQuickDesignerSupportMetaInfo made by Qt's copy constructor:
    a C++ QQuickDesignerSupportMetaInfo of its own, which Python owns,
    holding what this one holds.
    """
    return QQuickDesignerSupportMetaInfo(self)

  def __deepcopy__(self, memo: dict) -> QQuickDesignerSupportMetaInfo:
    """As '__copy__': C++ copies a QQuickDesignerSupportMetaInfo whole."""
    return QQuickDesignerSupportMetaInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickDesignerSupportMetaInfo::QQuickDesignerSupportMetaInfo()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignersupportmetainfo.html
    """
    #  QQuickDesignerSupportMetaInfo::QQuickDesignerSupportMetaInfo()
    self._noteCreation(
        QQuickDesignerSupportMetaInfo, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN29QQuickDesignerSupportMetaInfoC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQuickDesignerSupportMetaInfo) -> None:
    """
    Notes what was given, for Qt's
    'QQuickDesignerSupportMetaInfo::QQuickDesignerSupportMetaInfo(const
    QQuickDesignerSupportMetaInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdesignersupportmetainfo.html

    Parameters
    ----------

    other : QQuickDesignerSupportMetaInfo
      Passed on as a value: Qt reads the C++ QQuickDesignerSupportMetaInfo,
      which stays Python's own.
    """
    #  QQuickDesignerSupportMetaInfo::QQuickDesignerSupportMetaInfo(const
    #      QQuickDesignerSupportMetaInfo &other)
    self._noteCreation(
        QQuickDesignerSupportMetaInfo, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN29QQuickDesignerSupportMetaInfoC1ERKS_',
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
