"""
QHttpServerRouterRulePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverrouterrule_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QHttpServerRouterRulePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QHttpServerRequest


class QHttpServerRouterRulePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpServerRouterRulePrivate: a plain Python object
  standing in front of one C++ QHttpServerRouterRulePrivate.

  What exists
  -----------

  No function of Qt's QHttpServerRouterRulePrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QHttpServerRouterRulePrivate that Python can read are attributes, 3 in all:
  'pathPattern', 'methods', 'pathRegexp'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QHttpServerRouterRulePrivate is created at the first use, not by
    'QHttpServerRouterRulePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpServerRouterRulePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerRouterRulePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpServerRouterRulePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  pathPattern = Field()
  methods = Field()
  pathRegexp = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pathPattern.GET
  def _getPathPattern(self) -> str:
    """
    Reads Qt's data member 'QString
    QHttpServerRouterRulePrivate::pathPattern'.
    """
    #  reads the data member QString
    #      QHttpServerRouterRulePrivate::pathPattern
    return self.uglySide.call(
        'ritual_get_28QHttpServerRouterRulePrivate11pathPattern',
    )

  @methods.GET
  def _getMethods(self) -> QHttpServerRequest.Methods:
    """
    Reads Qt's data member 'QHttpServerRequest::Methods
    QHttpServerRouterRulePrivate::methods'.
    """
    #  reads the data member QHttpServerRequest::Methods
    #      QHttpServerRouterRulePrivate::methods
    return QHttpServerRequest.Methods(self.uglySide.call(
        'ritual_get_28QHttpServerRouterRulePrivate7methods',
    ))

  @pathRegexp.GET
  def _getPathRegexp(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QHttpServerRouterRulePrivate::pathRegexp' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHttpServerRouterRulePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRegularExpression
    #      QHttpServerRouterRulePrivate::pathRegexp
    address = self.uglySide.call(
        'ritual_get_28QHttpServerRouterRulePrivate10pathRegexp',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pathPattern.SET
  def _setPathPattern(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QHttpServerRouterRulePrivate::pathPattern'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('pathPattern', value, str)
    #  writes the data member QString
    #      QHttpServerRouterRulePrivate::pathPattern
    self.uglySide.call(
        'ritual_set_28QHttpServerRouterRulePrivate11pathPattern', value,
    )

  @methods.SET
  def _setMethods(self, value: QHttpServerRequest.Methods) -> None:
    """
    Writes Qt's data member 'QHttpServerRequest::Methods
    QHttpServerRouterRulePrivate::methods'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpServerRequest.Methods):
      raise TypeException('methods', value, QHttpServerRequest.Methods)
    #  writes the data member QHttpServerRequest::Methods
    #      QHttpServerRouterRulePrivate::methods
    self.uglySide.call(
        'ritual_set_28QHttpServerRouterRulePrivate7methods', value.value,
    )

  @pathRegexp.SET
  def _setPathRegexp(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QHttpServerRouterRulePrivate::pathRegexp'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('pathRegexp', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QHttpServerRouterRulePrivate::pathRegexp
    self.uglySide.call(
        'ritual_set_28QHttpServerRouterRulePrivate10pathRegexp',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerRouterRulePrivate::QHttpServerRouterRulePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouterruleprivate.html
    """
    #  QHttpServerRouterRulePrivate::QHttpServerRouterRulePrivate()
    self._noteCreation(
        QHttpServerRouterRulePrivate, lambda: Rituals.callFrom(
            'QtHttpServer', 'ritual_ZN28QHttpServerRouterRulePrivateC1Ev',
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
