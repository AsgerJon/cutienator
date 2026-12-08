//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiReadbackResult::~QRhiReadbackResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRhiReadbackResultD1Ev(QRhiReadbackResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QRhiReadbackResult::QRhiReadbackResult()
extern "C" Q_DECL_EXPORT
QRhiReadbackResult *ritual_ZN18QRhiReadbackResultC1Ev() {
  return new QRhiReadbackResult();
}

//  QRhiReadbackResult::QRhiReadbackResult(const QRhiReadbackResult &other)
extern "C" Q_DECL_EXPORT
QRhiReadbackResult *ritual_ZN18QRhiReadbackResultC1ERKS_(
    const QRhiReadbackResult *other) {
  return new QRhiReadbackResult(*other);
}

//  reads the data member QRhiTexture::Format QRhiReadbackResult::format
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_get_18QRhiReadbackResult6format(
    QRhiReadbackResult *self) {
  return self->format;
}

//  writes the data member QRhiTexture::Format QRhiReadbackResult::format
extern "C" Q_DECL_EXPORT
void ritual_set_18QRhiReadbackResult6format(
    QRhiReadbackResult *self,
    QRhiTexture::Format value) {
  self->format = value;
}

//  reads the data member QSize QRhiReadbackResult::pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_18QRhiReadbackResult9pixelSize(QRhiReadbackResult *self) {
  return &self->pixelSize;
}

//  writes the data member QSize QRhiReadbackResult::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QRhiReadbackResult9pixelSize(
    QRhiReadbackResult *self,
    const QSize *value) {
  self->pixelSize = *value;
}

//  reads the data member QByteArray QRhiReadbackResult::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QRhiReadbackResult4data(QRhiReadbackResult *self) {
  return &self->data;
}

//  writes the data member QByteArray QRhiReadbackResult::data
extern "C" Q_DECL_EXPORT
void ritual_set_18QRhiReadbackResult4data(
    QRhiReadbackResult *self,
    const QByteArray *value) {
  self->data = *value;
}

//  QList<QRhiReadbackResult *>::QList()
extern "C" Q_DECL_EXPORT
QList<QRhiReadbackResult *> *ritual_list_make_QRhiReadbackResult_ptr() {
  return new QList<QRhiReadbackResult *>();
}

//  void QList<QRhiReadbackResult *>::append(const QRhiReadbackResult *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRhiReadbackResult_ptr(
    QList<QRhiReadbackResult *> *self,
    QRhiReadbackResult *element) {
  self->append(element);
}

//  qsizetype QList<QRhiReadbackResult *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRhiReadbackResult_ptr(
    const QList<QRhiReadbackResult *> *self) {
  return self->size();
}

//  const QRhiReadbackResult * &QList<QRhiReadbackResult *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QRhiReadbackResult *ritual_list_at_QRhiReadbackResult_ptr(
    const QList<QRhiReadbackResult *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QRhiReadbackResult *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRhiReadbackResult_ptr(
    QList<QRhiReadbackResult *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiReadbackResult, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiReadbackResult() {
  return new QMetaType(QMetaType::fromType<QRhiReadbackResult>());
}

//  the QMetaType of QList<QRhiReadbackResult *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRhiReadbackResult_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QRhiReadbackResult *>>());
}

//  the QMetaSequence of QList<QRhiReadbackResult *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRhiReadbackResult_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRhiReadbackResult *>>());
}
