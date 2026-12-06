"""
Qt3DRender::QTextureImageDataGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/qtextureimagedatagenerator.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QTextureImageDataGenerator(Qt3DCore.QAbstractFunctor):
  """
  The cute side of Qt's Qt3DRender::QTextureImageDataGenerator: a plain
  Python object standing in front of one C++
  Qt3DRender::QTextureImageDataGenerator.

  It is built on the cute 'Qt3DCore::QAbstractFunctor', as Qt's
  Qt3DRender::QTextureImageDataGenerator is built on Qt's
  Qt3DCore::QAbstractFunctor, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QTextureImageDataGenerator that has a
  ritual and that Python can call so far, 2 names in all: '__call__',
  '__eq__'. None can be made from Python: one comes out of a function of
  another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::QTextureImageDataGenerator::~QTextureImageDataGenerator()':
    the destructor: Python never removes a C++
    Qt3DRender::QTextureImageDataGenerator.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the Cute++ class does not fill in every function it leaves
  open.

  What to expect
  --------------

  - The C++ Qt3DRender::QTextureImageDataGenerator is created at the first
    use, not by 'Qt3DRender::QTextureImageDataGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QTextureImageDataGenerator.
  - Each name of Qt's Qt3DRender::QTextureImageDataGenerator that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QTextureImageDataGenerator'

  #  A C++ Qt3DRender::QTextureImageDataGenerator Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QTextureImageDataGenerator'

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

  def __call__(self) -> Optional[Qt3DRender.QTextureImageData]:
    """
    Calls Qt's 'QTextureImageDataPtr
    Qt3DRender::QTextureImageDataGenerator::operator()()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedatagenerator.html

    Returns
    -------

    Optional[Qt3DRender.QTextureImageData]
      The cute object the QSharedPointer<Qt3DRender::QTextureImageData> Qt
      gave back points at, which holds a copy of it, so the object lives as
      long as Python holds it; None when it points at none.
    """
    #  QTextureImageDataPtr
    #      Qt3DRender::QTextureImageDataGenerator::operator()()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender26QTextureImageDataGeneratorclEv',
    )
    return Qt3DRender.QTextureImageData._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QTextureImageDataGenerator__qsp_Qt3DRender_QTextur'
            'eImageData'))

  @overload(THIS)
  def __eq__(self, other: QTextureImageDataGenerator) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::QTextureImageDataGenerator::operator==(const
    QTextureImageDataGenerator &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtextureimagedatagenerator.html

    Parameters
    ----------

    other : QTextureImageDataGenerator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Qt3DRender::QTextureImageDataGenerator::operator==(const
    #      QTextureImageDataGenerator &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender26QTextureImageDataGeneratoreqERKS0_',
        self._addressOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'Qt3DRender::QTextureImageDataGenerator::QTextureImageDataGenerator()':
    the class is abstract, so C++ cannot make one, and the Cute++ class does
    not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'Qt3DRender.QTextureImageDataGenerator.__init__' has no cute "
        "function yet. Qt's "
        "'Qt3DRender::QTextureImageDataGenerator::QTextureImageDataGenerator"
        "()': the class is abstract, so C++ cannot make one, and the Cute++ "
        "class does not fill in every function it leaves open.")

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
