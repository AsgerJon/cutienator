//  Written by hand on 2026-11-25 from
//  QtQuickControls2IOSStyleImpl/6.12.0/QtQuickControls2IOSStyleImpl/private/
//  qquickioscursorflashtimer_p.h, Qt 6.12.0, from Qt's source. Kept
//  as it is when the generator runs again.
//  Qt builds this part only with its feature 'quickcontrols2-ios',
//  for macOS and iOS. Qt's library offers nothing of this class by
//  name: only its virtual functions are called, through the object,
//  and the destructor C++ writes for it, virtual through QObject,
//  through 'delete'.
//  Not written: the constructor, 'tr' and the other functions, which
//  are defined outside the header; the signals.
#include <QtCore/qglobal.h>
#include <QtQuickControls2/6.12.0/QtQuickControls2/private/qtquickcontrols2-config_p.h>
#if QT_CONFIG(quickcontrols2_ios)
#include <QtQuickControls2IOSStyleImpl/qtquickcontrols2iosstyleimplexports.h>
#include <QtQuickControls2IOSStyleImpl/6.12.0/QtQuickControls2IOSStyleImpl/private/qquickioscursorflashtimer_p.h>

//  const QMetaObject *QQuickIOSCursorFlashTimer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QQuickIOSCursorFlashTimer10metaObjectEv(
    const QQuickIOSCursorFlashTimer *self) {
  return self->metaObject();
}

//  QQuickIOSCursorFlashTimer::~QQuickIOSCursorFlashTimer()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickIOSCursorFlashTimerD1Ev(
    QQuickIOSCursorFlashTimer *self) {
  delete self;
}

//  void QQuickIOSCursorFlashTimer::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickIOSCursorFlashTimer10timerEventEP11QTimerEvent(
    QQuickIOSCursorFlashTimer *self,
    QTimerEvent *event) {
  self->timerEvent(event);
}

#endif  // QT_CONFIG(quickcontrols2_ios)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quickcontrols2_ios)
//  reads the data member bool QQuickIOSCursorFlashTimer::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickIOSCursorFlashTimer9m_visible(
    QQuickIOSCursorFlashTimer *self) {
  return self->m_visible;
}

//  writes the data member bool QQuickIOSCursorFlashTimer::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickIOSCursorFlashTimer9m_visible(
    QQuickIOSCursorFlashTimer *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member int QQuickIOSCursorFlashTimer::m_cursorPosition
extern "C" Q_DECL_EXPORT
int ritual_get_25QQuickIOSCursorFlashTimer16m_cursorPosition(
    QQuickIOSCursorFlashTimer *self) {
  return self->m_cursorPosition;
}

//  writes the data member int QQuickIOSCursorFlashTimer::m_cursorPosition
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickIOSCursorFlashTimer16m_cursorPosition(
    QQuickIOSCursorFlashTimer *self,
    int value) {
  self->m_cursorPosition = value;
}

//  reads the data member int QQuickIOSCursorFlashTimer::m_timer
extern "C" Q_DECL_EXPORT
int ritual_get_25QQuickIOSCursorFlashTimer7m_timer(
    QQuickIOSCursorFlashTimer *self) {
  return self->m_timer;
}

//  writes the data member int QQuickIOSCursorFlashTimer::m_timer
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickIOSCursorFlashTimer7m_timer(
    QQuickIOSCursorFlashTimer *self,
    int value) {
  self->m_timer = value;
}

//  reads the data member bool QQuickIOSCursorFlashTimer::m_running
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickIOSCursorFlashTimer9m_running(
    QQuickIOSCursorFlashTimer *self) {
  return self->m_running;
}

//  writes the data member bool QQuickIOSCursorFlashTimer::m_running
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickIOSCursorFlashTimer9m_running(
    QQuickIOSCursorFlashTimer *self,
    bool value) {
  self->m_running = value;
}

