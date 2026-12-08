//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquickstacklayout_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickLayouts/private/qquicklayoutglobal_p.h>
#include <QtQuickLayouts/QtQuickLayouts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickLayouts/private/qquickstacklayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickStackLayout *QQuickStackLayoutPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickStackLayout *ritual_ZN24QQuickStackLayoutPrivate6q_funcEv(
    QQuickStackLayoutPrivate *self) {
  return self->q_func();
}

//  const QQuickStackLayout *QQuickStackLayoutPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickStackLayout *ritual_ZNK24QQuickStackLayoutPrivate6q_funcEv(
    const QQuickStackLayoutPrivate *self) {
  return self->q_func();
}

//  QQuickStackLayoutPrivate::QQuickStackLayoutPrivate()
extern "C" Q_DECL_EXPORT
QQuickStackLayoutPrivate *ritual_ZN24QQuickStackLayoutPrivateC1Ev() {
  return new QQuickStackLayoutPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQuickStackLayoutPrivate::count
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuickStackLayoutPrivate5count(
    QQuickStackLayoutPrivate *self) {
  return self->count;
}

//  writes the data member int QQuickStackLayoutPrivate::count
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickStackLayoutPrivate5count(
    QQuickStackLayoutPrivate *self,
    int value) {
  self->count = value;
}

//  reads the data member int QQuickStackLayoutPrivate::currentIndex
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuickStackLayoutPrivate12currentIndex(
    QQuickStackLayoutPrivate *self) {
  return self->currentIndex;
}

//  writes the data member int QQuickStackLayoutPrivate::currentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickStackLayoutPrivate12currentIndex(
    QQuickStackLayoutPrivate *self,
    int value) {
  self->currentIndex = value;
}

//  reads the data member bool QQuickStackLayoutPrivate::explicitCurrentIndex
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickStackLayoutPrivate20explicitCurrentIndex(
    QQuickStackLayoutPrivate *self) {
  return self->explicitCurrentIndex;
}

//  writes the data member bool
//      QQuickStackLayoutPrivate::explicitCurrentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickStackLayoutPrivate20explicitCurrentIndex(
    QQuickStackLayoutPrivate *self,
    bool value) {
  self->explicitCurrentIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickStackLayoutPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStackLayoutPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickStackLayoutPrivate>());
}
