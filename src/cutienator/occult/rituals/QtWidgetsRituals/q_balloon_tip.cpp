//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qsystemtrayicon_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if !defined(QT_NO_SYSTEMTRAYICON)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qsystemtrayicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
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
#include <QtWidgets/qsystemtrayicon.h>
#include <QtWidgets/private/qsystemtrayicon_p.h>
#ifndef QT_NO_SYSTEMTRAYICON
#if QT_CONFIG(menu)
#include <QtWidgets/qmenu.h>
#endif
#include <QtCore/qlist.h>
#include <QtGui/qevent.h>
#include <QtCore/qpoint.h>
#if QT_CONFIG(label)
#include <QtWidgets/qlabel.h>
#include <QtWidgets/private/qlabel_p.h>
#endif
#if QT_CONFIG(pushbutton)
#include <QtWidgets/qpushbutton.h>
#endif
#include <QtGui/qpainterpath.h>
#include <QtGui/qpainter.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qgridlayout.h>
#include <QtWidgets/qapplication.h>
#include <QtGui/qbitmap.h>
#include <QtGui/private/qhighdpiscaling_p.h>
#include <QtGui/qpa/qplatformscreen.h>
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

//  from src/widgets/util/qsystemtrayicon.cpp, line 556, as _ZN11QBalloonTip10paintEventEP11QPaintEvent
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QBalloonTip::paintEvent(QPaintEvent *)
{
    QPainter painter(this);
    painter.drawPixmap(rect(), pixmap);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon.cpp, line 562, as _ZN11QBalloonTip11resizeEventEP12QResizeEvent
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QBalloonTip::resizeEvent(QResizeEvent *ev)
{
    QWidget::resizeEvent(ev);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon.cpp, line 659, as _ZN11QBalloonTip15mousePressEventEP11QMouseEvent
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QBalloonTip::mousePressEvent(QMouseEvent *e)
{
    close();
    if (e->button() == Qt::LeftButton)
        emit trayIcon->messageClicked();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon.cpp, line 666, as _ZN11QBalloonTip10timerEventEP11QTimerEvent
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QBalloonTip::timerEvent(QTimerEvent *e)
{
    if (e->id() == timer.id()) {
        timer.stop();
        if (!underMouse())
            close();
        return;
    }
    QWidget::timerEvent(e);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
//  -----------------------------------------------------------------------

//  Only a class built on QBalloonTip may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQBalloonTip : QBalloonTip {
  using QBalloonTip::paintEvent;
  using QBalloonTip::resizeEvent;
  using QBalloonTip::mousePressEvent;
  using QBalloonTip::timerEvent;
};

//  const QMetaObject *QBalloonTip::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QBalloonTip10metaObjectEv(
    const QBalloonTip *self) {
  return self->metaObject();
}

//  void *QBalloonTip::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QBalloonTip11qt_metacastEPKc(
    QBalloonTip *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBalloonTip::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QBalloonTip11qt_metacallEN11QMetaObject4CallEiPPv(
    QBalloonTip *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QBalloonTip::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBalloonTip10paintEventEP11QPaintEvent(
    QBalloonTip *self,
    QPaintEvent *a0) {
  self->paintEvent(a0);
}

//  void QBalloonTip::resizeEvent(QResizeEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBalloonTip11resizeEventEP12QResizeEvent(
    QBalloonTip *self,
    QResizeEvent *a0) {
  self->resizeEvent(a0);
}

//  void QBalloonTip::mousePressEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBalloonTip15mousePressEventEP11QMouseEvent(
    QBalloonTip *self,
    QMouseEvent *e) {
  self->mousePressEvent(e);
}

//  void QBalloonTip::timerEvent(QTimerEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBalloonTip10timerEventEP11QTimerEvent(
    QBalloonTip *self,
    QTimerEvent *e) {
  self->timerEvent(e);
}

#if !defined(QT_NO_SYSTEMTRAYICON)
//  void QBalloonTip::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QBalloonTip10paintEventEP11QPaintEvent(
    QBalloonTip *self,
    QPaintEvent *a0) {
  static_cast<OwnQBalloonTip *>(self)->OwnQBalloonTip::paintEvent(a0);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  void QBalloonTip::resizeEvent(QResizeEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QBalloonTip11resizeEventEP12QResizeEvent(
    QBalloonTip *self,
    QResizeEvent *a0) {
  static_cast<OwnQBalloonTip *>(self)->OwnQBalloonTip::resizeEvent(a0);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  void QBalloonTip::mousePressEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QBalloonTip15mousePressEventEP11QMouseEvent(
    QBalloonTip *self,
    QMouseEvent *e) {
  static_cast<OwnQBalloonTip *>(self)->OwnQBalloonTip::mousePressEvent(e);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  void QBalloonTip::timerEvent(QTimerEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QBalloonTip10timerEventEP11QTimerEvent(
    QBalloonTip *self,
    QTimerEvent *e) {
  static_cast<OwnQBalloonTip *>(self)->OwnQBalloonTip::timerEvent(e);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_SYSTEMTRAYICON)
#include <QtGui/qpixmap.h>

//  reads the data member QSystemTrayIcon * QBalloonTip::trayIcon
extern "C" Q_DECL_EXPORT
QSystemTrayIcon *ritual_get_11QBalloonTip8trayIcon(QBalloonTip *self) {
  return self->trayIcon;
}

//  writes the data member QSystemTrayIcon * QBalloonTip::trayIcon
extern "C" Q_DECL_EXPORT
void ritual_set_11QBalloonTip8trayIcon(
    QBalloonTip *self,
    QSystemTrayIcon *value) {
  self->trayIcon = value;
}

//  reads the data member QPixmap QBalloonTip::pixmap
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_11QBalloonTip6pixmap(QBalloonTip *self) {
  return &self->pixmap;
}

//  writes the data member QPixmap QBalloonTip::pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_11QBalloonTip6pixmap(
    QBalloonTip *self,
    const QPixmap *value) {
  self->pixmap = *value;
}

//  reads the data member bool QBalloonTip::showArrow
extern "C" Q_DECL_EXPORT
bool ritual_get_11QBalloonTip9showArrow(QBalloonTip *self) {
  return self->showArrow;
}

//  writes the data member bool QBalloonTip::showArrow
extern "C" Q_DECL_EXPORT
void ritual_set_11QBalloonTip9showArrow(QBalloonTip *self, bool value) {
  self->showArrow = value;
}

#endif  // !defined(QT_NO_SYSTEMTRAYICON)
