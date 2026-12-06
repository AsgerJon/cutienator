"""
QFormDataBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qformdatabuilder.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QFormDataPartBuilder, QHttpMultiPart


class QFormDataBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFormDataBuilder: a plain Python object standing in
  front of one C++ QFormDataBuilder.

  What exists
  -----------

  Every function of Qt's QFormDataBuilder that has a ritual and that Python
  can call so far, 4 names in all: 'swap', 'part', 'buildMultiPart',
  'd_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QFormDataBuilder that Python can read are attributes, 1 in
  all: 'd_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFormDataBuilder::QFormDataBuilder(QFormDataBuilder &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QFormDataBuilder &QFormDataBuilder::operator=(QFormDataBuilder
    &&other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QFormDataBuilder::~QFormDataBuilder()': the destructor: Python
    never removes a C++ QFormDataBuilder.
  - Qt's 'const QFormDataBuilderPrivate *QFormDataBuilder::d_func() const':
    takes in Python what 'QFormDataBuilderPrivate
    *QFormDataBuilder::d_func()' takes.
  - Qt's 'writes the data member QFormDataBuilderPrivate *
    QFormDataBuilder::d_ptr': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QFormDataBuilder is created at the first use, not by
    'QFormDataBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFormDataBuilder.
  """

  #  The enums Qt writes inside QFormDataBuilder, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Option(CuteFlags, scoped=True):
    """
    The flags enum 'QFormDataBuilder::Option' of Qt, with the 5 names Qt
    gives in it. Qt names the type of its combinations
    'QFormDataBuilder::Options'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    Default = 0x0
    OmitRfc8187EncodedFilename = 0x1
    UseRfc7578PercentEncodedFilename = 0x2
    PreferLatin1EncodedFilename = 0x4
    StrictRfc7578 = 0x3

  Options = Option

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFormDataBuilder'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFormDataBuilder, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[int]:
    """
    Reads Qt's data member 'QFormDataBuilderPrivate *
    QFormDataBuilder::d_ptr'.
    """
    #  reads the data member QFormDataBuilderPrivate *
    #      QFormDataBuilder::d_ptr
    return self.uglySide.call('ritual_get_16QFormDataBuilder5d_ptr')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QFormDataBuilder::QFormDataBuilder()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qformdatabuilder.html#QFormDataBuilder
    """
    #  QFormDataBuilder::QFormDataBuilder()
    self._noteCreation(QFormDataBuilder, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN16QFormDataBuilderC1Ev',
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

  @overload(THIS)
  def swap(self, other: QFormDataBuilder) -> None:
    """
    Calls Qt's 'void QFormDataBuilder::swap(QFormDataBuilder &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qformdatabuilder.html#swap

    Parameters
    ----------

    other : QFormDataBuilder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QFormDataBuilder::swap(QFormDataBuilder &other)
    self.uglySide.call(
        'ritual_ZN16QFormDataBuilder4swapERS_', self._addressOf(other),
    )

  @overload(str)
  def part(self, name: str) -> QFormDataPartBuilder:
    """
    Calls Qt's 'QFormDataPartBuilder QFormDataBuilder::part(QAnyStringView
    name)'.

    Qt's own words: https://doc.qt.io/qt-6/qformdatabuilder.html#part

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QFormDataPartBuilder
      A new cute QFormDataPartBuilder around the copy Qt gave back. Python
      owns it.
    """
    #  QFormDataPartBuilder QFormDataBuilder::part(QAnyStringView name)
    address = self.uglySide.call(
        'ritual_ZN16QFormDataBuilder4partE14QAnyStringView', name,
    )
    from . import QFormDataPartBuilder
    return QFormDataPartBuilder._cuteOwning(address)

  @overload()
  @overload(Options)
  def buildMultiPart(
      self,
      options: Options = Options(),
  ) -> Optional[QHttpMultiPart]:
    """
    Calls Qt's 'std::unique_ptr<QHttpMultiPart>
    QFormDataBuilder::buildMultiPart(Options options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qformdatabuilder.html#buildMultiPart

    Parameters
    ----------

    options : Options
      Passed on as its number. May be left out, as in Qt: it is then
      Options().

    Returns
    -------

    Optional[QHttpMultiPart]
      The object Qt gave out of its std::unique_ptr<QHttpMultiPart>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QHttpMultiPart>
    #      QFormDataBuilder::buildMultiPart(Options options)
    address = self.uglySide.call(
        'ritual_ZN16QFormDataBuilder14buildMultiPartE6QFlagsINS_6OptionEE',
        options.value,
    )
    from . import QHttpMultiPart
    return QHttpMultiPart._cuteTaken(address)

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QFormDataBuilderPrivate *QFormDataBuilder::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qformdatabuilder.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QFormDataBuilderPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QFormDataBuilderPrivate *QFormDataBuilder::d_func()
    return self.uglySide.call('ritual_ZN16QFormDataBuilder6d_funcEv')
