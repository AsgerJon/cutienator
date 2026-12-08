//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qlabel_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(label)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qlabel.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qlabel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformbackingstore.h>
#include <QtWidgets/private/qwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qframe.h>
#include <QtGui/qbitmap.h>
#include <QtWidgets/qdrawutil.h>
#include <QtGui/qevent.h>
#include <QtGui/qpainter.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtWidgets/qstylepainter.h>
#include <QtWidgets/qapplication.h>
#include <QtWidgets/private/qframe_p.h>
#include <QtGui/qpainter.h>
#include <QtGui/qevent.h>
#include <QtGui/qpixmapcache.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtWidgets/private/qlabel_p.h>
#include <QtGui/private/qhexstring_p.h>
#include <QtCore/qmath.h>
#if QT_CONFIG(style_stylesheet)
#include <QtWidgets/private/qstylesheetstyle_p.h>
#endif
#if QT_CONFIG(abstractbutton)
#include <QtWidgets/qabstractbutton.h>
#endif
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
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

//  from src/widgets/widgets/qframe.cpp, line 19, as _ZN13QFramePrivateC2Ev
inline QFramePrivate::QFramePrivate()
    : frect(0, 0, 0, 0),
      frameStyle(QFrame::NoFrame | QFrame::Plain),
      lineWidth(1),
      midLineWidth(0),
      frameWidth(0),
      leftFrameWidth(0), rightFrameWidth(0),
      topFrameWidth(0), bottomFrameWidth(0)
{
}

//  from src/widgets/widgets/qframe.cpp, line 30, as _ZN13QFramePrivateD2Ev
inline QFramePrivate::~QFramePrivate()
{
}

//  from src/widgets/widgets/qlabel.cpp, line 28, as _ZN13QLabelPrivateC1Ev
inline QLabelPrivate::QLabelPrivate()
    : QFramePrivate(),
      valid_hints(false),
      scaledcontents(false),
      textLayoutDirty(false),
      textDirty(false),
      isTextLabel(false),
      hasShortcut(false),
#ifndef QT_NO_CURSOR
      validCursor(false),
      onAnchor(false),
#endif
      openExternalLinks(false)
{
}

//  from src/widgets/widgets/qlabel.cpp, line 44, as _ZN13QLabelPrivateD1Ev
inline QLabelPrivate::~QLabelPrivate()
{
}

//  from src/widgets/widgets/qlabel.cpp, line 202, as _ZN13QLabelPrivate4initEv
inline void QLabelPrivate::init()
{
    Q_Q(QLabel);

    q->setSizePolicy(QSizePolicy(QSizePolicy::Preferred, QSizePolicy::Preferred,
                                 QSizePolicy::Label));
    setLayoutItemMargins(QStyle::SE_LabelLayoutItem);
}

//  from src/widgets/widgets/qlabel.cpp, line 1299, as _ZN13QLabelPrivate13clearContentsEv
inline void QLabelPrivate::clearContents()
{
    delete control;
    control = nullptr;
    isTextLabel = false;
    hasShortcut = false;

#ifndef QT_NO_PICTURE
    picture.reset();
#endif
    icon.reset();
    pixmapSize = QSize();

    text.clear();
    Q_Q(QLabel);
#ifndef QT_NO_SHORTCUT
    if (shortcutId)
        q->releaseShortcut(shortcutId);
    shortcutId = 0;
#endif
#if QT_CONFIG(movie)
    for (auto &conn : movieConnections)
        QObject::disconnect(conn);
    movie = nullptr;
#endif
#ifndef QT_NO_CURSOR
    if (onAnchor) {
        if (validCursor)
            q->setCursor(cursor);
        else
            q->unsetCursor();
    }
    validCursor = false;
    onAnchor = false;
#endif
}

//  from src/widgets/widgets/qlabel.cpp, line 1117, as _ZN13QLabelPrivate11updateLabelEv
inline void QLabelPrivate::updateLabel()
{
    Q_Q(QLabel);
    valid_hints = false;

    if (isTextLabel) {
        QSizePolicy policy = q->sizePolicy();
        const bool wrap = align & Qt::TextWordWrap;
        policy.setHeightForWidth(wrap);
        if (policy != q->sizePolicy())  // ### should be replaced by WA_WState_OwnSizePolicy idiom
            q->setSizePolicy(policy);
        textLayoutDirty = true;
    }
    q->updateGeometry();
    q->update(q->contentsRect());
}

