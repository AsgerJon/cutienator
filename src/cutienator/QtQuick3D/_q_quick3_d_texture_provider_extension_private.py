"""
QQuick3DTextureProviderExtensionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dtextureproviderextension_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DTextureProviderExtensionPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuick3DObjectPrivate, QQuick3DTextureProviderExtension


class QQuick3DTextureProviderExtensionPrivate(QQuick3DObjectPrivate):
  """
  The cute side of Qt's QQuick3DTextureProviderExtensionPrivate: a plain
  Python object standing in front of one C++
  QQuick3DTextureProviderExtensionPrivate.

  It is built on the cute 'QQuick3DObjectPrivate', as Qt's
  QQuick3DTextureProviderExtensionPrivate is built on Qt's
  QQuick3DObjectPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's QQuick3DTextureProviderExtensionPrivate yet. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DTextureProviderExtensionPrivate that Python can read are
  attributes, 1 in all: 'samplerHint'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuick3DTextureProviderExtensionPrivate is created at the first
    use, not by 'QQuick3DTextureProviderExtensionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DTextureProviderExtensionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DTextureProviderExtensionPrivate'

  #  A C++ QQuick3DTextureProviderExtensionPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DTextureProviderExtensionPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DTextureProviderExtensionPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  samplerHint = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @samplerHint.GET
  def _getSamplerHint(self) -> QQuick3DTextureProviderExtension.SamplerHint:
    """
    Reads Qt's data member 'QQuick3DTextureProviderExtension::SamplerHint
    QQuick3DTextureProviderExtensionPrivate::samplerHint'.
    """
    #  reads the data member QQuick3DTextureProviderExtension::SamplerHint
    #      QQuick3DTextureProviderExtensionPrivate::samplerHint
    return QQuick3DTextureProviderExtension.SamplerHint(self.uglySide.call(
        'ritual_get_39QQuick3DTextureProviderExtensionPrivate11samplerHint',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @samplerHint.SET
  def _setSamplerHint(
      self,
      value: QQuick3DTextureProviderExtension.SamplerHint,
  ) -> None:
    """
    Writes Qt's data member 'QQuick3DTextureProviderExtension::SamplerHint
    QQuick3DTextureProviderExtensionPrivate::samplerHint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTextureProviderExtension.SamplerHint):
      raise TypeException(
          'samplerHint', value, QQuick3DTextureProviderExtension.SamplerHint)
    #  writes the data member QQuick3DTextureProviderExtension::SamplerHint
    #      QQuick3DTextureProviderExtensionPrivate::samplerHint
    self.uglySide.call(
        'ritual_set_39QQuick3DTextureProviderExtensionPrivate11samplerHint',
        value.value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuick3DTextureProviderExtensionPrivate::
    QQuick3DTextureProviderExtensionPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtextureproviderextensionprivate.html
    """
    #  QQuick3DTextureProviderExtensionPrivate::
    #      QQuick3DTextureProviderExtensionPrivate()
    self._noteCreation(
        QQuick3DTextureProviderExtensionPrivate, lambda: Rituals.callFrom(
            'QtQuick3D',
            'ritual_ZN39QQuick3DTextureProviderExtensionPrivateC1Ev',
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
