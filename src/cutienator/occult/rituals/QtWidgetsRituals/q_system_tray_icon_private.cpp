//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qsystemtrayicon_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if !defined(QT_NO_SYSTEMTRAYICON)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qsystemtrayicon.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qsystemtrayicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from src/widgets/util/qsystemtrayicon_x11.cpp, line 42, as local:qsystemtrayicon_x11.cpp:QSystemTrayIconSys
#if !defined(QT_NO_SYSTEMTRAYICON)
class QSystemTrayIconSys : public QWidget
{
    Q_OBJECT
public:
    explicit QSystemTrayIconSys(QSystemTrayIcon *q);

    inline void updateIcon() { update(); }
    inline QSystemTrayIcon *systemTrayIcon() const { return q; }

    QRect globalGeometry() const;

protected:
    virtual void mousePressEvent(QMouseEvent *ev) override;
    virtual void mouseDoubleClickEvent(QMouseEvent *ev) override;
    virtual bool event(QEvent *) override;
    virtual void paintEvent(QPaintEvent *) override;
    virtual void resizeEvent(QResizeEvent *) override;
    virtual void moveEvent(QMoveEvent *) override;

private:
    QSystemTrayIcon *q;
};
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon_x11.cpp, line 65, as local:qsystemtrayicon_x11.cpp:QSystemTrayIconSys::QSystemTrayIconSys
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QSystemTrayIconSys::QSystemTrayIconSys(QSystemTrayIcon *qIn)
    : QWidget(nullptr, Qt::Window | Qt::FramelessWindowHint | Qt::BypassWindowManagerHint)
    , q(qIn)
{
    setObjectName(QStringLiteral("QSystemTrayIconSys"));
#if QT_CONFIG(tooltip)
    setToolTip(q->toolTip());
#endif
    setAttribute(Qt::WA_AlwaysShowToolTips, true);
    setAttribute(Qt::WA_QuitOnClose, false);
    const QSize size(22, 22); // Gnome, standard size
    setGeometry(QRect(QPoint(0, 0), size));
    setMinimumSize(size);
    setAttribute(Qt::WA_TranslucentBackground);
    setMouseTracking(true);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon_x11.cpp, line 82, as local:qsystemtrayicon_x11.cpp:QSystemTrayIconSys::globalGeometry
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QRect QSystemTrayIconSys::globalGeometry() const
{
    return QRect(mapToGlobal(QPoint(0, 0)), size());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon_x11.cpp, line 87, as local:qsystemtrayicon_x11.cpp:QSystemTrayIconSys::mousePressEvent
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QSystemTrayIconSys::mousePressEvent(QMouseEvent *ev)
{
#ifndef QT_NO_CONTEXTMENU
    if (ev->button() == Qt::RightButton && q->contextMenu()) {
        const QPoint globalPos = ev->globalPosition().toPoint();
        q->contextMenu()->popup(globalPos);
    }
#endif // QT_NO_CONTEXTMENU

    if (QBalloonTip::isBalloonVisible()) {
        emit q->messageClicked();
        QBalloonTip::hideBalloon();
    }

    if (ev->button() == Qt::LeftButton)
        emit q->activated(QSystemTrayIcon::Trigger);
    else if (ev->button() == Qt::RightButton)
        emit q->activated(QSystemTrayIcon::Context);
    else if (ev->button() == Qt::MiddleButton)
        emit q->activated(QSystemTrayIcon::MiddleClick);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon_x11.cpp, line 109, as local:qsystemtrayicon_x11.cpp:QSystemTrayIconSys::mouseDoubleClickEvent
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QSystemTrayIconSys::mouseDoubleClickEvent(QMouseEvent *ev)
{
    if (ev->button() == Qt::LeftButton)
        emit q->activated(QSystemTrayIcon::DoubleClick);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon_x11.cpp, line 115, as local:qsystemtrayicon_x11.cpp:QSystemTrayIconSys::event
#if !defined(QT_NO_SYSTEMTRAYICON)
inline bool QSystemTrayIconSys::event(QEvent *e)
{
    switch (e->type()) {
    case QEvent::ToolTip:
        QCoreApplication::sendEvent(q, e);
        break;
#if QT_CONFIG(wheelevent)
    case QEvent::Wheel:
        return QCoreApplication::sendEvent(q, e);
#endif
    default:
        break;
    }
    return QWidget::event(e);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon_x11.cpp, line 131, as local:qsystemtrayicon_x11.cpp:QSystemTrayIconSys::paintEvent
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QSystemTrayIconSys::paintEvent(QPaintEvent *)
{
    const QRect rect(QPoint(0, 0), geometry().size());
    QPainter painter(this);

    q->icon().paint(&painter, rect);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon_x11.cpp, line 139, as local:qsystemtrayicon_x11.cpp:QSystemTrayIconSys::moveEvent
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QSystemTrayIconSys::moveEvent(QMoveEvent *event)
{
    QWidget::moveEvent(event);
    if (QBalloonTip::isBalloonVisible())
        QBalloonTip::updateBalloonPosition(globalGeometry().center());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon_x11.cpp, line 146, as local:qsystemtrayicon_x11.cpp:QSystemTrayIconSys::resizeEvent
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QSystemTrayIconSys::resizeEvent(QResizeEvent *event)
{
    update();
    QWidget::resizeEvent(event);
    if (QBalloonTip::isBalloonVisible())
        QBalloonTip::updateBalloonPosition(globalGeometry().center());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon.cpp, line 417, as _ZN22QSystemTrayIconPrivate16_q_emitActivatedEN23QPlatformSystemTrayIcon16ActivationReasonE
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QSystemTrayIconPrivate::_q_emitActivated(QPlatformSystemTrayIcon::ActivationReason reason)
{
    Q_Q(QSystemTrayIcon);
    emit q->activated(static_cast<QSystemTrayIcon::ActivationReason>(reason));
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon.cpp, line 690, as _ZN22QSystemTrayIconPrivate14remove_sys_qpaEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QSystemTrayIconPrivate::remove_sys_qpa()
{
    QObject::disconnect(qpa_sys, SIGNAL(activated(QPlatformSystemTrayIcon::ActivationReason)),
                        q_func(), SLOT(_q_emitActivated(QPlatformSystemTrayIcon::ActivationReason)));
    QObject::disconnect(qpa_sys, &QPlatformSystemTrayIcon::messageClicked,
                        q_func(), &QSystemTrayIcon::messageClicked);
    qpa_sys->cleanup();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/widgets/util/qsystemtrayicon.cpp, line 699, as _ZNK22QSystemTrayIconPrivate15addPlatformMenuEP5QMenu
#if !defined(QT_NO_SYSTEMTRAYICON)
inline void QSystemTrayIconPrivate::addPlatformMenu(QMenu *menu) const
{
#if QT_CONFIG(menu)
    if (menu->platformMenu())
        return; // The platform menu already exists.

    // The recursion depth is the same as menu depth, so should not
    // be higher than 3 levels.
    const auto actions = menu->actions();
    for (QAction *action : actions) {
        if (action->menu())
            addPlatformMenu(action->menu());
    }

    // This menu should be processed *after* its children, otherwise
    // setMenu() is not called on respective QPlatformMenuItems.
    QPlatformMenu *platformMenu = qpa_sys->createMenu();
    if (platformMenu)
        menu->setPlatformMenu(platformMenu);
#else
    Q_UNUSED(menu);
#endif // QT_CONFIG(menu)
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
//  -----------------------------------------------------------------------

//  A QSystemTrayIconPrivate that Python can take functions over in. Every QSystemTrayIconPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSystemTrayIconPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSystemTrayIconPrivate : public QSystemTrayIconPrivate {
public:
  using QSystemTrayIconPrivate::QSystemTrayIconPrivate;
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
      CuteQSystemTrayIconPrivateCall0 cuteCall = reinterpret_cast<CuteQSystemTrayIconPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QSystemTrayIcon *QSystemTrayIconPrivate::q_func()
extern "C" Q_DECL_EXPORT
QSystemTrayIcon *ritual_ZN22QSystemTrayIconPrivate6q_funcEv(
    QSystemTrayIconPrivate *self) {
  return self->q_func();
}

//  const QSystemTrayIcon *QSystemTrayIconPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSystemTrayIcon *ritual_ZNK22QSystemTrayIconPrivate6q_funcEv(
    const QSystemTrayIconPrivate *self) {
  return self->q_func();
}

#if !defined(QT_NO_SYSTEMTRAYICON)
//  void QSystemTrayIconPrivate::_q_emitActivated(QPlatformSystemTrayIcon::Ac
//      tivationReason reason)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSystemTrayIconPrivate16_q_emitActivatedEN23QPlatformSystemTrayIcon16ActivationReasonE(
    QSystemTrayIconPrivate *self,
    QPlatformSystemTrayIcon::ActivationReason reason) {
  self->_q_emitActivated(reason);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  void QSystemTrayIconPrivate::remove_sys_qpa()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSystemTrayIconPrivate14remove_sys_qpaEv(
    QSystemTrayIconPrivate *self) {
  self->remove_sys_qpa();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  void QSystemTrayIconPrivate::addPlatformMenu(QMenu *menu) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK22QSystemTrayIconPrivate15addPlatformMenuEP5QMenu(
    const QSystemTrayIconPrivate *self,
    QMenu *menu) {
  self->addPlatformMenu(menu);
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_SYSTEMTRAYICON)
#include <QtGui/qicon.h>
#include <QtCore/qstring.h>

//  reads the data member QIcon QSystemTrayIconPrivate::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_22QSystemTrayIconPrivate4icon(
    QSystemTrayIconPrivate *self) {
  return &self->icon;
}

//  writes the data member QIcon QSystemTrayIconPrivate::icon
extern "C" Q_DECL_EXPORT
void ritual_set_22QSystemTrayIconPrivate4icon(
    QSystemTrayIconPrivate *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member QString QSystemTrayIconPrivate::toolTip
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QSystemTrayIconPrivate7toolTip(
    QSystemTrayIconPrivate *self) {
  return new QString(self->toolTip);
}

//  writes the data member QString QSystemTrayIconPrivate::toolTip
extern "C" Q_DECL_EXPORT
void ritual_set_22QSystemTrayIconPrivate7toolTip(
    QSystemTrayIconPrivate *self,
    const QString *value) {
  self->toolTip = *value;
}

//  reads the data member QSystemTrayIconSys * QSystemTrayIconPrivate::sys
extern "C" Q_DECL_EXPORT
QSystemTrayIconSys *ritual_get_22QSystemTrayIconPrivate3sys(
    QSystemTrayIconPrivate *self) {
  return self->sys;
}

//  writes the data member QSystemTrayIconSys * QSystemTrayIconPrivate::sys
extern "C" Q_DECL_EXPORT
void ritual_set_22QSystemTrayIconPrivate3sys(
    QSystemTrayIconPrivate *self,
    QSystemTrayIconSys *value) {
  self->sys = value;
}

//  reads the data member QPlatformSystemTrayIcon *
//      QSystemTrayIconPrivate::qpa_sys
extern "C" Q_DECL_EXPORT
QPlatformSystemTrayIcon *ritual_get_22QSystemTrayIconPrivate7qpa_sys(
    QSystemTrayIconPrivate *self) {
  return self->qpa_sys;
}

//  writes the data member QPlatformSystemTrayIcon *
//      QSystemTrayIconPrivate::qpa_sys
extern "C" Q_DECL_EXPORT
void ritual_set_22QSystemTrayIconPrivate7qpa_sys(
    QSystemTrayIconPrivate *self,
    QPlatformSystemTrayIcon *value) {
  self->qpa_sys = value;
}

//  reads the data member bool QSystemTrayIconPrivate::visible
extern "C" Q_DECL_EXPORT
bool ritual_get_22QSystemTrayIconPrivate7visible(
    QSystemTrayIconPrivate *self) {
  return self->visible;
}

//  writes the data member bool QSystemTrayIconPrivate::visible
extern "C" Q_DECL_EXPORT
void ritual_set_22QSystemTrayIconPrivate7visible(
    QSystemTrayIconPrivate *self,
    bool value) {
  self->visible = value;
}

//  reads the data member QSystemTrayWatcher *
//      QSystemTrayIconPrivate::trayWatcher
extern "C" Q_DECL_EXPORT
QSystemTrayWatcher *ritual_get_22QSystemTrayIconPrivate11trayWatcher(
    QSystemTrayIconPrivate *self) {
  return self->trayWatcher;
}

//  writes the data member QSystemTrayWatcher *
//      QSystemTrayIconPrivate::trayWatcher
extern "C" Q_DECL_EXPORT
void ritual_set_22QSystemTrayIconPrivate11trayWatcher(
    QSystemTrayIconPrivate *self,
    QSystemTrayWatcher *value) {
  self->trayWatcher = value;
}

#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_SYSTEMTRAYICON)

//  reads the data member QPointer<QMenu> QSystemTrayIconPrivate::menu
extern "C" Q_DECL_EXPORT
QMenu *ritual_get_22QSystemTrayIconPrivate4menu(
    QSystemTrayIconPrivate *self) {
  return (self->menu).data();
}

//  writes the data member QPointer<QMenu> QSystemTrayIconPrivate::menu
extern "C" Q_DECL_EXPORT
void ritual_set_22QSystemTrayIconPrivate4menu(
    QSystemTrayIconPrivate *self,
    QMenu *value) {
  self->menu = QPointer<QMenu>(value);
}

#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_SYSTEMTRAYICON)

//  a Python function taken by a CuteQSystemTrayIconPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSystemTrayIconPrivate(
    QSystemTrayIconPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSystemTrayIconPrivate *>(self)->take(key, call);
}

#endif  // !defined(QT_NO_SYSTEMTRAYICON)
