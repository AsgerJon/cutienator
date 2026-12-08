"""
QPdfLinkModelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPdf/6.12.0/QtPdf/private/qpdflinkmodel_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPdfLinkModelPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QPdfLinkModel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPdfLinkModel = WAIT['QPdfLinkModel']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPdfLinkModelPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPdfLinkModelPrivate: a plain Python object standing
  in front of one C++ QPdfLinkModelPrivate.

  C++ hands a QPdfLinkModelPrivate around as a copy, so every C++
  QPdfLinkModelPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPdfLinkModelPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QPdfLinkModelPrivate that Python can read are attributes, 5 in all:
  'q_ptr', 'roleNames', 'document', 'links', 'page'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPdfLinkModel *QPdfLinkModelPrivate::q_func() const': takes
    in Python what 'QPdfLinkModel *QPdfLinkModelPrivate::q_func()' takes.
  - Qt's 'QPdfLinkModelPrivate::~QPdfLinkModelPrivate()': the destructor:
    Python removes its C++ QPdfLinkModelPrivate by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QPdfLinkModelPrivate is created at the first use, not by
    'QPdfLinkModelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPdfLinkModelPrivate back gives a copy the ritual
    made for Python, in a new cute QPdfLinkModelPrivate.
  - Each name of Qt's QPdfLinkModelPrivate that has no cute function yet,
    'update', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QPdfLinkModelPrivate'

  #  Qt's '~QPdfLinkModelPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPdfLinkModelPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QPdfLinkModelPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdfLinkModelPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  roleNames = Field()
  document = Field()
  links = Field()
  page = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QPdfLinkModel]:
    """
    Reads Qt's data member 'QPdfLinkModel * QPdfLinkModelPrivate::q_ptr'.
    """
    #  reads the data member QPdfLinkModel * QPdfLinkModelPrivate::q_ptr
    address = self.uglySide.call('ritual_get_20QPdfLinkModelPrivate5q_ptr')
    from . import QPdfLinkModel
    return QPdfLinkModel._cuteAt(address)

  @roleNames.GET
  def _getRoleNames(self) -> QHash[int, QByteArray]:
    """
    Reads Qt's data member 'QHash<int, QByteArray>
    QPdfLinkModelPrivate::roleNames' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QPdfLinkModelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, QByteArray>
    #      QPdfLinkModelPrivate::roleNames
    address = self.uglySide.call(
        'ritual_get_20QPdfLinkModelPrivate9roleNames',
    )
    from ..QtCore import QByteArray
    return QHash[int, QByteArray]._cuteInside(address, self)

  @document.GET
  def _getDocument(self) -> Optional[QPdfDocument]:
    """
    Reads Qt's data member 'QPdfDocument * QPdfLinkModelPrivate::document'.
    """
    #  reads the data member QPdfDocument * QPdfLinkModelPrivate::document
    address = self.uglySide.call(
        'ritual_get_20QPdfLinkModelPrivate8document',
    )
    from . import QPdfDocument
    return QPdfDocument._cuteAt(address)

  @links.GET
  def _getLinks(self) -> QList[QPdfLink]:
    """
    Reads Qt's data member 'QList<QPdfLink> QPdfLinkModelPrivate::links' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPdfLinkModelPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QPdfLink> QPdfLinkModelPrivate::links
    address = self.uglySide.call('ritual_get_20QPdfLinkModelPrivate5links')
    from . import QPdfLink
    return QList[QPdfLink]._cuteInside(address, self)

  @page.GET
  def _getPage(self) -> int:
    """
    Reads Qt's data member 'int QPdfLinkModelPrivate::page'.
    """
    #  reads the data member int QPdfLinkModelPrivate::page
    return self.uglySide.call('ritual_get_20QPdfLinkModelPrivate4page')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QPdfLinkModel) -> None:
    """
    Writes Qt's data member 'QPdfLinkModel * QPdfLinkModelPrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPdfLinkModel
    if not isinstance(value, (QPdfLinkModel, NoneType)):
      raise TypeException('q_ptr', value, QPdfLinkModel, NoneType)
    #  writes the data member QPdfLinkModel * QPdfLinkModelPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_20QPdfLinkModelPrivate5q_ptr', self._addressOf(value),
    )

  @roleNames.SET
  def _setRoleNames(self, value: QHash[int, QByteArray]) -> None:
    """
    Writes Qt's data member 'QHash<int, QByteArray>
    QPdfLinkModelPrivate::roleNames'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QHash[int, QByteArray](value)
    if not isinstance(value, QHash[int, QByteArray]):
      raise TypeException('roleNames', value, QHash[int, QByteArray])
    #  writes the data member QHash<int, QByteArray>
    #      QPdfLinkModelPrivate::roleNames
    self.uglySide.call(
        'ritual_set_20QPdfLinkModelPrivate9roleNames', self._valueOf(value),
    )

  @document.SET
  def _setDocument(self, value: QPdfDocument) -> None:
    """
    Writes Qt's data member 'QPdfDocument * QPdfLinkModelPrivate::document'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPdfDocument
    if not isinstance(value, (QPdfDocument, NoneType)):
      raise TypeException('document', value, QPdfDocument, NoneType)
    #  writes the data member QPdfDocument * QPdfLinkModelPrivate::document
    self.uglySide.call(
        'ritual_set_20QPdfLinkModelPrivate8document', self._addressOf(value),
    )

  @links.SET
  def _setLinks(self, value: QList[QPdfLink]) -> None:
    """
    Writes Qt's data member 'QList<QPdfLink> QPdfLinkModelPrivate::links'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPdfLink
    if isinstance(value, (list, tuple)):
      value = QList[QPdfLink](value)
    if not isinstance(value, QList[QPdfLink]):
      raise TypeException('links', value, QList[QPdfLink])
    #  writes the data member QList<QPdfLink> QPdfLinkModelPrivate::links
    self.uglySide.call(
        'ritual_set_20QPdfLinkModelPrivate5links', self._valueOf(value),
    )

  @page.SET
  def _setPage(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPdfLinkModelPrivate::page'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('page', value, int)
    #  writes the data member int QPdfLinkModelPrivate::page
    self.uglySide.call('ritual_set_20QPdfLinkModelPrivate4page', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPdfLinkModelPrivate:
    """
    Gives a new QPdfLinkModelPrivate made by Qt's copy constructor: a C++
    QPdfLinkModelPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPdfLinkModelPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPdfLinkModelPrivate:
    """As '__copy__': C++ copies a QPdfLinkModelPrivate whole."""
    return QPdfLinkModelPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPdfLinkModel)
  @overload(NoneType)
  def __init__(self, qq: Optional[QPdfLinkModel]) -> None:
    """
    Notes what was given, for Qt's
    'QPdfLinkModelPrivate::QPdfLinkModelPrivate(QPdfLinkModel *qq)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdflinkmodelprivate.html#QPdfLinkModelPrivate

    Parameters
    ----------

    qq : Optional[QPdfLinkModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPdfLinkModelPrivate::QPdfLinkModelPrivate(QPdfLinkModel *qq)
    self._noteCreation(QPdfLinkModelPrivate, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN20QPdfLinkModelPrivateC1EP13QPdfLinkModel',
        self._addressOf(qq),
    ))

  @overload(THIS)
  def __init__(self, other: QPdfLinkModelPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPdfLinkModelPrivate::QPdfLinkModelPrivate(const QPdfLinkModelPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdflinkmodelprivate.html#QPdfLinkModelPrivate

    Parameters
    ----------

    other : QPdfLinkModelPrivate
      Passed on as a value: Qt reads the C++ QPdfLinkModelPrivate, which
      stays Python's own.
    """
    #  QPdfLinkModelPrivate::QPdfLinkModelPrivate(const QPdfLinkModelPrivate
    #      &other)
    self._noteCreation(QPdfLinkModelPrivate, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN20QPdfLinkModelPrivateC1ERKS_',
        self._valueOf(other),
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

  def q_func(self) -> Optional[QPdfLinkModel]:
    """
    Calls Qt's 'QPdfLinkModel *QPdfLinkModelPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdflinkmodelprivate.html#q_func

    Returns
    -------

    Optional[QPdfLinkModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPdfLinkModel *QPdfLinkModelPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QPdfLinkModelPrivate6q_funcEv')
    from . import QPdfLinkModel
    return QPdfLinkModel._cuteAt(address)

  @staticmethod
  def update(*__, **_) -> Never:
    """
    Qt's 'void QPdfLinkModelPrivate::update()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file:
    member access into incomplete type 'QPdfDocumentPrivate'.
    """
    raise NotImplementedError(
        "'QPdfLinkModelPrivate.update' has no cute function yet. Qt's 'void "
        "QPdfLinkModelPrivate::update()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "member access into incomplete type 'QPdfDocumentPrivate'.")
