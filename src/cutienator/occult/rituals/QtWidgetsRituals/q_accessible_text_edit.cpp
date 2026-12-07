//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qaccessiblewidgets_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qaccessiblewidgets_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qaccessible.h>
#include <QtCore/qpoint.h>
#include <QtGui/qtextcursor.h>
#include <QtCore/qrect.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qaccessiblewidgets_p.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtWidgets/qapplication.h>
#include <QtGui/qclipboard.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/qtextobject.h>
#if QT_CONFIG(textedit)
#include <QtWidgets/qplaintextedit.h>
#include <QtWidgets/qtextedit.h>
#include <QtWidgets/private/qtextedit_p.h>
#endif
#include <QtCore/qtextboundaryfinder.h>
#if QT_CONFIG(scrollbar)
#include <QtWidgets/qscrollbar.h>
#endif
#include <QtCore/qdebug.h>
#include <QtWidgets/QApplication>
#if QT_CONFIG(stackedwidget)
#include <QtWidgets/QStackedWidget>
#endif
#if QT_CONFIG(toolbox)
#include <QtWidgets/QToolBox>
#endif
#if QT_CONFIG(mdiarea)
#include <QtWidgets/QMdiArea>
#include <QtWidgets/QMdiSubWindow>
#endif
#if QT_CONFIG(dialogbuttonbox)
#include <QtWidgets/QDialogButtonBox>
#endif
#include <limits.h>
#if QT_CONFIG(rubberband)
#include <QtWidgets/QRubberBand>
#endif
#if QT_CONFIG(textbrowser)
#include <QtWidgets/QTextBrowser>
#endif
#if QT_CONFIG(calendarwidget)
#include <QtWidgets/QCalendarWidget>
#endif
#if QT_CONFIG(itemviews)
#include <QtWidgets/QAbstractItemView>
#endif
#if QT_CONFIG(dockwidget)
#include <QtWidgets/QDockWidget>
#include <QtWidgets/private/qdockwidget_p.h>
#endif
#if QT_CONFIG(mainwindow)
#include <QtWidgets/QMainWindow>
#endif
#include <QtWidgets/QFocusFrame>
#if QT_CONFIG(menu)
#include <QtWidgets/QMenu>
#endif
#if QT_CONFIG(accessibility)
#include <QtGui/private/qaccessiblehelper_p.h>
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

