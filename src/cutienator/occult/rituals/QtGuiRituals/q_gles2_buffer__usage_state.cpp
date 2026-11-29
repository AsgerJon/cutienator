//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGles2Buffer::UsageState::~UsageState()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QGles2Buffer10UsageStateD1Ev(
    QGles2Buffer::UsageState *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2Buffer::UsageState::UsageState()
extern "C" Q_DECL_EXPORT
QGles2Buffer::UsageState *ritual_ZN12QGles2Buffer10UsageStateC1Ev() {
  return new QGles2Buffer::UsageState();
}

//  QGles2Buffer::UsageState::UsageState(const QGles2Buffer::UsageState
//      &other)
extern "C" Q_DECL_EXPORT
QGles2Buffer::UsageState *ritual_ZN12QGles2Buffer10UsageStateC1ERKS0_(
    const QGles2Buffer::UsageState *other) {
  return new QGles2Buffer::UsageState(*other);
}

//  reads the data member Access QGles2Buffer::UsageState::access
extern "C" Q_DECL_EXPORT
QGles2Buffer::Access ritual_get_12QGles2Buffer10UsageState6access(
    QGles2Buffer::UsageState *self) {
  return self->access;
}

//  writes the data member Access QGles2Buffer::UsageState::access
extern "C" Q_DECL_EXPORT
void ritual_set_12QGles2Buffer10UsageState6access(
    QGles2Buffer::UsageState *self,
    QGles2Buffer::Access value) {
  self->access = value;
}

#endif  // QT_CONFIG(opengl)
