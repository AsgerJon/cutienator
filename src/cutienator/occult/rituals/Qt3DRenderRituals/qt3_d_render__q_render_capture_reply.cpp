//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qrendercapture.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qrendercapture.h>
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>

//  const QMetaObject *Qt3DRender::QRenderCaptureReply::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender19QRenderCaptureReply10metaObjectEv(
    const Qt3DRender::QRenderCaptureReply *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QRenderCaptureReply::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender19QRenderCaptureReply11qt_metacastEPKc(
    Qt3DRender::QRenderCaptureReply *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QRenderCaptureReply::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender19QRenderCaptureReply11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QRenderCaptureReply *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QRenderCaptureReply::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender19QRenderCaptureReply2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QRenderCaptureReply::tr(s, c, n));
}

//  QImage Qt3DRender::QRenderCaptureReply::image() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK10Qt3DRender19QRenderCaptureReply5imageEv(
    const Qt3DRender::QRenderCaptureReply *self) {
  return new QImage(self->image());
}

//  int Qt3DRender::QRenderCaptureReply::captureId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender19QRenderCaptureReply9captureIdEv(
    const Qt3DRender::QRenderCaptureReply *self) {
  return self->captureId();
}

//  bool Qt3DRender::QRenderCaptureReply::isComplete() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender19QRenderCaptureReply10isCompleteEv(
    const Qt3DRender::QRenderCaptureReply *self) {
  return self->isComplete();
}

//  bool Qt3DRender::QRenderCaptureReply::saveImage(const QString &fileName)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender19QRenderCaptureReply9saveImageERK7QString(
    const Qt3DRender::QRenderCaptureReply *self,
    const QString *fileName) {
  return self->saveImage(*fileName);
}

//  void Qt3DRender::QRenderCaptureReply::completed()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender19QRenderCaptureReply9completedEv(
    Qt3DRender::QRenderCaptureReply *self) {
  self->completed();
}

//  QRenderCaptureReplyPrivate *Qt3DRender::QRenderCaptureReply::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCaptureReplyPrivate *ritual_ZN10Qt3DRender19QRenderCaptureReply6d_funcEv(
    Qt3DRender::QRenderCaptureReply *self) {
  return self->d_func();
}

//  const QRenderCaptureReplyPrivate
//      *Qt3DRender::QRenderCaptureReply::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QRenderCaptureReplyPrivate *ritual_ZNK10Qt3DRender19QRenderCaptureReply6d_funcEv(
    const Qt3DRender::QRenderCaptureReply *self) {
  return self->d_func();
}

//  Qt3DRender::QRenderCaptureReply::QRenderCaptureReply(QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCaptureReply *ritual_ZN10Qt3DRender19QRenderCaptureReplyC1EP7QObject(
    QObject *parent) {
  return new Qt3DRender::QRenderCaptureReply(parent);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<Qt3DRender::QRenderCaptureReply *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QRenderCaptureReply *> *ritual_list_make_Qt3DRender__QRenderCaptureReply_ptr() {
  return new QList<Qt3DRender::QRenderCaptureReply *>();
}

//  void QList<Qt3DRender::QRenderCaptureReply *>::append(const
//      Qt3DRender::QRenderCaptureReply * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QRenderCaptureReply_ptr(
    QList<Qt3DRender::QRenderCaptureReply *> *self,
    Qt3DRender::QRenderCaptureReply *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DRender::QRenderCaptureReply *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QRenderCaptureReply_ptr(
    const QList<Qt3DRender::QRenderCaptureReply *> *self) {
  return self->size();
}

//  const Qt3DRender::QRenderCaptureReply *
//      &QList<Qt3DRender::QRenderCaptureReply *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCaptureReply *ritual_list_at_Qt3DRender__QRenderCaptureReply_ptr(
    const QList<Qt3DRender::QRenderCaptureReply *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DRender::QRenderCaptureReply *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QRenderCaptureReply_ptr(
    QList<Qt3DRender::QRenderCaptureReply *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DRender::QRenderCaptureReply *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QRenderCaptureReply_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QRenderCaptureReply *>>());
}

//  the QMetaSequence of QList<Qt3DRender::QRenderCaptureReply *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QRenderCaptureReply_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QRenderCaptureReply *>>());
}
