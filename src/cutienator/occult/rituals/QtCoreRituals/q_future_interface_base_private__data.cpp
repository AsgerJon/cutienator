//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfutureinterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfutureinterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#if !defined(QT_NO_EXCEPTIONS)
//  void QFutureInterfaceBasePrivate::Data::setException(const
//      std::exception_ptr &e)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate4Data12setExceptionERKNSt15__exception_ptr13exception_ptrE(
    QFutureInterfaceBasePrivate::Data *self,
    const std::exception_ptr *e) {
  self->setException(*e);
}
#endif  // !defined(QT_NO_EXCEPTIONS)

//  QFutureInterfaceBasePrivate::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate4DataD1Ev(
    QFutureInterfaceBasePrivate::Data *self) {
  delete self;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/qresultstore.h>
#include <QtCore/qexception.h>

//  reads the data member QtPrivate::ResultStoreBase
//      QFutureInterfaceBasePrivate::Data::m_results
extern "C" Q_DECL_EXPORT
QtPrivate::ResultStoreBase *ritual_get_27QFutureInterfaceBasePrivate4Data9m_results(
    QFutureInterfaceBasePrivate::Data *self) {
  return &self->m_results;
}

//  writes the data member QtPrivate::ResultStoreBase
//      QFutureInterfaceBasePrivate::Data::m_results
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate4Data9m_results(
    QFutureInterfaceBasePrivate::Data *self,
    const QtPrivate::ResultStoreBase *value) {
  self->m_results = *value;
}

//  reads the data member QtPrivate::ExceptionStore
//      QFutureInterfaceBasePrivate::Data::m_exceptionStore
extern "C" Q_DECL_EXPORT
QtPrivate::ExceptionStore *ritual_get_27QFutureInterfaceBasePrivate4Data16m_exceptionStore(
    QFutureInterfaceBasePrivate::Data *self) {
  return &self->m_exceptionStore;
}

//  writes the data member QtPrivate::ExceptionStore
//      QFutureInterfaceBasePrivate::Data::m_exceptionStore
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate4Data16m_exceptionStore(
    QFutureInterfaceBasePrivate::Data *self,
    const QtPrivate::ExceptionStore *value) {
  self->m_exceptionStore = *value;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  the QMetaType of QFutureInterfaceBasePrivate::Data, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFutureInterfaceBasePrivate_Data() {
  return new QMetaType(QMetaType::fromType<QFutureInterfaceBasePrivate::Data>());
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
