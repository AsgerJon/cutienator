"""
QQmlJS::Export binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsscope_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJS::Export to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QTypeRevision


class Export(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::Export: a plain Python object standing in
  front of one C++ QQmlJS::Export.

  C++ hands a QQmlJS::Export around as a copy, so every C++ QQmlJS::Export
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJS::Export that has a ritual and that Python can
  call so far, 4 names in all: 'package', 'type', 'version', 'revision'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QQmlJS::Export that Python can read are attributes, 4 in all:
  'm_package', 'm_type', 'm_version', 'm_revision'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::Export::~Export()': the destructor: Python removes its C++
    QQmlJS::Export by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQmlJS::Export is created at the first use, not by
    'QQmlJS::Export(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJS::Export back gives a copy the ritual made for
    Python, in a new cute QQmlJS::Export.
  - Each name of Qt's QQmlJS::Export that has no cute function yet,
    'isValid', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QQmlJS::Export'

  #  Qt's '~QQmlJS::Export()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlJS::Export behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlJS6ExportD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::Export, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_package = Field()
  m_type = Field()
  m_version = Field()
  m_revision = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_package.GET
  def _getM_package(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJS::Export::m_package'.
    """
    #  reads the data member QString QQmlJS::Export::m_package
    return self.uglySide.call('ritual_get_6QQmlJS6Export9m_package')

  @m_type.GET
  def _getM_type(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJS::Export::m_type'.
    """
    #  reads the data member QString QQmlJS::Export::m_type
    return self.uglySide.call('ritual_get_6QQmlJS6Export6m_type')

  @m_version.GET
  def _getM_version(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision QQmlJS::Export::m_version' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJS::Export. It keeps this object alive while
    it is held.
    """
    #  reads the data member QTypeRevision QQmlJS::Export::m_version
    address = self.uglySide.call('ritual_get_6QQmlJS6Export9m_version')
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @m_revision.GET
  def _getM_revision(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision QQmlJS::Export::m_revision' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJS::Export. It keeps this object alive while
    it is held.
    """
    #  reads the data member QTypeRevision QQmlJS::Export::m_revision
    address = self.uglySide.call('ritual_get_6QQmlJS6Export10m_revision')
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  def package(self) -> str:
    """
    Calls Qt's 'QString QQmlJS::Export::package() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-export.html#package

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJS::Export::package() const
    return self.uglySide.call('ritual_ZNK6QQmlJS6Export7packageEv')

  def type(self) -> str:
    """
    Calls Qt's 'QString QQmlJS::Export::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-export.html#type

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJS::Export::type() const
    return self.uglySide.call('ritual_ZNK6QQmlJS6Export4typeEv')

  def version(self) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlJS::Export::version() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-export.html#version

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlJS::Export::version() const
    address = self.uglySide.call('ritual_ZNK6QQmlJS6Export7versionEv')
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  def revision(self) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlJS::Export::revision() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-export.html#revision

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlJS::Export::revision() const
    address = self.uglySide.call('ritual_ZNK6QQmlJS6Export8revisionEv')
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_package.SET
  def _setM_package(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJS::Export::m_package'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_package', value, str)
    #  writes the data member QString QQmlJS::Export::m_package
    self.uglySide.call('ritual_set_6QQmlJS6Export9m_package', value)

  @m_type.SET
  def _setM_type(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJS::Export::m_type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_type', value, str)
    #  writes the data member QString QQmlJS::Export::m_type
    self.uglySide.call('ritual_set_6QQmlJS6Export6m_type', value)

  @m_version.SET
  def _setM_version(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision QQmlJS::Export::m_version'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('m_version', value, QTypeRevision)
    #  writes the data member QTypeRevision QQmlJS::Export::m_version
    self.uglySide.call(
        'ritual_set_6QQmlJS6Export9m_version', self._valueOf(value),
    )

  @m_revision.SET
  def _setM_revision(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision QQmlJS::Export::m_revision'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('m_revision', value, QTypeRevision)
    #  writes the data member QTypeRevision QQmlJS::Export::m_revision
    self.uglySide.call(
        'ritual_set_6QQmlJS6Export10m_revision', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Export:
    """
    Gives a new QQmlJS::Export made by Qt's copy constructor: a C++
    QQmlJS::Export of its own, which Python owns, holding what this one
    holds.
    """
    return Export(self)

  def __deepcopy__(self, memo: dict) -> Export:
    """As '__copy__': C++ copies a QQmlJS::Export whole."""
    return Export(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::Export::Export()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-export.html#Export
    """
    #  QQmlJS::Export::Export()
    self._noteCreation(Export, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS6ExportC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Export) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::Export::Export(const
    QQmlJS::Export &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-export.html#Export

    Parameters
    ----------

    other : Export
      Passed on as a value: Qt reads the C++ QQmlJS::Export, which stays
      Python's own.
    """
    #  QQmlJS::Export::Export(const QQmlJS::Export &other)
    self._noteCreation(Export, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlJS6ExportC1ERKS0_',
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

  @staticmethod
  def isValid(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJS::Export::isValid() const': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlJS.Export.isValid' has no cute function yet. Qt's 'bool "
        "QQmlJS::Export::isValid() const': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")


#  Qt's 'QList<QQmlJS::Export>': the list of QQmlJS::Export, which
#  'QList[Export]' gives. It is made here, so that there is one as soon as
#  there can be a QQmlJS::Export.
QList.createSpecialization(
    Export, 'value',
    make='ritual_list_make_QQmlJS__Export',
    add='ritual_list_add_QQmlJS__Export',
    size='ritual_list_size_QQmlJS__Export',
    at='ritual_list_at_QQmlJS__Export',
    drop='ritual_list_drop_QQmlJS__Export',
)
