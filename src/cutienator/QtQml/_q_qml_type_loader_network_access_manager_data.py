"""
QQmlTypeLoaderNetworkAccessManagerData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypeloaderdata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlTypeLoaderNetworkAccessManagerData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlTypeLoaderNetworkAccessManagerData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlTypeLoaderNetworkAccessManagerData: a plain
  Python object standing in front of one C++
  QQmlTypeLoaderNetworkAccessManagerData.

  What exists
  -----------

  No function of Qt's QQmlTypeLoaderNetworkAccessManagerData yet. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlTypeLoaderNetworkAccessManagerData that Python can read are attributes,
  1 in all: 'networkAccessManagerFactory'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 5 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQmlTypeLoaderNetworkAccessManagerData is created at the first
    use, not by 'QQmlTypeLoaderNetworkAccessManagerData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlTypeLoaderNetworkAccessManagerData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlTypeLoaderNetworkAccessManagerData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlTypeLoaderNetworkAccessManagerData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  networkAccessManagerFactory = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @networkAccessManagerFactory.GET
  def _getNetworkAccessManagerFactory(
      self,
  ) -> Optional[QQmlNetworkAccessManagerFactory]:
    """
    Reads Qt's data member 'QQmlNetworkAccessManagerFactory *
    QQmlTypeLoaderNetworkAccessManagerData::networkAccessManagerFactory'.
    """
    #  reads the data member QQmlNetworkAccessManagerFactory *
    #      QQmlTypeLoaderNetworkAccessManagerData::
    #      networkAccessManagerFactory
    address = self.uglySide.call(
        'ritual_get_38QQmlTypeLoaderNetworkAccessManagerData27networkAccess'
        'ManagerFactory',
    )
    from . import QQmlNetworkAccessManagerFactory
    return QQmlNetworkAccessManagerFactory._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @networkAccessManagerFactory.SET
  def _setNetworkAccessManagerFactory(
      self,
      value: QQmlNetworkAccessManagerFactory,
  ) -> None:
    """
    Writes Qt's data member 'QQmlNetworkAccessManagerFactory *
    QQmlTypeLoaderNetworkAccessManagerData::networkAccessManagerFactory'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlNetworkAccessManagerFactory
    if not isinstance(value, (QQmlNetworkAccessManagerFactory, NoneType)):
      raise TypeException(
          'networkAccessManagerFactory', value, QQmlNetworkAccessManagerFactory, NoneType)
    #  writes the data member QQmlNetworkAccessManagerFactory *
    #      QQmlTypeLoaderNetworkAccessManagerData::
    #      networkAccessManagerFactory
    self.uglySide.call(
        'ritual_set_38QQmlTypeLoaderNetworkAccessManagerData27networkAccess'
        'ManagerFactory',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlTypeLoaderNetworkAccessManagerData::
    QQmlTypeLoaderNetworkAccessManagerData()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloadernetworkaccessmanagerdata.html
    """
    #  QQmlTypeLoaderNetworkAccessManagerData::
    #      QQmlTypeLoaderNetworkAccessManagerData()
    self._noteCreation(
        QQmlTypeLoaderNetworkAccessManagerData, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN38QQmlTypeLoaderNetworkAccessManagerDataC1Ev'))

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