#endif  // QT_CONFIG(quickcontrols2_ios)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(quickcontrols2_ios)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2IOSStyleImpl/private/qquickioscursorflashtimer_p.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qstylehints.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/ios/impl/qquickioscursorflashtimer.cpp, line 16, as _ZNK25QQuickIOSCursorFlashTimer7visibleEv
inline bool QQuickIOSCursorFlashTimer::visible() const
{
    return m_visible;
}

//  from ../qtdeclarative/src/quickcontrols/ios/impl/qquickioscursorflashtimer.cpp, line 29, as _ZNK25QQuickIOSCursorFlashTimer14cursorPositionEv
inline int QQuickIOSCursorFlashTimer::cursorPosition() const
{
    return m_cursorPosition;
}

//  from ../qtdeclarative/src/quickcontrols/ios/impl/qquickioscursorflashtimer.cpp, line 43, as _ZNK25QQuickIOSCursorFlashTimer7runningEv
inline bool QQuickIOSCursorFlashTimer::running() const
{
    return m_running;
}

//  from ../qtdeclarative/src/quickcontrols/ios/impl/qquickioscursorflashtimer.cpp, line 62, as _ZN25QQuickIOSCursorFlashTimer5startEv
inline void QQuickIOSCursorFlashTimer::start()
{
    stop();
    m_timer = startTimer(QGuiApplication::styleHints()->cursorFlashTime() / 2);
}

//  from ../qtdeclarative/src/quickcontrols/ios/impl/qquickioscursorflashtimer.cpp, line 68, as _ZN25QQuickIOSCursorFlashTimer4stopEv
inline void QQuickIOSCursorFlashTimer::stop()
{
    killTimer(m_timer);
    m_timer = 0;
}

//  -----------------------------------------------------------------------

//  bool QQuickIOSCursorFlashTimer::visible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QQuickIOSCursorFlashTimer7visibleEv(
    const QQuickIOSCursorFlashTimer *self) {
  return self->visible();
}

//  int QQuickIOSCursorFlashTimer::cursorPosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QQuickIOSCursorFlashTimer14cursorPositionEv(
    const QQuickIOSCursorFlashTimer *self) {
  return self->cursorPosition();
}

//  bool QQuickIOSCursorFlashTimer::running() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QQuickIOSCursorFlashTimer7runningEv(
    const QQuickIOSCursorFlashTimer *self) {
  return self->running();
}

//  void QQuickIOSCursorFlashTimer::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickIOSCursorFlashTimer5startEv(
    QQuickIOSCursorFlashTimer *self) {
  self->start();
}

//  void QQuickIOSCursorFlashTimer::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickIOSCursorFlashTimer4stopEv(
    QQuickIOSCursorFlashTimer *self) {
  self->stop();
}

//  void QQuickIOSCursorFlashTimer::visibleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickIOSCursorFlashTimer14visibleChangedEv(
    QQuickIOSCursorFlashTimer *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickIOSCursorFlashTimer")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "visibleChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "visibleChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickIOSCursorFlashTimer::cursorPositionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickIOSCursorFlashTimer21cursorPositionChangedEv(
    QQuickIOSCursorFlashTimer *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickIOSCursorFlashTimer")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "cursorPositionChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "cursorPositionChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickIOSCursorFlashTimer::runningChanged(bool running)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickIOSCursorFlashTimer14runningChangedEb(
    QQuickIOSCursorFlashTimer *self,
    bool running) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickIOSCursorFlashTimer")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "runningChanged(bool)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "runningChanged(bool)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&running)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

#endif  // QT_CONFIG(quickcontrols2_ios)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void *QQuickIOSCursorFlashTimer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QQuickIOSCursorFlashTimer11qt_metacastEPKc(
    QQuickIOSCursorFlashTimer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickIOSCursorFlashTimer::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QQuickIOSCursorFlashTimer11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickIOSCursorFlashTimer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}
