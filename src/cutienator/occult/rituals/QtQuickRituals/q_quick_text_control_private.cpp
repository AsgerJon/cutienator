//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextcontrol_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextcontrol_p.h>
#include <QtQuick/private/qquicktextcontrol_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#include <QtQuick/private/qquicktextcontrol_p.h>
#include <QtQuick/private/qquicktextcontrol_p_p.h>
#ifndef QT_NO_TEXTCONTROL
#include <QtCore/qcoreapplication.h>
#include <QtGui/qfont.h>
#include <QtGui/qfontmetrics.h>
#include <QtGui/qevent.h>
#include <QtCore/qdebug.h>
#include <QtGui/qclipboard.h>
#include <QtCore/qtimer.h>
#include <QtGui/qinputmethod.h>
#include <QtGui/private/qtextdocumentlayout_p.h>
#include <QtGui/private/qabstracttextdocumentlayout_p.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/private/qtextdocument_p.h>
#include <QtGui/qtextlist.h>
#include <QtGui/qtextdocumentwriter.h>
#include <QtGui/private/qtextcursor_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtGui/qtextformat.h>
#include <QtGui/qtransform.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qbuffer.h>
#include <QtGui/qguiapplication.h>
#include <limits.h>
#include <QtGui/qtexttable.h>
#include <QtCore/qvariant.h>
#include <QtCore/qurl.h>
#include <QtGui/qstylehints.h>
#include <QtCore/qmetaobject.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQuick/private/qquickdeliveryagent_p_p.h>
#include <cstring>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 43, as local:qquicktextcontrol.cpp:textCursorWidth
#if !defined(QT_NO_TEXTCONTROL)
const int textCursorWidth = 1;
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 48, as local:qquicktextcontrol.cpp:currentTextLine
#if !defined(QT_NO_TEXTCONTROL)
static QTextLine currentTextLine(const QTextCursor &cursor)
{
    const QTextBlock block = cursor.block();
    if (!block.isValid())
        return QTextLine();

    const QTextLayout *layout = block.layout();
    if (!layout)
        return QTextLine();

    const int relativePos = cursor.position() - block.position();
    return layout->lineForTextPosition(relativePos);
}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/util/qquickdeliveryagent.cpp, line 38, as _Z12lcHoverTracev
inline const QLoggingCategory &lcHoverTrace()
{
    static const QLoggingCategory category("qt.quick.hover.trace");
    return category;
}

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 62, as _ZN24QQuickTextControlPrivateC1Ev
#if !defined(QT_NO_TEXTCONTROL)
inline QQuickTextControlPrivate::QQuickTextControlPrivate()
    : doc(nullptr),
#if QT_CONFIG(im)
      preeditCursor(0),
