//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlglobal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlglobal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlApplication *QQmlApplicationPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlApplication *ritual_ZN22QQmlApplicationPrivate6q_funcEv(
    QQmlApplicationPrivate *self) {
  return self->q_func();
}

//  const QQmlApplication *QQmlApplicationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlApplication *ritual_ZNK22QQmlApplicationPrivate6q_funcEv(
    const QQmlApplicationPrivate *self) {
  return self->q_func();
}

//  QQmlApplicationPrivate::QQmlApplicationPrivate()
extern "C" Q_DECL_EXPORT
QQmlApplicationPrivate *ritual_ZN22QQmlApplicationPrivateC1Ev() {
  return new QQmlApplicationPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member bool QQmlApplicationPrivate::argsInit
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQmlApplicationPrivate8argsInit(
    QQmlApplicationPrivate *self) {
  return self->argsInit;
}

//  writes the data member bool QQmlApplicationPrivate::argsInit
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlApplicationPrivate8argsInit(
    QQmlApplicationPrivate *self,
    bool value) {
  self->argsInit = value;
}

//  reads the data member QStringList QQmlApplicationPrivate::args
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_22QQmlApplicationPrivate4args(
    QQmlApplicationPrivate *self) {
  return &self->args;
}

//  writes the data member QStringList QQmlApplicationPrivate::args
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlApplicationPrivate4args(
    QQmlApplicationPrivate *self,
    const QList<QString> *value) {
  self->args = *value;
}