//  from src/widgets/widgets/qlabel.cpp, line 533, as _ZNK13QLabelPrivate12sizeForWidthEi
inline QSize QLabelPrivate::sizeForWidth(int w) const
{
    Q_Q(const QLabel);
    if (q->minimumWidth() > 0)
        w = qMax(w, q->minimumWidth());
    QSize contentsMargin(leftmargin + rightmargin, topmargin + bottommargin);

    QRect br;

    int hextra = 2 * margin;
    int vextra = hextra;
    QFontMetrics fm = q->fontMetrics();

    if (icon && !icon->isNull()) {
        br = QRect(QPoint(0, 0), pixmapSize);
#ifndef QT_NO_PICTURE
    } else if (picture && !picture->isNull()) {
        br = picture->boundingRect();
#endif
#if QT_CONFIG(movie)
    } else if (movie && !movie->currentPixmap().isNull()) {
        br = movie->currentPixmap().rect();
        br.setSize(movie->currentPixmap().deviceIndependentSize().toSize());
#endif
    } else if (isTextLabel) {
        int align = QStyle::visualAlignment(textDirection(), QFlag(this->align));
        // Add indentation
        int m = indent;

        if (m < 0 && q->frameWidth()) // no indent, but we do have a frame
            m = fm.horizontalAdvance(u'x') - margin*2;
        if (m > 0) {
            if ((align & Qt::AlignLeft) || (align & Qt::AlignRight))
                hextra += m;
            if ((align & Qt::AlignTop) || (align & Qt::AlignBottom))
                vextra += m;
        }

        if (control) {
            ensureTextLayouted();
            const qreal oldTextWidth = control->textWidth();
            // Calculate the length of document if w is the width
            if (align & Qt::TextWordWrap) {
                if (w >= 0) {
                    w = qMax(w-hextra-contentsMargin.width(), 0); // strip margin and indent
                    control->setTextWidth(w);
                } else {
                    control->adjustSize();
                }
            } else {
                control->setTextWidth(-1);
            }

            QSizeF controlSize = control->size();
            br = QRect(QPoint(0, 0), QSize(qCeil(controlSize.width()), qCeil(controlSize.height())));

            // restore state
            control->setTextWidth(oldTextWidth);
        } else {
            // Turn off center alignment in order to avoid rounding errors for centering,
            // since centering involves a division by 2. At the end, all we want is the size.
            int flags = align & ~(Qt::AlignVCenter | Qt::AlignHCenter);
            if (hasShortcut) {
                flags |= Qt::TextShowMnemonic;
                QStyleOption opt;
                opt.initFrom(q);
                if (!q->style()->styleHint(QStyle::SH_UnderlineShortcut, &opt, q))
                    flags |= Qt::TextHideMnemonic;
            }

            bool tryWidth = (w < 0) && (align & Qt::TextWordWrap);
            if (tryWidth)
                w = qMin(fm.averageCharWidth() * 80, q->maximumSize().width());
            else if (w < 0)
                w = 2000;
            w -= (hextra + contentsMargin.width());
            br = fm.boundingRect(0, 0, w ,2000, flags, text);
            if (tryWidth && br.height() < 4*fm.lineSpacing() && br.width() > w/2)
                br = fm.boundingRect(0, 0, w/2, 2000, flags, text);
            if (tryWidth && br.height() < 2*fm.lineSpacing() && br.width() > w/4)
                br = fm.boundingRect(0, 0, w/4, 2000, flags, text);
        }
    } else {
        br = QRect(QPoint(0, 0), QSize(fm.averageCharWidth(), fm.lineSpacing()));
    }

    const QSize contentsSize(br.width() + hextra, br.height() + vextra);
    return (contentsSize + contentsMargin).expandedTo(q->minimumSize());
}

//  from src/widgets/widgets/qlabel.cpp, line 1230, as _ZN13QLabelPrivate12movieUpdatedERK5QRect
#if QT_CONFIG(movie)
inline void QLabelPrivate::movieUpdated(const QRect &rect)
{
    Q_Q(QLabel);
    if (movie && movie->isValid()) {
        QRect r;
        if (scaledcontents) {
            QRect cr = q->contentsRect();
            QRect pixmapRect(cr.topLeft(), movie->currentPixmap().size());
            if (pixmapRect.isEmpty())
                return;
            r.setRect(cr.left(), cr.top(),
                      (rect.width() * cr.width()) / pixmapRect.width(),
                      (rect.height() * cr.height()) / pixmapRect.height());
        } else {
            r = q->style()->itemPixmapRect(q->contentsRect(), align, movie->currentPixmap());
            r.translate(rect.x(), rect.y());
            r.setWidth(qMin(r.width(), rect.width()));
            r.setHeight(qMin(r.height(), rect.height()));
        }
        q->update(r);
    }
}
#endif  // QT_CONFIG(movie)

//  from src/widgets/widgets/qlabel.cpp, line 1253, as _ZN13QLabelPrivate12movieResizedERK5QSize
#if QT_CONFIG(movie)
inline void QLabelPrivate::movieResized(const QSize &size)
{
    Q_Q(QLabel);
    q->update(); //we need to refresh the whole background in case the new size is smaller
    valid_hints = false;
    movieUpdated(QRect(QPoint(0,0), size));
    q->updateGeometry();
}
#endif  // QT_CONFIG(movie)

//  from src/widgets/widgets/qlabel.cpp, line 1204, as _ZN13QLabelPrivate14updateShortcutEv
#if !defined(QT_NO_SHORTCUT)
inline void QLabelPrivate::updateShortcut()
{
    Q_Q(QLabel);
    Q_ASSERT(shortcutId == 0);
    // Introduce an extra boolean to indicate the presence of a shortcut in the
    // text. We cannot use the shortcutId itself because on the mac mnemonics are
    // off by default, so QKeySequence::mnemonic always returns an empty sequence.
    // But then we do want to hide the ampersands, so we can't use shortcutId.
    hasShortcut = false;

    if (!text.contains(u'&'))
        return;
    hasShortcut = true;
    shortcutId = q->grabShortcut(QKeySequence::mnemonic(text));
}
#endif  // !defined(QT_NO_SHORTCUT)

//  from src/widgets/widgets/qlabel.cpp, line 1221, as _ZN13QLabelPrivate12buddyDeletedEv
#if !defined(QT_NO_SHORTCUT)
inline void QLabelPrivate::buddyDeleted()
{
    Q_Q(QLabel);
    q->setBuddy(nullptr);
}
#endif  // !defined(QT_NO_SHORTCUT)

