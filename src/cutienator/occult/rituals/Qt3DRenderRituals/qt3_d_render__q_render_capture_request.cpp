//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrendercapture_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrendercapture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QRenderCaptureRequest::~QRenderCaptureRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender21QRenderCaptureRequestD1Ev(
    Qt3DRender::QRenderCaptureRequest *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  Qt3DRender::QRenderCaptureRequest::QRenderCaptureRequest()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCaptureRequest *ritual_ZN10Qt3DRender21QRenderCaptureRequestC1Ev() {
  return new Qt3DRender::QRenderCaptureRequest();
}

//  Qt3DRender::QRenderCaptureRequest::QRenderCaptureRequest(const
//      Qt3DRender::QRenderCaptureRequest &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCaptureRequest *ritual_ZN10Qt3DRender21QRenderCaptureRequestC1ERKS0_(
    const Qt3DRender::QRenderCaptureRequest *other) {
  return new Qt3DRender::QRenderCaptureRequest(*other);
}

//  reads the data member int Qt3DRender::QRenderCaptureRequest::captureId
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender21QRenderCaptureRequest9captureId(
    Qt3DRender::QRenderCaptureRequest *self) {
  return self->captureId;
}

//  writes the data member int Qt3DRender::QRenderCaptureRequest::captureId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QRenderCaptureRequest9captureId(
    Qt3DRender::QRenderCaptureRequest *self,
    int value) {
  self->captureId = value;
}

//  reads the data member QRect Qt3DRender::QRenderCaptureRequest::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_10Qt3DRender21QRenderCaptureRequest4rect(
    Qt3DRender::QRenderCaptureRequest *self) {
  return &self->rect;
}

//  writes the data member QRect Qt3DRender::QRenderCaptureRequest::rect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QRenderCaptureRequest4rect(
    Qt3DRender::QRenderCaptureRequest *self,
    const QRect *value) {
  self->rect = *value;
}

//  QList<Qt3DRender::QRenderCaptureRequest>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QRenderCaptureRequest> *ritual_list_make_Qt3DRender__QRenderCaptureRequest() {
  return new QList<Qt3DRender::QRenderCaptureRequest>();
}

//  void QList<Qt3DRender::QRenderCaptureRequest>::append(const
//      Qt3DRender::QRenderCaptureRequest &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QRenderCaptureRequest(
    QList<Qt3DRender::QRenderCaptureRequest> *self,
    const Qt3DRender::QRenderCaptureRequest *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DRender::QRenderCaptureRequest>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QRenderCaptureRequest(
    const QList<Qt3DRender::QRenderCaptureRequest> *self) {
  return self->size();
}

//  const Qt3DRender::QRenderCaptureRequest
//      &QList<Qt3DRender::QRenderCaptureRequest>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCaptureRequest *ritual_list_at_Qt3DRender__QRenderCaptureRequest(
    const QList<Qt3DRender::QRenderCaptureRequest> *self,
    long long index) {
  return new Qt3DRender::QRenderCaptureRequest(self->at(index));
}

//  QList<Qt3DRender::QRenderCaptureRequest>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QRenderCaptureRequest(
    QList<Qt3DRender::QRenderCaptureRequest> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QRenderCaptureRequest, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QRenderCaptureRequest() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QRenderCaptureRequest>());
}

//  the QMetaType of QList<Qt3DRender::QRenderCaptureRequest>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QRenderCaptureRequest() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QRenderCaptureRequest>>());
}

//  the QMetaSequence of QList<Qt3DRender::QRenderCaptureRequest>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QRenderCaptureRequest() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QRenderCaptureRequest>>());
}