#endif
      interactionFlags(Qt::TextEditorInteraction),
      cursorOn(false),
      cursorIsFocusIndicator(false),
      mousePressed(false),
      lastSelectionState(false),
      ignoreAutomaticScrollbarAdjustement(false),
      overwriteMode(false),
      acceptRichText(true),
      cursorVisible(false),
      cursorBlinkingEnabled(false),
      hasFocus(false),
      hadSelectionOnMousePress(false),
      wordSelectionEnabled(false),
      hasImState(false),
      cursorRectangleChanged(false),
      hoveredMarker(false),
      selectByTouchDrag(false),
      imSelectionAfterPress(false),
      beingEdited(false),
      lastSelectionStart(-1),
      lastSelectionEnd(-1)
{}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 324, as _ZN24QQuickTextControlPrivate17setCursorPositionERK7QPointF
#if !defined(QT_NO_TEXTCONTROL)
inline void QQuickTextControlPrivate::setCursorPosition(const QPointF &pos)
{
    Q_Q(QQuickTextControl);
    const int cursorPos = q->hitTest(pos, Qt::FuzzyHit);
    if (cursorPos == -1)
        return;
    cursor.setPosition(cursorPos);
}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 333, as _ZN24QQuickTextControlPrivate17setCursorPositionEiN11QTextCursor8MoveModeE
#if !defined(QT_NO_TEXTCONTROL)
inline void QQuickTextControlPrivate::setCursorPosition(int pos, QTextCursor::MoveMode mode)
{
    cursor.setPosition(pos, mode);

    if (mode != QTextCursor::KeepAnchor) {
        selectedWordOnDoubleClick = QTextCursor();
        selectedBlockOnTripleClick = QTextCursor();
    }
}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 419, as _ZN24QQuickTextControlPrivate21setClipboardSelectionEv
#if !defined(QT_NO_TEXTCONTROL)
#if QT_CONFIG(clipboard)
inline void QQuickTextControlPrivate::setClipboardSelection()
{
    QClipboard *clipboard = QGuiApplication::clipboard();
    if (!cursor.hasSelection() || !clipboard->supportsSelection())
        return;
    Q_Q(QQuickTextControl);
    QMimeData *data = q->createMimeDataFromSelection();
    clipboard->setMimeData(data, QClipboard::Selection);
}
#endif  // QT_CONFIG(clipboard)
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 808, as _ZN24QQuickTextControlPrivate15keyReleaseEventEP9QKeyEvent
#if !defined(QT_NO_TEXTCONTROL)
inline void QQuickTextControlPrivate::keyReleaseEvent(QKeyEvent *e)
{
    e->ignore();
}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 1289, as _ZN24QQuickTextControlPrivate28sendMouseEventToInputContextEP11QMouseEventRK7QPointF
#if !defined(QT_NO_TEXTCONTROL)
inline bool QQuickTextControlPrivate::sendMouseEventToInputContext(QMouseEvent *e, const QPointF &pos)
{
#if QT_CONFIG(im)
    Q_Q(QQuickTextControl);

    Q_UNUSED(e);

    if (isPreediting()) {
        QTextLayout *layout = cursor.block().layout();
        int cursorPos = q->hitTest(pos, Qt::FuzzyHit) - cursor.position();

        if (cursorPos >= 0 && cursorPos <= layout->preeditAreaText().size()) {
            if (e->type() == QEvent::MouseButtonRelease) {
                QGuiApplication::inputMethod()->invokeAction(QInputMethod::Click, cursorPos);
            }

            return true;
        }
    }
#else
    Q_UNUSED(e);
    Q_UNUSED(pos);
#endif
    return false;
}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 1794, as _ZNK24QQuickTextControlPrivate12isPreeditingEv
#if !defined(QT_NO_TEXTCONTROL)
#if QT_CONFIG(im)
inline bool QQuickTextControlPrivate::isPreediting() const
{
    QTextLayout *layout = cursor.block().layout();
    if (layout && !layout->preeditAreaText().isEmpty())
        return true;

    return false;
}
#endif  // QT_CONFIG(im)
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 1803, as _ZN24QQuickTextControlPrivate13commitPreeditEv
#if !defined(QT_NO_TEXTCONTROL)
#if QT_CONFIG(im)
inline void QQuickTextControlPrivate::commitPreedit()
{
    Q_Q(QQuickTextControl);

    if (!hasImState)
        return;

    QGuiApplication::inputMethod()->commit();

    if (!hasImState)
        return;

    QInputMethodEvent event;
    QCoreApplication::sendEvent(q->parent(), &event);
}
#endif  // QT_CONFIG(im)
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 1819, as _ZN24QQuickTextControlPrivate13cancelPreeditEv
#if !defined(QT_NO_TEXTCONTROL)
#if QT_CONFIG(im)
inline void QQuickTextControlPrivate::cancelPreedit()
{
    Q_Q(QQuickTextControl);

    if (!hasImState)
        return;

    QGuiApplication::inputMethod()->reset();

    QInputMethodEvent event;
    QCoreApplication::sendEvent(q->parent(), &event);
}
#endif  // QT_CONFIG(im)
#endif  // !defined(QT_NO_TEXTCONTROL)

