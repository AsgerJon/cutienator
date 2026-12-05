"""
QQmlTypeModuleVersion binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypemoduleversion_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlTypeModuleVersion to be private: it declares the class in a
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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QTypeRevision
  from . import QQmlTypeModule
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlTypeModule = WAIT['QQmlTypeModule']
  QTypeRevision = WAIT['QTypeRevision']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlTypeModuleVersion(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlTypeModuleVersion: a plain Python object standing
  in front of one C++ QQmlTypeModuleVersion.

  C++ hands a QQmlTypeModuleVersion around as a copy, so every C++
  QQmlTypeModuleVersion behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlTypeModuleVersion yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QQmlTypeModuleVersion
  that Python can read are attributes, 2 in all: 'm_module', 'm_minor'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlTypeModuleVersion &QQmlTypeModuleVersion::operator=(const
    QQmlTypeModuleVersion &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQmlTypeModuleVersion::~QQmlTypeModuleVersion()': the destructor:
    Python removes its C++ QQmlTypeModuleVersion by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQmlTypeModuleVersion is created at the first use, not by
    'QQmlTypeModuleVersion(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlTypeModuleVersion back gives a copy the ritual
    made for Python, in a new cute QQmlTypeModuleVersion.
  - Each name of Qt's QQmlTypeModuleVersion that has no cute function yet,
    'type', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QQmlTypeModuleVersion'

  #  Qt's '~QQmlTypeModuleVersion()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlTypeModuleVersion behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQmlTypeModuleVersionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlTypeModuleVersion, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_module = Field()
  m_minor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_module.GET
  def _getM_module(self) -> Optional[QQmlTypeModule]:
    """
    Reads Qt's data member 'QQmlTypeModule *
    QQmlTypeModuleVersion::m_module'.
    """
    #  reads the data member QQmlTypeModule * QQmlTypeModuleVersion::m_module
    address = self.uglySide.call(
        'ritual_get_21QQmlTypeModuleVersion8m_module',
    )
    from . import QQmlTypeModule
    return QQmlTypeModule._cuteAt(address)

  @m_minor.GET
  def _getM_minor(self) -> int:
    """
    Reads Qt's data member 'quint8 QQmlTypeModuleVersion::m_minor'.
    """
    #  reads the data member quint8 QQmlTypeModuleVersion::m_minor
    return self.uglySide.call('ritual_get_21QQmlTypeModuleVersion7m_minor')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_module.SET
  def _setM_module(self, value: QQmlTypeModule) -> None:
    """
    Writes Qt's data member 'QQmlTypeModule *
    QQmlTypeModuleVersion::m_module'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlTypeModule
    if not isinstance(value, (QQmlTypeModule, NoneType)):
      raise TypeException('m_module', value, QQmlTypeModule, NoneType)
    #  writes the data member QQmlTypeModule *
    #      QQmlTypeModuleVersion::m_module
    self.uglySide.call(
        'ritual_set_21QQmlTypeModuleVersion8m_module',
        self._addressOf(value),
    )

  @m_minor.SET
  def _setM_minor(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QQmlTypeModuleVersion::m_minor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minor', value, int)
    #  writes the data member quint8 QQmlTypeModuleVersion::m_minor
    self.uglySide.call('ritual_set_21QQmlTypeModuleVersion7m_minor', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlTypeModuleVersion:
    """
    Gives a new QQmlTypeModuleVersion made by Qt's copy constructor: a C++
    QQmlTypeModuleVersion of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlTypeModuleVersion(self)

  def __deepcopy__(self, memo: dict) -> QQmlTypeModuleVersion:
    """As '__copy__': C++ copies a QQmlTypeModuleVersion whole."""
    return QQmlTypeModuleVersion(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlTypeModuleVersion::QQmlTypeModuleVersion()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypemoduleversion.html#QQmlTypeModuleVersion
    """
    #  QQmlTypeModuleVersion::QQmlTypeModuleVersion()
    self._noteCreation(QQmlTypeModuleVersion, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlTypeModuleVersionC1Ev',
    ))

  @overload(QQmlTypeModule, QTypeRevision)
  @overload(NoneType, QTypeRevision)
  def __init__(
      self,
      module: Optional[QQmlTypeModule],
      version: QTypeRevision,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlTypeModuleVersion::QQmlTypeModuleVersion(QQmlTypeModule *a0,
    QTypeRevision a1)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypemoduleversion.html#QQmlTypeModuleVersion

    Parameters
    ----------

    module : Optional[QQmlTypeModule]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    version : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  QQmlTypeModuleVersion::QQmlTypeModuleVersion(QQmlTypeModule *a0,
    #      QTypeRevision a1)
    self._noteCreation(QQmlTypeModuleVersion, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN21QQmlTypeModuleVersionC1EP14QQmlTypeModule13QTypeRevisio'
        'n',
        self._addressOf(module), self._valueOf(version),
    ))

  @overload(THIS)
  def __init__(self, o: QQmlTypeModuleVersion) -> None:
    """
    Notes what was given, for Qt's
    'QQmlTypeModuleVersion::QQmlTypeModuleVersion(const QQmlTypeModuleVersion
    &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypemoduleversion.html#QQmlTypeModuleVersion

    Parameters
    ----------

    o : QQmlTypeModuleVersion
      Passed on as a value: Qt reads the C++ QQmlTypeModuleVersion, which
      stays Python's own.
    """
    #  QQmlTypeModuleVersion::QQmlTypeModuleVersion(const
    #      QQmlTypeModuleVersion &a0)
    self._noteCreation(QQmlTypeModuleVersion, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlTypeModuleVersionC1ERKS_', self._valueOf(o),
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
  def type(*__, **_) -> Never:
    """
    Qt's 'QQmlTypeModuleVersion::type': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlTypeModuleVersion.type' has no cute function yet. Qt's "
        "'QQmlTypeModuleVersion::type': a template: a pattern and no single "
        "function.")


#  Qt's 'QList<QQmlTypeModuleVersion>': the list of QQmlTypeModuleVersion,
#  which 'QList[QQmlTypeModuleVersion]' gives. It is made here, so that there
#  is one as soon as there can be a QQmlTypeModuleVersion.
QList.createSpecialization(
    QQmlTypeModuleVersion, 'value',
    make='ritual_list_make_QQmlTypeModuleVersion',
    add='ritual_list_add_QQmlTypeModuleVersion',
    size='ritual_list_size_QQmlTypeModuleVersion',
    at='ritual_list_at_QQmlTypeModuleVersion',
    drop='ritual_list_drop_QQmlTypeModuleVersion',
)