//  from src/widgets/widgets/qlabel.cpp, line 1492, as _ZNK13QLabelPrivate19ensureTextPopulatedEv
inline void QLabelPrivate::ensureTextPopulated() const
{
    if (!textDirty)
        return;
    if (control) {
        QTextDocument *doc = control->document();
        if (textDirty) {
            if (effectiveTextFormat == Qt::PlainText) {
                doc->setPlainText(text);
#if QT_CONFIG(texthtmlparser)
            } else if (effectiveTextFormat == Qt::RichText) {
                doc->setHtml(text);
#endif
#if QT_CONFIG(textmarkdownreader)
            } else if (effectiveTextFormat == Qt::MarkdownText) {
                doc->setMarkdown(text);
#endif
            } else {
                doc->setPlainText(text);
            }
            doc->setUndoRedoEnabled(false);

#ifndef QT_NO_SHORTCUT
            if (hasShortcut) {
                // Underline the first character that follows an ampersand (and remove the others ampersands)
                int from = 0;
                bool found = false;
                QTextCursor cursor;
                while (!(cursor = control->document()->find(("&"_L1), from)).isNull()) {
                    cursor.deleteChar(); // remove the ampersand
                    cursor.movePosition(QTextCursor::NextCharacter, QTextCursor::KeepAnchor);
                    from = cursor.position();
                    if (!found && cursor.selectedText() != "&"_L1) { //not a second &
                        found = true;
                        shortcutCursor = cursor;
                    }
                }
            }
#endif
        }
    }
    textDirty = false;
}

//  from src/widgets/widgets/qlabel.cpp, line 1536, as _ZNK13QLabelPrivate18ensureTextLayoutedEv
inline void QLabelPrivate::ensureTextLayouted() const
{
    if (!textLayoutDirty)
        return;
    ensureTextPopulated();
    if (control) {
        QTextDocument *doc = control->document();
        QTextOption opt = doc->defaultTextOption();

        opt.setAlignment(QFlag(this->align));

        if (this->align & Qt::TextWordWrap)
            opt.setWrapMode(QTextOption::WordWrap);
        else
            opt.setWrapMode(QTextOption::ManualWrap);

        doc->setDefaultTextOption(opt);

        QTextFrameFormat fmt = doc->rootFrame()->frameFormat();
        fmt.setMargin(0);
        doc->rootFrame()->setFrameFormat(fmt);
        doc->setTextWidth(documentRect().width());
    }
    textLayoutDirty = false;
}

//  from src/widgets/widgets/qlabel.cpp, line 1562, as _ZNK13QLabelPrivate17ensureTextControlEv
inline void QLabelPrivate::ensureTextControl() const
{
    Q_Q(const QLabel);
    if (!isTextLabel)
        return;
    if (!control) {
        control = new QWidgetTextControl(const_cast<QLabel *>(q));
        control->document()->setUndoRedoEnabled(false);
        control->document()->setDefaultFont(q->font());
        if (resourceProvider != nullptr)
            control->document()->setResourceProvider(resourceProvider);
        control->setTextInteractionFlags(textInteractionFlags);
        control->setOpenExternalLinks(openExternalLinks);
        control->setPalette(q->palette());
        control->setFocus(q->hasFocus());
        QObject::connect(control, &QWidgetTextControl::updateRequest,
                         q, qOverload<>(&QLabel::update));
        QObject::connect(control, &QWidgetTextControl::linkActivated,
                         q, &QLabel::linkActivated);
        QObjectPrivate::connect(control, &QWidgetTextControl::linkHovered,
                                this, &QLabelPrivate::linkHovered);
        textLayoutDirty = true;
        textDirty = true;
    }
}

//  from src/widgets/widgets/qlabel.cpp, line 1588, as _ZN13QLabelPrivate16sendControlEventEP6QEvent
inline void QLabelPrivate::sendControlEvent(QEvent *e)
{
    Q_Q(QLabel);
    if (!isTextLabel || !control || textInteractionFlags == Qt::NoTextInteraction) {
        e->ignore();
        return;
    }
    control->processEvent(e, -layoutRect().topLeft(), q);
}

//  from src/widgets/widgets/qlabel.cpp, line 1598, as _ZN13QLabelPrivate11linkHoveredERK7QString
inline void QLabelPrivate::linkHovered(const QString &anchor)
{
    Q_Q(QLabel);
#ifndef QT_NO_CURSOR
    if (anchor.isEmpty()) { // restore cursor
        if (validCursor)
            q->setCursor(cursor);
        else
            q->unsetCursor();
        onAnchor = false;
    } else if (!onAnchor) {
        validCursor = q->testAttribute(Qt::WA_SetCursor);
        if (validCursor) {
            cursor = q->cursor();
        }
        q->setCursor(Qt::PointingHandCursor);
        onAnchor = true;
    }
#endif
    emit q->linkHovered(anchor);
}

//  from src/widgets/widgets/qlabel.cpp, line 1623, as _ZNK13QLabelPrivate10layoutRectEv
inline QRectF QLabelPrivate::layoutRect() const
{
    QRectF cr = documentRect();
    if (!control)
        return cr;
    ensureTextLayouted();
    // Calculate y position manually
    qreal rh = control->document()->documentLayout()->documentSize().height();
    qreal yo = 0;
    if (align & Qt::AlignVCenter)
        yo = qMax((cr.height()-rh)/2, qreal(0));
    else if (align & Qt::AlignBottom)
        yo = qMax(cr.height()-rh, qreal(0));
    return QRectF(cr.x(), yo + cr.y(), cr.width(), cr.height());
}

