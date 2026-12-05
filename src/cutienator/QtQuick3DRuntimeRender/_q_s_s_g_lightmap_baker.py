"""
QSSGLightmapBaker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssglightmapbaker_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGLightmapBaker to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGLightmapBaker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLightmapBaker: a plain Python object standing in
  front of one C++ QSSGLightmapBaker.

  What exists
  -----------

  No function of Qt's QSSGLightmapBaker yet. It can be made from Python, in 1
  way; see '__init__'.

  What has no ritual
  ------------------

  3 of the 4 functions Qt declares: 3 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QSSGLightmapBaker is created at the first use, not by
    'QSSGLightmapBaker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGLightmapBaker.
  - Each name of Qt's QSSGLightmapBaker that has no cute function yet,
    'process', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QSSGLightmapBaker, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum, scoped=True):
    """
    The enum 'QSSGLightmapBaker::Status' of Qt, with the 4 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Preparing = Kee[int](0)
    Running = Kee[int](1)
    Baking = Kee[int](2)
    Finished = Kee[int](3)

  #  The classes Qt writes inside QSSGLightmapBaker, each a class in here as
  #  in C++.

  class Context(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGLightmapBaker::Context: a plain Python object
    standing in front of one C++ QSSGLightmapBaker::Context.

    C++ hands a QSSGLightmapBaker::Context around as a copy, so every C++
    QSSGLightmapBaker::Context behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGLightmapBaker::Context yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGLightmapBaker::Context::~Context()': the destructor: Python
      removes its C++ QSSGLightmapBaker::Context by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGLightmapBaker::Context is created at the first use, not by
      'QSSGLightmapBaker::Context(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGLightmapBaker::Context back gives a copy the
      ritual made for Python, in a new cute QSSGLightmapBaker::Context.
    """

    #  The classes Qt writes inside QSSGLightmapBaker::Context, each a class
    #  in here as in C++.

    class Callbacks(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QSSGLightmapBaker::Context::Callbacks: a plain
      Python object standing in front of one C++
      QSSGLightmapBaker::Context::Callbacks.

      C++ hands a QSSGLightmapBaker::Context::Callbacks around as a copy, so
      every C++ QSSGLightmapBaker::Context::Callbacks behind a cute one is
      Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QSSGLightmapBaker::Context::Callbacks yet. It can
      be made from Python, in 2 ways; see '__init__'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QSSGLightmapBaker::Context::Callbacks::~Callbacks()': the
        destructor: Python removes its C++
        QSSGLightmapBaker::Context::Callbacks by it, and has no other use for
        it.

      What to expect
      --------------

      - The C++ QSSGLightmapBaker::Context::Callbacks is created at the first
        use, not by 'QSSGLightmapBaker::Context::Callbacks(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QSSGLightmapBaker::Context::Callbacks back gives
        a copy the ritual made for Python, in a new cute
        QSSGLightmapBaker::Context::Callbacks.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QSSGLightmapBaker::Context::Callbacks'

      #  Qt's '~QSSGLightmapBaker::Context::Callbacks()'. Naming it makes
      #  this a value class: Python owns every C++
      #  QSSGLightmapBaker::Context::Callbacks behind a cute one, and removes
      #  it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN17QSSGLightmapBaker7Context9CallbacksD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Callbacks:
        """
        Gives a new QSSGLightmapBaker::Context::Callbacks made by Qt's copy
        constructor: a C++ QSSGLightmapBaker::Context::Callbacks of its own,
        which Python owns, holding what this one holds.
        """
        return QSSGLightmapBaker.Context.Callbacks(self)

      def __deepcopy__(self, memo: dict) -> Callbacks:
        """As '__copy__': C++ copies a QSSGLightmapBaker::Context::Callbacks whole."""
        return QSSGLightmapBaker.Context.Callbacks(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QSSGLightmapBaker::Context::Callbacks::Callbacks()', which is called
        at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssglightmapbaker-context-callbacks.html
        """
        #  QSSGLightmapBaker::Context::Callbacks::Callbacks()
        self._noteCreation(
            QSSGLightmapBaker.Context.Callbacks, lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN17QSSGLightmapBaker7Context9CallbacksC1Ev',
            ))

      @overload(THIS)
      def __init__(self, other: QSSGLightmapBaker.Context.Callbacks) -> None:
        """
        Notes what was given, for Qt's
        'QSSGLightmapBaker::Context::Callbacks::Callbacks(const
        QSSGLightmapBaker::Context::Callbacks &other)', which is called at
        the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssglightmapbaker-context-callbacks.html

        Parameters
        ----------

        other : QSSGLightmapBaker.Context.Callbacks
          Passed on as a value: Qt reads the C++
          QSSGLightmapBaker::Context::Callbacks, which stays Python's own.
        """
        #  QSSGLightmapBaker::Context::Callbacks::Callbacks(const
        #      QSSGLightmapBaker::Context::Callbacks &other)
        self._noteCreation(
            QSSGLightmapBaker.Context.Callbacks, lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN17QSSGLightmapBaker7Context9CallbacksC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Environment(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QSSGLightmapBaker::Context::Environment: a plain
      Python object standing in front of one C++
      QSSGLightmapBaker::Context::Environment.

      C++ hands a QSSGLightmapBaker::Context::Environment around as a copy,
      so every C++ QSSGLightmapBaker::Context::Environment behind a cute one
      is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QSSGLightmapBaker::Context::Environment yet. It can
      be made from Python, in 2 ways; see '__init__'. The data members of
      Qt's QSSGLightmapBaker::Context::Environment that Python can read are
      attributes, 3 in all: 'rhiCtx', 'renderer', 'lmOptions'; see the
      section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QSSGLightmapBaker::Context::Environment::~Environment()': the
        destructor: Python removes its C++
        QSSGLightmapBaker::Context::Environment by it, and has no other use
        for it.

      What to expect
      --------------

      - The C++ QSSGLightmapBaker::Context::Environment is created at the
        first use, not by 'QSSGLightmapBaker::Context::Environment(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QSSGLightmapBaker::Context::Environment back
        gives a copy the ritual made for Python, in a new cute
        QSSGLightmapBaker::Context::Environment.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QSSGLightmapBaker::Context::Environment'

      #  Qt's '~QSSGLightmapBaker::Context::Environment()'. Naming it makes
      #  this a value class: Python owns every C++
      #  QSSGLightmapBaker::Context::Environment behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN17QSSGLightmapBaker7Context11EnvironmentD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QSSGLightmapBaker::Context::Environment,
      #  each read and written by rituals of its own. A member that is a
      #  value of a class is read in place: what reading it gives stands for
      #  the member itself, so a change made through it changes this object,
      #  as in C++. One that cannot be changed has no function writing it,
      #  and writing it is refused.
      rhiCtx = Field()
      renderer = Field()
      lmOptions = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @rhiCtx.GET
      def _getRhiCtx(self) -> Optional[QSSGRhiContext]:
        """
        Reads Qt's data member 'QSSGRhiContext *
        QSSGLightmapBaker::Context::Environment::rhiCtx'.
        """
        #  reads the data member QSSGRhiContext *
        #      QSSGLightmapBaker::Context::Environment::rhiCtx
        address = self.uglySide.call(
            'ritual_get_17QSSGLightmapBaker7Context11Environment6rhiCtx',
        )
        from . import QSSGRhiContext
        return QSSGRhiContext._cuteAt(address)

      @renderer.GET
      def _getRenderer(self) -> Optional[QSSGRenderer]:
        """
        Reads Qt's data member 'QSSGRenderer *
        QSSGLightmapBaker::Context::Environment::renderer'.
        """
        #  reads the data member QSSGRenderer *
        #      QSSGLightmapBaker::Context::Environment::renderer
        address = self.uglySide.call(
            'ritual_get_17QSSGLightmapBaker7Context11Environment8renderer',
        )
        from . import QSSGRenderer
        return QSSGRenderer._cuteAt(address)

      @lmOptions.GET
      def _getLmOptions(self) -> QSSGLightmapperOptions:
        """
        Reads Qt's data member 'QSSGLightmapperOptions
        QSSGLightmapBaker::Context::Environment::lmOptions' in place: what it
        gives stands for the member itself, and a change made through it
        changes this QSSGLightmapBaker::Context::Environment. It keeps this
        object alive while it is held.
        """
        #  reads the data member QSSGLightmapperOptions
        #      QSSGLightmapBaker::Context::Environment::lmOptions
        address = self.uglySide.call(
            'ritual_get_17QSSGLightmapBaker7Context11Environment9lmOptions',
        )
        from . import QSSGLightmapperOptions
        return QSSGLightmapperOptions._cuteInside(address, self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @rhiCtx.SET
      def _setRhiCtx(self, value: QSSGRhiContext) -> None:
        """
        Writes Qt's data member 'QSSGRhiContext *
        QSSGLightmapBaker::Context::Environment::rhiCtx'. Anything but what
        the member holds is refused with 'TypeException'.
        """
        from . import QSSGRhiContext
        if not isinstance(value, (QSSGRhiContext, NoneType)):
          raise TypeException('rhiCtx', value, QSSGRhiContext, NoneType)
        #  writes the data member QSSGRhiContext *
        #      QSSGLightmapBaker::Context::Environment::rhiCtx
        self.uglySide.call(
            'ritual_set_17QSSGLightmapBaker7Context11Environment6rhiCtx',
            self._addressOf(value),
        )

      @renderer.SET
      def _setRenderer(self, value: QSSGRenderer) -> None:
        """
        Writes Qt's data member 'QSSGRenderer *
        QSSGLightmapBaker::Context::Environment::renderer'. Anything but what
        the member holds is refused with 'TypeException'.
        """
        from . import QSSGRenderer
        if not isinstance(value, (QSSGRenderer, NoneType)):
          raise TypeException('renderer', value, QSSGRenderer, NoneType)
        #  writes the data member QSSGRenderer *
        #      QSSGLightmapBaker::Context::Environment::renderer
        self.uglySide.call(
            'ritual_set_17QSSGLightmapBaker7Context11Environment8renderer',
            self._addressOf(value),
        )

      @lmOptions.SET
      def _setLmOptions(self, value: QSSGLightmapperOptions) -> None:
        """
        Writes Qt's data member 'QSSGLightmapperOptions
        QSSGLightmapBaker::Context::Environment::lmOptions'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        from . import QSSGLightmapperOptions
        if not isinstance(value, QSSGLightmapperOptions):
          raise TypeException('lmOptions', value, QSSGLightmapperOptions)
        #  writes the data member QSSGLightmapperOptions
        #      QSSGLightmapBaker::Context::Environment::lmOptions
        self.uglySide.call(
            'ritual_set_17QSSGLightmapBaker7Context11Environment9lmOptions',
            self._valueOf(value),
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Environment:
        """
        Gives a new QSSGLightmapBaker::Context::Environment made by Qt's copy
        constructor: a C++ QSSGLightmapBaker::Context::Environment of its
        own, which Python owns, holding what this one holds.
        """
        return QSSGLightmapBaker.Context.Environment(self)

      def __deepcopy__(self, memo: dict) -> Environment:
        """As '__copy__': C++ copies a QSSGLightmapBaker::Context::Environment whole."""
        return QSSGLightmapBaker.Context.Environment(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QSSGLightmapBaker::Context::Environment::Environment()', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssglightmapbaker-context-environment.html
        """
        #  QSSGLightmapBaker::Context::Environment::Environment()
        self._noteCreation(
            QSSGLightmapBaker.Context.Environment, lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN17QSSGLightmapBaker7Context11EnvironmentC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QSSGLightmapBaker.Context.Environment,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QSSGLightmapBaker::Context::Environment::Environment(const
        QSSGLightmapBaker::Context::Environment &other)', which is called at
        the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssglightmapbaker-context-environment.html

        Parameters
        ----------

        other : QSSGLightmapBaker.Context.Environment
          Passed on as a value: Qt reads the C++
          QSSGLightmapBaker::Context::Environment, which stays Python's own.
        """
        #  QSSGLightmapBaker::Context::Environment::Environment(const
        #      QSSGLightmapBaker::Context::Environment &other)
        self._noteCreation(
            QSSGLightmapBaker.Context.Environment, lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN17QSSGLightmapBaker7Context11EnvironmentC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class Settings(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QSSGLightmapBaker::Context::Settings: a plain
      Python object standing in front of one C++
      QSSGLightmapBaker::Context::Settings.

      C++ hands a QSSGLightmapBaker::Context::Settings around as a copy, so
      every C++ QSSGLightmapBaker::Context::Settings behind a cute one is
      Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QSSGLightmapBaker::Context::Settings yet. It can be
      made from Python, in 2 ways; see '__init__'. The data members of Qt's
      QSSGLightmapBaker::Context::Settings that Python can read are
      attributes, 3 in all: 'bakeRequested', 'denoiseRequested',
      'quitWhenFinished'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QSSGLightmapBaker::Context::Settings::~Settings()': the
        destructor: Python removes its C++
        QSSGLightmapBaker::Context::Settings by it, and has no other use for
        it.

      What to expect
      --------------

      - The C++ QSSGLightmapBaker::Context::Settings is created at the first
        use, not by 'QSSGLightmapBaker::Context::Settings(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QSSGLightmapBaker::Context::Settings back gives a
        copy the ritual made for Python, in a new cute
        QSSGLightmapBaker::Context::Settings.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QSSGLightmapBaker::Context::Settings'

      #  Qt's '~QSSGLightmapBaker::Context::Settings()'. Naming it makes this
      #  a value class: Python owns every C++
      #  QSSGLightmapBaker::Context::Settings behind a cute one, and removes
      #  it by this ritual.
      __delete_ritual__ = 'ritual_ZN17QSSGLightmapBaker7Context8SettingsD1Ev'

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QSSGLightmapBaker::Context::Settings, each
      #  read and written by rituals of its own. A member that is a value of
      #  a class is read in place: what reading it gives stands for the
      #  member itself, so a change made through it changes this object, as
      #  in C++. One that cannot be changed has no function writing it, and
      #  writing it is refused.
      bakeRequested = Field()
      denoiseRequested = Field()
      quitWhenFinished = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @bakeRequested.GET
      def _getBakeRequested(self) -> bool:
        """
        Reads Qt's data member 'bool
        QSSGLightmapBaker::Context::Settings::bakeRequested'.
        """
        #  reads the data member bool
        #      QSSGLightmapBaker::Context::Settings::bakeRequested
        return self.uglySide.call(
            'ritual_get_17QSSGLightmapBaker7Context8Settings13bakeRequested',
        )

      @denoiseRequested.GET
      def _getDenoiseRequested(self) -> bool:
        """
        Reads Qt's data member 'bool
        QSSGLightmapBaker::Context::Settings::denoiseRequested'.
        """
        #  reads the data member bool
        #      QSSGLightmapBaker::Context::Settings::denoiseRequested
        return self.uglySide.call(
            'ritual_get_17QSSGLightmapBaker7Context8Settings16denoiseReques'
            'ted',
        )

      @quitWhenFinished.GET
      def _getQuitWhenFinished(self) -> bool:
        """
        Reads Qt's data member 'bool
        QSSGLightmapBaker::Context::Settings::quitWhenFinished'.
        """
        #  reads the data member bool
        #      QSSGLightmapBaker::Context::Settings::quitWhenFinished
        return self.uglySide.call(
            'ritual_get_17QSSGLightmapBaker7Context8Settings16quitWhenFinis'
            'hed',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @bakeRequested.SET
      def _setBakeRequested(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        QSSGLightmapBaker::Context::Settings::bakeRequested'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('bakeRequested', value, bool)
        #  writes the data member bool
        #      QSSGLightmapBaker::Context::Settings::bakeRequested
        self.uglySide.call(
            'ritual_set_17QSSGLightmapBaker7Context8Settings13bakeRequested',
            value,
        )

      @denoiseRequested.SET
      def _setDenoiseRequested(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        QSSGLightmapBaker::Context::Settings::denoiseRequested'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('denoiseRequested', value, bool)
        #  writes the data member bool
        #      QSSGLightmapBaker::Context::Settings::denoiseRequested
        self.uglySide.call(
            'ritual_set_17QSSGLightmapBaker7Context8Settings16denoiseReques'
            'ted',
            value,
        )

      @quitWhenFinished.SET
      def _setQuitWhenFinished(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        QSSGLightmapBaker::Context::Settings::quitWhenFinished'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('quitWhenFinished', value, bool)
        #  writes the data member bool
        #      QSSGLightmapBaker::Context::Settings::quitWhenFinished
        self.uglySide.call(
            'ritual_set_17QSSGLightmapBaker7Context8Settings16quitWhenFinis'
            'hed',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Settings:
        """
        Gives a new QSSGLightmapBaker::Context::Settings made by Qt's copy
        constructor: a C++ QSSGLightmapBaker::Context::Settings of its own,
        which Python owns, holding what this one holds.
        """
        return QSSGLightmapBaker.Context.Settings(self)

      def __deepcopy__(self, memo: dict) -> Settings:
        """As '__copy__': C++ copies a QSSGLightmapBaker::Context::Settings whole."""
        return QSSGLightmapBaker.Context.Settings(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QSSGLightmapBaker::Context::Settings::Settings()', which is called
        at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssglightmapbaker-context-settings.html
        """
        #  QSSGLightmapBaker::Context::Settings::Settings()
        self._noteCreation(
            QSSGLightmapBaker.Context.Settings, lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN17QSSGLightmapBaker7Context8SettingsC1Ev',
            ))

      @overload(THIS)
      def __init__(self, other: QSSGLightmapBaker.Context.Settings) -> None:
        """
        Notes what was given, for Qt's
        'QSSGLightmapBaker::Context::Settings::Settings(const
        QSSGLightmapBaker::Context::Settings &other)', which is called at the
        first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssglightmapbaker-context-settings.html

        Parameters
        ----------

        other : QSSGLightmapBaker.Context.Settings
          Passed on as a value: Qt reads the C++
          QSSGLightmapBaker::Context::Settings, which stays Python's own.
        """
        #  QSSGLightmapBaker::Context::Settings::Settings(const
        #      QSSGLightmapBaker::Context::Settings &other)
        self._noteCreation(
            QSSGLightmapBaker.Context.Settings, lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN17QSSGLightmapBaker7Context8SettingsC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGLightmapBaker::Context'

    #  Qt's '~QSSGLightmapBaker::Context()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGLightmapBaker::Context behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QSSGLightmapBaker7ContextD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Context:
      """
      Gives a new QSSGLightmapBaker::Context made by Qt's copy constructor: a
      C++ QSSGLightmapBaker::Context of its own, which Python owns, holding
      what this one holds.
      """
      return QSSGLightmapBaker.Context(self)

    def __deepcopy__(self, memo: dict) -> Context:
      """As '__copy__': C++ copies a QSSGLightmapBaker::Context whole."""
      return QSSGLightmapBaker.Context(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSSGLightmapBaker::Context::Context()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglightmapbaker-context.html#Context
      """
      #  QSSGLightmapBaker::Context::Context()
      self._noteCreation(QSSGLightmapBaker.Context, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN17QSSGLightmapBaker7ContextC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSSGLightmapBaker.Context) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLightmapBaker::Context::Context(const QSSGLightmapBaker::Context
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglightmapbaker-context.html#Context

      Parameters
      ----------

      other : QSSGLightmapBaker.Context
        Passed on as a value: Qt reads the C++ QSSGLightmapBaker::Context,
        which stays Python's own.
      """
      #  QSSGLightmapBaker::Context::Context(const QSSGLightmapBaker::Context
      #      &other)
      self._noteCreation(QSSGLightmapBaker.Context, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN17QSSGLightmapBaker7ContextC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLightmapBaker'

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

  @overload(THIS)
  def __init__(self, other: QSSGLightmapBaker) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLightmapBaker::QSSGLightmapBaker(const QSSGLightmapBaker &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapbaker.html#QSSGLightmapBaker

    Parameters
    ----------

    other : QSSGLightmapBaker
      Passed on as a value: Qt reads the C++ QSSGLightmapBaker, which stays
      Python's own.
    """
    #  QSSGLightmapBaker::QSSGLightmapBaker(const QSSGLightmapBaker &other)
    self._noteCreation(QSSGLightmapBaker, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17QSSGLightmapBakerC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  def process(*__, **_) -> Never:
    """
    Qt's 'Status QSSGLightmapBaker::process()': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapBaker.process' has no cute function yet. Qt's 'Status "
        "QSSGLightmapBaker::process()': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")
