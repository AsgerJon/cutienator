"""
QV4::Heap::QMetaObjectWrapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4qmetaobjectwrapper_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QV4::Heap::QMetaObjectWrapper to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QMetaType
  from . import QQmlPropertyData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']
  QMetaType = WAIT['QMetaType']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaObjectWrapper(QV4.Heap.FunctionObject):
  """
  The cute side of Qt's QV4::Heap::QMetaObjectWrapper: a plain Python object
  standing in front of one C++ QV4::Heap::QMetaObjectWrapper.

  It is built on the cute 'QV4::Heap::FunctionObject', as Qt's
  QV4::Heap::QMetaObjectWrapper is built on Qt's QV4::Heap::FunctionObject,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::QMetaObjectWrapper that has a ritual and
  that Python can call so far, 6 names in all: 'init', 'destroy',
  'metaObject', 'metaType', 'ensureConstructorsCache', 'createConstructors'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's QV4::Heap::QMetaObjectWrapper
  that Python can read are attributes, 2 in all: 'm_metaObject',
  'm_constructors'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QV4::Heap::QMetaObjectWrapper is created at the first use, not by
    'QV4::Heap::QMetaObjectWrapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::QMetaObjectWrapper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QMetaObject, QMetaType)
  @overload(NoneType, QMetaType)
  def createConstructors(
      metaObject: Optional[QMetaObject],
      metaType: QMetaType,
  ) -> Optional[QQmlPropertyData]:
    """
    Calls Qt's 'const QQmlPropertyData
    *QV4::Heap::QMetaObjectWrapper::createConstructors(const QMetaObject
    *metaObject, QMetaType metaType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qmetaobjectwrapper.html

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    Optional[QQmlPropertyData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QQmlPropertyData
    #      *QV4::Heap::QMetaObjectWrapper::createConstructors(const
    #      QMetaObject *metaObject, QMetaType metaType)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV44Heap18QMetaObjectWrapper18createConstructorsEPK11QMe'
        'taObject9QMetaType',
        CuteMixin._addressOf(metaObject, 'QMetaObject'),
        CuteMixin._valueOf(metaType),
    )
    from . import QQmlPropertyData
    return QQmlPropertyData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::QMetaObjectWrapper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::QMetaObjectWrapper, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_metaObject = Field()
  m_constructors = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_metaObject.GET
  def _getM_metaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QV4::Heap::QMetaObjectWrapper::m_metaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QV4::Heap::QMetaObjectWrapper::m_metaObject
    address = self.uglySide.call(
        'ritual_get_3QV44Heap18QMetaObjectWrapper12m_metaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @m_constructors.GET
  def _getM_constructors(self) -> Optional[QQmlPropertyData]:
    """
    Reads Qt's data member 'const QQmlPropertyData *
    QV4::Heap::QMetaObjectWrapper::m_constructors'.
    """
    #  reads the data member const QQmlPropertyData *
    #      QV4::Heap::QMetaObjectWrapper::m_constructors
    address = self.uglySide.call(
        'ritual_get_3QV44Heap18QMetaObjectWrapper14m_constructors',
    )
    from . import QQmlPropertyData
    return QQmlPropertyData._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QV4::Heap::QMetaObjectWrapper::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qmetaobjectwrapper.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QV4::Heap::QMetaObjectWrapper::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK3QV44Heap18QMetaObjectWrapper10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QV4::Heap::QMetaObjectWrapper::metaType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qmetaobjectwrapper.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QV4::Heap::QMetaObjectWrapper::metaType() const
    address = self.uglySide.call(
        'ritual_ZNK3QV44Heap18QMetaObjectWrapper8metaTypeEv',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_metaObject.SET
  def _setM_metaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QV4::Heap::QMetaObjectWrapper::m_metaObject'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('m_metaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QV4::Heap::QMetaObjectWrapper::m_metaObject
    self.uglySide.call(
        'ritual_set_3QV44Heap18QMetaObjectWrapper12m_metaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @m_constructors.SET
  def _setM_constructors(self, value: QQmlPropertyData) -> None:
    """
    Writes Qt's data member 'const QQmlPropertyData *
    QV4::Heap::QMetaObjectWrapper::m_constructors'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlPropertyData
    if not isinstance(value, (QQmlPropertyData, NoneType)):
      raise TypeException(
          'm_constructors', value, QQmlPropertyData, NoneType)
    #  writes the data member const QQmlPropertyData *
    #      QV4::Heap::QMetaObjectWrapper::m_constructors
    self.uglySide.call(
        'ritual_set_3QV44Heap18QMetaObjectWrapper14m_constructors',
        self._addressOf(value),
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

  @overload(QMetaObject)
  @overload(NoneType)
  def init(self, metaObject: Optional[QMetaObject]) -> None:
    """
    Calls Qt's 'void QV4::Heap::QMetaObjectWrapper::init(const QMetaObject
    *metaObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qmetaobjectwrapper.html#init

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Heap::QMetaObjectWrapper::init(const QMetaObject
    #      *metaObject)
    self.uglySide.call(
        'ritual_ZN3QV44Heap18QMetaObjectWrapper4initEPK11QMetaObject',
        self._addressOf(metaObject, 'QMetaObject'),
    )

  def destroy(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::QMetaObjectWrapper::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qmetaobjectwrapper.html#destroy
    """
    #  void QV4::Heap::QMetaObjectWrapper::destroy()
    self.uglySide.call('ritual_ZN3QV44Heap18QMetaObjectWrapper7destroyEv')

  @overload(QMetaObject, QMetaType)
  @overload(NoneType, QMetaType)
  def ensureConstructorsCache(
      self,
      metaObject: Optional[QMetaObject],
      metaType: QMetaType,
  ) -> Optional[QQmlPropertyData]:
    """
    Calls Qt's 'const QQmlPropertyData
    *QV4::Heap::QMetaObjectWrapper::ensureConstructorsCache(const QMetaObject
    *metaObject, QMetaType metaType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qmetaobjectwrapper.html

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    Optional[QQmlPropertyData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QQmlPropertyData
    #      *QV4::Heap::QMetaObjectWrapper::ensureConstructorsCache(const
    #      QMetaObject *metaObject, QMetaType metaType)
    address = self.uglySide.call(
        'ritual_ZN3QV44Heap18QMetaObjectWrapper23ensureConstructorsCacheEPK'
        '11QMetaObject9QMetaType',
        self._addressOf(metaObject, 'QMetaObject'), self._valueOf(metaType),
    )
    from . import QQmlPropertyData
    return QQmlPropertyData._cuteAt(address)
