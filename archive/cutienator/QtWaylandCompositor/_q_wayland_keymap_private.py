"""
QWaylandKeymapPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandkeymap_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWaylandKeymapPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QWaylandKeymap


class QWaylandKeymapPrivate(QObjectPrivate):
  """
  The cute side of Qt's QWaylandKeymapPrivate: a plain Python object standing
  in front of one C++ QWaylandKeymapPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QWaylandKeymapPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandKeymapPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QWaylandKeymapPrivate that Python can read are attributes, 5 in all:
  'm_layout', 'm_variant', 'm_options', 'm_rules', 'm_model'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWaylandKeymap *QWaylandKeymapPrivate::q_func() const': takes
    in Python what 'QWaylandKeymap *QWaylandKeymapPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QWaylandKeymapPrivate is created at the first use, not by
    'QWaylandKeymapPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandKeymapPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandKeymapPrivate'

  #  A C++ QWaylandKeymapPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandKeymapPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandKeymapPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_layout = Field()
  m_variant = Field()
  m_options = Field()
  m_rules = Field()
  m_model = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layout.GET
  def _getM_layout(self) -> str:
    """
    Reads Qt's data member 'QString QWaylandKeymapPrivate::m_layout'.
    """
    #  reads the data member QString QWaylandKeymapPrivate::m_layout
    return self.uglySide.call('ritual_get_21QWaylandKeymapPrivate8m_layout')

  @m_variant.GET
  def _getM_variant(self) -> str:
    """
    Reads Qt's data member 'QString QWaylandKeymapPrivate::m_variant'.
    """
    #  reads the data member QString QWaylandKeymapPrivate::m_variant
    return self.uglySide.call('ritual_get_21QWaylandKeymapPrivate9m_variant')

  @m_options.GET
  def _getM_options(self) -> str:
    """
    Reads Qt's data member 'QString QWaylandKeymapPrivate::m_options'.
    """
    #  reads the data member QString QWaylandKeymapPrivate::m_options
    return self.uglySide.call('ritual_get_21QWaylandKeymapPrivate9m_options')

  @m_rules.GET
  def _getM_rules(self) -> str:
    """
    Reads Qt's data member 'QString QWaylandKeymapPrivate::m_rules'.
    """
    #  reads the data member QString QWaylandKeymapPrivate::m_rules
    return self.uglySide.call('ritual_get_21QWaylandKeymapPrivate7m_rules')

  @m_model.GET
  def _getM_model(self) -> str:
    """
    Reads Qt's data member 'QString QWaylandKeymapPrivate::m_model'.
    """
    #  reads the data member QString QWaylandKeymapPrivate::m_model
    return self.uglySide.call('ritual_get_21QWaylandKeymapPrivate7m_model')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layout.SET
  def _setM_layout(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWaylandKeymapPrivate::m_layout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_layout', value, str)
    #  writes the data member QString QWaylandKeymapPrivate::m_layout
    self.uglySide.call('ritual_set_21QWaylandKeymapPrivate8m_layout', value)

  @m_variant.SET
  def _setM_variant(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWaylandKeymapPrivate::m_variant'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_variant', value, str)
    #  writes the data member QString QWaylandKeymapPrivate::m_variant
    self.uglySide.call('ritual_set_21QWaylandKeymapPrivate9m_variant', value)

  @m_options.SET
  def _setM_options(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWaylandKeymapPrivate::m_options'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_options', value, str)
    #  writes the data member QString QWaylandKeymapPrivate::m_options
    self.uglySide.call('ritual_set_21QWaylandKeymapPrivate9m_options', value)

  @m_rules.SET
  def _setM_rules(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWaylandKeymapPrivate::m_rules'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rules', value, str)
    #  writes the data member QString QWaylandKeymapPrivate::m_rules
    self.uglySide.call('ritual_set_21QWaylandKeymapPrivate7m_rules', value)

  @m_model.SET
  def _setM_model(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWaylandKeymapPrivate::m_model'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_model', value, str)
    #  writes the data member QString QWaylandKeymapPrivate::m_model
    self.uglySide.call('ritual_set_21QWaylandKeymapPrivate7m_model', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str, str, str, str)
  def __init__(
      self,
      layout: str,
      variant: str,
      options: str,
      model: str,
      rules: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QWaylandKeymapPrivate::QWaylandKeymapPrivate(const QString &layout,
    const QString &variant, const QString &options, const QString &model,
    const QString &rules)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandkeymapprivate.html#QWaylandKeymapPrivate

    Parameters
    ----------

    layout : str
      Passed on as it is: a QString is made of it for the call.

    variant : str
      Passed on as it is: a QString is made of it for the call.

    options : str
      Passed on as it is: a QString is made of it for the call.

    model : str
      Passed on as it is: a QString is made of it for the call.

    rules : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QWaylandKeymapPrivate::QWaylandKeymapPrivate(const QString &layout,
    #      const QString &variant, const QString &options, const QString
    #      &model, const QString &rules)
    self._noteCreation(QWaylandKeymapPrivate, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN21QWaylandKeymapPrivateC1ERK7QStringS2_S2_S2_S2_',
        layout, variant, options, model, rules,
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

  def q_func(self) -> Optional[QWaylandKeymap]:
    """
    Calls Qt's 'QWaylandKeymap *QWaylandKeymapPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandkeymapprivate.html#q_func

    Returns
    -------

    Optional[QWaylandKeymap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandKeymap *QWaylandKeymapPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QWaylandKeymapPrivate6q_funcEv')
    from . import QWaylandKeymap
    return QWaylandKeymap._cuteAt(address)
