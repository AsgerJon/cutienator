"""
QStaticPlugin binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qplugin.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QJsonObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStaticPlugin(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStaticPlugin: a plain Python object standing in
  front of one C++ QStaticPlugin.

  C++ hands a QStaticPlugin around as a copy, so every C++ QStaticPlugin
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QStaticPlugin that has a ritual and that Python can
  call so far, 1 name in all: 'metaData'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QStaticPlugin that Python
  can read are attributes, 3 in all: 'instance', 'rawMetaDataSize',
  'rawMetaData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStaticPlugin::~QStaticPlugin()': the destructor: Python removes
    its C++ QStaticPlugin by it, and has no other use for it.
  - Qt's 'writes the data member QtPluginInstanceFunction
    QStaticPlugin::instance': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member const void * QStaticPlugin::rawMetaData': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QStaticPlugin is created at the first use, not by
    'QStaticPlugin(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStaticPlugin back gives a copy the ritual made for
    Python, in a new cute QStaticPlugin.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStaticPlugin'

  #  Qt's '~QStaticPlugin()'. Naming it makes this a value class: Python owns
  #  every C++ QStaticPlugin behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QStaticPluginD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStaticPlugin, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  instance = Field()
  rawMetaDataSize = Field()
  rawMetaData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @instance.GET
  def _getInstance(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtPluginInstanceFunction
    QStaticPlugin::instance'.
    """
    #  reads the data member QtPluginInstanceFunction QStaticPlugin::instance
    return self.uglySide.call('ritual_get_13QStaticPlugin8instance')

  @rawMetaDataSize.GET
  def _getRawMetaDataSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype QStaticPlugin::rawMetaDataSize'.
    """
    #  reads the data member qsizetype QStaticPlugin::rawMetaDataSize
    return self.uglySide.call('ritual_get_13QStaticPlugin15rawMetaDataSize')

  @rawMetaData.GET
  def _getRawMetaData(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QStaticPlugin::rawMetaData'.
    """
    #  reads the data member const void * QStaticPlugin::rawMetaData
    return self.uglySide.call('ritual_get_13QStaticPlugin11rawMetaData')

  def metaData(self) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QStaticPlugin::metaData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstaticplugin.html#metaData

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QStaticPlugin::metaData() const
    address = self.uglySide.call('ritual_ZNK13QStaticPlugin8metaDataEv')
    from . import QJsonObject
    return QJsonObject._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rawMetaDataSize.SET
  def _setRawMetaDataSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QStaticPlugin::rawMetaDataSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rawMetaDataSize', value, int)
    #  writes the data member qsizetype QStaticPlugin::rawMetaDataSize
    self.uglySide.call('ritual_set_13QStaticPlugin15rawMetaDataSize', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStaticPlugin:
    """
    Gives a new QStaticPlugin made by Qt's copy constructor: a C++
    QStaticPlugin of its own, which Python owns, holding what this one holds.
    """
    return QStaticPlugin(self)

  def __deepcopy__(self, memo: dict) -> QStaticPlugin:
    """As '__copy__': C++ copies a QStaticPlugin whole."""
    return QStaticPlugin(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QStaticPlugin) -> None:
    """
    Notes what was given, for Qt's 'QStaticPlugin::QStaticPlugin(const
    QStaticPlugin &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstaticplugin.html#QStaticPlugin

    Parameters
    ----------

    other : QStaticPlugin
      Passed on as a value: Qt reads the C++ QStaticPlugin, which stays
      Python's own.
    """
    #  QStaticPlugin::QStaticPlugin(const QStaticPlugin &other)
    self._noteCreation(QStaticPlugin, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QStaticPluginC1ERKS_', self._valueOf(other),
    ))

  @overload(int, int)
  @overload(int, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def __init__(self, i: Optional[int], m: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QStaticPlugin::QStaticPlugin(QtPluginInstanceFunction i,
    QtPluginMetaDataFunction m)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qstaticplugin.html#QStaticPlugin

    Parameters
    ----------

    i : Optional[int]
      The address of a 'QObject *(*)()', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    m : Optional[int]
      The address of a 'QPluginMetaData (*)()', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  QStaticPlugin::QStaticPlugin(QtPluginInstanceFunction i,
    #      QtPluginMetaDataFunction m)
    self._noteCreation(QStaticPlugin, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QStaticPluginC1EPFP7QObjectvEPF15QPluginMetaDatavE',
        i, m,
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


#  Qt's 'QList<QStaticPlugin>': the list of QStaticPlugin, which
#  'QList[QStaticPlugin]' gives. It is made here, so that there is one as
#  soon as there can be a QStaticPlugin.
QList.createSpecialization(
    QStaticPlugin, 'value',
    make='ritual_list_make_QStaticPlugin',
    add='ritual_list_add_QStaticPlugin',
    size='ritual_list_size_QStaticPlugin',
    at='ritual_list_at_QStaticPlugin',
    drop='ritual_list_drop_QStaticPlugin',
)
