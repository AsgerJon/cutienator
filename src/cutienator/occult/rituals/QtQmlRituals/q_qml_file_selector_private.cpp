//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlfileselector_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlfileselector.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlfileselector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlFileSelector *QQmlFileSelectorPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlFileSelector *ritual_ZN23QQmlFileSelectorPrivate6q_funcEv(
    QQmlFileSelectorPrivate *self) {
  return self->q_func();
}

//  const QQmlFileSelector *QQmlFileSelectorPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlFileSelector *ritual_ZNK23QQmlFileSelectorPrivate6q_funcEv(
    const QQmlFileSelectorPrivate *self) {
  return self->q_func();
}

//  QQmlFileSelectorPrivate::QQmlFileSelectorPrivate()
extern "C" Q_DECL_EXPORT
QQmlFileSelectorPrivate *ritual_ZN23QQmlFileSelectorPrivateC1Ev() {
  return new QQmlFileSelectorPrivate();
}

//  QQmlFileSelectorPrivate::~QQmlFileSelectorPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlFileSelectorPrivateD1Ev(QQmlFileSelectorPrivate *self) {
  delete self;
}

//  void QQmlFileSelectorPrivate::deleteSelectorIfOwned()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlFileSelectorPrivate21deleteSelectorIfOwnedEv(
    QQmlFileSelectorPrivate *self) {
  self->deleteSelectorIfOwned();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQml/qqmlengine.h>

//  reads the data member QPointer<QQmlEngine>
//      QQmlFileSelectorPrivate::engine
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_get_23QQmlFileSelectorPrivate6engine(
    QQmlFileSelectorPrivate *self) {
  return (self->engine).data();
}

//  writes the data member QPointer<QQmlEngine>
//      QQmlFileSelectorPrivate::engine
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlFileSelectorPrivate6engine(
    QQmlFileSelectorPrivate *self,
    QQmlEngine *value) {
  self->engine = QPointer<QQmlEngine>(value);
}