//  from ../qtdeclarative/src/quick/items/qquicktextcontrol.cpp, line 975, as _ZNK24QQuickTextControlPrivate15rectForPositionEi
#if !defined(QT_NO_TEXTCONTROL)
inline QRectF QQuickTextControlPrivate::rectForPosition(int position) const
{
    Q_Q(const QQuickTextControl);
    const QTextBlock block = doc->findBlock(position);
    if (!block.isValid())
        return QRectF();
    const QTextLayout *layout = block.layout();
    const QPointF layoutPos = q->blockBoundingRect(block).topLeft();
    int relativePos = position - block.position();
#if QT_CONFIG(im)
    if (preeditCursor != 0) {
        int preeditPos = layout->preeditAreaPosition();
        if (relativePos == preeditPos)
            relativePos += preeditCursor;
        else if (relativePos > preeditPos)
            relativePos += layout->preeditAreaText().size();
    }
#endif
    QTextLine line = layout->lineForTextPosition(relativePos);

    QRectF r;

    if (line.isValid()) {
        qreal x = line.cursorToX(relativePos);
        qreal w = 0;
        if (overwriteMode) {
            if (relativePos < line.textLength() - line.textStart())
                w = line.cursorToX(relativePos + 1) - x;
            else
                w = QFontMetrics(block.layout()->font()).horizontalAdvance(QLatin1Char(' ')); // in sync with QTextLine::draw()
        }
        r = QRectF(layoutPos.x() + x, layoutPos.y() + line.y(), textCursorWidth + w, line.height());
    } else {
        r = QRectF(layoutPos.x(), layoutPos.y(), textCursorWidth, 10); // #### correct height
    }

    return r;
}
#endif  // !defined(QT_NO_TEXTCONTROL)
//  -----------------------------------------------------------------------

//  A QQuickTextControlPrivate that Python can take functions over in. Every QQuickTextControlPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickTextControlPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickTextControlPrivate : public QQuickTextControlPrivate {
public:
  using QQuickTextControlPrivate::QQuickTextControlPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickTextControlPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickTextControlPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickTextControl *QQuickTextControlPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickTextControl *ritual_ZN24QQuickTextControlPrivate6q_funcEv(
    QQuickTextControlPrivate *self) {
  return self->q_func();
}

//  const QQuickTextControl *QQuickTextControlPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickTextControl *ritual_ZNK24QQuickTextControlPrivate6q_funcEv(
    const QQuickTextControlPrivate *self) {
  return self->q_func();
}

//  QQuickTextControlPrivate::QQuickTextControlPrivate()
extern "C" Q_DECL_EXPORT
QQuickTextControlPrivate *ritual_ZN24QQuickTextControlPrivateC1Ev() {
  return new CuteQQuickTextControlPrivate();
}

#if !defined(QT_NO_TEXTCONTROL)
//  void QQuickTextControlPrivate::setCursorPosition(const QPointF &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickTextControlPrivate17setCursorPositionERK7QPointF(
    QQuickTextControlPrivate *self,
    const QPointF *pos) {
  self->setCursorPosition(*pos);
}
#endif  // !defined(QT_NO_TEXTCONTROL)

#if !defined(QT_NO_TEXTCONTROL)
//  void QQuickTextControlPrivate::setCursorPosition(int pos,
//      QTextCursor::MoveMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickTextControlPrivate17setCursorPositionEiN11QTextCursor8MoveModeE(
    QQuickTextControlPrivate *self,
    int pos,
    QTextCursor::MoveMode mode) {
  self->setCursorPosition(pos, mode);
}
#endif  // !defined(QT_NO_TEXTCONTROL)

#if QT_CONFIG(clipboard)
#if !defined(QT_NO_TEXTCONTROL)
//  void QQuickTextControlPrivate::setClipboardSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickTextControlPrivate21setClipboardSelectionEv(
    QQuickTextControlPrivate *self) {
  self->setClipboardSelection();
}
#endif  // !defined(QT_NO_TEXTCONTROL)
#endif  // QT_CONFIG(clipboard)

#if !defined(QT_NO_TEXTCONTROL)
//  void QQuickTextControlPrivate::keyReleaseEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickTextControlPrivate15keyReleaseEventEP9QKeyEvent(
    QQuickTextControlPrivate *self,
    QKeyEvent *e) {
  self->keyReleaseEvent(e);
}
#endif  // !defined(QT_NO_TEXTCONTROL)

#if !defined(QT_NO_TEXTCONTROL)
#if QT_CONFIG(im)
//  bool QQuickTextControlPrivate::sendMouseEventToInputContext(QMouseEvent
//      *event, const QPointF &pos)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QQuickTextControlPrivate28sendMouseEventToInputContextEP11QMouseEventRK7QPointF(
    QQuickTextControlPrivate *self,
    QMouseEvent *event,
    const QPointF *pos) {
  return self->sendMouseEventToInputContext(event, *pos);
}
#endif  // QT_CONFIG(im)
#endif  // !defined(QT_NO_TEXTCONTROL)

