"""
Qt3DRender::QShaderProgramPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qshaderprogram_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QShaderProgramPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QShaderProgramPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QShaderProgramPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QShaderProgramPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QShaderProgramPrivate is built on Qt's Qt3DCore::QNodePrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QShaderProgramPrivate that has a ritual
  and that Python can call so far, 5 names in all: 'q_func', 'setLog',
  'setStatus', 'deincludify', 'resolveAutoBindingIndices'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QShaderProgramPrivate that Python can read are attributes, 9 in
  all: 'm_vertexShaderCode', 'm_tessControlShaderCode',
  'm_tessEvalShaderCode', 'm_geometryShaderCode', 'm_fragmentShaderCode',
  'm_computeShaderCode', 'm_log', 'm_status', 'm_format'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QShaderProgram *Qt3DRender::QShaderProgramPrivate::q_func()
    const': takes in Python what 'QShaderProgram
    *Qt3DRender::QShaderProgramPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QShaderProgramPrivate is created at the first use,
    not by 'Qt3DRender::QShaderProgramPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QShaderProgramPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArray, str)
  def deincludify(contents: QByteArray, filePath: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    Qt3DRender::QShaderProgramPrivate::deincludify(const QByteArray
    &contents, const QString &filePath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogramprivate.html#deincludify

    Parameters
    ----------

    contents : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray Qt3DRender::QShaderProgramPrivate::deincludify(const
    #      QByteArray &contents, const QString &filePath)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender21QShaderProgramPrivate11deincludifyERK10QByt'
        'eArrayRK7QString',
        CuteMixin._valueOf(contents), filePath,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(str)
  def deincludify(filePath: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    Qt3DRender::QShaderProgramPrivate::deincludify(const QString &filePath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogramprivate.html#deincludify

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray Qt3DRender::QShaderProgramPrivate::deincludify(const
    #      QString &filePath)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender21QShaderProgramPrivate11deincludifyERK7QStri'
        'ng',
        filePath,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QByteArray, int, int, int)
  def resolveAutoBindingIndices(
      content: QByteArray,
      currentBinding: int,
      currentInputLocation: int,
      currentOutputLocation: int,
  ) -> Tuple[QByteArray, int, int, int]:
    """
    Calls Qt's 'QByteArray
    Qt3DRender::QShaderProgramPrivate::resolveAutoBindingIndices(const
    QByteArray &content, int &currentBinding, int &currentInputLocation, int
    &currentOutputLocation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogramprivate.html

    Parameters
    ----------

    content : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    currentBinding : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    currentInputLocation : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    currentOutputLocation : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[QByteArray, int, int, int]
      A new cute QByteArray around the copy Qt gave back. Python owns it.
      Then what Qt left in 'currentBinding', 'currentInputLocation' and
      'currentOutputLocation'.
    """
    #  QByteArray
    #      Qt3DRender::QShaderProgramPrivate::resolveAutoBindingIndices(const
    #      QByteArray &content, int &currentBinding, int
    #      &currentInputLocation, int &currentOutputLocation)
    currentBinding = ctypes.c_int(currentBinding)
    currentInputLocation = ctypes.c_int(currentInputLocation)
    currentOutputLocation = ctypes.c_int(currentOutputLocation)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender21QShaderProgramPrivate25resolveAutoBindingIn'
        'dicesERK10QByteArrayRiS4_S4_',
        CuteMixin._valueOf(content), ctypes.addressof(currentBinding),
        ctypes.addressof(currentInputLocation),
        ctypes.addressof(currentOutputLocation),
    )
    from ..QtCore import QByteArray
    given = QByteArray._cuteOwning(address)
    return (
        given, currentBinding.value, currentInputLocation.value,
        currentOutputLocation.value
    )

  @staticmethod
  @overload(QByteArray)
  def resolveAutoBindingIndices(content: QByteArray) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    Qt3DRender::QShaderProgramPrivate::resolveAutoBindingIndices(const
    QByteArray &content)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogramprivate.html

    Parameters
    ----------

    content : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray
    #      Qt3DRender::QShaderProgramPrivate::resolveAutoBindingIndices(const
    #      QByteArray &content)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender21QShaderProgramPrivate25resolveAutoBindingIn'
        'dicesERK10QByteArray',
        CuteMixin._valueOf(content),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QShaderProgramPrivate'

  #  A C++ Qt3DRender::QShaderProgramPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QShaderProgramPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QShaderProgramPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_vertexShaderCode = Field()
  m_tessControlShaderCode = Field()
  m_tessEvalShaderCode = Field()
  m_geometryShaderCode = Field()
  m_fragmentShaderCode = Field()
  m_computeShaderCode = Field()
  m_log = Field()
  m_status = Field()
  m_format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexShaderCode.GET
  def _getM_vertexShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_vertexShaderCode' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QShaderProgramPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_vertexShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QShaderProgramPrivate18m_vertexShaderCode',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_tessControlShaderCode.GET
  def _getM_tessControlShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_tessControlShaderCode' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_tessControlShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QShaderProgramPrivate23m_tessControlShade'
        'rCode',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_tessEvalShaderCode.GET
  def _getM_tessEvalShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_tessEvalShaderCode' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_tessEvalShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QShaderProgramPrivate20m_tessEvalShaderCo'
        'de',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_geometryShaderCode.GET
  def _getM_geometryShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_geometryShaderCode' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_geometryShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QShaderProgramPrivate20m_geometryShaderCo'
        'de',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_fragmentShaderCode.GET
  def _getM_fragmentShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_fragmentShaderCode' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::QShaderProgramPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_fragmentShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QShaderProgramPrivate20m_fragmentShaderCo'
        'de',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_computeShaderCode.GET
  def _getM_computeShaderCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_computeShaderCode' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QShaderProgramPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_computeShaderCode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender21QShaderProgramPrivate19m_computeShaderCod'
        'e',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_log.GET
  def _getM_log(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DRender::QShaderProgramPrivate::m_log'.
    """
    #  reads the data member QString Qt3DRender::QShaderProgramPrivate::m_log
    return self.uglySide.call(
        'ritual_get_10Qt3DRender21QShaderProgramPrivate5m_log',
    )

  @m_status.GET
  def _getM_status(self) -> Qt3DRender.QShaderProgram.Status:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram::Status
    Qt3DRender::QShaderProgramPrivate::m_status'.
    """
    #  reads the data member QShaderProgram::Status
    #      Qt3DRender::QShaderProgramPrivate::m_status
    return Qt3DRender.QShaderProgram.Status(self.uglySide.call(
        'ritual_get_10Qt3DRender21QShaderProgramPrivate8m_status',
    ))

  @m_format.GET
  def _getM_format(self) -> Qt3DRender.QShaderProgram.Format:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram::Format
    Qt3DRender::QShaderProgramPrivate::m_format'.
    """
    #  reads the data member QShaderProgram::Format
    #      Qt3DRender::QShaderProgramPrivate::m_format
    return Qt3DRender.QShaderProgram.Format(self.uglySide.call(
        'ritual_get_10Qt3DRender21QShaderProgramPrivate8m_format',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vertexShaderCode.SET
  def _setM_vertexShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_vertexShaderCode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_vertexShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_vertexShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QShaderProgramPrivate18m_vertexShaderCode',
        self._valueOf(value),
    )

  @m_tessControlShaderCode.SET
  def _setM_tessControlShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_tessControlShaderCode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_tessControlShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_tessControlShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QShaderProgramPrivate23m_tessControlShade'
        'rCode',
        self._valueOf(value),
    )

  @m_tessEvalShaderCode.SET
  def _setM_tessEvalShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_tessEvalShaderCode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_tessEvalShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_tessEvalShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QShaderProgramPrivate20m_tessEvalShaderCo'
        'de',
        self._valueOf(value),
    )

  @m_geometryShaderCode.SET
  def _setM_geometryShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_geometryShaderCode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_geometryShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_geometryShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QShaderProgramPrivate20m_geometryShaderCo'
        'de',
        self._valueOf(value),
    )

  @m_fragmentShaderCode.SET
  def _setM_fragmentShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_fragmentShaderCode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_fragmentShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_fragmentShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QShaderProgramPrivate20m_fragmentShaderCo'
        'de',
        self._valueOf(value),
    )

  @m_computeShaderCode.SET
  def _setM_computeShaderCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::QShaderProgramPrivate::m_computeShaderCode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_computeShaderCode', value, QByteArray)
    #  writes the data member QByteArray
    #      Qt3DRender::QShaderProgramPrivate::m_computeShaderCode
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QShaderProgramPrivate19m_computeShaderCod'
        'e',
        self._valueOf(value),
    )

  @m_log.SET
  def _setM_log(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DRender::QShaderProgramPrivate::m_log'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_log', value, str)
    #  writes the data member QString
    #      Qt3DRender::QShaderProgramPrivate::m_log
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QShaderProgramPrivate5m_log', value,
    )

  @m_status.SET
  def _setM_status(self, value: Qt3DRender.QShaderProgram.Status) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram::Status
    Qt3DRender::QShaderProgramPrivate::m_status'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QShaderProgram.Status):
      raise TypeException(
          'm_status', value, Qt3DRender.QShaderProgram.Status)
    #  writes the data member QShaderProgram::Status
    #      Qt3DRender::QShaderProgramPrivate::m_status
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QShaderProgramPrivate8m_status',
        value.value,
    )

  @m_format.SET
  def _setM_format(self, value: Qt3DRender.QShaderProgram.Format) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram::Format
    Qt3DRender::QShaderProgramPrivate::m_format'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QShaderProgram.Format):
      raise TypeException(
          'm_format', value, Qt3DRender.QShaderProgram.Format)
    #  writes the data member QShaderProgram::Format
    #      Qt3DRender::QShaderProgramPrivate::m_format
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QShaderProgramPrivate8m_format',
        value.value,
    )

  @overload(str)
  def setLog(self, log: str) -> None:
    """
    Calls Qt's 'void Qt3DRender::QShaderProgramPrivate::setLog(const QString
    &log)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogramprivate.html#setLog

    Parameters
    ----------

    log : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DRender::QShaderProgramPrivate::setLog(const QString &log)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender21QShaderProgramPrivate6setLogERK7QString',
        log,
    )

  @overload(Qt3DRender.QShaderProgram.Status)
  def setStatus(self, status: Qt3DRender.QShaderProgram.Status) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QShaderProgramPrivate::setStatus(QShaderProgram::Status
    status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogramprivate.html#setStatus

    Parameters
    ----------

    status : Qt3DRender.QShaderProgram.Status
      Passed on as its number.
    """
    #  void Qt3DRender::QShaderProgramPrivate::setStatus(QShaderProgram::
    #      Status status)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender21QShaderProgramPrivate9setStatusENS_14QShade'
        'rProgram6StatusE',
        status.value,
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
    'Qt3DRender::QShaderProgramPrivate::QShaderProgramPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogramprivate.html
    """
    #  Qt3DRender::QShaderProgramPrivate::QShaderProgramPrivate()
    self._noteCreation(QShaderProgramPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21QShaderProgramPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Calls Qt's 'QShaderProgram *Qt3DRender::QShaderProgramPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderprogramprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QShaderProgram]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QShaderProgram *Qt3DRender::QShaderProgramPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender21QShaderProgramPrivate6q_funcEv',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)
