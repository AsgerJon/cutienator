//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemviewtransition_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quick_viewtransitions)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemviewtransition_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qobject.h>
#include <QtCore/qlist.h>

//  QQuickItemViewTransitioner::QQuickItemViewTransitioner()
extern "C" Q_DECL_EXPORT
QQuickItemViewTransitioner *ritual_ZN26QQuickItemViewTransitionerC1Ev() {
  return new QQuickItemViewTransitioner();
}

//  QQuickItemViewTransitioner::~QQuickItemViewTransitioner()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickItemViewTransitionerD1Ev(
    QQuickItemViewTransitioner *self) {
  delete self;
}

//  bool QQuickItemViewTransitioner::canTransition(QQuickItemViewTransitioner
//      ::TransitionType type, bool asTarget) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QQuickItemViewTransitioner13canTransitionENS_14TransitionTypeEb(
    const QQuickItemViewTransitioner *self,
    QQuickItemViewTransitioner::TransitionType type,
    bool asTarget) {
  return self->canTransition(type, asTarget);
}

//  void QQuickItemViewTransitioner::transitionNextReposition(QQuickItemViewT
//      ransitionableItem *item, QQuickItemViewTransitioner::TransitionType
//      type, bool isTarget)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickItemViewTransitioner24transitionNextRepositionEP32QQuickItemViewTransitionableItemNS_14TransitionTypeEb(
    QQuickItemViewTransitioner *self,
    QQuickItemViewTransitionableItem *item,
    QQuickItemViewTransitioner::TransitionType type,
    bool isTarget) {
  self->transitionNextReposition(item, type, isTarget);
}

//  void QQuickItemViewTransitioner::addToTargetLists(QQuickItemViewTransitio
//      ner::TransitionType type, QQuickItemViewTransitionableItem *item, int
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickItemViewTransitioner16addToTargetListsENS_14TransitionTypeEP32QQuickItemViewTransitionableItemi(
    QQuickItemViewTransitioner *self,
    QQuickItemViewTransitioner::TransitionType type,
    QQuickItemViewTransitionableItem *item,
    int index) {
  self->addToTargetLists(type, item, index);
}

//  void QQuickItemViewTransitioner::resetTargetLists()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickItemViewTransitioner16resetTargetListsEv(
    QQuickItemViewTransitioner *self) {
  self->resetTargetLists();
}

//  QQuickTransition *QQuickItemViewTransitioner::transitionObject(QQuickItem
//      ViewTransitioner::TransitionType type, bool asTarget) const
extern "C" Q_DECL_EXPORT
QQuickTransition *ritual_ZNK26QQuickItemViewTransitioner16transitionObjectENS_14TransitionTypeEb(
    const QQuickItemViewTransitioner *self,
    QQuickItemViewTransitioner::TransitionType type,
    bool asTarget) {
  return self->transitionObject(type, asTarget);
}

//  const QList<int> &QQuickItemViewTransitioner::targetIndexes(QQuickItemVie
//      wTransitioner::TransitionType type) const
extern "C" Q_DECL_EXPORT
const QList<int> *ritual_ZNK26QQuickItemViewTransitioner13targetIndexesENS_14TransitionTypeE(
    const QQuickItemViewTransitioner *self,
    QQuickItemViewTransitioner::TransitionType type) {
  return &(self->targetIndexes(type));
}

//  const QList<QObject *> &QQuickItemViewTransitioner::targetItems(QQuickIte
//      mViewTransitioner::TransitionType type) const
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_ZNK26QQuickItemViewTransitioner11targetItemsENS_14TransitionTypeE(
    const QQuickItemViewTransitioner *self,
    QQuickItemViewTransitioner::TransitionType type) {
  return new QList<QObject *>(self->targetItems(type));
}

//  void QQuickItemViewTransitioner::setPopulateTransitionEnabled(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickItemViewTransitioner28setPopulateTransitionEnabledEb(
    QQuickItemViewTransitioner *self,
    bool b) {
  self->setPopulateTransitionEnabled(b);
}

//  bool QQuickItemViewTransitioner::populateTransitionEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QQuickItemViewTransitioner25populateTransitionEnabledEv(
    const QQuickItemViewTransitioner *self) {
  return self->populateTransitionEnabled();
}

//  void QQuickItemViewTransitioner::setChangeListener(QQuickItemViewTransiti
//      onChangeListener *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickItemViewTransitioner17setChangeListenerEP38QQuickItemViewTransitionChangeListener(
    QQuickItemViewTransitioner *self,
    QQuickItemViewTransitionChangeListener *obj) {
  self->setChangeListener(obj);
}

//  void QQuickItemViewTransitioner::finishedTransition(QQuickItemViewTransit
//      ionJob *job, QQuickItemViewTransitionableItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickItemViewTransitioner18finishedTransitionEP27QQuickItemViewTransitionJobP32QQuickItemViewTransitionableItem(
    QQuickItemViewTransitioner *self,
    QQuickItemViewTransitionJob *job,
    QQuickItemViewTransitionableItem *item) {
  self->finishedTransition(job, item);
}

#endif  // QT_CONFIG(quick_viewtransitions)
#endif  // QT_CONFIG(quick_viewtransitions)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quick_viewtransitions)

