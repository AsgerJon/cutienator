"""
QQuickDragMimeData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickdrag_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickDragMimeData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import Qt, QMimeData, QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickDragMimeData(QMimeData):
  """
  The cute side of Qt's QQuickDragMimeData: a plain Python object standing in
  front of one C++ QQuickDragMimeData.

  It is built on the cute 'QMimeData', as Qt's QQuickDragMimeData is built on
  Qt's QMimeData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickDragMimeData that has a ritual and that Python
  can call so far, 3 names in all: 'metaObject', 'keys', 'source'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QQuickDragMimeData that Python can
  read are attributes, 3 in all: 'm_source', 'm_supportedActions', 'm_keys';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickDragMimeData::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickDragMimeData::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 not a gap; 1 leans on
  'QQuickDragMimeData; 1 leans on 'vtable for QQuickDragMimeData', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken.

  What to expect
  --------------

  - The C++ QQuickDragMimeData is created at the first use, not by
    'QQuickDragMimeData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickDragMimeData.
  - Qt tells when it has removed the C++ QQuickDragMimeData. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickDragMimeData that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickDragMimeData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickDragMimeData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_source = Field()
  m_supportedActions = Field()
  m_keys = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQuickDragMimeData::m_source'.
    """
    #  reads the data member QObject * QQuickDragMimeData::m_source
    address = self.uglySide.call('ritual_get_18QQuickDragMimeData8m_source')
    return QObject._cuteAt(address)

  @m_supportedActions.GET
  def _getM_supportedActions(self) -> Qt.DropActions:
    """
    Reads Qt's data member 'Qt::DropActions
    QQuickDragMimeData::m_supportedActions'.
    """
    #  reads the data member Qt::DropActions
    #      QQuickDragMimeData::m_supportedActions
    return Qt.DropActions(self.uglySide.call(
        'ritual_get_18QQuickDragMimeData18m_supportedActions',
    ))

  @m_keys.GET
  def _getM_keys(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQuickDragMimeData::m_keys' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickDragMimeData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QQuickDragMimeData::m_keys
    address = self.uglySide.call('ritual_get_18QQuickDragMimeData6m_keys')
    return QStringList._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickDragMimeData::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdragmimedata.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickDragMimeData::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickDragMimeData10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def keys(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQuickDragMimeData::keys() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdragmimedata.html#keys

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQuickDragMimeData::keys() const
    address = self.uglySide.call('ritual_ZNK18QQuickDragMimeData4keysEv')
    return QStringList._cuteOwning(address)

  def source(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQuickDragMimeData::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdragmimedata.html#source

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickDragMimeData::source() const
    address = self.uglySide.call('ritual_ZNK18QQuickDragMimeData6sourceEv')
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQuickDragMimeData::m_source'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_source', value, QObject, NoneType)
    #  writes the data member QObject * QQuickDragMimeData::m_source
    self.uglySide.call(
        'ritual_set_18QQuickDragMimeData8m_source',
        self._addressOf(value, 'QObject'),
    )

  @m_supportedActions.SET
  def _setM_supportedActions(self, value: Qt.DropActions) -> None:
    """
    Writes Qt's data member 'Qt::DropActions
    QQuickDragMimeData::m_supportedActions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropActions):
      raise TypeException('m_supportedActions', value, Qt.DropActions)
    #  writes the data member Qt::DropActions
    #      QQuickDragMimeData::m_supportedActions
    self.uglySide.call(
        'ritual_set_18QQuickDragMimeData18m_supportedActions', value.value,
    )

  @m_keys.SET
  def _setM_keys(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQuickDragMimeData::m_keys'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_keys', value, QStringList)
    #  writes the data member QStringList QQuickDragMimeData::m_keys
    self.uglySide.call(
        'ritual_set_18QQuickDragMimeData6m_keys', self._valueOf(value),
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
    Qt's 'QQuickDragMimeData::QQuickDragMimeData()': leans on 'vtable for
    QQuickDragMimeData', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickDragMimeData.__init__' has no cute function yet. Qt's "
        "'QQuickDragMimeData::QQuickDragMimeData()': leans on 'vtable for "
        "QQuickDragMimeData', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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
