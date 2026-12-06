"""
QQuick3DShaderUtilsRenderPassColorAttachment binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DShaderUtilsRenderPassColorAttachment to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QQuick3DShaderUtilsRenderCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject
  from ..QtQuick3DRuntimeRender import QSSGCommand
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DShaderUtilsRenderPassColorAttachment(QQuick3DShaderUtilsRenderCommand):
  """
  The cute side of Qt's QQuick3DShaderUtilsRenderPassColorAttachment: a plain
  Python object standing in front of one C++
  QQuick3DShaderUtilsRenderPassColorAttachment.

  It is built on the cute 'QQuick3DShaderUtilsRenderCommand', as Qt's
  QQuick3DShaderUtilsRenderPassColorAttachment is built on Qt's
  QQuick3DShaderUtilsRenderCommand, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DShaderUtilsRenderPassColorAttachment that
  has a ritual and that Python can call so far, 5 names in all: 'metaObject',
  'tr', 'name', 'setName', 'cloneCommand'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  QQuick3DShaderUtilsRenderPassColorAttachment that Python can read are
  attributes, 2 in all: 'target', 'm_name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    *QQuick3DShaderUtilsRenderPassColorAttachment::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QQuick3DShaderUtilsRenderPassColorAttachment::qt_metacall(QMetaObject::
    Call a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DShaderUtilsRenderPassColorAttachment::
    ~QQuick3DShaderUtilsRenderPassColorAttachment()': the destructor: Python
    never removes a C++ QQuick3DShaderUtilsRenderPassColorAttachment.
  - Qt's 'writes the data member
    QPointer<QQuick3DShaderUtilsRenderPassTexture>
    QQuick3DShaderUtilsRenderPassColorAttachment::target': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DShaderUtilsRenderPassColorAttachment is created at the
    first use, not by 'QQuick3DShaderUtilsRenderPassColorAttachment(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    QQuick3DShaderUtilsRenderPassColorAttachment.
  - Qt tells when it has removed the C++
    QQuick3DShaderUtilsRenderPassColorAttachment. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString
    QQuick3DShaderUtilsRenderPassColorAttachment::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpasscolorattachment.html

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DShaderUtilsRenderPassColorAttachment::tr(const char
    #      *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN44QQuick3DShaderUtilsRenderPassColorAttachment2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DShaderUtilsRenderPassColorAttachment'

  #  A C++ QQuick3DShaderUtilsRenderPassColorAttachment Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DShaderUtilsRenderPassColorAttachment'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DShaderUtilsRenderPassColorAttachment,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  target = Field()
  m_name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.GET
  def _getTarget(self) -> Optional[QQuick3DShaderUtilsRenderPassTexture]:
    """
    Reads Qt's data member 'QPointer<QQuick3DShaderUtilsRenderPassTexture>
    QQuick3DShaderUtilsRenderPassColorAttachment::target'.
    """
    #  reads the data member QPointer<QQuick3DShaderUtilsRenderPassTexture>
    #      QQuick3DShaderUtilsRenderPassColorAttachment::target
    address = self.uglySide.call(
        'ritual_get_44QQuick3DShaderUtilsRenderPassColorAttachment6target',
    )
    from . import QQuick3DShaderUtilsRenderPassTexture
    return QQuick3DShaderUtilsRenderPassTexture._cuteAt(address)

  @m_name.GET
  def _getM_name(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QQuick3DShaderUtilsRenderPassColorAttachment::m_name' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DShaderUtilsRenderPassColorAttachment. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray
    #      QQuick3DShaderUtilsRenderPassColorAttachment::m_name
    address = self.uglySide.call(
        'ritual_get_44QQuick3DShaderUtilsRenderPassColorAttachment6m_name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuick3DShaderUtilsRenderPassColorAttachment::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpasscolorattachment.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *QQuick3DShaderUtilsRenderPassColorAttachment::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK44QQuick3DShaderUtilsRenderPassColorAttachment10metaObje'
        'ctEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QQuick3DShaderUtilsRenderPassColorAttachment::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpasscolorattachment.html

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QQuick3DShaderUtilsRenderPassColorAttachment::name() const
    address = self.uglySide.call(
        'ritual_ZNK44QQuick3DShaderUtilsRenderPassColorAttachment4nameEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QQuick3DShaderUtilsRenderPassColorAttachment::m_name'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_name', value, QByteArray)
    #  writes the data member QByteArray
    #      QQuick3DShaderUtilsRenderPassColorAttachment::m_name
    self.uglySide.call(
        'ritual_set_44QQuick3DShaderUtilsRenderPassColorAttachment6m_name',
        self._valueOf(value),
    )

  @overload(QByteArray)
  def setName(self, newName: QByteArray) -> None:
    """
    Calls Qt's 'void
    QQuick3DShaderUtilsRenderPassColorAttachment::setName(const QByteArray
    &newName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpasscolorattachment.html

    Parameters
    ----------

    newName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QQuick3DShaderUtilsRenderPassColorAttachment::setName(const
    #      QByteArray &newName)
    self.uglySide.call(
        'ritual_ZN44QQuick3DShaderUtilsRenderPassColorAttachment7setNameERK'
        '10QByteArray',
        self._valueOf(newName),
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
    'QQuick3DShaderUtilsRenderPassColorAttachment::
    QQuick3DShaderUtilsRenderPassColorAttachment()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpasscolorattachment.html
    """
    #  QQuick3DShaderUtilsRenderPassColorAttachment::
    #      QQuick3DShaderUtilsRenderPassColorAttachment()
    self._noteCreation(
        QQuick3DShaderUtilsRenderPassColorAttachment,
        lambda: Rituals.callFrom(
            'QtQuick3D',
            'ritual_ZN44QQuick3DShaderUtilsRenderPassColorAttachmentC1Ev',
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

  def cloneCommand(self) -> Optional[QSSGCommand]:
    """
    Calls Qt's 'QSSGCommand
    *QQuick3DShaderUtilsRenderPassColorAttachment::cloneCommand()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpasscolorattachment.html

    Returns
    -------

    Optional[QSSGCommand]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGCommand
    #      *QQuick3DShaderUtilsRenderPassColorAttachment::cloneCommand()
    ritual = (
        'ritual_ZN44QQuick3DShaderUtilsRenderPassColorAttachment12cloneComm'
        'andEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN44QQuick3DShaderUtilsRenderPassColorAttachment12clo'
          'neCommandEv')
    address = self.uglySide.call(ritual)
    from ..QtQuick3DRuntimeRender import QSSGCommand
    return QSSGCommand._cuteAt(address)
