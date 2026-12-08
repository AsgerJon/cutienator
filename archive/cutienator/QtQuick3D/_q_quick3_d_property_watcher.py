"""
QQuick3DPropertyWatcher binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DPropertyWatcher to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DPropertyWatcher(QObject):
  """
  The cute side of Qt's QQuick3DPropertyWatcher: a plain Python object
  standing in front of one C++ QQuick3DPropertyWatcher.

  It is built on the cute 'QObject', as Qt's QQuick3DPropertyWatcher is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DPropertyWatcher that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject',
  'onValuePropertyChanged', 'onPointerPropertyChanged'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QQuick3DPropertyWatcher that Python can read are
  attributes, 2 in all: 'm_tracker', 'm_property'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DPropertyWatcher::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DPropertyWatcher::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 not a gap; 2 leans on
  'QQuick3DPropertyWatcher.

  What to expect
  --------------

  - The C++ QQuick3DPropertyWatcher is created at the first use, not by
    'QQuick3DPropertyWatcher(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DPropertyWatcher.
  - Qt tells when it has removed the C++ QQuick3DPropertyWatcher. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DPropertyWatcher that has no cute function yet,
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
  __qt_class__ = 'QQuick3DPropertyWatcher'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DPropertyWatcher, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_tracker = Field()
  m_property = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tracker.GET
  def _getM_tracker(self) -> Optional[QQuick3DPropertyChangedTracker]:
    """
    Reads Qt's data member 'QQuick3DPropertyChangedTracker *
    QQuick3DPropertyWatcher::m_tracker'.
    """
    #  reads the data member QQuick3DPropertyChangedTracker *
    #      QQuick3DPropertyWatcher::m_tracker
    address = self.uglySide.call(
        'ritual_get_23QQuick3DPropertyWatcher9m_tracker',
    )
    from . import QQuick3DPropertyChangedTracker
    return QQuick3DPropertyChangedTracker._cuteAt(address)

  @m_property.GET
  def _getM_property(self) -> QMetaProperty:
    """
    Reads Qt's data member 'QMetaProperty
    QQuick3DPropertyWatcher::m_property' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DPropertyWatcher. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaProperty
    #      QQuick3DPropertyWatcher::m_property
    address = self.uglySide.call(
        'ritual_get_23QQuick3DPropertyWatcher10m_property',
    )
    from ..QtCore import QMetaProperty
    return QMetaProperty._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DPropertyWatcher::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpropertywatcher.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DPropertyWatcher::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuick3DPropertyWatcher10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_tracker.SET
  def _setM_tracker(self, value: QQuick3DPropertyChangedTracker) -> None:
    """
    Writes Qt's data member 'QQuick3DPropertyChangedTracker *
    QQuick3DPropertyWatcher::m_tracker'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DPropertyChangedTracker
    if not isinstance(value, (QQuick3DPropertyChangedTracker, NoneType)):
      raise TypeException(
          'm_tracker', value, QQuick3DPropertyChangedTracker, NoneType)
    #  writes the data member QQuick3DPropertyChangedTracker *
    #      QQuick3DPropertyWatcher::m_tracker
    self.uglySide.call(
        'ritual_set_23QQuick3DPropertyWatcher9m_tracker',
        self._addressOf(value, 'QQuick3DPropertyChangedTracker'),
    )

  @m_property.SET
  def _setM_property(self, value: QMetaProperty) -> None:
    """
    Writes Qt's data member 'QMetaProperty
    QQuick3DPropertyWatcher::m_property'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QMetaProperty
    if not isinstance(value, QMetaProperty):
      raise TypeException('m_property', value, QMetaProperty)
    #  writes the data member QMetaProperty
    #      QQuick3DPropertyWatcher::m_property
    self.uglySide.call(
        'ritual_set_23QQuick3DPropertyWatcher10m_property',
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
    Qt's 'QQuick3DPropertyWatcher::QQuick3DPropertyWatcher(
    QQuick3DPropertyChangedTracker *tracker, QMetaProperty property)': leans
    on 'QQuick3DPropertyWatcher::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DPropertyWatcher.__init__' has no cute function yet. Qt's "
        "'QQuick3DPropertyWatcher::QQuick3DPropertyWatcher(QQuick3DPropertyC"
        "hangedTracker *tracker, QMetaProperty property)': leans on "
        "'QQuick3DPropertyWatcher::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  def onValuePropertyChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DPropertyWatcher::onValuePropertyChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpropertywatcher.html
    """
    #  void QQuick3DPropertyWatcher::onValuePropertyChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DPropertyWatcher22onValuePropertyChangedEv',
    )

  def onPointerPropertyChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DPropertyWatcher::onPointerPropertyChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dpropertywatcher.html
    """
    #  void QQuick3DPropertyWatcher::onPointerPropertyChanged()
    self.uglySide.call(
        'ritual_ZN23QQuick3DPropertyWatcher24onPointerPropertyChangedEv',
    )