//  QQuickItemViewTransitioner::QQuickItemViewTransitioner(const
//      QQuickItemViewTransitioner &other)
extern "C" Q_DECL_EXPORT
QQuickItemViewTransitioner *ritual_ZN26QQuickItemViewTransitionerC1ERKS_(
    const QQuickItemViewTransitioner *other) {
  return new QQuickItemViewTransitioner(*other);
}

//  reads the data member QList<int>
//      QQuickItemViewTransitioner::addTransitionIndexes
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_26QQuickItemViewTransitioner20addTransitionIndexes(
    QQuickItemViewTransitioner *self) {
  return &self->addTransitionIndexes;
}

//  writes the data member QList<int>
//      QQuickItemViewTransitioner::addTransitionIndexes
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickItemViewTransitioner20addTransitionIndexes(
    QQuickItemViewTransitioner *self,
    const QList<int> *value) {
  self->addTransitionIndexes = *value;
}

//  reads the data member QList<int>
//      QQuickItemViewTransitioner::moveTransitionIndexes
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_26QQuickItemViewTransitioner21moveTransitionIndexes(
    QQuickItemViewTransitioner *self) {
  return &self->moveTransitionIndexes;
}

//  writes the data member QList<int>
//      QQuickItemViewTransitioner::moveTransitionIndexes
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickItemViewTransitioner21moveTransitionIndexes(
    QQuickItemViewTransitioner *self,
    const QList<int> *value) {
  self->moveTransitionIndexes = *value;
}

//  reads the data member QList<int>
//      QQuickItemViewTransitioner::removeTransitionIndexes
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_26QQuickItemViewTransitioner23removeTransitionIndexes(
    QQuickItemViewTransitioner *self) {
  return &self->removeTransitionIndexes;
}

//  writes the data member QList<int>
//      QQuickItemViewTransitioner::removeTransitionIndexes
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickItemViewTransitioner23removeTransitionIndexes(
    QQuickItemViewTransitioner *self,
    const QList<int> *value) {
  self->removeTransitionIndexes = *value;
}

//  reads the data member QList<QObject *>
//      QQuickItemViewTransitioner::addTransitionTargets
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_26QQuickItemViewTransitioner20addTransitionTargets(
    QQuickItemViewTransitioner *self) {
  return &self->addTransitionTargets;
}

//  writes the data member QList<QObject *>
//      QQuickItemViewTransitioner::addTransitionTargets
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickItemViewTransitioner20addTransitionTargets(
    QQuickItemViewTransitioner *self,
    const QList<QObject *> *value) {
  self->addTransitionTargets = *value;
}

//  reads the data member QList<QObject *>
//      QQuickItemViewTransitioner::moveTransitionTargets
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_26QQuickItemViewTransitioner21moveTransitionTargets(
    QQuickItemViewTransitioner *self) {
  return &self->moveTransitionTargets;
}

//  writes the data member QList<QObject *>
//      QQuickItemViewTransitioner::moveTransitionTargets
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickItemViewTransitioner21moveTransitionTargets(
    QQuickItemViewTransitioner *self,
    const QList<QObject *> *value) {
  self->moveTransitionTargets = *value;
}

//  reads the data member QList<QObject *>
//      QQuickItemViewTransitioner::removeTransitionTargets
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_26QQuickItemViewTransitioner23removeTransitionTargets(
    QQuickItemViewTransitioner *self) {
  return &self->removeTransitionTargets;
}

//  writes the data member QList<QObject *>
//      QQuickItemViewTransitioner::removeTransitionTargets
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickItemViewTransitioner23removeTransitionTargets(
    QQuickItemViewTransitioner *self,
    const QList<QObject *> *value) {
  self->removeTransitionTargets = *value;
}

//  reads the data member QQuickItemViewTransitionChangeListener *
//      QQuickItemViewTransitioner::changeListener
extern "C" Q_DECL_EXPORT
QQuickItemViewTransitionChangeListener *ritual_get_26QQuickItemViewTransitioner14changeListener(
    QQuickItemViewTransitioner *self) {
  return self->changeListener;
}

//  writes the data member QQuickItemViewTransitionChangeListener *
//      QQuickItemViewTransitioner::changeListener
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickItemViewTransitioner14changeListener(
    QQuickItemViewTransitioner *self,
    QQuickItemViewTransitionChangeListener *value) {
  self->changeListener = value;
}

//  reads the data member bool
//      QQuickItemViewTransitioner::usePopulateTransition
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickItemViewTransitioner21usePopulateTransition(
    QQuickItemViewTransitioner *self) {
  return self->usePopulateTransition;
}

//  writes the data member bool
//      QQuickItemViewTransitioner::usePopulateTransition
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickItemViewTransitioner21usePopulateTransition(
    QQuickItemViewTransitioner *self,
    bool value) {
  self->usePopulateTransition = value;
}

#endif  // QT_CONFIG(quick_viewtransitions)
#endif  // QT_CONFIG(quick_viewtransitions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quick_viewtransitions)

//  the QMetaType of QQuickItemViewTransitioner, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickItemViewTransitioner() {
  return new QMetaType(QMetaType::fromType<QQuickItemViewTransitioner>());
}

#endif  // QT_CONFIG(quick_viewtransitions)
#endif  // QT_CONFIG(quick_viewtransitions)
