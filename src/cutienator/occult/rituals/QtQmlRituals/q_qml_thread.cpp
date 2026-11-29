//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlthread_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlthread_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlThread::~QQmlThread()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlThreadD1Ev(QQmlThread *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQmlThreadPrivate * QQmlThread::d
extern "C" Q_DECL_EXPORT
QQmlThreadPrivate *ritual_get_10QQmlThread1d(QQmlThread *self) {
  return self->d;
}

//  writes the data member QQmlThreadPrivate * QQmlThread::d
extern "C" Q_DECL_EXPORT
void ritual_set_10QQmlThread1d(QQmlThread *self, QQmlThreadPrivate *value) {
  self->d = value;
}
