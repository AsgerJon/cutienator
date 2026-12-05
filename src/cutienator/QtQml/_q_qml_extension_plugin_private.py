"""
QQmlExtensionPluginPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlextensionplugin_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlExtensionPluginPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlExtensionPlugin
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlExtensionPlugin = WAIT['QQmlExtensionPlugin']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlExtensionPluginPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQmlExtensionPluginPrivate: a plain Python object
  standing in front of one C++ QQmlExtensionPluginPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QQmlExtensionPluginPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlExtensionPluginPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'q_func', 'get'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlExtensionPluginPrivate that Python can read are attributes, 1 in all:
  'baseUrl'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlExtensionPlugin *QQmlExtensionPluginPrivate::q_func()
    const': takes in Python what 'QQmlExtensionPlugin
    *QQmlExtensionPluginPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQmlExtensionPluginPrivate is created at the first use, not by
    'QQmlExtensionPluginPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlExtensionPluginPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlExtensionPlugin)
  @overload(NoneType)
  def get(
      e: Optional[QQmlExtensionPlugin],
  ) -> Optional[QQmlExtensionPluginPrivate]:
    """
    Calls Qt's 'QQmlExtensionPluginPrivate
    *QQmlExtensionPluginPrivate::get(QQmlExtensionPlugin *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlextensionpluginprivate.html#get

    Parameters
    ----------

    e : Optional[QQmlExtensionPlugin]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlExtensionPluginPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlExtensionPluginPrivate
    #      *QQmlExtensionPluginPrivate::get(QQmlExtensionPlugin *e)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN26QQmlExtensionPluginPrivate3getEP19QQmlExtensionPlugin',
        CuteMixin._addressOf(e),
    )
    return QQmlExtensionPluginPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlExtensionPluginPrivate'

  #  A C++ QQmlExtensionPluginPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlExtensionPluginPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlExtensionPluginPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  baseUrl = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @baseUrl.GET
  def _getBaseUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQmlExtensionPluginPrivate::baseUrl' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlExtensionPluginPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QQmlExtensionPluginPrivate::baseUrl
    address = self.uglySide.call(
        'ritual_get_26QQmlExtensionPluginPrivate7baseUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @baseUrl.SET
  def _setBaseUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQmlExtensionPluginPrivate::baseUrl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('baseUrl', value, QUrl)
    #  writes the data member QUrl QQmlExtensionPluginPrivate::baseUrl
    self.uglySide.call(
        'ritual_set_26QQmlExtensionPluginPrivate7baseUrl',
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
    'QQmlExtensionPluginPrivate::QQmlExtensionPluginPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlextensionpluginprivate.html
    """
    #  QQmlExtensionPluginPrivate::QQmlExtensionPluginPrivate()
    self._noteCreation(QQmlExtensionPluginPrivate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN26QQmlExtensionPluginPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlExtensionPlugin]:
    """
    Calls Qt's 'QQmlExtensionPlugin *QQmlExtensionPluginPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlextensionpluginprivate.html#q_func

    Returns
    -------

    Optional[QQmlExtensionPlugin]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlExtensionPlugin *QQmlExtensionPluginPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QQmlExtensionPluginPrivate6q_funcEv',
    )
    from . import QQmlExtensionPlugin
    return QQmlExtensionPlugin._cuteAt(address)
