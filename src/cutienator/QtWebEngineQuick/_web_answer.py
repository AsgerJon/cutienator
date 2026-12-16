"""
WebAnswer hands a function of Python what a page of Qt Quick's web engine
answers.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. It stands for no class of Qt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import Slot
from ..QtCore import QObject
from ..QtQml import QJSValue

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from ..QtQml import QJSEngine


class WebAnswer(QObject):
  """
  Hands a function of Python one answer of a page: Qt's functions for it,
  as 'runJavaScript' of QQuickWebEngineView, take a function of JavaScript
  alone. 'askedBy' makes one, which calls the slot 'take' of an object of
  this class, and that calls the function of Python.

  The function of JavaScript holds this object, Qt holds that function until
  the page has answered, and the engine removes both once nothing has them
  any more. This object lets go of the function of Python as it calls it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  What makes the function of JavaScript around an object of this class.
  __making_text__ = """(function (answer) {
    return function (value) { answer.take(value); };
  })"""

  #  Private Variables
  #  The function of the program, until it is called.
  __asking_function__ = None  # type: Optional[Callable]
  #  The class of what it is handed: QVariant, or that of the value in it.
  __value_class__ = None  # type: Optional[type]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def askedBy(
      cls,
      engine: QJSEngine,
      function: Callable,
      valueClass: type,
  ) -> QJSValue:
    """
    Gives a function of JavaScript that calls one of Python.

    Parameters
    ----------

    engine : QJSEngine
      The engine the function of JavaScript is made in: that of the view.

    function : Callable
      The function of the program, called with one value.

    valueClass : type
      QVariant, or the class of what is in it.

    Returns
    -------

    QJSValue
      The function of JavaScript.
    """
    answer = cls()
    answer.__asking_function__ = function
    answer.__value_class__ = valueClass
    making = engine.evaluate(cls.__making_text__)
    return making.call([engine.newQObject(answer)])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @Slot(QJSValue)
  def take(self, value: QJSValue) -> None:
    """Calls the function of the program with what the page answered, once.

    Parameters
    ----------

    value : QJSValue
      What the page answered, as JavaScript has it.
    """
    from ..QtCore import QVariant
    function, self.__asking_function__ = self.__asking_function__, None
    if function is None:
      return
    given = value.toVariant()
    if self.__value_class__ is not QVariant:
      given = given.value(self.__value_class__)
    function(given)
