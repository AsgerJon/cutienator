"""
QQmlUnbindableToBindablePropertyBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertytopropertybinding_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlUnbindableToBindablePropertyBinding to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlNotifierEndpoint, QQmlPropertyToBindablePropertyBinding

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QMetaProperty
  from . import QQmlEngine, QQmlProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']
  QMetaProperty = WAIT['QMetaProperty']
  QQmlEngine = WAIT['QQmlEngine']
  QQmlProperty = WAIT['QQmlProperty']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlUnbindableToBindablePropertyBinding(QQmlPropertyToBindablePropertyBinding, QQmlNotifierEndpoint):
  """
  The cute side of Qt's QQmlUnbindableToBindablePropertyBinding: a plain
  Python object standing in front of one C++
  QQmlUnbindableToBindablePropertyBinding.

  It is built on the cute 'QQmlPropertyToBindablePropertyBinding', as Qt's
  QQmlUnbindableToBindablePropertyBinding is built on Qt's
  QQmlPropertyToBindablePropertyBinding, and has everything that class has.
  It is built on the cute 'QQmlNotifierEndpoint' as well, as Qt's
  QQmlUnbindableToBindablePropertyBinding is built on Qt's
  QQmlNotifierEndpoint too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlUnbindableToBindablePropertyBinding that has a
  ritual and that Python can call so far, 2 names in all: 'update',
  'captureProperty'. It can be made from Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ QQmlUnbindableToBindablePropertyBinding is created at the first
    use, not by 'QQmlUnbindableToBindablePropertyBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlUnbindableToBindablePropertyBinding.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlUnbindableToBindablePropertyBinding'

  #  Qt's QQmlUnbindableToBindablePropertyBinding is built on more than one
  #  class. The part of a C++ QQmlUnbindableToBindablePropertyBinding that
  #  belongs to a class after the first begins somewhere inside the object,
  #  and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlNotifierEndpoint':
          'ritual_cast_QQmlUnbindableToBindablePropertyBinding_QQmlNotifierEndpoint',
  }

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlEngine, QQmlProperty, QQmlProperty)
  @overload(NoneType, QQmlProperty, QQmlProperty)
  def __init__(
      self,
      engine: Optional[QQmlEngine],
      source: QQmlProperty,
      target: QQmlProperty,
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlUnbindableToBindablePropertyBinding::
    QQmlUnbindableToBindablePropertyBinding(QQmlEngine *engine, const
    QQmlProperty &source, const QQmlProperty &target)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlunbindabletobindablepropertybinding.html

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    source : QQmlProperty
      Passed on as a value: Qt reads the C++ QQmlProperty, which stays
      Python's own.

    target : QQmlProperty
      Passed on as a value: Qt reads the C++ QQmlProperty, which stays
      Python's own.
    """
    #  QQmlUnbindableToBindablePropertyBinding::
    #      QQmlUnbindableToBindablePropertyBinding(QQmlEngine *engine, const
    #      QQmlProperty &source, const QQmlProperty &target)
    self._noteCreation(
        QQmlUnbindableToBindablePropertyBinding, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN39QQmlUnbindableToBindablePropertyBindingC1EP10QQmlEn'
            'gineRK12QQmlPropertyS4_',
            self._addressOf(engine), self._valueOf(source),
            self._valueOf(target),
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

  def update(self) -> None:
    """
    Calls Qt's 'void QQmlUnbindableToBindablePropertyBinding::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlunbindabletobindablepropertybinding.html
    """
    #  void QQmlUnbindableToBindablePropertyBinding::update()
    self.uglySide.call(
        'ritual_ZN39QQmlUnbindableToBindablePropertyBinding6updateEv',
    )

  @overload(QMetaObject, QMetaProperty)
  @overload(NoneType, QMetaProperty)
  def captureProperty(
      self,
      a0: Optional[QMetaObject],
      property: QMetaProperty,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlUnbindableToBindablePropertyBinding::captureProperty(const
    QMetaObject *a0, const QMetaProperty &property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlunbindabletobindablepropertybinding.html

    Parameters
    ----------

    a0 : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.
    """
    #  void QQmlUnbindableToBindablePropertyBinding::captureProperty(const
    #      QMetaObject *a0, const QMetaProperty &property)
    self.uglySide.call(
        'ritual_ZN39QQmlUnbindableToBindablePropertyBinding15capturePropert'
        'yEPK11QMetaObjectRK13QMetaProperty',
        self._addressOf(a0, 'QMetaObject'), self._valueOf(property),
    )