//  from src/widgets/widgets/qlabel.cpp, line 1468, as _ZNK13QLabelPrivate12documentRectEv
inline QRect QLabelPrivate::documentRect() const
{
    Q_Q(const QLabel);
    Q_ASSERT_X(isTextLabel, "documentRect", "document rect called for label that is not a text label!");
    QRect cr = q->contentsRect();
    cr.adjust(margin, margin, -margin, -margin);
    const int align = QStyle::visualAlignment(isTextLabel ? textDirection()
                                                          : q->layoutDirection(), QFlag(this->align));
    int m = indent;
    if (m < 0 && q->frameWidth()) // no indent, but we do have a frame
        m = q->fontMetrics().horizontalAdvance(u'x') / 2 - margin;
    if (m > 0) {
        if (align & Qt::AlignLeft)
            cr.setLeft(cr.left() + m);
        if (align & Qt::AlignRight)
            cr.setRight(cr.right() - m);
        if (align & Qt::AlignTop)
            cr.setTop(cr.top() + m);
        if (align & Qt::AlignBottom)
            cr.setBottom(cr.bottom() - m);
    }
    return cr;
}

//  from src/widgets/widgets/qlabel.cpp, line 1640, as _ZNK13QLabelPrivate11layoutPointERK6QPoint
inline QPoint QLabelPrivate::layoutPoint(const QPoint& p) const
{
    QRect lr = layoutRect().toRect();
    return p - lr.topLeft();
}

//  from src/widgets/widgets/qlabel.cpp, line 1456, as _ZNK13QLabelPrivate13textDirectionEv
inline Qt::LayoutDirection QLabelPrivate::textDirection() const
{
    if (control) {
        QTextOption opt = control->document()->defaultTextOption();
        return opt.textDirection();
    }

    return text.isRightToLeft() ? Qt::RightToLeft : Qt::LeftToRight;
}

//  from src/widgets/widgets/qlabel.cpp, line 1647, as _ZN13QLabelPrivate25createStandardContextMenuERK6QPoint
#if !defined(QT_NO_CONTEXTMENU)
inline QMenu *QLabelPrivate::createStandardContextMenu(const QPoint &pos)
{
    if (!control)
        return nullptr;

    const QPoint p = layoutPoint(pos);
    return control->createStandardContextMenu(p, q_func());
}
#endif  // !defined(QT_NO_CONTEXTMENU)
//  -----------------------------------------------------------------------

