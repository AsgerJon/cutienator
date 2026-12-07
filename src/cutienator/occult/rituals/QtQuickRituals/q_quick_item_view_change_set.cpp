//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemview_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlchangeset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickItemViewChangeSet::QQuickItemViewChangeSet()
extern "C" Q_DECL_EXPORT
QQuickItemViewChangeSet *ritual_ZN23QQuickItemViewChangeSetC1Ev() {
  return new QQuickItemViewChangeSet();
}

//  bool QQuickItemViewChangeSet::hasPendingChanges() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickItemViewChangeSet17hasPendingChangesEv(
    const QQuickItemViewChangeSet *self) {
  return self->hasPendingChanges();
}

//  void QQuickItemViewChangeSet::prepare(int currentIndex, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickItemViewChangeSet7prepareEii(
    QQuickItemViewChangeSet *self,
    int currentIndex,
    int count) {
  self->prepare(currentIndex, count);
}

//  void QQuickItemViewChangeSet::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickItemViewChangeSet5resetEv(
    QQuickItemViewChangeSet *self) {
  self->reset();
}

//  void QQuickItemViewChangeSet::applyChanges(const QQmlChangeSet
//      &changeSet)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickItemViewChangeSet12applyChangesERK13QQmlChangeSet(
    QQuickItemViewChangeSet *self,
    const QQmlChangeSet *changeSet) {
  self->applyChanges(*changeSet);
}

//  void QQuickItemViewChangeSet::applyBufferedChanges(const
//      QQuickItemViewChangeSet &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickItemViewChangeSet20applyBufferedChangesERKS_(
    QQuickItemViewChangeSet *self,
    const QQuickItemViewChangeSet *other) {
  self->applyBufferedChanges(*other);
}

//  QQuickItemViewChangeSet::~QQuickItemViewChangeSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickItemViewChangeSetD1Ev(QQuickItemViewChangeSet *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)

//  QQuickItemViewChangeSet::QQuickItemViewChangeSet(const
//      QQuickItemViewChangeSet &other)
extern "C" Q_DECL_EXPORT
QQuickItemViewChangeSet *ritual_ZN23QQuickItemViewChangeSetC1ERKS_(
    const QQuickItemViewChangeSet *other) {
  return new QQuickItemViewChangeSet(*other);
}

//  reads the data member int QQuickItemViewChangeSet::itemCount
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuickItemViewChangeSet9itemCount(
    QQuickItemViewChangeSet *self) {
  return self->itemCount;
}

//  writes the data member int QQuickItemViewChangeSet::itemCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickItemViewChangeSet9itemCount(
    QQuickItemViewChangeSet *self,
    int value) {
  self->itemCount = value;
}

//  reads the data member int QQuickItemViewChangeSet::newCurrentIndex
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuickItemViewChangeSet15newCurrentIndex(
    QQuickItemViewChangeSet *self) {
  return self->newCurrentIndex;
}

//  writes the data member int QQuickItemViewChangeSet::newCurrentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickItemViewChangeSet15newCurrentIndex(
    QQuickItemViewChangeSet *self,
    int value) {
  self->newCurrentIndex = value;
}

//  reads the data member QQmlChangeSet
//      QQuickItemViewChangeSet::pendingChanges
extern "C" Q_DECL_EXPORT
QQmlChangeSet *ritual_get_23QQuickItemViewChangeSet14pendingChanges(
    QQuickItemViewChangeSet *self) {
  return &self->pendingChanges;
}

//  writes the data member QQmlChangeSet
//      QQuickItemViewChangeSet::pendingChanges
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickItemViewChangeSet14pendingChanges(
    QQuickItemViewChangeSet *self,
    const QQmlChangeSet *value) {
  self->pendingChanges = *value;
}

//  reads the data member bool QQuickItemViewChangeSet::active
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQuickItemViewChangeSet6active(
    QQuickItemViewChangeSet *self) {
  return self->active;
}

//  writes the data member bool QQuickItemViewChangeSet::active
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickItemViewChangeSet6active(
    QQuickItemViewChangeSet *self,
    bool value) {
  self->active = value;
}

//  reads the data member bool QQuickItemViewChangeSet::currentChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQuickItemViewChangeSet14currentChanged(
    QQuickItemViewChangeSet *self) {
  return self->currentChanged;
}

//  writes the data member bool QQuickItemViewChangeSet::currentChanged
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickItemViewChangeSet14currentChanged(
    QQuickItemViewChangeSet *self,
    bool value) {
  self->currentChanged = value;
}

//  reads the data member bool QQuickItemViewChangeSet::currentRemoved
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQuickItemViewChangeSet14currentRemoved(
    QQuickItemViewChangeSet *self) {
  return self->currentRemoved;
}

//  writes the data member bool QQuickItemViewChangeSet::currentRemoved
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickItemViewChangeSet14currentRemoved(
    QQuickItemViewChangeSet *self,
    bool value) {
  self->currentRemoved = value;
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)

//  the QMetaType of QQuickItemViewChangeSet, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickItemViewChangeSet() {
  return new QMetaType(QMetaType::fromType<QQuickItemViewChangeSet>());
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)
