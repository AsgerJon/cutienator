"""ClipPanel is the panel of Cute Video that shows and sets what the clip
chosen is like: its fades, length and sound, and the text of a title."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtGui import QColor
from cutienator.QtWidgets import QColorDialog, QInputDialog, QLabel
from cutienator.QtWidgets import QVBoxLayout, QWidget

from ..cute_kit import Button, CheckBox, ScaleBar

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from ._clip import Clip
  from ._project import Project


class ClipPanel(QWidget):
  """
  What the clip chosen is like, each to set:

  - every clip: how long it fades in and out;
  - a still image or a title: how long it is;
  - a video: whether its sound is heard;
  - a title: its text, the height of its letters and where it stands, in
    percent of the height of the picture, and its color.

  Each bar, box and button reaches Python through a function Qt calls
  itself; see 'ScaleBar', 'CheckBox' and 'Button' of 'cute_kit'. A drag
  of a bar is one step of the history.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __panel_project__ = None
  __name_label__ = None
  __fade_in_bar__ = None
  __fade_out_bar__ = None
  __length_bar__ = None
  __size_bar__ = None
  __height_bar__ = None
  __mute_box__ = None
  #  Each widget, and the kinds of clip it is shown for.
  __shown_for__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getProject(self) -> Project:
    """Gives the project whose clip chosen is shown."""
    if self.__panel_project__ is None:
      raise MissingVariable(self, '__panel_project__', object)
    return self.__panel_project__

  def _getClip(self) -> Clip:
    """Gives the clip chosen; there is one while the panel is used."""
    return self.getProject().getSelected()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setProject(self, project: Project) -> None:
    """Shows the clip chosen of a project, and is told when it changes."""
    self.__panel_project__ = project
    project.addListener(self._noteProject)
    self._noteProject()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteProject(self) -> None:
    """The project changed: the panel shows the clip chosen, and only
    what fits its kind."""
    project = self.getProject()
    clip = project.getSelected()
    kind = None if clip is None else clip.getKind()
    for widget, kinds in self.__shown_for__:
      widget.setVisible(kind in kinds)
    if clip is None:
      count = len(project.getSelection())
      self.__name_label__.setText(
          '%d clips chosen.' % count if count else 'No clip chosen.')
      return
    self.__name_label__.setText('<b>%s</b><br>%s, %.2f s' % (
        clip.getName(), kind, clip.getLength() / 1000.0))
    fadeIn, fadeOut = clip.getFades()
    self.__fade_in_bar__.setValue(fadeIn / 1000.0)
    self.__fade_out_bar__.setValue(fadeOut / 1000.0)
    self.__length_bar__.setValue(clip.getLength() / 1000.0)
    self.__mute_box__.setChecked(clip.isMuted())
    media = clip.getMedia()
    self.__mute_box__.setEnabled(media is not None and media.hasSound())
    self.__size_bar__.setValue(clip.getTextSize())
    self.__height_bar__.setValue(clip.getTextHeight())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The label, bars, box and buttons, laid out."""
    super().__init__(parent)
    layout = QVBoxLayout(self)
    layout.setContentsMargins(8, 8, 8, 8)
    layout.setSpacing(6)
    self.__name_label__ = QLabel()
    self.__name_label__.setWordWrap(True)
    layout.addWidget(self.__name_label__)
    every, still = ('video', 'image', 'title'), ('image', 'title')
    shown = []
    for name, low, high, digits, unit, kinds, act in (
        ('Fade in', 0.0, 5.0, 1, ' s', every, self._setFadeIn),
        ('Fade out', 0.0, 5.0, 1, ' s', every, self._setFadeOut),
        ('Length', 0.1, 120.0, 1, ' s', still, self._setLength),
        ('Text size', 2.0, 40.0, 1, ' %', ('title',), self._setTextSize),
        ('Text height', 0.0, 100.0, 0, ' %', ('title',),
         self._setTextHeight)):
      bar = ScaleBar()
      bar.setName(name)
      bar.setRange(low, high, digits, unit)
      bar.setBeginAction(self._createBegin(name))
      bar.setAction(act)
      layout.addWidget(bar)
      shown.append((bar, kinds))
    (self.__fade_in_bar__, self.__fade_out_bar__, self.__length_bar__,
     self.__size_bar__, self.__height_bar__) = [bar for bar, _ in shown]
    self.__mute_box__ = CheckBox('Mute its sound')
    self.__mute_box__.setAction(self._setMuted)
    layout.addWidget(self.__mute_box__)
    shown.append((self.__mute_box__, ('video',)))
    for text, act in (('Edit Text...', self._editText),
                      ('Color...', self._chooseColor)):
      button = Button(text)
      button.setAction(act)
      layout.addWidget(button)
      shown.append((button, ('title',)))
    layout.addStretch()
    self.__shown_for__ = shown

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _createBegin(self, name: str) -> Callable[[], None]:
    """Gives the function that begins a step of a name, at the press of
    a bar."""
    return lambda: self.getProject().beginChange(name)

  def _setFadeIn(self, seconds: float) -> None:
    """Sets how long the clip fades in."""
    clip = self._getClip()
    clip.setFades(int(seconds * 1000), clip.getFades()[1])
    self.getProject().noteChange()

  def _setFadeOut(self, seconds: float) -> None:
    """Sets how long the clip fades out."""
    clip = self._getClip()
    clip.setFades(clip.getFades()[0], int(seconds * 1000))
    self.getProject().noteChange()

  def _setLength(self, seconds: float) -> None:
    """Sets how long a still image or a title is."""
    clip = self._getClip()
    clip.setPlace(clip.getStart(), clip.getInPoint(), int(seconds * 1000))
    self.getProject().noteChange()

  def _setTextSize(self, size: float) -> None:
    """Sets the height of the letters of a title."""
    clip = self._getClip()
    clip.setTitle(clip.getText(), size, clip.getTextColor(),
                  clip.getTextHeight())
    self.getProject().noteChange()

  def _setTextHeight(self, height: float) -> None:
    """Sets where a title stands."""
    clip = self._getClip()
    clip.setTitle(clip.getText(), clip.getTextSize(), clip.getTextColor(),
                  height)
    self.getProject().noteChange()

  def _setMuted(self, muted: bool) -> None:
    """Leaves the sound of a video clip out, or puts it back."""
    project = self.getProject()
    project.beginChange('Mute Sound' if muted else 'Unmute Sound')
    self._getClip().setMuted(muted)
    project.endChange()

  def _editText(self) -> None:
    """Asks for the text of a title, with Qt's 'QInputDialog.getText'."""
    clip = self._getClip()
    text, ok = QInputDialog.getText(self, 'Edit Title', 'Text',
                                    text=clip.getText())
    if ok and text.strip():
      project = self.getProject()
      project.beginChange('Edit Title')
      clip.setTitle(text.strip(), clip.getTextSize(), clip.getTextColor(),
                    clip.getTextHeight())
      project.endChange()

  def _chooseColor(self) -> None:
    """Asks for the color of a title, with Qt's color dialog."""
    clip = self._getClip()
    chosen = QColorDialog.getColor(QColor.fromRgba(clip.getTextColor()),
                                   self, 'Title Color')
    if chosen.isValid():
      project = self.getProject()
      project.beginChange('Title Color')
      clip.setTitle(clip.getText(), clip.getTextSize(), chosen.rgba(),
                    clip.getTextHeight())
      project.endChange()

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
