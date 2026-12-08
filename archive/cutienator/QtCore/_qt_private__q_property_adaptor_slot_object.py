"""
QtPrivate::QPropertyAdaptorSlotObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QtPrivate::QPropertyAdaptorSlotObject to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QUntypedPropertyData, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QMetaProperty, QObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPropertyAdaptorSlotObject(QUntypedPropertyData, QtPrivate.QSlotObjectBase):
  """
  The cute side of Qt's QtPrivate::QPropertyAdaptorSlotObject: a plain Python
  object standing in front of one C++ QtPrivate::QPropertyAdaptorSlotObject.

  It is built on the cute 'QUntypedPropertyData', as Qt's
  QtPrivate::QPropertyAdaptorSlotObject is built on Qt's
  QUntypedPropertyData, and has everything that class has. It is built on the
  cute 'QtPrivate::QSlotObjectBase' as well, as Qt's
  QtPrivate::QPropertyAdaptorSlotObject is built on Qt's
  QtPrivate::QSlotObjectBase too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtPrivate::QPropertyAdaptorSlotObject that has a
  ritual and that Python can call so far, 3 names in all: 'bindingData',
  'object', 'metaProperty'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QtPrivate::QPropertyAdaptorSlotObject that Python can read are attributes,
  2 in all: 'obj', 'metaProperty_'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPropertyBindingData
    &QtPrivate::QPropertyAdaptorSlotObject::bindingData()': takes in Python
    what 'const QPropertyBindingData
    &QtPrivate::QPropertyAdaptorSlotObject::bindingData() const' takes.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 2 leans on 'QtPrivate; 1 cannot be called
  and cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QtPrivate::QPropertyAdaptorSlotObject is created at the first
    use, not by 'QtPrivate::QPropertyAdaptorSlotObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtPrivate::QPropertyAdaptorSlotObject.
  - Each name of Qt's QtPrivate::QPropertyAdaptorSlotObject that has no cute
    function yet, '__init__', 'cast', 'impl', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QPropertyAdaptorSlotObject'

  #  Qt's QtPrivate::QPropertyAdaptorSlotObject is built on more than one
  #  class. The part of a C++ QtPrivate::QPropertyAdaptorSlotObject that
  #  belongs to a class after the first begins somewhere inside the object,
  #  and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QtPrivate::QSlotObjectBase':
          'ritual_cast_QtPrivate_QPropertyAdaptorSlotObject_QtPrivate_QSlotObjectBase',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QPropertyAdaptorSlotObject, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  obj = Field()
  metaProperty_ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @obj.GET
  def _getObj(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    QtPrivate::QPropertyAdaptorSlotObject::obj'.
    """
    #  reads the data member QObject *
    #      QtPrivate::QPropertyAdaptorSlotObject::obj
    address = self.uglySide.call(
        'ritual_get_9QtPrivate26QPropertyAdaptorSlotObject3obj',
    )
    from . import QObject
    return QObject._cuteAt(address)

  @metaProperty_.GET
  def _getMetaProperty_(self) -> QMetaProperty:
    """
    Reads Qt's data member 'QMetaProperty
    QtPrivate::QPropertyAdaptorSlotObject::metaProperty_' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QtPrivate::QPropertyAdaptorSlotObject. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMetaProperty
    #      QtPrivate::QPropertyAdaptorSlotObject::metaProperty_
    address = self.uglySide.call(
        'ritual_get_9QtPrivate26QPropertyAdaptorSlotObject13metaProperty_',
    )
    from . import QMetaProperty
    return QMetaProperty._cuteInside(address, self)

  def bindingData(self) -> Optional[QtPrivate.QPropertyBindingData]:
    """
    Calls Qt's 'const QPropertyBindingData
    &QtPrivate::QPropertyAdaptorSlotObject::bindingData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertyadaptorslotobject.html

    Returns
    -------

    Optional[QtPrivate.QPropertyBindingData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QPropertyBindingData
    #      &QtPrivate::QPropertyAdaptorSlotObject::bindingData() const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate26QPropertyAdaptorSlotObject11bindingDataEv',
    )
    return QtPrivate.QPropertyBindingData._cuteAt(address)

  def object(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QtPrivate::QPropertyAdaptorSlotObject::object()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertyadaptorslotobject.html#object

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QtPrivate::QPropertyAdaptorSlotObject::object() const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate26QPropertyAdaptorSlotObject6objectEv',
    )
    from . import QObject
    return QObject._cuteAt(address)

  def metaProperty(self) -> QMetaProperty:
    """
    Calls Qt's 'const QMetaProperty
    &QtPrivate::QPropertyAdaptorSlotObject::metaProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertyadaptorslotobject.html

    Returns
    -------

    QMetaProperty
      A new cute QMetaProperty around the copy Qt gave back. Python owns it.
    """
    #  const QMetaProperty
    #      &QtPrivate::QPropertyAdaptorSlotObject::metaProperty() const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate26QPropertyAdaptorSlotObject12metaPropertyEv',
    )
    from . import QMetaProperty
    return QMetaProperty._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @obj.SET
  def _setObj(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    QtPrivate::QPropertyAdaptorSlotObject::obj'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('obj', value, QObject, NoneType)
    #  writes the data member QObject *
    #      QtPrivate::QPropertyAdaptorSlotObject::obj
    self.uglySide.call(
        'ritual_set_9QtPrivate26QPropertyAdaptorSlotObject3obj',
        self._addressOf(value, 'QObject'),
    )

  @metaProperty_.SET
  def _setMetaProperty_(self, value: QMetaProperty) -> None:
    """
    Writes Qt's data member 'QMetaProperty
    QtPrivate::QPropertyAdaptorSlotObject::metaProperty_'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QMetaProperty
    if not isinstance(value, QMetaProperty):
      raise TypeException('metaProperty_', value, QMetaProperty)
    #  writes the data member QMetaProperty
    #      QtPrivate::QPropertyAdaptorSlotObject::metaProperty_
    self.uglySide.call(
        'ritual_set_9QtPrivate26QPropertyAdaptorSlotObject13metaProperty_',
        self._valueOf(value),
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
    Qt's 'QtPrivate::QPropertyAdaptorSlotObject::QPropertyAdaptorSlotObject(
    QObject *o, const QMetaProperty &p)': leans on
    'QtPrivate::QPropertyAdaptorSlotObject::impl(int,
    QtPrivate::QSlotObjectBase*, QObject*, void**, bool*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QtPrivate.QPropertyAdaptorSlotObject.__init__' has no cute "
        "function yet. Qt's "
        "'QtPrivate::QPropertyAdaptorSlotObject::QPropertyAdaptorSlotObject("
        "QObject *o, const QMetaProperty &p)': leans on "
        "'QtPrivate::QPropertyAdaptorSlotObject::impl(int, "
        "QtPrivate::QSlotObjectBase*, QObject*, void**, bool*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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

  @staticmethod
  def cast(*__, **_) -> Never:
    """
    Qt's 'QPropertyAdaptorSlotObject
    *QtPrivate::QPropertyAdaptorSlotObject::cast(QSlotObjectBase *ptr, int
    propertyIndex)': leans on
    'QtPrivate::QPropertyAdaptorSlotObject::impl(int,
    QtPrivate::QSlotObjectBase*, QObject*, void**, bool*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QtPrivate.QPropertyAdaptorSlotObject.cast' has no cute function "
        "yet. Qt's 'QPropertyAdaptorSlotObject "
        "*QtPrivate::QPropertyAdaptorSlotObject::cast(QSlotObjectBase *ptr, "
        "int propertyIndex)': leans on "
        "'QtPrivate::QPropertyAdaptorSlotObject::impl(int, "
        "QtPrivate::QSlotObjectBase*, QObject*, void**, bool*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def impl(*__, **_) -> Never:
    """
    Qt's 'void QtPrivate::QPropertyAdaptorSlotObject::impl(int which,
    QSlotObjectBase *this_, QObject *r, void **a, bool *ret)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QtPrivate.QPropertyAdaptorSlotObject.impl' has no cute function "
        "yet. Qt's 'void QtPrivate::QPropertyAdaptorSlotObject::impl(int "
        "which, QSlotObjectBase *this_, QObject *r, void **a, bool *ret)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")
