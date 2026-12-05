"""
QQuick3DShaderUtilsRenderPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DShaderUtilsRenderPass to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QQuick3DShaderUtilsRenderCommand, QQuick3DShaderUtilsShader
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DShaderUtilsRenderCommand = WAIT['QQuick3DShaderUtilsRenderCommand']
  QQuick3DShaderUtilsShader = WAIT['QQuick3DShaderUtilsShader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DShaderUtilsRenderPass(QQuick3DObject):
  """
  The cute side of Qt's QQuick3DShaderUtilsRenderPass: a plain Python object
  standing in front of one C++ QQuick3DShaderUtilsRenderPass.

  It is built on the cute 'QQuick3DObject', as Qt's
  QQuick3DShaderUtilsRenderPass is built on Qt's QQuick3DObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DShaderUtilsRenderPass that has a ritual and
  that Python can call so far, 11 names in all: 'metaObject', 'tr',
  'qmlAppendCommand', 'qmlCommandAt', 'qmlCommandCount', 'qmlCommandClear',
  'qmlAppendShader', 'qmlShaderAt', 'qmlShaderCount', 'qmlShaderClear',
  'changed'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QQuick3DShaderUtilsRenderPass that Python can read are
  attributes, 2 in all: 'm_commands', 'outputBuffer'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DShaderUtilsRenderPass::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuick3DShaderUtilsRenderPass::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DShaderUtilsRenderPass::~QQuick3DShaderUtilsRenderPass()':
    the destructor: Python never removes a C++ QQuick3DShaderUtilsRenderPass.
  - Qt's 'QQmlListProperty<QQuick3DShaderUtilsRenderCommand>
    QQuick3DShaderUtilsRenderPass::commands()': gives a type Python has no
    way to take yet.
  - Qt's 'QQmlListProperty<QQuick3DShaderUtilsShader>
    QQuick3DShaderUtilsRenderPass::shaders()': gives a type Python has no way
    to take yet.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DShaderUtilsRenderPass is created at the first use, not by
    'QQuick3DShaderUtilsRenderPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DShaderUtilsRenderPass.
  - Qt tells when it has removed the C++ QQuick3DShaderUtilsRenderPass. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DShaderUtilsRenderPass that has no cute function
    yet, 'commands', 'shaders', holds a function that raises
    'NotImplementedError', and its docstring says why.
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
    Calls Qt's 'QString QQuick3DShaderUtilsRenderPass::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html#tr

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
    #  QString QQuick3DShaderUtilsRenderPass::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN29QQuick3DShaderUtilsRenderPass2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QQuick3DShaderUtilsRenderCommand)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DShaderUtilsRenderCommand)
  @overload(NoneType, NoneType)
  def qmlAppendCommand(
      list: Optional[int],
      command: Optional[QQuick3DShaderUtilsRenderCommand],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DShaderUtilsRenderPass::qmlAppendCommand(
    QQmlListProperty<QQuick3DShaderUtilsRenderCommand> *list,
    QQuick3DShaderUtilsRenderCommand *command)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DShaderUtilsRenderCommand>',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.

    command : Optional[QQuick3DShaderUtilsRenderCommand]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DShaderUtilsRenderPass::qmlAppendCommand(
    #      QQmlListProperty<QQuick3DShaderUtilsRenderCommand> *list,
    #      QQuick3DShaderUtilsRenderCommand *command)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN29QQuick3DShaderUtilsRenderPass16qmlAppendCommandEP16QQml'
        'ListPropertyI32QQuick3DShaderUtilsRenderCommandEPS1_',
        list, CuteMixin._addressOf(command),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlCommandAt(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuick3DShaderUtilsRenderCommand]:
    """
    Calls Qt's 'QQuick3DShaderUtilsRenderCommand
    *QQuick3DShaderUtilsRenderPass::qmlCommandAt(
    QQmlListProperty<QQuick3DShaderUtilsRenderCommand> *list, qsizetype
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html#qmlCommandAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DShaderUtilsRenderCommand>',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DShaderUtilsRenderCommand]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DShaderUtilsRenderCommand
    #      *QQuick3DShaderUtilsRenderPass::qmlCommandAt(
    #      QQmlListProperty<QQuick3DShaderUtilsRenderCommand> *list,
    #      qsizetype index)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN29QQuick3DShaderUtilsRenderPass12qmlCommandAtEP16QQmlList'
        'PropertyI32QQuick3DShaderUtilsRenderCommandEx',
        list, index,
    )
    from . import QQuick3DShaderUtilsRenderCommand
    return QQuick3DShaderUtilsRenderCommand._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlCommandCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DShaderUtilsRenderPass::qmlCommandCount(
    QQmlListProperty<QQuick3DShaderUtilsRenderCommand> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html#qmlCommandCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DShaderUtilsRenderCommand>',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.
    """
    #  qsizetype QQuick3DShaderUtilsRenderPass::qmlCommandCount(
    #      QQmlListProperty<QQuick3DShaderUtilsRenderCommand> *list)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN29QQuick3DShaderUtilsRenderPass15qmlCommandCountEP16QQmlL'
        'istPropertyI32QQuick3DShaderUtilsRenderCommandE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlCommandClear(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DShaderUtilsRenderPass::qmlCommandClear(
    QQmlListProperty<QQuick3DShaderUtilsRenderCommand> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html#qmlCommandClear

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DShaderUtilsRenderCommand>',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.
    """
    #  void QQuick3DShaderUtilsRenderPass::qmlCommandClear(
    #      QQmlListProperty<QQuick3DShaderUtilsRenderCommand> *list)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN29QQuick3DShaderUtilsRenderPass15qmlCommandClearEP16QQmlL'
        'istPropertyI32QQuick3DShaderUtilsRenderCommandE',
        list,
    )

  @staticmethod
  @overload(int, QQuick3DShaderUtilsShader)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DShaderUtilsShader)
  @overload(NoneType, NoneType)
  def qmlAppendShader(
      list: Optional[int],
      shader: Optional[QQuick3DShaderUtilsShader],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DShaderUtilsRenderPass::qmlAppendShader(
    QQmlListProperty<QQuick3DShaderUtilsShader> *list,
    QQuick3DShaderUtilsShader *shader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html#qmlAppendShader

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DShaderUtilsShader>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    shader : Optional[QQuick3DShaderUtilsShader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DShaderUtilsRenderPass::qmlAppendShader(
    #      QQmlListProperty<QQuick3DShaderUtilsShader> *list,
    #      QQuick3DShaderUtilsShader *shader)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN29QQuick3DShaderUtilsRenderPass15qmlAppendShaderEP16QQmlL'
        'istPropertyI25QQuick3DShaderUtilsShaderEPS1_',
        list, CuteMixin._addressOf(shader),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlShaderAt(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuick3DShaderUtilsShader]:
    """
    Calls Qt's 'QQuick3DShaderUtilsShader
    *QQuick3DShaderUtilsRenderPass::qmlShaderAt(
    QQmlListProperty<QQuick3DShaderUtilsShader> *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html#qmlShaderAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DShaderUtilsShader>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DShaderUtilsShader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DShaderUtilsShader *QQuick3DShaderUtilsRenderPass::qmlShaderAt(
    #      QQmlListProperty<QQuick3DShaderUtilsShader> *list, qsizetype
    #      index)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN29QQuick3DShaderUtilsRenderPass11qmlShaderAtEP16QQmlListP'
        'ropertyI25QQuick3DShaderUtilsShaderEx',
        list, index,
    )
    from . import QQuick3DShaderUtilsShader
    return QQuick3DShaderUtilsShader._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlShaderCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DShaderUtilsRenderPass::qmlShaderCount(
    QQmlListProperty<QQuick3DShaderUtilsShader> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html#qmlShaderCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DShaderUtilsShader>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  qsizetype QQuick3DShaderUtilsRenderPass::qmlShaderCount(
    #      QQmlListProperty<QQuick3DShaderUtilsShader> *list)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN29QQuick3DShaderUtilsRenderPass14qmlShaderCountEP16QQmlLi'
        'stPropertyI25QQuick3DShaderUtilsShaderE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlShaderClear(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DShaderUtilsRenderPass::qmlShaderClear(
    QQmlListProperty<QQuick3DShaderUtilsShader> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html#qmlShaderClear

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DShaderUtilsShader>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  void QQuick3DShaderUtilsRenderPass::qmlShaderClear(
    #      QQmlListProperty<QQuick3DShaderUtilsShader> *list)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN29QQuick3DShaderUtilsRenderPass14qmlShaderClearEP16QQmlLi'
        'stPropertyI25QQuick3DShaderUtilsShaderE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DShaderUtilsRenderPass'
  #  The signals Qt declares in QQuick3DShaderUtilsRenderPass, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('changed',)

  #  A C++ QQuick3DShaderUtilsRenderPass Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DShaderUtilsRenderPass'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DShaderUtilsRenderPass, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_commands = Field()
  outputBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_commands.GET
  def _getM_commands(self) -> QList[QQuick3DShaderUtilsRenderCommand]:
    """
    Reads Qt's data member 'QVector<QQuick3DShaderUtilsRenderCommand *>
    QQuick3DShaderUtilsRenderPass::m_commands' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DShaderUtilsRenderPass. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<QQuick3DShaderUtilsRenderCommand *>
    #      QQuick3DShaderUtilsRenderPass::m_commands
    address = self.uglySide.call(
        'ritual_get_29QQuick3DShaderUtilsRenderPass10m_commands',
    )
    from . import QQuick3DShaderUtilsRenderCommand
    return QList[QQuick3DShaderUtilsRenderCommand]._cuteInside(address, self)

  @outputBuffer.GET
  def _getOutputBuffer(self) -> Optional[QQuick3DShaderUtilsBuffer]:
    """
    Reads Qt's data member 'QQuick3DShaderUtilsBuffer *
    QQuick3DShaderUtilsRenderPass::outputBuffer'.
    """
    #  reads the data member QQuick3DShaderUtilsBuffer *
    #      QQuick3DShaderUtilsRenderPass::outputBuffer
    address = self.uglySide.call(
        'ritual_get_29QQuick3DShaderUtilsRenderPass12outputBuffer',
    )
    from . import QQuick3DShaderUtilsBuffer
    return QQuick3DShaderUtilsBuffer._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuick3DShaderUtilsRenderPass::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DShaderUtilsRenderPass::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK29QQuick3DShaderUtilsRenderPass10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_commands.SET
  def _setM_commands(
      self,
      value: QList[QQuick3DShaderUtilsRenderCommand],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QQuick3DShaderUtilsRenderCommand *>
    QQuick3DShaderUtilsRenderPass::m_commands'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuick3DShaderUtilsRenderCommand
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DShaderUtilsRenderCommand](value)
    if not isinstance(value, QList[QQuick3DShaderUtilsRenderCommand]):
      raise TypeException(
          'm_commands', value, QList[QQuick3DShaderUtilsRenderCommand])
    #  writes the data member QVector<QQuick3DShaderUtilsRenderCommand *>
    #      QQuick3DShaderUtilsRenderPass::m_commands
    self.uglySide.call(
        'ritual_set_29QQuick3DShaderUtilsRenderPass10m_commands',
        self._valueOf(value),
    )

  @outputBuffer.SET
  def _setOutputBuffer(self, value: QQuick3DShaderUtilsBuffer) -> None:
    """
    Writes Qt's data member 'QQuick3DShaderUtilsBuffer *
    QQuick3DShaderUtilsRenderPass::outputBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuick3DShaderUtilsBuffer
    if not isinstance(value, (QQuick3DShaderUtilsBuffer, NoneType)):
      raise TypeException(
          'outputBuffer', value, QQuick3DShaderUtilsBuffer, NoneType)
    #  writes the data member QQuick3DShaderUtilsBuffer *
    #      QQuick3DShaderUtilsRenderPass::outputBuffer
    self.uglySide.call(
        'ritual_set_29QQuick3DShaderUtilsRenderPass12outputBuffer',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DShaderUtilsRenderPass::QQuick3DShaderUtilsRenderPass()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html
    """
    #  QQuick3DShaderUtilsRenderPass::QQuick3DShaderUtilsRenderPass()
    self._noteCreation(
        QQuick3DShaderUtilsRenderPass, lambda: Rituals.callFrom(
            'QtQuick3D', 'ritual_ZN29QQuick3DShaderUtilsRenderPassC1Ev',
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

  def changed(self) -> None:
    """
    Calls Qt's 'void QQuick3DShaderUtilsRenderPass::changed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dshaderutilsrenderpass.html#changed
    """
    #  void QQuick3DShaderUtilsRenderPass::changed()
    self.uglySide.call('ritual_ZN29QQuick3DShaderUtilsRenderPass7changedEv')

  @staticmethod
  def commands(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DShaderUtilsRenderCommand>
    QQuick3DShaderUtilsRenderPass::commands()': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DShaderUtilsRenderPass.commands' has no cute function yet. "
        "Qt's 'QQmlListProperty<QQuick3DShaderUtilsRenderCommand> "
        "QQuick3DShaderUtilsRenderPass::commands()': gives a type Python "
        "has no way to take yet.")

  @staticmethod
  def shaders(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DShaderUtilsShader>
    QQuick3DShaderUtilsRenderPass::shaders()': gives a type Python has no way
    to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DShaderUtilsRenderPass.shaders' has no cute function yet. "
        "Qt's 'QQmlListProperty<QQuick3DShaderUtilsShader> "
        "QQuick3DShaderUtilsRenderPass::shaders()': gives a type Python has "
        "no way to take yet.")


#  Qt's 'QList<QQuick3DShaderUtilsRenderPass *>': the list of
#  QQuick3DShaderUtilsRenderPass, which
#  'QList[QQuick3DShaderUtilsRenderPass]' gives. It is made here, so that
#  there is one as soon as there can be a QQuick3DShaderUtilsRenderPass.
QList.createSpecialization(
    QQuick3DShaderUtilsRenderPass, 'address',
    make='ritual_list_make_QQuick3DShaderUtilsRenderPass_ptr',
    add='ritual_list_add_QQuick3DShaderUtilsRenderPass_ptr',
    size='ritual_list_size_QQuick3DShaderUtilsRenderPass_ptr',
    at='ritual_list_at_QQuick3DShaderUtilsRenderPass_ptr',
    drop='ritual_list_drop_QQuick3DShaderUtilsRenderPass_ptr',
)
