//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPropertyObserverNodeProtector::QPropertyObserverNodeProtector(QPropertyO
//      bserver *observer)
extern "C" Q_DECL_EXPORT
QPropertyObserverNodeProtector *ritual_ZN30QPropertyObserverNodeProtectorC1EP17QPropertyObserver(
    QPropertyObserver *observer) {
  return new QPropertyObserverNodeProtector(observer);
}

//  QPropertyObserver *QPropertyObserverNodeProtector::next() const
extern "C" Q_DECL_EXPORT
QPropertyObserver *ritual_ZNK30QPropertyObserverNodeProtector4nextEv(
    const QPropertyObserverNodeProtector *self) {
  return self->next();
}

//  QPropertyObserverNodeProtector::~QPropertyObserverNodeProtector()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QPropertyObserverNodeProtectorD1Ev(
    QPropertyObserverNodeProtector *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qproperty.h>

//  reads the data member QPropertyObserverBase
//      QPropertyObserverNodeProtector::m_placeHolder
extern "C" Q_DECL_EXPORT
QPropertyObserverBase *ritual_get_30QPropertyObserverNodeProtector13m_placeHolder(
    QPropertyObserverNodeProtector *self) {
  return &self->m_placeHolder;
}

//  writes the data member QPropertyObserverBase
//      QPropertyObserverNodeProtector::m_placeHolder
extern "C" Q_DECL_EXPORT
void ritual_set_30QPropertyObserverNodeProtector13m_placeHolder(
    QPropertyObserverNodeProtector *self,
    const QPropertyObserverBase *value) {
  self->m_placeHolder = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPropertyObserverNodeProtector, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPropertyObserverNodeProtector() {
  return new QMetaType(QMetaType::fromType<QPropertyObserverNodeProtector>());
}
