"""
QSSGAllocateTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGAllocateTexture to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QDebug
  from ..QtQuick3DUtils import QSSGRenderTextureFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']
  QSSGRenderTextureFormat = WAIT['QSSGRenderTextureFormat']


class QSSGAllocateTexture(QSSGCommand):
  """
  The cute side of Qt's QSSGAllocateTexture: a plain Python object standing
  in front of one C++ QSSGAllocateTexture.

  It is built on the cute 'QSSGCommand', as Qt's QSSGAllocateTexture is built
  on Qt's QSSGCommand, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGAllocateTexture that has a ritual and that
  Python can call so far, 3 names in all: 'format', 'setFormat', 'addDebug'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QSSGAllocateTexture that Python can read are attributes, 1 in all:
  'm_format'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSSGManagedRhiTexturePtr &QSSGAllocateTexture::texture()
    const': gives 'std::unique_ptr<QSSGManagedRhiTexture>', which has no cute
    class yet.
  - Qt's 'void QSSGAllocateTexture::setTexture(const QSSGManagedRhiTexturePtr
    &tex)': names 'QSSGManagedRhiTexturePtr', which has no cute class yet.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSSGAllocateTexture is created at the first use, not by
    'QSSGAllocateTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGAllocateTexture.
  - Each name of Qt's QSSGAllocateTexture that has no cute function yet,
    'setTexture', 'texture', holds a function that raises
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
  __qt_class__ = 'QSSGAllocateTexture'

  #  What C++ makes a QSSGAllocateTexture of, unasked, where a
  #  QSSGAllocateTexture is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSSGAllocateTexture is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSSGRenderTextureFormat',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGAllocateTexture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_format.GET
  def _getM_format(self) -> QSSGRenderTextureFormat:
    """
    Reads Qt's data member 'QSSGRenderTextureFormat
    QSSGAllocateTexture::m_format' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGAllocateTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderTextureFormat
    #      QSSGAllocateTexture::m_format
    address = self.uglySide.call('ritual_get_19QSSGAllocateTexture8m_format')
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    return QSSGRenderTextureFormat._cuteInside(address, self)

  def format(self) -> QSSGRenderTextureFormat:
    """
    Calls Qt's 'QSSGRenderTextureFormat QSSGAllocateTexture::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgallocatetexture.html#format

    Returns
    -------

    QSSGRenderTextureFormat
      A new cute QSSGRenderTextureFormat around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderTextureFormat QSSGAllocateTexture::format() const
    address = self.uglySide.call('ritual_ZNK19QSSGAllocateTexture6formatEv')
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    return QSSGRenderTextureFormat._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_format.SET
  def _setM_format(self, value: QSSGRenderTextureFormat) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureFormat
    QSSGAllocateTexture::m_format'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    if not isinstance(value, QSSGRenderTextureFormat):
      raise TypeException('m_format', value, QSSGRenderTextureFormat)
    #  writes the data member QSSGRenderTextureFormat
    #      QSSGAllocateTexture::m_format
    self.uglySide.call(
        'ritual_set_19QSSGAllocateTexture8m_format', self._valueOf(value),
    )

  @overload(QSSGRenderTextureFormat)
  def setFormat(self, format: QSSGRenderTextureFormat) -> None:
    """
    Calls Qt's 'void QSSGAllocateTexture::setFormat(QSSGRenderTextureFormat
    format)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgallocatetexture.html#setFormat

    Parameters
    ----------

    format : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.
    """
    #  void QSSGAllocateTexture::setFormat(QSSGRenderTextureFormat format)
    self.uglySide.call(
        'ritual_ZN19QSSGAllocateTexture9setFormatE23QSSGRenderTextureFormat',
        self._valueOf(format),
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
    Notes what was given, for Qt's
    'QSSGAllocateTexture::QSSGAllocateTexture()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgallocatetexture.html#QSSGAllocateTexture
    """
    #  QSSGAllocateTexture::QSSGAllocateTexture()
    self._noteCreation(QSSGAllocateTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGAllocateTextureC1Ev',
    ))

  @overload(QSSGRenderTextureFormat)
  def __init__(self, inFormat: QSSGRenderTextureFormat) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAllocateTexture::QSSGAllocateTexture(QSSGRenderTextureFormat
    inFormat)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgallocatetexture.html#QSSGAllocateTexture

    Parameters
    ----------

    inFormat : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.
    """
    #  QSSGAllocateTexture::QSSGAllocateTexture(QSSGRenderTextureFormat
    #      inFormat)
    self._noteCreation(QSSGAllocateTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGAllocateTextureC1E23QSSGRenderTextureFormat',
        self._valueOf(inFormat),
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

  @overload(QDebug)
  def addDebug(self, stream: QDebug) -> None:
    """
    Calls Qt's 'void QSSGAllocateTexture::addDebug(QDebug &stream) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgallocatetexture.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGAllocateTexture::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK19QSSGAllocateTexture8addDebugER6QDebug',
        self._addressOf(stream),
    )

  @staticmethod
  def setTexture(*__, **_) -> Never:
    """
    Qt's 'void QSSGAllocateTexture::setTexture(const QSSGManagedRhiTexturePtr
    &tex)': names 'QSSGManagedRhiTexturePtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGAllocateTexture.setTexture' has no cute function yet. Qt's "
        "'void QSSGAllocateTexture::setTexture(const "
        "QSSGManagedRhiTexturePtr &tex)': names 'QSSGManagedRhiTexturePtr', "
        "which has no cute class yet.")

  @staticmethod
  def texture(*__, **_) -> Never:
    """
    Qt's 'const QSSGManagedRhiTexturePtr &QSSGAllocateTexture::texture()
    const': gives 'std::unique_ptr<QSSGManagedRhiTexture>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QSSGAllocateTexture.texture' has no cute function yet. Qt's "
        "'const QSSGManagedRhiTexturePtr &QSSGAllocateTexture::texture() "
        "const': gives 'std::unique_ptr<QSSGManagedRhiTexture>', which has "
        "no cute class yet.")
