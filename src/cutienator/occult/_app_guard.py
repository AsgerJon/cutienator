"""
AppGuard refuses a function of Qt that ends the program where there is no
application yet.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict


class AppGuard:
  """
  Much of Qt works only once the program has made its application, a
  QCoreApplication, a QGuiApplication or a QApplication. Where there is none
  Qt says so in a line of its own and ends the program, as for a QPixmap, a
  font that is measured and a widget, or reads the application at the address
  0. Forgetting it is the first mistake of nearly everybody.

  'Rituals' asks here, for the name of each ritual it runs, which application
  that needs, and C++ whether it is there. Where it is not, 'RuntimeError'
  says what is missing, and nothing reaches Qt.

  Which rituals those are is in '__needed_by__', by the class and the
  function in their names: found by trying every class of the packages of
  windows, widgets, printing, SVG and QML with no application. What a ritual
  needs is worked out once and noted in '__needs__'.

  Written by hand on 2026-12-22 (the ledger's P219).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findNeed(ritualName: str) -> int:
    """
    Finds which application a ritual needs, and notes it for the next call.

    Parameters
    ----------

    ritualName : str
      The name of the ritual.

    Returns
    -------

    int
      0 for none, 1 for any, 2 for a QGuiApplication, 3 for a QApplication:
      the numbers 'ritual_cute_application_there' of C++ says what there is
      by.
    """
    need = 0
    for number, pattern in AppGuard.__needed_by__:
      if re.match(r'ritual_([a-z]+_)?ZNK?(%s)' % pattern, ritualName,
                  re.VERBOSE):
        need = number
        break
    AppGuard.__needs__[ritualName] = need
    return need

  @staticmethod
  def createRefusal(ritualName: str, need: int) -> RuntimeError:
    """
    Gives the error for a ritual whose application is not there.

    Parameters
    ----------

    ritualName : str
      The name of the ritual.

    need : int
      Which application it needs; see 'findNeed'.
    """
    words, rest = [], ritualName.partition('_ZN')[2].lstrip('K')
    while rest[:1].isdigit():
      size = re.match(r'\d+', rest).group()
      rest = rest[len(size):]
      words.append(rest[:int(size)])
      rest = rest[int(size):]
    if rest[:1] == 'C':
      words.append(words[-1])
    kind = ('QCoreApplication', 'QGuiApplication', 'QApplication')[need - 1]
    infoSpec = """Qt's '%s' needs a %s, and there is none: make one before,
    as in 'app = %s(sys.argv)', and keep it."""
    info = infoSpec % ('::'.join(words), kind, kind)
    return RuntimeError(' '.join(info.split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The application needed, and what the names of the rituals needing it are
  #  like, without 'ritual_ZN'.
  __needed_by__ = (
      #  An engine of JavaScript or of QML.
      (1, r'''(9QJSEngine|10QQmlEngine|21QQmlApplicationEngine)C'''),
      #  A picture for the screen, and what is made of one or gives one.
      (2, r'''(7QPixmap|7QBitmap)
              (C|\d+(copy|scaled|transformed|from[A-Z]|load|mask|create))|
          7QCursor(C\dE(N2Qt|RK7Q)|\d+(?!\d|pos|setPos|swap))|
          6QBrush7textureEv|5QIcon\d+(pixmap|paint)E|12QPixmapCache4find|
          6QMovieC|5QDrag(C|6cancel)|15QGraphicsEffect12sourcePixmap|
          19QGraphicsPixmapItemC|10QQuickItem6cursorE'''),
      #  The fonts of the system, and what is written or measured by one.
      (2, r'''13QFontDatabase\d+
              (?!\d|systemFont|defaultFamily|writingSystemName|
                 writingSystemSample)|
          5QFont\d+(defaultFamily|exactMatch)|
          (9QFontInfo|12QFontMetrics|13QFontMetricsF)\d+(?!\d|swap)|
          8QRawFont(C\dERK(7QString|10QByteArray)|\d+(fromFont|loadFrom))|
          8QPainter\d+(drawText|drawStaticText|drawGlyphRun|fontMetrics|
                       fontInfo|boundingRect)|
          12QPainterPath7addText|11QStaticText\d+(prepare|size)|
          11QTextLayout\d+(createLine|draw|endLayout)|
          13QTextDocument\d+(adjustSize|documentLayoutE|drawContents|
                             idealWidth|pageCount|print|sizeEv)'''),
      #  What asks for the theme of the desktop, or for the shortcuts.
      (2, r'''12QKeySequence(C\dENS_11StandardKey|\d+keyBindings)|
          9QKeyEvent7matches|7QActionC|9QShortcutC|
          (10QUndoStack|10QUndoGroup)\d+create|
          15QVulkanInstance\d+(create|supported)|8QPrinterC'''),
      #  A widget Qt makes itself, and the scenes and layouts of widgets,
      #  which ask the application for its style.
      (3, r'''11QMessageBox\d+(information|question|warning|critical|about)|
          (11QFileDialog|12QInputDialog|12QColorDialog|11QFontDialog)\d+get|
          13QErrorMessage9qtHandler|10QCompleter5popupEv|
          8QToolTip\d+(showText|hideText)|10QWhatsThis\d+|
          12QApplication\d+(beep|aboutQt)|
          15QSystemTrayIcon(C|\d+(isSystemTray|supportsMessages))|
          7QWidget21createWindowContainer|14QGraphicsSceneC|
          (17QGraphicsTextItem|23QGraphicsSimpleTextItem)C|
          (21QGraphicsAnchorLayout|19QGraphicsGridLayout|
           21QGraphicsLinearLayout)\d+(horizontal|vertical|row|column|item)?
                                   [sS]pacingE|
          19QGraphicsLayoutItem\d+(minimum|maximum|preferred|effective)|
          11QFormLayout\d+(expanding|fieldGrowth|formAlignment|hasHeight|
                           heightFor|horizontalSpacing|labelAlignment|
                           minimumSize|rowWrap|sizeHint|spacing|
                           verticalSpacing)|
          7QLayout\d+total|
          (17QFileIconProvider|25QAbstractFileIconProvider)4iconE|
          \d+Q\w*Style\d+(standard(Pixmap|Icon)E|draw|generatedIcon|
                          polish|unpolish|sizeFromContents|subControlRect|
                          subElementRect|itemTextRect|itemPixmapRect)'''),
  )

  #  What each ritual seen so far needs, by its name.
  __needs__ = dict()  # type: Dict[str, int]