using namespace Qt::StringLiterals;

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 735, as local:qaccessiblewidgets.cpp:AttributeFormatterRef
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
namespace {
class AttributeFormatterRef {
    QString &string;
    const char *key;
    friend class AttributeFormatter;
    AttributeFormatterRef(QString &string, const char *key) : string(string), key(key) {}
public:
    template <typename RHS>
    void operator=(RHS &&rhs)
    { string += QLatin1StringView(key) + u':' + std::forward<RHS>(rhs) + u';'; }
};
}  // namespace
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 216, as _ZN19QAccessibleTextEdit13setTextCursorERK11QTextCursor
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline void QAccessibleTextEdit::setTextCursor(const QTextCursor &textCursor)
{
    textEdit()->setTextCursor(textCursor);
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 264, as _ZN19QAccessibleTextEdit14interface_castEN11QAccessible13InterfaceTypeE
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline void *QAccessibleTextEdit::interface_cast(QAccessible::InterfaceType t)
{
    if (t == QAccessible::TextInterface)
        return static_cast<QAccessibleTextInterface*>(this);
    else if (t == QAccessible::EditableTextInterface)
        return static_cast<QAccessibleEditableTextInterface*>(this);
    return QAccessibleWidgetV2::interface_cast(t);
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 273, as _ZN19QAccessibleTextEdit17scrollToSubstringEii
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline void QAccessibleTextEdit::scrollToSubstring(int startIndex, int endIndex)
{
    QTextEdit *edit = textEdit();

    QTextCursor cursor = textCursor();
    cursor.setPosition(startIndex);
    QRect r = edit->cursorRect(cursor);

    cursor.setPosition(endIndex);
    r.setBottomRight(edit->cursorRect(cursor).bottomRight());

    r.moveTo(r.x() + edit->horizontalScrollBar()->value(),
             r.y() + edit->verticalScrollBar()->value());

    // E V I L, but ensureVisible is not public
    if (Q_UNLIKELY(!QMetaObject::invokeMethod(edit, "_q_ensureVisible", Q_ARG(QRectF, r))))
        qWarning("AccessibleTextEdit::scrollToSubstring failed!");
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 242, as _ZN19QAccessibleTextEdit7setTextEN11QAccessible4TextERK7QString
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline void QAccessibleTextEdit::setText(QAccessible::Text t, const QString &text)
{
    if (t != QAccessible::Value) {
        QAccessibleWidgetV2::setText(t, text);
        return;
    }
    if (textEdit()->isReadOnly())
        return;

    textEdit()->setText(text);
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 1029, as _ZN21QAccessibleTextWidget10deleteTextEii
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline void QAccessibleTextWidget::deleteText(int startOffset, int endOffset)
{
    QTextCursor cursor = textCursorForRange(startOffset, endOffset);
    cursor.removeSelectedText();
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 1035, as _ZN21QAccessibleTextWidget10insertTextEiRK7QString
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline void QAccessibleTextWidget::insertText(int offset, const QString &text)
{
    QTextCursor cursor = textCursor();
    cursor.setPosition(offset);
    cursor.insertText(text);
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 1042, as _ZN21QAccessibleTextWidget11replaceTextEiiRK7QString
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline void QAccessibleTextWidget::replaceText(int startOffset, int endOffset, const QString &text)
{
    QTextCursor cursor = textCursorForRange(startOffset, endOffset);
    cursor.removeSelectedText();
    cursor.insertText(text);
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 987, as _ZN21QAccessibleTextWidget12addSelectionEii
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline void QAccessibleTextWidget::addSelection(int startOffset, int endOffset)
{
    setSelection(0, startOffset, endOffset);
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 1002, as _ZN21QAccessibleTextWidget12setSelectionEiii
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline void QAccessibleTextWidget::setSelection(int selectionIndex, int startOffset, int endOffset)
{
    if (selectionIndex != 0)
        return;

    QTextCursor cursor = textCursor();
    cursor.setPosition(startOffset, QTextCursor::MoveAnchor);
    cursor.setPosition(endOffset, QTextCursor::KeepAnchor);
    setTextCursor(cursor);
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 992, as _ZN21QAccessibleTextWidget15removeSelectionEi
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline void QAccessibleTextWidget::removeSelection(int selectionIndex)
{
    if (selectionIndex != 0)
        return;

    QTextCursor cursor = textCursor();
    cursor.clearSelection();
    setTextCursor(cursor);
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 980, as _ZN21QAccessibleTextWidget17setCursorPositionEi
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline void QAccessibleTextWidget::setCursorPosition(int position)
{
    QTextCursor cursor = textCursor();
    cursor.setPosition(position);
    setTextCursor(cursor);
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 653, as _ZN21QAccessibleTextWidgetC2EP7QWidgetN11QAccessible4RoleERK7QString
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline QAccessibleTextWidget::QAccessibleTextWidget(QWidget *o, QAccessible::Role r, const QString &name)
    : QAccessibleWidgetV2(o, r, name)
{

}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 206, as _ZNK19QAccessibleTextEdit10textCursorEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline QTextCursor QAccessibleTextEdit::textCursor() const
{
    return textEdit()->textCursor();
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 211, as _ZNK19QAccessibleTextEdit12textDocumentEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline QTextDocument *QAccessibleTextEdit::textDocument() const
{
    return textEdit()->document();
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 226, as _ZNK19QAccessibleTextEdit17scrollBarPositionEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline QPoint QAccessibleTextEdit::scrollBarPosition() const
{
    QPoint result;
    result.setX(textEdit()->horizontalScrollBar() ? textEdit()->horizontalScrollBar()->sliderPosition() : 0);
    result.setY(textEdit()->verticalScrollBar() ? textEdit()->verticalScrollBar()->sliderPosition() : 0);
    return result;
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 234, as _ZNK19QAccessibleTextEdit4textEN11QAccessible4TextE
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline QString QAccessibleTextEdit::text(QAccessible::Text t) const
{
    if (t == QAccessible::Value)
        return textEdit()->toPlainText();

    return QAccessibleWidgetV2::text(t);
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 254, as _ZNK19QAccessibleTextEdit5stateEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline QAccessible::State QAccessibleTextEdit::state() const
{
    QAccessible::State st = QAccessibleTextWidget::state();
    if (textEdit()->isReadOnly())
        st.readOnly = true;
    else
        st.editable = true;
    return st;
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 221, as _ZNK19QAccessibleTextEdit8viewportEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline QWidget *QAccessibleTextEdit::viewport() const
{
    return textEdit()->viewport();
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 973, as _ZNK21QAccessibleTextWidget12textAtOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline QString QAccessibleTextWidget::textAtOffset(int offset, QAccessible::TextBoundaryType boundaryType,
                                            int *startOffset, int *endOffset) const
{
    return qt_accTextAtOffsetHelper(*this, textCursor(), offset, boundaryType, startOffset,
                                    endOffset);
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 667, as _ZNK21QAccessibleTextWidget13characterRectEi
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline QRect QAccessibleTextWidget::characterRect(int offset) const
{
    QTextBlock block = textDocument()->findBlock(offset);
    if (!block.isValid())
        return QRect();

    QTextLayout *layout = block.layout();
    QPointF layoutPosition = layout->position();
    int relativeOffset = offset - block.position();
    QTextLine line = layout->lineForTextPosition(relativeOffset);

    QRect r;

    if (line.isValid()) {
        qreal x = line.cursorToX(relativeOffset);

        QTextCharFormat format;
        QTextBlock::iterator iter = block.begin();
        if (iter.atEnd())
            format = block.charFormat();
        else {
            while (!iter.atEnd() && !iter.fragment().contains(offset))
                ++iter;
            if (iter.atEnd()) // newline should have same format as preceding character
                --iter;
            format = iter.fragment().charFormat();
        }

        QFontMetrics fm(format.font());
        const QString ch = text(offset, offset + 1);
        if (!ch.isEmpty()) {
            int w = fm.horizontalAdvance(ch);
            int h = fm.height();
            r = QRect(layoutPosition.x() + x, layoutPosition.y() + line.y() + line.ascent() + fm.descent() - h,
                      w, h);
            r.moveTo(viewport()->mapToGlobal(r.topLeft()));
        }
        r.translate(-scrollBarPosition());
    }

    return r;
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 710, as _ZNK21QAccessibleTextWidget13offsetAtPointERK6QPoint
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline int QAccessibleTextWidget::offsetAtPoint(const QPoint &point) const
{
    QPoint p = viewport()->mapFromGlobal(point);
    // convert to document coordinates
    p += scrollBarPosition();
    return textDocument()->documentLayout()->hitTest(p, Qt::ExactHit);
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 1013, as _ZNK21QAccessibleTextWidget14characterCountEv
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline int QAccessibleTextWidget::characterCount() const
{
    QTextCursor cursor = textCursor();
    cursor.movePosition(QTextCursor::End);
    return cursor.position();
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 926, as _ZNK21QAccessibleTextWidget14cursorPositionEv
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline int QAccessibleTextWidget::cursorPosition() const
{
    return textCursor().position();
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 718, as _ZNK21QAccessibleTextWidget14selectionCountEv
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline int QAccessibleTextWidget::selectionCount() const
{
    return textCursor().hasSelection() ? 1 : 0;
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 966, as _ZNK21QAccessibleTextWidget15textAfterOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline QString QAccessibleTextWidget::textAfterOffset(int offset, QAccessible::TextBoundaryType boundaryType,
                                              int *startOffset, int *endOffset) const
{
    return qt_accTextAfterOffsetHelper(*this, textCursor(), offset, boundaryType, startOffset,
                                       endOffset);
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 959, as _ZNK21QAccessibleTextWidget16textBeforeOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline QString QAccessibleTextWidget::textBeforeOffset(int offset, QAccessible::TextBoundaryType boundaryType,
                                                int *startOffset, int *endOffset) const
{
    return qt_accTextBeforeOffsetHelper(*this, textCursor(), offset, boundaryType, startOffset,
                                        endOffset);
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 943, as _ZNK21QAccessibleTextWidget4textEii
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline QString QAccessibleTextWidget::text(int startOffset, int endOffset) const
{
    QTextCursor cursor(textCursor());

    cursor.setPosition(startOffset, QTextCursor::MoveAnchor);
    cursor.setPosition(endOffset, QTextCursor::KeepAnchor);

    return cursor.selectedText().replace(QChar(QChar::ParagraphSeparator), u'\n');
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 931, as _ZNK21QAccessibleTextWidget9selectionEiPiS0_
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline void QAccessibleTextWidget::selection(int selectionIndex, int *startOffset, int *endOffset) const
{
    *startOffset = *endOffset = 0;
    QTextCursor cursor = textCursor();

    if (selectionIndex != 0 || !cursor.hasSelection())
        return;

    *startOffset = cursor.selectionStart();
    *endOffset = cursor.selectionEnd();
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 659, as _ZNK21QAccessibleTextWidget5stateEv
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
inline QAccessible::State QAccessibleTextWidget::state() const
{
    QAccessible::State s = QAccessibleWidgetV2::state();
    s.selectableText = true;
    s.multiLine = true;
    return s;
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 201, as _ZNK19QAccessibleTextEdit8textEditEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
inline QTextEdit *QAccessibleTextEdit::textEdit() const
{
    return static_cast<QTextEdit *>(widget());
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 760, as local:qaccessiblewidgets.cpp:AttributeFormatter
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
namespace {
class AttributeFormatter {
    QString string;
public:
    AttributeFormatterRef operator[](const char *key)
    { return AttributeFormatterRef(string, key); }

    QString toFormatted() const { return string; }
};
}  // namespace
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
//  -----------------------------------------------------------------------

//  Only a class built on QAccessibleTextEdit may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAccessibleTextEdit : QAccessibleTextEdit {
  using QAccessibleTextEdit::scrollBarPosition;
  using QAccessibleTextEdit::textCursor;
  using QAccessibleTextEdit::setTextCursor;
  using QAccessibleTextEdit::textDocument;
  using QAccessibleTextEdit::viewport;
};

//  A QAccessibleTextEdit that Python can take functions over in. Every QAccessibleTextEdit
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
typedef QString * (*CuteQAccessibleTextEditCall0)(const void *, int, int *);
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
typedef void (*CuteQAccessibleTextEditCall1)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
typedef const QAccessible::State * (*CuteQAccessibleTextEditCall2)(const void *, int *);
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
typedef void * (*CuteQAccessibleTextEditCall3)(const void *, int, int *);
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
typedef void (*CuteQAccessibleTextEditCall4)(const void *, int, int, int *);
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
typedef const QPoint * (*CuteQAccessibleTextEditCall5)(const void *, int *);
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
typedef const QTextCursor * (*CuteQAccessibleTextEditCall6)(const void *, int *);
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
typedef void (*CuteQAccessibleTextEditCall7)(const void *, const QTextCursor *, int *);
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
typedef void * (*CuteQAccessibleTextEditCall8)(const void *, int *);
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
typedef void * (*CuteQAccessibleTextEditCall9)(const void *, int *);
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef void (*CuteQAccessibleTextEditCall10)(const void *, int, int *, int *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef int (*CuteQAccessibleTextEditCall11)(const void *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef void (*CuteQAccessibleTextEditCall12)(const void *, int, int, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef void (*CuteQAccessibleTextEditCall13)(const void *, int, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef void (*CuteQAccessibleTextEditCall14)(const void *, int, int, int, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef int (*CuteQAccessibleTextEditCall15)(const void *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef void (*CuteQAccessibleTextEditCall16)(const void *, int, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef QString * (*CuteQAccessibleTextEditCall17)(const void *, int, int, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef QString * (*CuteQAccessibleTextEditCall18)(const void *, int, int, int *, int *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef QString * (*CuteQAccessibleTextEditCall19)(const void *, int, int, int *, int *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef QString * (*CuteQAccessibleTextEditCall20)(const void *, int, int, int *, int *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef int (*CuteQAccessibleTextEditCall21)(const void *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef const QRect * (*CuteQAccessibleTextEditCall22)(const void *, int, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef int (*CuteQAccessibleTextEditCall23)(const void *, const QPoint *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef QString * (*CuteQAccessibleTextEditCall24)(const void *, int, int *, int *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef void (*CuteQAccessibleTextEditCall25)(const void *, int, int, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef void (*CuteQAccessibleTextEditCall26)(const void *, int, const QString *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
typedef void (*CuteQAccessibleTextEditCall27)(const void *, int, int, const QString *, int *);
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessible::Attribute> * (*CuteQAccessibleTextEditCall28)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleTextEditCall29)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleTextEditCall30)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTextEditCall31)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTextEditCall32)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTextEditCall33)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTextEditCall34)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleTextEditCall35)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTextEditCall36)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTextEditCall37)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTextEditCall38)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleTextEditCall39)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleTextEditCall40)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleTextEditCall41)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleTextEditCall42)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleTextEditCall43)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTextEditCall44)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTextEditCall45)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleTextEditCall46)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleTextEditCall47)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleTextEditCall48)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleTextEdit : public QAccessibleTextEdit {
public:
  using QAccessibleTextEdit::QAccessibleTextEdit;
  void *taken[49] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface17scrollToSubstringEii")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
    if (!std::strcmp(key, "_ZNK21QAccessibleTextWidget17scrollBarPositionEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
    if (!std::strcmp(key, "_ZNK21QAccessibleTextWidget10textCursorEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
    if (!std::strcmp(key, "_ZN21QAccessibleTextWidget13setTextCursorERK11QTextCursor")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
    if (!std::strcmp(key, "_ZNK21QAccessibleTextWidget12textDocumentEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
    if (!std::strcmp(key, "_ZNK21QAccessibleTextWidget8viewportEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface9selectionEiPiS0_")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14selectionCountEv")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface12addSelectionEii")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface15removeSelectionEi")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface12setSelectionEiii")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14cursorPositionEv")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface17setCursorPositionEi")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface4textEii")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface16textBeforeOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface15textAfterOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface12textAtOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14characterCountEv")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface13characterRectEi")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface13offsetAtPointERK6QPoint")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface10attributesEiPiS0_")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZN32QAccessibleEditableTextInterface10deleteTextEii")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZN32QAccessibleEditableTextInterface10insertTextEiRK7QString")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZN32QAccessibleEditableTextInterface11replaceTextEiiRK7QString")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface13attributeKeysEv")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAccessible9AttributeE")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
  //  QString QAccessibleTextEdit::text(QAccessible::Text t) const
  QString text(QAccessible::Text t) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall0 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleTextEdit::text(t);
  }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
  //  void QAccessibleTextEdit::setText(QAccessible::Text t, const QString
  //      &text)
  void setText(QAccessible::Text t, const QString &text) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall1 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall1>(taken[1]);
      cuteCall(this, static_cast<int>(t), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextEdit::setText(t, text);
  }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
  //  QAccessible::State QAccessibleTextEdit::state() const
  QAccessible::State state() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall2 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall2>(taken[2]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleTextEdit::state();
  }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
  //  void *QAccessibleTextEdit::interface_cast(QAccessible::InterfaceType
  //      t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall3 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QAccessibleTextEdit::interface_cast(t);
  }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
  //  void QAccessibleTextEdit::scrollToSubstring(int startIndex, int
  //      endIndex)
  void scrollToSubstring(int startIndex, int endIndex) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall4 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall4>(taken[4]);
      cuteCall(this, startIndex, endIndex, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextEdit::scrollToSubstring(startIndex, endIndex);
  }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
  //  QPoint QAccessibleTextEdit::scrollBarPosition() const
  QPoint scrollBarPosition() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall5 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall5>(taken[5]);
      const QPoint * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleTextEdit::scrollBarPosition();
  }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
  //  QTextCursor QAccessibleTextEdit::textCursor() const
  QTextCursor textCursor() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall6 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall6>(taken[6]);
      const QTextCursor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleTextEdit::textCursor();
  }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
  //  void QAccessibleTextEdit::setTextCursor(const QTextCursor
  //      &textCursor)
  void setTextCursor(const QTextCursor &textCursor) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall7 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall7>(taken[7]);
      cuteCall(this, &textCursor, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextEdit::setTextCursor(textCursor);
  }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
  //  QTextDocument *QAccessibleTextEdit::textDocument() const
  QTextDocument *textDocument() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall8 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QTextDocument *>(cuteGiven);
    }
    return QAccessibleTextEdit::textDocument();
  }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)
  //  QWidget *QAccessibleTextEdit::viewport() const
  QWidget *viewport() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall9 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return QAccessibleTextEdit::viewport();
  }
#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  void QAccessibleTextWidget::selection(int selectionIndex, int
  //      *startOffset, int *endOffset) const
  void selection(
      int selectionIndex,
      int *startOffset,
      int *endOffset) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall10 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall10>(taken[10]);
      cuteCall(this, selectionIndex, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextWidget::selection(selectionIndex, startOffset, endOffset);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  int QAccessibleTextWidget::selectionCount() const
  int selectionCount() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall11 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall11>(taken[11]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleTextWidget::selectionCount();
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  void QAccessibleTextWidget::addSelection(int startOffset, int
  //      endOffset)
  void addSelection(int startOffset, int endOffset) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall12 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall12>(taken[12]);
      cuteCall(this, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextWidget::addSelection(startOffset, endOffset);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  void QAccessibleTextWidget::removeSelection(int selectionIndex)
  void removeSelection(int selectionIndex) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall13 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall13>(taken[13]);
      cuteCall(this, selectionIndex, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextWidget::removeSelection(selectionIndex);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  void QAccessibleTextWidget::setSelection(int selectionIndex, int
  //      startOffset, int endOffset)
  void setSelection(
      int selectionIndex,
      int startOffset,
      int endOffset) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall14 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall14>(taken[14]);
      cuteCall(this, selectionIndex, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextWidget::setSelection(selectionIndex, startOffset, endOffset);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  int QAccessibleTextWidget::cursorPosition() const
  int cursorPosition() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall15 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleTextWidget::cursorPosition();
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  void QAccessibleTextWidget::setCursorPosition(int position)
  void setCursorPosition(int position) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall16 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall16>(taken[16]);
      cuteCall(this, position, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextWidget::setCursorPosition(position);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  QString QAccessibleTextWidget::text(int startOffset, int endOffset)
  //      const
  QString text(int startOffset, int endOffset) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall17 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall17>(taken[17]);
      QString * cuteGiven = cuteCall(this, startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleTextWidget::text(startOffset, endOffset);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  QString QAccessibleTextWidget::textBeforeOffset(int offset,
  //      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
  //      *endOffset) const
  QString textBeforeOffset(
      int offset,
      QAccessible::TextBoundaryType boundaryType,
      int *startOffset,
      int *endOffset) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall18 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall18>(taken[18]);
      QString * cuteGiven = cuteCall(this, offset, static_cast<int>(boundaryType), startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleTextWidget::textBeforeOffset(offset, boundaryType, startOffset, endOffset);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  QString QAccessibleTextWidget::textAfterOffset(int offset,
  //      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
  //      *endOffset) const
  QString textAfterOffset(
      int offset,
      QAccessible::TextBoundaryType boundaryType,
      int *startOffset,
      int *endOffset) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall19 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall19>(taken[19]);
      QString * cuteGiven = cuteCall(this, offset, static_cast<int>(boundaryType), startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleTextWidget::textAfterOffset(offset, boundaryType, startOffset, endOffset);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  QString QAccessibleTextWidget::textAtOffset(int offset,
  //      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
  //      *endOffset) const
  QString textAtOffset(
      int offset,
      QAccessible::TextBoundaryType boundaryType,
      int *startOffset,
      int *endOffset) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall20 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall20>(taken[20]);
      QString * cuteGiven = cuteCall(this, offset, static_cast<int>(boundaryType), startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleTextWidget::textAtOffset(offset, boundaryType, startOffset, endOffset);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  int QAccessibleTextWidget::characterCount() const
  int characterCount() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall21 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall21>(taken[21]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleTextWidget::characterCount();
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  QRect QAccessibleTextWidget::characterRect(int offset) const
  QRect characterRect(int offset) const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall22 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall22>(taken[22]);
      const QRect * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleTextWidget::characterRect(offset);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  int QAccessibleTextWidget::offsetAtPoint(const QPoint &point) const
  int offsetAtPoint(const QPoint &point) const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall23 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall23>(taken[23]);
      int cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleTextWidget::offsetAtPoint(point);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  QString QAccessibleTextWidget::attributes(int offset, int
  //      *startOffset, int *endOffset) const
  QString attributes(
      int offset,
      int *startOffset,
      int *endOffset) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall24 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall24>(taken[24]);
      QString * cuteGiven = cuteCall(this, offset, startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleTextWidget::attributes(offset, startOffset, endOffset);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  void QAccessibleTextWidget::deleteText(int startOffset, int
  //      endOffset)
  void deleteText(int startOffset, int endOffset) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall25 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall25>(taken[25]);
      cuteCall(this, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextWidget::deleteText(startOffset, endOffset);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  void QAccessibleTextWidget::insertText(int offset, const QString
  //      &text)
  void insertText(int offset, const QString &text) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall26 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall26>(taken[26]);
      cuteCall(this, offset, &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextWidget::insertText(offset, text);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
  //  void QAccessibleTextWidget::replaceText(int startOffset, int
  //      endOffset, const QString &text)
  void replaceText(
      int startOffset,
      int endOffset,
      const QString &text) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall27 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall27>(taken[27]);
      cuteCall(this, startOffset, endOffset, &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleTextWidget::replaceText(startOffset, endOffset, text);
  }
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QList<QAccessible::Attribute> QAccessibleWidgetV2::attributeKeys()
  //      const
  QList<QAccessible::Attribute> attributeKeys() const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall28 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall28>(taken[28]);
      const QList<QAccessible::Attribute> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidgetV2::attributeKeys();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleWidgetV2::attributeValue(QAccessible::Attribute
  //      key) const
  QVariant attributeValue(QAccessible::Attribute key) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall29 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall29>(taken[29]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(key), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidgetV2::attributeValue(key);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleWidget::isValid() const
  bool isValid() const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall30 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall30>(taken[30]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleWidget::window() const
  QWindow *window() const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall31 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall31>(taken[31]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleWidget::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleWidget::childCount() const
  int childCount() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall32 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall32>(taken[32]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::childCount();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleWidget::indexOfChild(const QAccessibleInterface
  //      *child) const
  int indexOfChild(const QAccessibleInterface *child) const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall33 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall33>(taken[33]);
      int cuteGiven = cuteCall(this, child, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::indexOfChild(child);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall34 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall34>(taken[34]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleWidget::rect() const
  QRect rect() const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall35 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall35>(taken[35]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::rect();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall36 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall36>(taken[36]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall37 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::child(index);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QAccessibleWidget::role() const
  QAccessible::Role role() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall38 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall38>(taken[38]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleWidget::role();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall39 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall39>(taken[39]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall40 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall40>(taken[40]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleWidget::actionNames() const
  QStringList actionNames() const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall41 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall41>(taken[41]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::actionNames();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleWidget::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall42 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall42>(taken[42]);
      cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleWidget::doAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleWidget::keyBindingsForAction(const QString
  //      &actionName) const
  QStringList keyBindingsForAction(
      const QString &actionName) const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall43 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall43>(taken[43]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall44 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall44>(taken[44]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QAccessibleObject::object();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleObject::childAt(int x, int y) const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall45 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall45>(taken[45]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleObject::childAt(x, y);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall46 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall46>(taken[46]);
      cuteCall(this, id, data, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleInterface::virtual_hook(id, data);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleActionInterface::localizedActionName(const QString
  //      &name) const
  QString localizedActionName(const QString &name) const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall47 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall47>(taken[47]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleActionInterface::localizedActionName(name);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleActionInterface::localizedActionDescription(const
  //      QString &name) const
  QString localizedActionDescription(const QString &name) const override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQAccessibleTextEditCall48 cuteCall = reinterpret_cast<CuteQAccessibleTextEditCall48>(taken[48]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleActionInterface::localizedActionDescription(name);
  }
#endif  // QT_CONFIG(accessibility)
};

//  QString QAccessibleTextEdit::text(QAccessible::Text t) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QAccessibleTextEdit4textEN11QAccessible4TextE(
    const QAccessibleTextEdit *self,
    QAccessible::Text t) {
  return new QString(self->text(t));
}

//  void QAccessibleTextEdit::setText(QAccessible::Text t, const QString
//      &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAccessibleTextEdit7setTextEN11QAccessible4TextERK7QString(
    QAccessibleTextEdit *self,
    QAccessible::Text t,
    const QString *text) {
  self->setText(t, *text);
}

//  QAccessible::State QAccessibleTextEdit::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZNK19QAccessibleTextEdit5stateEv(
    const QAccessibleTextEdit *self) {
  return new QAccessible::State(self->state());
}

//  void *QAccessibleTextEdit::interface_cast(QAccessible::InterfaceType t)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QAccessibleTextEdit14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleTextEdit *self,
    QAccessible::InterfaceType t) {
  return self->interface_cast(t);
}

//  void QAccessibleTextEdit::scrollToSubstring(int startIndex, int endIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAccessibleTextEdit17scrollToSubstringEii(
    QAccessibleTextEdit *self,
    int startIndex,
    int endIndex) {
  self->scrollToSubstring(startIndex, endIndex);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
//  QTextEdit *QAccessibleTextEdit::textEdit() const
extern "C" Q_DECL_EXPORT
QTextEdit *ritual_ZNK19QAccessibleTextEdit8textEditEv(
    const QAccessibleTextEdit *self) {
  return self->textEdit();
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

//  QPoint QAccessibleTextEdit::scrollBarPosition() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK19QAccessibleTextEdit17scrollBarPositionEv(
    const QAccessibleTextEdit *self) {
  return new QPoint(self->scrollBarPosition());
}

//  QTextCursor QAccessibleTextEdit::textCursor() const
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_ZNK19QAccessibleTextEdit10textCursorEv(
    const QAccessibleTextEdit *self) {
  return new QTextCursor(self->textCursor());
}

//  void QAccessibleTextEdit::setTextCursor(const QTextCursor &textCursor)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAccessibleTextEdit13setTextCursorERK11QTextCursor(
    QAccessibleTextEdit *self,
    const QTextCursor *textCursor) {
  self->setTextCursor(*textCursor);
}

//  QTextDocument *QAccessibleTextEdit::textDocument() const
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_ZNK19QAccessibleTextEdit12textDocumentEv(
    const QAccessibleTextEdit *self) {
  return self->textDocument();
}

//  QWidget *QAccessibleTextEdit::viewport() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK19QAccessibleTextEdit8viewportEv(
    const QAccessibleTextEdit *self) {
  return self->viewport();
}

//  a Python function taken by a CuteQAccessibleTextEdit, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleTextEdit(
    QAccessibleTextEdit *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleTextEdit *>(self)->take(key, call);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
//  QString QAccessibleTextEdit::text(QAccessible::Text t) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK19QAccessibleTextEdit4textEN11QAccessible4TextE(
    const QAccessibleTextEdit *self,
    QAccessible::Text t) {
  return new QString(self->QAccessibleTextEdit::text(t));
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
//  void QAccessibleTextEdit::setText(QAccessible::Text t, const QString
//      &text)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QAccessibleTextEdit7setTextEN11QAccessible4TextERK7QString(
    QAccessibleTextEdit *self,
    QAccessible::Text t,
    const QString *text) {
  self->QAccessibleTextEdit::setText(t, *text);
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#if !defined(QT_NO_CURSOR)
//  QAccessible::State QAccessibleTextEdit::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_own_ZNK19QAccessibleTextEdit5stateEv(
    const QAccessibleTextEdit *self) {
  return new QAccessible::State(self->QAccessibleTextEdit::state());
}
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
//  void *QAccessibleTextEdit::interface_cast(QAccessible::InterfaceType t)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN19QAccessibleTextEdit14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleTextEdit *self,
    QAccessible::InterfaceType t) {
  return self->QAccessibleTextEdit::interface_cast(t);
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
//  void QAccessibleTextEdit::scrollToSubstring(int startIndex, int endIndex)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QAccessibleTextEdit17scrollToSubstringEii(
    QAccessibleTextEdit *self,
    int startIndex,
    int endIndex) {
  self->QAccessibleTextEdit::scrollToSubstring(startIndex, endIndex);
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
//  QPoint QAccessibleTextEdit::scrollBarPosition() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_own_ZNK19QAccessibleTextEdit17scrollBarPositionEv(
    const QAccessibleTextEdit *self) {
  return new QPoint(
      static_cast<const OwnQAccessibleTextEdit *>(self)->OwnQAccessibleTextEdit::scrollBarPosition());
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
//  QTextCursor QAccessibleTextEdit::textCursor() const
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_own_ZNK19QAccessibleTextEdit10textCursorEv(
    const QAccessibleTextEdit *self) {
  return new QTextCursor(
      static_cast<const OwnQAccessibleTextEdit *>(self)->OwnQAccessibleTextEdit::textCursor());
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
//  void QAccessibleTextEdit::setTextCursor(const QTextCursor &textCursor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QAccessibleTextEdit13setTextCursorERK11QTextCursor(
    QAccessibleTextEdit *self,
    const QTextCursor *textCursor) {
  static_cast<OwnQAccessibleTextEdit *>(self)->OwnQAccessibleTextEdit::setTextCursor(
      *textCursor);
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
//  QTextDocument *QAccessibleTextEdit::textDocument() const
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_own_ZNK19QAccessibleTextEdit12textDocumentEv(
    const QAccessibleTextEdit *self) {
  return static_cast<const OwnQAccessibleTextEdit *>(self)->OwnQAccessibleTextEdit::textDocument();
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
//  QWidget *QAccessibleTextEdit::viewport() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_own_ZNK19QAccessibleTextEdit8viewportEv(
    const QAccessibleTextEdit *self) {
  return static_cast<const OwnQAccessibleTextEdit *>(self)->OwnQAccessibleTextEdit::viewport();
}
#endif  // QT_CONFIG(textedit) && !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if !defined(QT_NO_CURSOR)
#if QT_CONFIG(textedit)

//  the QMetaType of QAccessibleTextEdit, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleTextEdit() {
  return new QMetaType(QMetaType::fromType<QAccessibleTextEdit>());
}

#endif  // QT_CONFIG(textedit)
#endif  // !defined(QT_NO_CURSOR)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
