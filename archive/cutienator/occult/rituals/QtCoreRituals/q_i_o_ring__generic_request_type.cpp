//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qioring_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qioring_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QIORing::GenericRequestType::cleanupExtra(Operation op, void *extra)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QIORing18GenericRequestType12cleanupExtraEN9QtPrivate9OperationEPv(
    QIORing::Operation op,
    void *extra) {
  QIORing::GenericRequestType::cleanupExtra(op, extra);
}

//  void QIORing::GenericRequestType::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QIORing18GenericRequestType5resetEv(
    QIORing::GenericRequestType *self) {
  self->reset();
}

//  QIORing::GenericRequestType::~GenericRequestType()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QIORing18GenericRequestTypeD1Ev(
    QIORing::GenericRequestType *self) {
  delete self;
}

//  bool operator==(const GenericRequestType &l, const GenericRequestType &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN7QIORing18GenericRequestTypeES2_(
    const QIORing::GenericRequestType *l,
    const QIORing::GenericRequestType *r) {
  return operator==(*l, *r);
}

//  bool operator!=(const GenericRequestType &l, const GenericRequestType &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN7QIORing18GenericRequestTypeES2_(
    const QIORing::GenericRequestType *l,
    const QIORing::GenericRequestType *r) {
  return operator!=(*l, *r);
}

//  Operation QIORing::GenericRequestType::operation() const
extern "C" Q_DECL_EXPORT
QIORing::Operation ritual_ZNK7QIORing18GenericRequestType9operationEv(
    const QIORing::GenericRequestType *self) {
  return self->operation();
}

//  bool QIORing::GenericRequestType::wasQueued() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QIORing18GenericRequestType9wasQueuedEv(
    const QIORing::GenericRequestType *self) {
  return self->wasQueued();
}

//  void QIORing::GenericRequestType::setQueued(bool status)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QIORing18GenericRequestType9setQueuedEb(
    QIORing::GenericRequestType *self,
    bool status) {
  self->setQueued(status);
}

//  reads the data member void * QIORing::GenericRequestType::extraData
extern "C" Q_DECL_EXPORT
void *ritual_get_7QIORing18GenericRequestType9extraData(
    QIORing::GenericRequestType *self) {
  return self->extraData;
}

//  writes the data member void * QIORing::GenericRequestType::extraData
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing18GenericRequestType9extraData(
    QIORing::GenericRequestType *self,
    void *value) {
  self->extraData = value;
}

//  reads the data member bool QIORing::GenericRequestType::queued
extern "C" Q_DECL_EXPORT
bool ritual_get_7QIORing18GenericRequestType6queued(
    QIORing::GenericRequestType *self) {
  return self->queued;
}

//  writes the data member bool QIORing::GenericRequestType::queued
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing18GenericRequestType6queued(
    QIORing::GenericRequestType *self,
    bool value) {
  self->queued = value;
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  the QMetaType of QIORing::GenericRequestType, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIORing_GenericRequestType() {
  return new QMetaType(QMetaType::fromType<QIORing::GenericRequestType>());
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))
