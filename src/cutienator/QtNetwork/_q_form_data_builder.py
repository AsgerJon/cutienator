"""
QFormDataBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qformdatabuilder.h, Qt 6.12.0. Changes made here are lost, save
#  '__kept_others__', 'swap' and 'part', written by hand on 2026-12-23, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QFormDataPartBuilder, QHttpMultiPart


class QFormDataBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFormDataBuilder: a plain Python object standing in
  front of one C++ QFormDataBuilder.

  Nothing of Qt takes a QFormDataBuilder over once a program made it, so the
  C++ QFormDataBuilder behind a cute one a program made is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes, and its destructor runs then, as it does in C++ at the end of
  a block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QFormDataBuilder that has a ritual and that Python
  can call so far, 3 names in all: 'swap', 'part', 'buildMultiPart'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFormDataBuilder::QFormDataBuilder(QFormDataBuilder &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QFormDataBuilder &QFormDataBuilder::operator=(QFormDataBuilder
    &&other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QFormDataBuilder::~QFormDataBuilder()': the destructor: Python
    removes its C++ QFormDataBuilder by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QFormDataBuilder is created at the first use, not by
    'QFormDataBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QFormDataBuilder a program made when its cute
    object goes, unless Qt was handed its address. One Qt made and handed out
    is Qt's, and stays.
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

  #  Qt's '~QFormDataBuilder()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QFormDataBuilder behind a cute
  #  one a program made, and removes it by this ritual when the cute object
  #  goes.
  __delete_ritual__ = 'ritual_ZN16QFormDataBuilderD1Ev'

  #  The builders this one was swapped with: what a part of it writes into
  #  may be in one of them. Written by hand on 2026-12-23 (the ledger's
  #  P247).
  __kept_others__ = ()

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    others = (*self.__kept_others__, *other.__kept_others__, self, other)
    self.__kept_others__ = other.__kept_others__ = others
    self.uglySide.call(
        'ritual_ZN16QFormDataBuilder4swapERS_', self._valueOf(other),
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
    part = QFormDataPartBuilder._cuteOwning(address)
    #  It writes into this builder: by hand on 2026-12-23 (the ledger's
    #  P247).
    part.__kept_builder__ = self
    return part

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
