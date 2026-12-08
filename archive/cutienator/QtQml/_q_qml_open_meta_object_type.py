"""
QQmlOpenMetaObjectType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlopenmetaobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlOpenMetaObjectType to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject, QMetaPropertyBuilder
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMetaObject = WAIT['QMetaObject']
  QMetaPropertyBuilder = WAIT['QMetaPropertyBuilder']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlOpenMetaObjectType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlOpenMetaObjectType: a plain Python object
  standing in front of one C++ QQmlOpenMetaObjectType.

  What exists
  -----------

  Every function of Qt's QQmlOpenMetaObjectType that has a ritual and that
  Python can call so far, 7 names in all: 'createProperties',
  'createProperty', 'propertyOffset', 'signalOffset', 'propertyCount',
  'propertyName', 'propertyCreated'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QQmlOpenMetaObjectType that Python
  can read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlOpenMetaObjectType::~QQmlOpenMetaObjectType()': the destructor:
    Python never removes a C++ QQmlOpenMetaObjectType.
  - Qt's 'QQmlPropertyCache::Ptr QQmlOpenMetaObjectType::cache() const':
    gives a type Python has no way to take yet.
  - Qt's 'writes the data member QQmlOpenMetaObjectTypePrivate *
    QQmlOpenMetaObjectType::d': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QQmlOpenMetaObjectType is created at the first use, not by
    'QQmlOpenMetaObjectType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlOpenMetaObjectType.
  - Each name of Qt's QQmlOpenMetaObjectType that has no cute function yet,
    'cache', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QQmlOpenMetaObjectType'

  #  What C++ makes a QQmlOpenMetaObjectType of, unasked, where a
  #  QQmlOpenMetaObjectType is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlOpenMetaObjectType is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QMetaObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlOpenMetaObjectType, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlOpenMetaObjectTypePrivate *
    QQmlOpenMetaObjectType::d'.
    """
    #  reads the data member QQmlOpenMetaObjectTypePrivate *
    #      QQmlOpenMetaObjectType::d
    return self.uglySide.call('ritual_get_22QQmlOpenMetaObjectType1d')

  def propertyOffset(self) -> int:
    """
    Calls Qt's 'int QQmlOpenMetaObjectType::propertyOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobjecttype.html#propertyOffset
    """
    #  int QQmlOpenMetaObjectType::propertyOffset() const
    return self.uglySide.call(
        'ritual_ZNK22QQmlOpenMetaObjectType14propertyOffsetEv',
    )

  def signalOffset(self) -> int:
    """
    Calls Qt's 'int QQmlOpenMetaObjectType::signalOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobjecttype.html#signalOffset
    """
    #  int QQmlOpenMetaObjectType::signalOffset() const
    return self.uglySide.call(
        'ritual_ZNK22QQmlOpenMetaObjectType12signalOffsetEv',
    )

  def propertyCount(self) -> int:
    """
    Calls Qt's 'int QQmlOpenMetaObjectType::propertyCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobjecttype.html#propertyCount
    """
    #  int QQmlOpenMetaObjectType::propertyCount() const
    return self.uglySide.call(
        'ritual_ZNK22QQmlOpenMetaObjectType13propertyCountEv',
    )

  @overload(int)
  def propertyName(self, idx: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QQmlOpenMetaObjectType::propertyName(int a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobjecttype.html#propertyName

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QQmlOpenMetaObjectType::propertyName(int a0) const
    address = self.uglySide.call(
        'ritual_ZNK22QQmlOpenMetaObjectType12propertyNameEi', idx,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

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

  @overload(QMetaObject)
  @overload(NoneType)
  def __init__(self, base: Optional[QMetaObject]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlOpenMetaObjectType::QQmlOpenMetaObjectType(const QMetaObject
    *base)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobjecttype.html#QQmlOpenMetaObjectType

    Parameters
    ----------

    base : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlOpenMetaObjectType::QQmlOpenMetaObjectType(const QMetaObject
    #      *base)
    self._noteCreation(QQmlOpenMetaObjectType, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN22QQmlOpenMetaObjectTypeC1EPK11QMetaObject',
        self._addressOf(base, 'QMetaObject'),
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

  @overload(QList[QByteArray])
  def createProperties(self, names: QList[QByteArray]) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObjectType::createProperties(const
    QList<QByteArray> &names)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobjecttype.html#createProperties

    Parameters
    ----------

    names : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlOpenMetaObjectType::createProperties(const QList<QByteArray>
    #      &names)
    self.uglySide.call(
        'ritual_ZN22QQmlOpenMetaObjectType16createPropertiesERK5QListI10QBy'
        'teArrayE',
        self._valueOf(names),
    )

  @overload(QByteArray)
  def createProperty(self, name: QByteArray) -> int:
    """
    Calls Qt's 'int QQmlOpenMetaObjectType::createProperty(const QByteArray
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobjecttype.html#createProperty

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  int QQmlOpenMetaObjectType::createProperty(const QByteArray &name)
    return self.uglySide.call(
        'ritual_ZN22QQmlOpenMetaObjectType14createPropertyERK10QByteArray',
        self._valueOf(name),
    )

  @overload(int, QMetaPropertyBuilder)
  def propertyCreated(self, id: int, builder: QMetaPropertyBuilder) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObjectType::propertyCreated(int a0,
    QMetaPropertyBuilder &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobjecttype.html#propertyCreated

    Parameters
    ----------

    id : int
      Passed on as it is.

    builder : QMetaPropertyBuilder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQmlOpenMetaObjectType::propertyCreated(int a0,
    #      QMetaPropertyBuilder &a1)
    self.uglySide.call(
        'ritual_ZN22QQmlOpenMetaObjectType15propertyCreatedEiR20QMetaProper'
        'tyBuilder',
        id, self._addressOf(builder),
    )

  @staticmethod
  def cache(*__, **_) -> Never:
    """
    Qt's 'QQmlPropertyCache::Ptr QQmlOpenMetaObjectType::cache() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlOpenMetaObjectType.cache' has no cute function yet. Qt's "
        "'QQmlPropertyCache::Ptr QQmlOpenMetaObjectType::cache() const': "
        "gives a type Python has no way to take yet.")