#if QT_CONFIG(im)
#if !defined(QT_NO_TEXTCONTROL)
//  bool QQuickTextControlPrivate::isPreediting() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QQuickTextControlPrivate12isPreeditingEv(
    const QQuickTextControlPrivate *self) {
  return self->isPreediting();
}
#endif  // !defined(QT_NO_TEXTCONTROL)
#endif  // QT_CONFIG(im)

#if QT_CONFIG(im)
#if !defined(QT_NO_TEXTCONTROL)
//  void QQuickTextControlPrivate::commitPreedit()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickTextControlPrivate13commitPreeditEv(
    QQuickTextControlPrivate *self) {
  self->commitPreedit();
}
#endif  // !defined(QT_NO_TEXTCONTROL)
#endif  // QT_CONFIG(im)

#if QT_CONFIG(im)
#if !defined(QT_NO_TEXTCONTROL)
//  void QQuickTextControlPrivate::cancelPreedit()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickTextControlPrivate13cancelPreeditEv(
    QQuickTextControlPrivate *self) {
  self->cancelPreedit();
}
#endif  // !defined(QT_NO_TEXTCONTROL)
#endif  // QT_CONFIG(im)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qtextcursor.h>
#include <QtCore/qstring.h>
#include <QtGui/qtextobject.h>

//  reads the data member QPointF QQuickTextControlPrivate::tripleClickPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_24QQuickTextControlPrivate16tripleClickPoint(
    QQuickTextControlPrivate *self) {
  return &self->tripleClickPoint;
}

//  writes the data member QPointF QQuickTextControlPrivate::tripleClickPoint
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate16tripleClickPoint(
    QQuickTextControlPrivate *self,
    const QPointF *value) {
  self->tripleClickPoint = *value;
}

//  reads the data member QPointF QQuickTextControlPrivate::mousePressPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_24QQuickTextControlPrivate13mousePressPos(
    QQuickTextControlPrivate *self) {
  return &self->mousePressPos;
}

//  writes the data member QPointF QQuickTextControlPrivate::mousePressPos
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate13mousePressPos(
    QQuickTextControlPrivate *self,
    const QPointF *value) {
  self->mousePressPos = *value;
}

//  reads the data member QTextCharFormat
//      QQuickTextControlPrivate::lastCharFormat
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_get_24QQuickTextControlPrivate14lastCharFormat(
    QQuickTextControlPrivate *self) {
  return &self->lastCharFormat;
}

//  writes the data member QTextCharFormat
//      QQuickTextControlPrivate::lastCharFormat
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate14lastCharFormat(
    QQuickTextControlPrivate *self,
    const QTextCharFormat *value) {
  self->lastCharFormat = *value;
}

//  reads the data member QTextDocument * QQuickTextControlPrivate::doc
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_get_24QQuickTextControlPrivate3doc(
    QQuickTextControlPrivate *self) {
  return self->doc;
}

//  writes the data member QTextDocument * QQuickTextControlPrivate::doc
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate3doc(
    QQuickTextControlPrivate *self,
    QTextDocument *value) {
  self->doc = value;
}

//  reads the data member QTextCursor QQuickTextControlPrivate::cursor
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_get_24QQuickTextControlPrivate6cursor(
    QQuickTextControlPrivate *self) {
  return &self->cursor;
}

//  writes the data member QTextCursor QQuickTextControlPrivate::cursor
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate6cursor(
    QQuickTextControlPrivate *self,
    const QTextCursor *value) {
  self->cursor = *value;
}

//  reads the data member QTextCursor
//      QQuickTextControlPrivate::selectedWordOnDoubleClick
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_get_24QQuickTextControlPrivate25selectedWordOnDoubleClick(
    QQuickTextControlPrivate *self) {
  return &self->selectedWordOnDoubleClick;
}

//  writes the data member QTextCursor
//      QQuickTextControlPrivate::selectedWordOnDoubleClick
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate25selectedWordOnDoubleClick(
    QQuickTextControlPrivate *self,
    const QTextCursor *value) {
  self->selectedWordOnDoubleClick = *value;
}

//  reads the data member QTextCursor
//      QQuickTextControlPrivate::selectedBlockOnTripleClick
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_get_24QQuickTextControlPrivate26selectedBlockOnTripleClick(
    QQuickTextControlPrivate *self) {
  return &self->selectedBlockOnTripleClick;
}

