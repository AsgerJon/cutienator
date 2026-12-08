//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldatablob_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldatablob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qatomic.h>

//  QQmlDataBlob::ThreadData::ThreadData()
extern "C" Q_DECL_EXPORT
QQmlDataBlob::ThreadData *ritual_ZN12QQmlDataBlob10ThreadDataC1Ev() {
  return new QQmlDataBlob::ThreadData();
}

//  QQmlDataBlob::Status QQmlDataBlob::ThreadData::status() const
extern "C" Q_DECL_EXPORT
QQmlDataBlob::Status ritual_ZNK12QQmlDataBlob10ThreadData6statusEv(
    const QQmlDataBlob::ThreadData *self) {
  return self->status();
}

//  bool QQmlDataBlob::ThreadData::isAsync() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlDataBlob10ThreadData7isAsyncEv(
    const QQmlDataBlob::ThreadData *self) {
  return self->isAsync();
}

//  qreal QQmlDataBlob::ThreadData::progress() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QQmlDataBlob10ThreadData8progressEv(
    const QQmlDataBlob::ThreadData *self) {
  return self->progress();
}

//  bool QQmlDataBlob::ThreadData::setStatus(QQmlDataBlob::Status status)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlDataBlob10ThreadData9setStatusENS_6StatusE(
    QQmlDataBlob::ThreadData *self,
    QQmlDataBlob::Status status) {
  return self->setStatus(status);
}

//  bool QQmlDataBlob::ThreadData::setIsAsync(bool v)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlDataBlob10ThreadData10setIsAsyncEb(
    QQmlDataBlob::ThreadData *self,
    bool v) {
  return self->setIsAsync(v);
}

//  bool QQmlDataBlob::ThreadData::setProgress(qreal progress)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQmlDataBlob10ThreadData11setProgressEd(
    QQmlDataBlob::ThreadData *self,
    qreal progress) {
  return self->setProgress(progress);
}

//  reads the data member QAtomicInt QQmlDataBlob::ThreadData::_p
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_12QQmlDataBlob10ThreadData2_p(
    QQmlDataBlob::ThreadData *self) {
  return &self->_p;
}

//  writes the data member QAtomicInt QQmlDataBlob::ThreadData::_p
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlDataBlob10ThreadData2_p(
    QQmlDataBlob::ThreadData *self,
    const QAtomicInt *value) {
  self->_p = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlDataBlob::ThreadData::~ThreadData()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlDataBlob10ThreadDataD1Ev(
    QQmlDataBlob::ThreadData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlDataBlob::ThreadData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDataBlob_ThreadData() {
  return new QMetaType(QMetaType::fromType<QQmlDataBlob::ThreadData>());
}
