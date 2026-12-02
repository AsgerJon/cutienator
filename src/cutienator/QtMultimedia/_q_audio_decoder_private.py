"""
QAudioDecoderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qaudiodecoder_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAudioDecoderPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAudioDecoder


class QAudioDecoderPrivate(QObjectPrivate):
  """
  The cute side of Qt's QAudioDecoderPrivate: a plain Python object standing
  in front of one C++ QAudioDecoderPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QAudioDecoderPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAudioDecoderPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QAudioDecoderPrivate that Python can read are
  attributes, 1 in all: 'unresolvedUrl'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAudioDecoder *QAudioDecoderPrivate::q_func() const': takes
    in Python what 'QAudioDecoder *QAudioDecoderPrivate::q_func()' takes.
  - Qt's 'QAudioDecoderPrivate::~QAudioDecoderPrivate()': the destructor:
    Python never removes a C++ QAudioDecoderPrivate.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QAudioDecoderPrivate is created at the first use, not by
    'QAudioDecoderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAudioDecoderPrivate.
  - Each name of Qt's QAudioDecoderPrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QAudioDecoderPrivate'

  #  A C++ QAudioDecoderPrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAudioDecoderPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAudioDecoderPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  unresolvedUrl = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @unresolvedUrl.GET
  def _getUnresolvedUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QAudioDecoderPrivate::unresolvedUrl' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAudioDecoderPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QUrl QAudioDecoderPrivate::unresolvedUrl
    address = self.uglySide.call(
        'ritual_get_20QAudioDecoderPrivate13unresolvedUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @unresolvedUrl.SET
  def _setUnresolvedUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QAudioDecoderPrivate::unresolvedUrl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('unresolvedUrl', value, QUrl)
    #  writes the data member QUrl QAudioDecoderPrivate::unresolvedUrl
    self.uglySide.call(
        'ritual_set_20QAudioDecoderPrivate13unresolvedUrl',
        self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QAudioDecoderPrivate::QAudioDecoderPrivate(QAudioDecoder *a0)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'createPlatformDecoder'.
    """
    raise NotImplementedError(
        "'QAudioDecoderPrivate.__init__' has no cute function yet. Qt's "
        "'QAudioDecoderPrivate::QAudioDecoderPrivate(QAudioDecoder *a0)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'createPlatformDecoder'.")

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

  def q_func(self) -> Optional[QAudioDecoder]:
    """
    Calls Qt's 'QAudioDecoder *QAudioDecoderPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qaudiodecoderprivate.html#q_func

    Returns
    -------

    Optional[QAudioDecoder]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAudioDecoder *QAudioDecoderPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QAudioDecoderPrivate6q_funcEv')
    from . import QAudioDecoder
    return QAudioDecoder._cuteAt(address)