//  writes the data member QTextCursor
//      QQuickTextControlPrivate::selectedBlockOnTripleClick
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate26selectedBlockOnTripleClick(
    QQuickTextControlPrivate *self,
    const QTextCursor *value) {
  self->selectedBlockOnTripleClick = *value;
}

//  reads the data member QString
//      QQuickTextControlPrivate::anchorOnMousePress
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QQuickTextControlPrivate18anchorOnMousePress(
    QQuickTextControlPrivate *self) {
  return new QString(self->anchorOnMousePress);
}

//  writes the data member QString
//      QQuickTextControlPrivate::anchorOnMousePress
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate18anchorOnMousePress(
    QQuickTextControlPrivate *self,
    const QString *value) {
  self->anchorOnMousePress = *value;
}

//  reads the data member QString QQuickTextControlPrivate::linkToCopy
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QQuickTextControlPrivate10linkToCopy(
    QQuickTextControlPrivate *self) {
  return new QString(self->linkToCopy);
}

//  writes the data member QString QQuickTextControlPrivate::linkToCopy
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate10linkToCopy(
    QQuickTextControlPrivate *self,
    const QString *value) {
  self->linkToCopy = *value;
}

//  reads the data member QString QQuickTextControlPrivate::hoveredLink
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QQuickTextControlPrivate11hoveredLink(
    QQuickTextControlPrivate *self) {
  return new QString(self->hoveredLink);
}

//  writes the data member QString QQuickTextControlPrivate::hoveredLink
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate11hoveredLink(
    QQuickTextControlPrivate *self,
    const QString *value) {
  self->hoveredLink = *value;
}

//  reads the data member QTextBlock
//      QQuickTextControlPrivate::blockWithMarkerUnderMousePress
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_get_24QQuickTextControlPrivate30blockWithMarkerUnderMousePress(
    QQuickTextControlPrivate *self) {
  return &self->blockWithMarkerUnderMousePress;
}

//  writes the data member QTextBlock
//      QQuickTextControlPrivate::blockWithMarkerUnderMousePress
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate30blockWithMarkerUnderMousePress(
    QQuickTextControlPrivate *self,
    const QTextBlock *value) {
  self->blockWithMarkerUnderMousePress = *value;
}

//  reads the data member ulong
//      QQuickTextControlPrivate::timestampAtLastDoubleClick
extern "C" Q_DECL_EXPORT
ulong ritual_get_24QQuickTextControlPrivate26timestampAtLastDoubleClick(
    QQuickTextControlPrivate *self) {
  return self->timestampAtLastDoubleClick;
}

//  writes the data member ulong
//      QQuickTextControlPrivate::timestampAtLastDoubleClick
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate26timestampAtLastDoubleClick(
    QQuickTextControlPrivate *self,
    ulong value) {
  self->timestampAtLastDoubleClick = value;
}

#if QT_CONFIG(im)
//  reads the data member int QQuickTextControlPrivate::preeditCursor
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuickTextControlPrivate13preeditCursor(
    QQuickTextControlPrivate *self) {
  return self->preeditCursor;
}
#endif  // QT_CONFIG(im)

#if QT_CONFIG(im)
//  writes the data member int QQuickTextControlPrivate::preeditCursor
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate13preeditCursor(
    QQuickTextControlPrivate *self,
    int value) {
  self->preeditCursor = value;
}
#endif  // QT_CONFIG(im)

//  reads the data member Qt::TextInteractionFlags
//      QQuickTextControlPrivate::interactionFlags
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuickTextControlPrivate16interactionFlags(
    QQuickTextControlPrivate *self) {
  return static_cast<int>(self->interactionFlags.toInt());
}

//  writes the data member Qt::TextInteractionFlags
//      QQuickTextControlPrivate::interactionFlags
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate16interactionFlags(
    QQuickTextControlPrivate *self,
    int value) {
  self->interactionFlags = QFlags<Qt::TextInteractionFlag>::fromInt(value);
}

//  reads the data member bool QQuickTextControlPrivate::cursorOn
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate8cursorOn(
    QQuickTextControlPrivate *self) {
  return self->cursorOn;
}

//  writes the data member bool QQuickTextControlPrivate::cursorOn
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate8cursorOn(
    QQuickTextControlPrivate *self,
    bool value) {
  self->cursorOn = value;
}

