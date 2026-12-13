"""
QHelpLink binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHelp/qhelplink.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QHelpLink(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHelpLink: a plain Python object standing in front of
  one C++ QHelpLink.

  C++ hands a QHelpLink around as a copy, so every C++ QHelpLink behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QHelpLink yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QHelpLink that Python can read are
  attributes, 2 in all: 'url', 'title'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHelpLink::~QHelpLink()': the destructor: Python removes its C++
    QHelpLink by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QHelpLink is created by 'QHelpLink(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHelpLink back gives a copy the ritual made for
    Python, in a new cute QHelpLink.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHelpLink'

  #  Qt's '~QHelpLink()'. Naming it makes this a value class: Python owns
  #  every C++ QHelpLink behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QHelpLinkD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHelpLink, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  url = Field()
  title = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QHelpLink::url' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHelpLink. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QHelpLink::url
    address = self.uglySide.call('ritual_get_9QHelpLink3url')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @title.GET
  def _getTitle(self) -> str:
    """
    Reads Qt's data member 'QString QHelpLink::title'.
    """
    #  reads the data member QString QHelpLink::title
    return self.uglySide.call('ritual_get_9QHelpLink5title')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QHelpLink::url'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QHelpLink::url
    self.uglySide.call('ritual_set_9QHelpLink3url', self._valueOf(value))

  @title.SET
  def _setTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHelpLink::title'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('title', value, str)
    #  writes the data member QString QHelpLink::title
    self.uglySide.call('ritual_set_9QHelpLink5title', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHelpLink:
    """
    Gives a new QHelpLink made by Qt's copy constructor: a C++ QHelpLink of
    its own, which Python owns, holding what this one holds.
    """
    return QHelpLink(self)

  def __deepcopy__(self, memo: dict) -> QHelpLink:
    """As '__copy__': C++ copies a QHelpLink whole."""
    return QHelpLink(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QHelpLink::QHelpLink()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhelplink.html#QHelpLink
    """
    #  QHelpLink::QHelpLink()
    self._noteCreation(QHelpLink, lambda: Rituals.callFrom(
        'QtHelp', 'ritual_ZN9QHelpLinkC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHelpLink) -> None:
    """
    Calls Qt's 'QHelpLink::QHelpLink(const QHelpLink &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qhelplink.html#QHelpLink

    Parameters
    ----------

    other : QHelpLink
      Passed on as a value: Qt reads the C++ QHelpLink, which stays Python's
      own.
    """
    #  QHelpLink::QHelpLink(const QHelpLink &other)
    self._noteCreation(QHelpLink, lambda: Rituals.callFrom(
        'QtHelp', 'ritual_ZN9QHelpLinkC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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


#  Qt's 'QList<QHelpLink>': the list of QHelpLink, which 'QList[QHelpLink]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QHelpLink.
QList.createSpecialization(
    QHelpLink, 'value',
    make='ritual_list_make_QHelpLink',
    add='ritual_list_add_QHelpLink',
    size='ritual_list_size_QHelpLink',
    at='ritual_list_at_QHelpLink',
    drop='ritual_list_drop_QHelpLink',
)