//  A QLabelPrivate that Python can take functions over in. Every QLabelPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQLabelPrivateCall0)(const void *, bool, int *);
typedef void (*CuteQLabelPrivateCall1)(const void *, int, int *);
typedef void (*CuteQLabelPrivateCall2)(const void *, int *);
typedef void (*CuteQLabelPrivateCall3)(const void *, int *);
typedef void * (*CuteQLabelPrivateCall4)(const void *, int *);
typedef const QPlatformBackingStoreRhiConfig * (*CuteQLabelPrivateCall5)(const void *, int *);
typedef const QWidgetPrivate::TextureData * (*CuteQLabelPrivateCall6)(const void *, int *);
typedef int (*CuteQLabelPrivateCall7)(const void *, int *);
typedef const QImage * (*CuteQLabelPrivateCall8)(const void *, int *);
typedef void (*CuteQLabelPrivateCall9)(const void *, int *);
typedef void (*CuteQLabelPrivateCall10)(const void *, int *);
typedef void (*CuteQLabelPrivateCall11)(const void *, int *);
typedef void (*CuteQLabelPrivateCall12)(const void *, int *);
typedef void (*CuteQLabelPrivateCall13)(const void *, int *);
typedef void (*CuteQLabelPrivateCall14)(const void *, int *);
typedef void (*CuteQLabelPrivateCall15)(const void *, int *);
typedef bool (*CuteQLabelPrivateCall16)(const void *, int *);
typedef bool (*CuteQLabelPrivateCall17)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQLabelPrivateCall18)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQLabelPrivate : public QLabelPrivate {
public:
  using QLabelPrivate::QLabelPrivate;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QWidgetPrivate10setVisibleEb")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate14setWindowFlagsE6QFlagsIN2Qt10WindowTypeEE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate14aboutToDestroyEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate8recreateEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate11focusObjectEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWidgetPrivate9rhiConfigEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWidgetPrivate7textureEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate16textureListFlagsEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate15grabFramebufferEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate25beginBackingStorePaintingEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate23endBackingStorePaintingEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate12beginComposeEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate10endComposeEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate29initializeViewportFramebufferEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate25resizeViewportFramebufferEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate14resolveSamplesEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate15isStereoEnabledEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate24toggleStereoTargetBufferEv")) {
      taken[17] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QWidgetPrivate::setVisible(bool a0)
  void setVisible(bool a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQLabelPrivateCall0 call = reinterpret_cast<CuteQLabelPrivateCall0>(taken[0]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QWidgetPrivate::setVisible(a0);
  }

  //  void QWidgetPrivate::setWindowFlags(Qt::WindowFlags windowFlags)
  void setWindowFlags(Qt::WindowFlags windowFlags) override {
    if (taken[1]) {
      int handled = 0;
      CuteQLabelPrivateCall1 call = reinterpret_cast<CuteQLabelPrivateCall1>(taken[1]);
      call(this, static_cast<int>(windowFlags.toInt()), &handled);
      if (handled) return;
    }
    QWidgetPrivate::setWindowFlags(windowFlags);
  }

  //  void QWidgetPrivate::aboutToDestroy()
  void aboutToDestroy() override {
    if (taken[2]) {
      int handled = 0;
      CuteQLabelPrivateCall2 call = reinterpret_cast<CuteQLabelPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::aboutToDestroy();
  }

  //  void QWidgetPrivate::recreate()
  void recreate() override {
    if (taken[3]) {
      int handled = 0;
      CuteQLabelPrivateCall3 call = reinterpret_cast<CuteQLabelPrivateCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::recreate();
  }

  //  QObject *QWidgetPrivate::focusObject()
  QObject *focusObject() override {
    if (taken[4]) {
      int handled = 0;
      CuteQLabelPrivateCall4 call = reinterpret_cast<CuteQLabelPrivateCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QObject *>(given);
    }
    return QWidgetPrivate::focusObject();
  }

  //  QPlatformBackingStoreRhiConfig QWidgetPrivate::rhiConfig() const
  QPlatformBackingStoreRhiConfig rhiConfig() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQLabelPrivateCall5 call = reinterpret_cast<CuteQLabelPrivateCall5>(taken[5]);
      const QPlatformBackingStoreRhiConfig * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWidgetPrivate::rhiConfig();
  }

  //  TextureData QWidgetPrivate::texture() const
  QWidgetPrivate::TextureData texture() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQLabelPrivateCall6 call = reinterpret_cast<CuteQLabelPrivateCall6>(taken[6]);
      const QWidgetPrivate::TextureData * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWidgetPrivate::texture();
  }

  //  QPlatformTextureList::Flags QWidgetPrivate::textureListFlags()
  QPlatformTextureList::Flags textureListFlags() override {
    if (taken[7]) {
      int handled = 0;
      CuteQLabelPrivateCall7 call = reinterpret_cast<CuteQLabelPrivateCall7>(taken[7]);
      int given = call(this, &handled);
      if (handled) return QFlags<QPlatformTextureList::Flag>::fromInt(given);
    }
    return QWidgetPrivate::textureListFlags();
  }

  //  QImage QWidgetPrivate::grabFramebuffer()
  QImage grabFramebuffer() override {
    if (taken[8]) {
      int handled = 0;
      CuteQLabelPrivateCall8 call = reinterpret_cast<CuteQLabelPrivateCall8>(taken[8]);
      const QImage * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWidgetPrivate::grabFramebuffer();
  }

  //  void QWidgetPrivate::beginBackingStorePainting()
  void beginBackingStorePainting() override {
    if (taken[9]) {
      int handled = 0;
      CuteQLabelPrivateCall9 call = reinterpret_cast<CuteQLabelPrivateCall9>(taken[9]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::beginBackingStorePainting();
  }

  //  void QWidgetPrivate::endBackingStorePainting()
  void endBackingStorePainting() override {
    if (taken[10]) {
      int handled = 0;
      CuteQLabelPrivateCall10 call = reinterpret_cast<CuteQLabelPrivateCall10>(taken[10]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::endBackingStorePainting();
  }

  //  void QWidgetPrivate::beginCompose()
  void beginCompose() override {
    if (taken[11]) {
      int handled = 0;
      CuteQLabelPrivateCall11 call = reinterpret_cast<CuteQLabelPrivateCall11>(taken[11]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::beginCompose();
  }

  //  void QWidgetPrivate::endCompose()
  void endCompose() override {
    if (taken[12]) {
      int handled = 0;
      CuteQLabelPrivateCall12 call = reinterpret_cast<CuteQLabelPrivateCall12>(taken[12]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::endCompose();
  }

  //  void QWidgetPrivate::initializeViewportFramebuffer()
  void initializeViewportFramebuffer() override {
    if (taken[13]) {
      int handled = 0;
      CuteQLabelPrivateCall13 call = reinterpret_cast<CuteQLabelPrivateCall13>(taken[13]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::initializeViewportFramebuffer();
  }

  //  void QWidgetPrivate::resizeViewportFramebuffer()
  void resizeViewportFramebuffer() override {
    if (taken[14]) {
      int handled = 0;
      CuteQLabelPrivateCall14 call = reinterpret_cast<CuteQLabelPrivateCall14>(taken[14]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::resizeViewportFramebuffer();
  }

  //  void QWidgetPrivate::resolveSamples()
  void resolveSamples() override {
    if (taken[15]) {
      int handled = 0;
      CuteQLabelPrivateCall15 call = reinterpret_cast<CuteQLabelPrivateCall15>(taken[15]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::resolveSamples();
  }

  //  bool QWidgetPrivate::isStereoEnabled()
  bool isStereoEnabled() override {
    if (taken[16]) {
      int handled = 0;
      CuteQLabelPrivateCall16 call = reinterpret_cast<CuteQLabelPrivateCall16>(taken[16]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWidgetPrivate::isStereoEnabled();
  }

  //  bool QWidgetPrivate::toggleStereoTargetBuffer()
  bool toggleStereoTargetBuffer() override {
    if (taken[17]) {
      int handled = 0;
      CuteQLabelPrivateCall17 call = reinterpret_cast<CuteQLabelPrivateCall17>(taken[17]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWidgetPrivate::toggleStereoTargetBuffer();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[18]) {
      int handled = 0;
      CuteQLabelPrivateCall18 call = reinterpret_cast<CuteQLabelPrivateCall18>(taken[18]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QLabel *QLabelPrivate::q_func()
extern "C" Q_DECL_EXPORT
QLabel *ritual_ZN13QLabelPrivate6q_funcEv(QLabelPrivate *self) {
  return self->q_func();
}

//  const QLabel *QLabelPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QLabel *ritual_ZNK13QLabelPrivate6q_funcEv(const QLabelPrivate *self) {
  return self->q_func();
}

//  QLabelPrivate::QLabelPrivate()
extern "C" Q_DECL_EXPORT
QLabelPrivate *ritual_ZN13QLabelPrivateC1Ev() {
  return new CuteQLabelPrivate();
}

//  QLabelPrivate::~QLabelPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLabelPrivateD1Ev(QLabelPrivate *self) {
  delete self;
}

//  void QLabelPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLabelPrivate4initEv(QLabelPrivate *self) {
  self->init();
}

//  void QLabelPrivate::clearContents()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLabelPrivate13clearContentsEv(QLabelPrivate *self) {
  self->clearContents();
}

//  void QLabelPrivate::updateLabel()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLabelPrivate11updateLabelEv(QLabelPrivate *self) {
  self->updateLabel();
}

//  QSize QLabelPrivate::sizeForWidth(int w) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QLabelPrivate12sizeForWidthEi(
    const QLabelPrivate *self,
    int w) {
  return new QSize(self->sizeForWidth(w));
}

#if QT_CONFIG(movie)
//  void QLabelPrivate::movieUpdated(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLabelPrivate12movieUpdatedERK5QRect(
    QLabelPrivate *self,
    const QRect *rect) {
  self->movieUpdated(*rect);
}
#endif  // QT_CONFIG(movie)

#if QT_CONFIG(movie)
//  void QLabelPrivate::movieResized(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLabelPrivate12movieResizedERK5QSize(
    QLabelPrivate *self,
    const QSize *size) {
  self->movieResized(*size);
}
#endif  // QT_CONFIG(movie)

#if !defined(QT_NO_SHORTCUT)
//  void QLabelPrivate::updateShortcut()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLabelPrivate14updateShortcutEv(QLabelPrivate *self) {
  self->updateShortcut();
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  void QLabelPrivate::buddyDeleted()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLabelPrivate12buddyDeletedEv(QLabelPrivate *self) {
  self->buddyDeleted();
}
#endif  // !defined(QT_NO_SHORTCUT)

//  bool QLabelPrivate::needTextControl() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QLabelPrivate15needTextControlEv(
    const QLabelPrivate *self) {
  return self->needTextControl();
}

//  void QLabelPrivate::ensureTextPopulated() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QLabelPrivate19ensureTextPopulatedEv(
    const QLabelPrivate *self) {
  self->ensureTextPopulated();
}

//  void QLabelPrivate::ensureTextLayouted() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QLabelPrivate18ensureTextLayoutedEv(
    const QLabelPrivate *self) {
  self->ensureTextLayouted();
}

//  void QLabelPrivate::ensureTextControl() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QLabelPrivate17ensureTextControlEv(
    const QLabelPrivate *self) {
  self->ensureTextControl();
}

//  void QLabelPrivate::sendControlEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLabelPrivate16sendControlEventEP6QEvent(
    QLabelPrivate *self,
    QEvent *e) {
  self->sendControlEvent(e);
}

//  void QLabelPrivate::linkHovered(const QString &link)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLabelPrivate11linkHoveredERK7QString(
    QLabelPrivate *self,
    const QString *link) {
  self->linkHovered(*link);
}

//  QRectF QLabelPrivate::layoutRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QLabelPrivate10layoutRectEv(const QLabelPrivate *self) {
  return new QRectF(self->layoutRect());
}

//  QRect QLabelPrivate::documentRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK13QLabelPrivate12documentRectEv(const QLabelPrivate *self) {
  return new QRect(self->documentRect());
}

//  QPoint QLabelPrivate::layoutPoint(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK13QLabelPrivate11layoutPointERK6QPoint(
    const QLabelPrivate *self,
    const QPoint *p) {
  return new QPoint(self->layoutPoint(*p));
}

//  Qt::LayoutDirection QLabelPrivate::textDirection() const
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_ZNK13QLabelPrivate13textDirectionEv(
    const QLabelPrivate *self) {
  return self->textDirection();
}

#if !defined(QT_NO_CONTEXTMENU)
//  QMenu *QLabelPrivate::createStandardContextMenu(const QPoint &pos)
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZN13QLabelPrivate25createStandardContextMenuERK6QPoint(
    QLabelPrivate *self,
    const QPoint *pos) {
  return self->createStandardContextMenu(*pos);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

//  a Python function taken by a CuteQLabelPrivate, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLabelPrivate(
    QLabelPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLabelPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(label)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(label)
#include <QtGui/qtextcursor.h>
#include <QtGui/qcursor.h>
#include <QtWidgets/qsizepolicy.h>

//  reads the data member QSize QLabelPrivate::sh
extern "C" Q_DECL_EXPORT
QSize *ritual_get_13QLabelPrivate2sh(QLabelPrivate *self) {
  return &self->sh;
}

//  writes the data member QSize QLabelPrivate::sh
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate2sh(QLabelPrivate *self, const QSize *value) {
  self->sh = *value;
}

//  reads the data member QSize QLabelPrivate::msh
extern "C" Q_DECL_EXPORT
QSize *ritual_get_13QLabelPrivate3msh(QLabelPrivate *self) {
  return &self->msh;
}

//  writes the data member QSize QLabelPrivate::msh
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate3msh(
    QLabelPrivate *self,
    const QSize *value) {
  self->msh = *value;
}

//  reads the data member QString QLabelPrivate::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QLabelPrivate4text(QLabelPrivate *self) {
  return new QString(self->text);
}

//  writes the data member QString QLabelPrivate::text
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate4text(
    QLabelPrivate *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QSize QLabelPrivate::pixmapSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_13QLabelPrivate10pixmapSize(QLabelPrivate *self) {
  return &self->pixmapSize;
}

//  writes the data member QSize QLabelPrivate::pixmapSize
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate10pixmapSize(
    QLabelPrivate *self,
    const QSize *value) {
  self->pixmapSize = *value;
}

//  reads the data member QWidgetTextControl * QLabelPrivate::control
extern "C" Q_DECL_EXPORT
QWidgetTextControl *ritual_get_13QLabelPrivate7control(QLabelPrivate *self) {
  return self->control;
}

//  writes the data member QWidgetTextControl * QLabelPrivate::control
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate7control(
    QLabelPrivate *self,
    QWidgetTextControl *value) {
  self->control = value;
}

//  reads the data member QTextCursor QLabelPrivate::shortcutCursor
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_get_13QLabelPrivate14shortcutCursor(
    QLabelPrivate *self) {
  return &self->shortcutCursor;
}

//  writes the data member QTextCursor QLabelPrivate::shortcutCursor
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate14shortcutCursor(
    QLabelPrivate *self,
    const QTextCursor *value) {
  self->shortcutCursor = *value;
}

#if !defined(QT_NO_CURSOR)
//  reads the data member QCursor QLabelPrivate::cursor
extern "C" Q_DECL_EXPORT
QCursor *ritual_get_13QLabelPrivate6cursor(QLabelPrivate *self) {
  return &self->cursor;
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  writes the data member QCursor QLabelPrivate::cursor
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate6cursor(
    QLabelPrivate *self,
    const QCursor *value) {
  self->cursor = *value;
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_SHORTCUT)
//  reads the data member int QLabelPrivate::shortcutId
extern "C" Q_DECL_EXPORT
int ritual_get_13QLabelPrivate10shortcutId(QLabelPrivate *self) {
  return self->shortcutId;
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  writes the data member int QLabelPrivate::shortcutId
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate10shortcutId(QLabelPrivate *self, int value) {
  self->shortcutId = value;
}
#endif  // !defined(QT_NO_SHORTCUT)

//  reads the data member Qt::TextFormat QLabelPrivate::textformat
extern "C" Q_DECL_EXPORT
Qt::TextFormat ritual_get_13QLabelPrivate10textformat(QLabelPrivate *self) {
  return self->textformat;
}

//  writes the data member Qt::TextFormat QLabelPrivate::textformat
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate10textformat(
    QLabelPrivate *self,
    Qt::TextFormat value) {
  self->textformat = value;
}

//  reads the data member Qt::TextFormat QLabelPrivate::effectiveTextFormat
extern "C" Q_DECL_EXPORT
Qt::TextFormat ritual_get_13QLabelPrivate19effectiveTextFormat(
    QLabelPrivate *self) {
  return self->effectiveTextFormat;
}

//  writes the data member Qt::TextFormat QLabelPrivate::effectiveTextFormat
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate19effectiveTextFormat(
    QLabelPrivate *self,
    Qt::TextFormat value) {
  self->effectiveTextFormat = value;
}

//  reads the data member Qt::TextInteractionFlags
//      QLabelPrivate::textInteractionFlags
extern "C" Q_DECL_EXPORT
int ritual_get_13QLabelPrivate20textInteractionFlags(QLabelPrivate *self) {
  return static_cast<int>(self->textInteractionFlags.toInt());
}

//  writes the data member Qt::TextInteractionFlags
//      QLabelPrivate::textInteractionFlags
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate20textInteractionFlags(
    QLabelPrivate *self,
    int value) {
  self->textInteractionFlags = QFlags<Qt::TextInteractionFlag>::fromInt(value);
}

//  reads the data member QSizePolicy QLabelPrivate::sizePolicy
extern "C" Q_DECL_EXPORT
QSizePolicy *ritual_get_13QLabelPrivate10sizePolicy(QLabelPrivate *self) {
  return &self->sizePolicy;
}

//  writes the data member QSizePolicy QLabelPrivate::sizePolicy
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate10sizePolicy(
    QLabelPrivate *self,
    const QSizePolicy *value) {
  self->sizePolicy = *value;
}

//  reads the data member int QLabelPrivate::margin
extern "C" Q_DECL_EXPORT
int ritual_get_13QLabelPrivate6margin(QLabelPrivate *self) {
  return self->margin;
}

//  writes the data member int QLabelPrivate::margin
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate6margin(QLabelPrivate *self, int value) {
  self->margin = value;
}

//  reads the data member int QLabelPrivate::align
extern "C" Q_DECL_EXPORT
int ritual_get_13QLabelPrivate5align(QLabelPrivate *self) {
  return self->align;
}

//  writes the data member int QLabelPrivate::align
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate5align(QLabelPrivate *self, int value) {
  self->align = value;
}

//  reads the data member int QLabelPrivate::indent
extern "C" Q_DECL_EXPORT
int ritual_get_13QLabelPrivate6indent(QLabelPrivate *self) {
  return self->indent;
}

//  writes the data member int QLabelPrivate::indent
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate6indent(QLabelPrivate *self, int value) {
  self->indent = value;
}

//  reads the data member uint QLabelPrivate::valid_hints
extern "C" Q_DECL_EXPORT
uint ritual_get_13QLabelPrivate11valid_hints(QLabelPrivate *self) {
  return self->valid_hints;
}

//  writes the data member uint QLabelPrivate::valid_hints
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate11valid_hints(
    QLabelPrivate *self,
    uint value) {
  self->valid_hints = value;
}

//  reads the data member uint QLabelPrivate::scaledcontents
extern "C" Q_DECL_EXPORT
uint ritual_get_13QLabelPrivate14scaledcontents(QLabelPrivate *self) {
  return self->scaledcontents;
}

//  writes the data member uint QLabelPrivate::scaledcontents
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate14scaledcontents(
    QLabelPrivate *self,
    uint value) {
  self->scaledcontents = value;
}

//  reads the data member uint QLabelPrivate::textLayoutDirty
extern "C" Q_DECL_EXPORT
uint ritual_get_13QLabelPrivate15textLayoutDirty(QLabelPrivate *self) {
  return self->textLayoutDirty;
}

//  writes the data member uint QLabelPrivate::textLayoutDirty
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate15textLayoutDirty(
    QLabelPrivate *self,
    uint value) {
  self->textLayoutDirty = value;
}

//  reads the data member uint QLabelPrivate::textDirty
extern "C" Q_DECL_EXPORT
uint ritual_get_13QLabelPrivate9textDirty(QLabelPrivate *self) {
  return self->textDirty;
}

//  writes the data member uint QLabelPrivate::textDirty
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate9textDirty(QLabelPrivate *self, uint value) {
  self->textDirty = value;
}

//  reads the data member uint QLabelPrivate::isTextLabel
extern "C" Q_DECL_EXPORT
uint ritual_get_13QLabelPrivate11isTextLabel(QLabelPrivate *self) {
  return self->isTextLabel;
}

//  writes the data member uint QLabelPrivate::isTextLabel
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate11isTextLabel(
    QLabelPrivate *self,
    uint value) {
  self->isTextLabel = value;
}

//  reads the data member uint QLabelPrivate::hasShortcut
extern "C" Q_DECL_EXPORT
uint ritual_get_13QLabelPrivate11hasShortcut(QLabelPrivate *self) {
  return self->hasShortcut;
}

//  writes the data member uint QLabelPrivate::hasShortcut
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate11hasShortcut(
    QLabelPrivate *self,
    uint value) {
  self->hasShortcut = value;
}

#if !defined(QT_NO_CURSOR)
//  reads the data member uint QLabelPrivate::validCursor
extern "C" Q_DECL_EXPORT
uint ritual_get_13QLabelPrivate11validCursor(QLabelPrivate *self) {
  return self->validCursor;
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  writes the data member uint QLabelPrivate::validCursor
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate11validCursor(
    QLabelPrivate *self,
    uint value) {
  self->validCursor = value;
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  reads the data member uint QLabelPrivate::onAnchor
extern "C" Q_DECL_EXPORT
uint ritual_get_13QLabelPrivate8onAnchor(QLabelPrivate *self) {
  return self->onAnchor;
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  writes the data member uint QLabelPrivate::onAnchor
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate8onAnchor(QLabelPrivate *self, uint value) {
  self->onAnchor = value;
}
#endif  // !defined(QT_NO_CURSOR)

//  reads the data member uint QLabelPrivate::openExternalLinks
extern "C" Q_DECL_EXPORT
uint ritual_get_13QLabelPrivate17openExternalLinks(QLabelPrivate *self) {
  return self->openExternalLinks;
}

//  writes the data member uint QLabelPrivate::openExternalLinks
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate17openExternalLinks(
    QLabelPrivate *self,
    uint value) {
  self->openExternalLinks = value;
}

#endif  // QT_CONFIG(label)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qicon.h>
#include <QtGui/qpicture.h>

#if QT_CONFIG(label)

//  reads the data member std::optional<QIcon> QLabelPrivate::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_13QLabelPrivate4icon(QLabelPrivate *self) {
  return [](std::optional<QIcon> given) -> QIcon * {
    return given ? new QIcon(std::move(*given)) : nullptr;
  }(self->icon);
}

//  writes the data member std::optional<QIcon> QLabelPrivate::icon
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate4icon(
    QLabelPrivate *self,
    const QIcon *value) {
  self->icon = value ? std::optional<QIcon>(*value) : std::optional<QIcon>();
}

#if !defined(QT_NO_PICTURE)
//  reads the data member std::optional<QPicture> QLabelPrivate::picture
extern "C" Q_DECL_EXPORT
QPicture *ritual_get_13QLabelPrivate7picture(QLabelPrivate *self) {
  return [](std::optional<QPicture> given) -> QPicture * {
    return given ? new QPicture(std::move(*given)) : nullptr;
  }(self->picture);
}
#endif  // !defined(QT_NO_PICTURE)

#if !defined(QT_NO_PICTURE)
//  writes the data member std::optional<QPicture> QLabelPrivate::picture
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate7picture(
    QLabelPrivate *self,
    const QPicture *value) {
  self->picture = value ? std::optional<QPicture>(*value) : std::optional<QPicture>();
}
#endif  // !defined(QT_NO_PICTURE)

#endif  // QT_CONFIG(label)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

#if QT_CONFIG(label)

#if QT_CONFIG(movie)
//  reads the data member QPointer<QMovie> QLabelPrivate::movie
extern "C" Q_DECL_EXPORT
QMovie *ritual_get_13QLabelPrivate5movie(QLabelPrivate *self) {
  return (self->movie).data();
}
#endif  // QT_CONFIG(movie)

#if QT_CONFIG(movie)
//  writes the data member QPointer<QMovie> QLabelPrivate::movie
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate5movie(QLabelPrivate *self, QMovie *value) {
  self->movie = QPointer<QMovie>(value);
}
#endif  // QT_CONFIG(movie)

#if !defined(QT_NO_SHORTCUT)
//  reads the data member QPointer<QWidget> QLabelPrivate::buddy
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_13QLabelPrivate5buddy(QLabelPrivate *self) {
  return (self->buddy).data();
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  writes the data member QPointer<QWidget> QLabelPrivate::buddy
extern "C" Q_DECL_EXPORT
void ritual_set_13QLabelPrivate5buddy(QLabelPrivate *self, QWidget *value) {
  self->buddy = QPointer<QWidget>(value);
}
#endif  // !defined(QT_NO_SHORTCUT)

#endif  // QT_CONFIG(label)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(label)

//  the QMetaType of QLabelPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLabelPrivate() {
  return new QMetaType(QMetaType::fromType<QLabelPrivate>());
}

#endif  // QT_CONFIG(label)