//  reads the data member bool
//      QQuickTextControlPrivate::cursorIsFocusIndicator
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate22cursorIsFocusIndicator(
    QQuickTextControlPrivate *self) {
  return self->cursorIsFocusIndicator;
}

//  writes the data member bool
//      QQuickTextControlPrivate::cursorIsFocusIndicator
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate22cursorIsFocusIndicator(
    QQuickTextControlPrivate *self,
    bool value) {
  self->cursorIsFocusIndicator = value;
}

//  reads the data member bool QQuickTextControlPrivate::mousePressed
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate12mousePressed(
    QQuickTextControlPrivate *self) {
  return self->mousePressed;
}

//  writes the data member bool QQuickTextControlPrivate::mousePressed
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate12mousePressed(
    QQuickTextControlPrivate *self,
    bool value) {
  self->mousePressed = value;
}

//  reads the data member bool QQuickTextControlPrivate::lastSelectionState
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate18lastSelectionState(
    QQuickTextControlPrivate *self) {
  return self->lastSelectionState;
}

//  writes the data member bool QQuickTextControlPrivate::lastSelectionState
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate18lastSelectionState(
    QQuickTextControlPrivate *self,
    bool value) {
  self->lastSelectionState = value;
}

//  reads the data member bool
//      QQuickTextControlPrivate::ignoreAutomaticScrollbarAdjustement
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate35ignoreAutomaticScrollbarAdjustement(
    QQuickTextControlPrivate *self) {
  return self->ignoreAutomaticScrollbarAdjustement;
}

//  writes the data member bool
//      QQuickTextControlPrivate::ignoreAutomaticScrollbarAdjustement
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate35ignoreAutomaticScrollbarAdjustement(
    QQuickTextControlPrivate *self,
    bool value) {
  self->ignoreAutomaticScrollbarAdjustement = value;
}

//  reads the data member bool QQuickTextControlPrivate::overwriteMode
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate13overwriteMode(
    QQuickTextControlPrivate *self) {
  return self->overwriteMode;
}

//  writes the data member bool QQuickTextControlPrivate::overwriteMode
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate13overwriteMode(
    QQuickTextControlPrivate *self,
    bool value) {
  self->overwriteMode = value;
}

//  reads the data member bool QQuickTextControlPrivate::acceptRichText
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate14acceptRichText(
    QQuickTextControlPrivate *self) {
  return self->acceptRichText;
}

//  writes the data member bool QQuickTextControlPrivate::acceptRichText
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate14acceptRichText(
    QQuickTextControlPrivate *self,
    bool value) {
  self->acceptRichText = value;
}

//  reads the data member bool QQuickTextControlPrivate::cursorVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate13cursorVisible(
    QQuickTextControlPrivate *self) {
  return self->cursorVisible;
}

//  writes the data member bool QQuickTextControlPrivate::cursorVisible
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate13cursorVisible(
    QQuickTextControlPrivate *self,
    bool value) {
  self->cursorVisible = value;
}

//  reads the data member bool
//      QQuickTextControlPrivate::cursorBlinkingEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate21cursorBlinkingEnabled(
    QQuickTextControlPrivate *self) {
  return self->cursorBlinkingEnabled;
}

//  writes the data member bool
//      QQuickTextControlPrivate::cursorBlinkingEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate21cursorBlinkingEnabled(
    QQuickTextControlPrivate *self,
    bool value) {
  self->cursorBlinkingEnabled = value;
}

//  reads the data member bool QQuickTextControlPrivate::hasFocus
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate8hasFocus(
    QQuickTextControlPrivate *self) {
  return self->hasFocus;
}

//  writes the data member bool QQuickTextControlPrivate::hasFocus
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate8hasFocus(
    QQuickTextControlPrivate *self,
    bool value) {
  self->hasFocus = value;
}

//  reads the data member bool
//      QQuickTextControlPrivate::hadSelectionOnMousePress
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate24hadSelectionOnMousePress(
    QQuickTextControlPrivate *self) {
  return self->hadSelectionOnMousePress;
}

//  writes the data member bool
//      QQuickTextControlPrivate::hadSelectionOnMousePress
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate24hadSelectionOnMousePress(
    QQuickTextControlPrivate *self,
    bool value) {
  self->hadSelectionOnMousePress = value;
}

