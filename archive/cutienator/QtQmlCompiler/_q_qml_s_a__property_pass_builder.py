"""
QQmlSA::PropertyPassBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsa_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlSA::PropertyPassBuilder to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QQmlSA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PropertyPassBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlSA::PropertyPassBuilder: a plain Python object
  standing in front of one C++ QQmlSA::PropertyPassBuilder.

  What exists
  -----------

  Every function of Qt's QQmlSA::PropertyPassBuilder that has a ritual and
  that Python can call so far, 6 names in all: 'withOnBinding', 'withOnRead',
  'withOnCall', 'withOnWrite', 'registerOn', 'registerOnBuiltin'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlSA::PropertyPassBuilder that Python can read are attributes, 1 in all:
  'm_passManager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlSA::PropertyPassBuilder::~PropertyPassBuilder()': the
    destructor: Python never removes a C++ QQmlSA::PropertyPassBuilder.

  What has no ritual
  ------------------

  5 of the 13 functions Qt declares: 5 forbidden.

  What to expect
  --------------

  - The C++ QQmlSA::PropertyPassBuilder is created at the first use, not by
    'QQmlSA::PropertyPassBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlSA::PropertyPassBuilder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSA::PropertyPassBuilder'

  #  What C++ makes a QQmlSA::PropertyPassBuilder of, unasked, where a
  #  QQmlSA::PropertyPassBuilder is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQmlSA::PropertyPassBuilder is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQmlSA.PassManager',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSA::PropertyPassBuilder, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_passManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_passManager.GET
  def _getM_passManager(self) -> Optional[QQmlSA.PassManager]:
    """
    Reads Qt's data member 'QQmlSA::PassManager *
    QQmlSA::PropertyPassBuilder::m_passManager'.
    """
    #  reads the data member PassManager *
    #      QQmlSA::PropertyPassBuilder::m_passManager
    address = self.uglySide.call(
        'ritual_get_6QQmlSA19PropertyPassBuilder13m_passManager',
    )
    return QQmlSA.PassManager._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_passManager.SET
  def _setM_passManager(self, value: QQmlSA.PassManager) -> None:
    """
    Writes Qt's data member 'QQmlSA::PassManager *
    QQmlSA::PropertyPassBuilder::m_passManager'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlSA.PassManager, NoneType)):
      raise TypeException(
          'm_passManager', value, QQmlSA.PassManager, NoneType)
    #  writes the data member PassManager *
    #      QQmlSA::PropertyPassBuilder::m_passManager
    self.uglySide.call(
        'ritual_set_6QQmlSA19PropertyPassBuilder13m_passManager',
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

  @overload(WAIT['QQmlSA.PassManager'])
  @overload(NoneType)
  def __init__(self, passManager: Optional[QQmlSA.PassManager]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::PropertyPassBuilder::PropertyPassBuilder(PassManager
    *passManager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-propertypassbuilder.html

    Parameters
    ----------

    passManager : Optional[QQmlSA.PassManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlSA::PropertyPassBuilder::PropertyPassBuilder(PassManager
    #      *passManager)
    self._noteCreation(PropertyPassBuilder, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA19PropertyPassBuilderC1EPNS_11PassManagerE',
        self._addressOf(passManager),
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

  @overload(int)
  @overload(NoneType)
  def withOnBinding(
      self,
      onBinding: Optional[int],
  ) -> Optional[PropertyPassBuilder]:
    """
    Calls Qt's 'PropertyPassBuilder
    &QQmlSA::PropertyPassBuilder::withOnBinding(GenericPropertyPass::
    OnBinding onBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-propertypassbuilder.html#withOnBinding

    Parameters
    ----------

    onBinding : Optional[int]
      The address of a 'void (*)(QQmlSA::PropertyPass *, const
      QQmlSA::Element &, const QString &, const QQmlSA::Binding &, const
      QQmlSA::Element &, const QQmlSA::Element &)', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    Optional[PropertyPassBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  PropertyPassBuilder
    #      &QQmlSA::PropertyPassBuilder::withOnBinding(GenericPropertyPass::
    #      OnBinding onBinding)
    address = self.uglySide.call(
        'ritual_ZN6QQmlSA19PropertyPassBuilder13withOnBindingEPFvPNS_12Prop'
        'ertyPassERKNS_7ElementERK7QStringRKNS_7BindingES5_S5_E',
        onBinding,
    )
    return PropertyPassBuilder._cuteAt(address)

  @overload(int)
  @overload(NoneType)
  def withOnRead(
      self,
      onRead: Optional[int],
  ) -> Optional[PropertyPassBuilder]:
    """
    Calls Qt's 'PropertyPassBuilder
    &QQmlSA::PropertyPassBuilder::withOnRead(GenericPropertyPass::OnRead
    onRead)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-propertypassbuilder.html#withOnRead

    Parameters
    ----------

    onRead : Optional[int]
      The address of a 'void (*)(QQmlSA::PropertyPass *, const
      QQmlSA::Element &, const QString &, const QQmlSA::Element &,
      QQmlSA::SourceLocation)', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    Optional[PropertyPassBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  PropertyPassBuilder
    #      &QQmlSA::PropertyPassBuilder::withOnRead(GenericPropertyPass::
    #      OnRead onRead)
    address = self.uglySide.call(
        'ritual_ZN6QQmlSA19PropertyPassBuilder10withOnReadEPFvPNS_12Propert'
        'yPassERKNS_7ElementERK7QStringS5_NS_14SourceLocationEE',
        onRead,
    )
    return PropertyPassBuilder._cuteAt(address)

  @overload(int)
  @overload(NoneType)
  def withOnCall(
      self,
      onCall: Optional[int],
  ) -> Optional[PropertyPassBuilder]:
    """
    Calls Qt's 'PropertyPassBuilder
    &QQmlSA::PropertyPassBuilder::withOnCall(GenericPropertyPass::OnCall
    onCall)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-propertypassbuilder.html#withOnCall

    Parameters
    ----------

    onCall : Optional[int]
      The address of a 'void (*)(QQmlSA::PropertyPass *, const
      QQmlSA::Element &, const QString &, const QQmlSA::Element &,
      QQmlSA::SourceLocation)', which no cute class stands for, as a number:
      an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    Optional[PropertyPassBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  PropertyPassBuilder
    #      &QQmlSA::PropertyPassBuilder::withOnCall(GenericPropertyPass::
    #      OnCall onCall)
    address = self.uglySide.call(
        'ritual_ZN6QQmlSA19PropertyPassBuilder10withOnCallEPFvPNS_12Propert'
        'yPassERKNS_7ElementERK7QStringS5_NS_14SourceLocationEE',
        onCall,
    )
    return PropertyPassBuilder._cuteAt(address)

  @overload(int)
  @overload(NoneType)
  def withOnWrite(
      self,
      onWrite: Optional[int],
  ) -> Optional[PropertyPassBuilder]:
    """
    Calls Qt's 'PropertyPassBuilder
    &QQmlSA::PropertyPassBuilder::withOnWrite(GenericPropertyPass::OnWrite
    onWrite)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-propertypassbuilder.html#withOnWrite

    Parameters
    ----------

    onWrite : Optional[int]
      The address of a 'void (*)(QQmlSA::PropertyPass *, const
      QQmlSA::Element &, const QString &, const QQmlSA::Element &, const
      QQmlSA::Element &, QQmlSA::SourceLocation)', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    Returns
    -------

    Optional[PropertyPassBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  PropertyPassBuilder
    #      &QQmlSA::PropertyPassBuilder::withOnWrite(GenericPropertyPass::
    #      OnWrite onWrite)
    address = self.uglySide.call(
        'ritual_ZN6QQmlSA19PropertyPassBuilder11withOnWriteEPFvPNS_12Proper'
        'tyPassERKNS_7ElementERK7QStringS5_S5_NS_14SourceLocationEE',
        onWrite,
    )
    return PropertyPassBuilder._cuteAt(address)

  @overload(str, str, str)
  def registerOn(self, module: str, type: str, property: str) -> None:
    """
    Calls Qt's 'void QQmlSA::PropertyPassBuilder::registerOn(QAnyStringView
    module, QAnyStringView type, QAnyStringView property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-propertypassbuilder.html#registerOn

    Parameters
    ----------

    module : str
      Passed on as it is: a QString is made of it for the call.

    type : str
      Passed on as it is: a QString is made of it for the call.

    property : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlSA::PropertyPassBuilder::registerOn(QAnyStringView module,
    #      QAnyStringView type, QAnyStringView property)
    self.uglySide.call(
        'ritual_ZN6QQmlSA19PropertyPassBuilder10registerOnE14QAnyStringView'
        'S1_S1_',
        module, type, property,
    )

  @overload(str, str)
  def registerOnBuiltin(self, type: str, property: str) -> None:
    """
    Calls Qt's 'void
    QQmlSA::PropertyPassBuilder::registerOnBuiltin(QAnyStringView type,
    QAnyStringView property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-propertypassbuilder.html#registerOnBuiltin

    Parameters
    ----------

    type : str
      Passed on as it is: a QString is made of it for the call.

    property : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlSA::PropertyPassBuilder::registerOnBuiltin(QAnyStringView
    #      type, QAnyStringView property)
    self.uglySide.call(
        'ritual_ZN6QQmlSA19PropertyPassBuilder17registerOnBuiltinE14QAnyStr'
        'ingViewS1_',
        type, property,
    )