//  reads the data member bool QQuickTextControlPrivate::wordSelectionEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate20wordSelectionEnabled(
    QQuickTextControlPrivate *self) {
  return self->wordSelectionEnabled;
}

//  writes the data member bool
//      QQuickTextControlPrivate::wordSelectionEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate20wordSelectionEnabled(
    QQuickTextControlPrivate *self,
    bool value) {
  self->wordSelectionEnabled = value;
}

//  reads the data member bool QQuickTextControlPrivate::hasImState
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate10hasImState(
    QQuickTextControlPrivate *self) {
  return self->hasImState;
}

//  writes the data member bool QQuickTextControlPrivate::hasImState
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate10hasImState(
    QQuickTextControlPrivate *self,
    bool value) {
  self->hasImState = value;
}

//  reads the data member bool
//      QQuickTextControlPrivate::cursorRectangleChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate22cursorRectangleChanged(
    QQuickTextControlPrivate *self) {
  return self->cursorRectangleChanged;
}

//  writes the data member bool
//      QQuickTextControlPrivate::cursorRectangleChanged
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate22cursorRectangleChanged(
    QQuickTextControlPrivate *self,
    bool value) {
  self->cursorRectangleChanged = value;
}

//  reads the data member bool QQuickTextControlPrivate::hoveredMarker
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate13hoveredMarker(
    QQuickTextControlPrivate *self) {
  return self->hoveredMarker;
}

//  writes the data member bool QQuickTextControlPrivate::hoveredMarker
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate13hoveredMarker(
    QQuickTextControlPrivate *self,
    bool value) {
  self->hoveredMarker = value;
}

//  reads the data member bool QQuickTextControlPrivate::selectByTouchDrag
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate17selectByTouchDrag(
    QQuickTextControlPrivate *self) {
  return self->selectByTouchDrag;
}

//  writes the data member bool QQuickTextControlPrivate::selectByTouchDrag
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate17selectByTouchDrag(
    QQuickTextControlPrivate *self,
    bool value) {
  self->selectByTouchDrag = value;
}

//  reads the data member bool
//      QQuickTextControlPrivate::imSelectionAfterPress
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate21imSelectionAfterPress(
    QQuickTextControlPrivate *self) {
  return self->imSelectionAfterPress;
}

//  writes the data member bool
//      QQuickTextControlPrivate::imSelectionAfterPress
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate21imSelectionAfterPress(
    QQuickTextControlPrivate *self,
    bool value) {
  self->imSelectionAfterPress = value;
}

//  reads the data member bool QQuickTextControlPrivate::beingEdited
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickTextControlPrivate11beingEdited(
    QQuickTextControlPrivate *self) {
  return self->beingEdited;
}

//  writes the data member bool QQuickTextControlPrivate::beingEdited
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate11beingEdited(
    QQuickTextControlPrivate *self,
    bool value) {
  self->beingEdited = value;
}

//  reads the data member int QQuickTextControlPrivate::lastSelectionStart
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuickTextControlPrivate18lastSelectionStart(
    QQuickTextControlPrivate *self) {
  return self->lastSelectionStart;
}

//  writes the data member int QQuickTextControlPrivate::lastSelectionStart
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate18lastSelectionStart(
    QQuickTextControlPrivate *self,
    int value) {
  self->lastSelectionStart = value;
}

//  reads the data member int QQuickTextControlPrivate::lastSelectionEnd
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuickTextControlPrivate16lastSelectionEnd(
    QQuickTextControlPrivate *self) {
  return self->lastSelectionEnd;
}

//  writes the data member int QQuickTextControlPrivate::lastSelectionEnd
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickTextControlPrivate16lastSelectionEnd(
    QQuickTextControlPrivate *self,
    int value) {
  self->lastSelectionEnd = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qrect.h>

#if !defined(QT_NO_TEXTCONTROL)
//  QRectF QQuickTextControlPrivate::rectForPosition(int position) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK24QQuickTextControlPrivate15rectForPositionEi(
    const QQuickTextControlPrivate *self,
    int position) {
  return new QRectF(self->rectForPosition(position));
}
#endif  // !defined(QT_NO_TEXTCONTROL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickTextControlPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTextControlPrivate(
    QQuickTextControlPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTextControlPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickTextControlPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextControlPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickTextControlPrivate>());
}
