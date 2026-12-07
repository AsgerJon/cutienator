//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhivisualizer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhivisualizer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::RhiVisualizer::DrawCall::~DrawCall()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13RhiVisualizer8DrawCallD1Ev(
    QSGBatchRenderer::RhiVisualizer::DrawCall *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSGBatchRenderer::RhiVisualizer::DrawCall::DrawCall()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer::DrawCall *ritual_ZN16QSGBatchRenderer13RhiVisualizer8DrawCallC1Ev() {
  return new QSGBatchRenderer::RhiVisualizer::DrawCall();
}

//  QSGBatchRenderer::RhiVisualizer::DrawCall::DrawCall(const
//      QSGBatchRenderer::RhiVisualizer::DrawCall &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer::DrawCall *ritual_ZN16QSGBatchRenderer13RhiVisualizer8DrawCallC1ERKS1_(
    const QSGBatchRenderer::RhiVisualizer::DrawCall *other) {
  return new QSGBatchRenderer::RhiVisualizer::DrawCall(*other);
}

//  QList<QSGBatchRenderer::RhiVisualizer::DrawCall>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGBatchRenderer::RhiVisualizer::DrawCall> *ritual_list_make_QSGBatchRenderer__RhiVisualizer__DrawCall() {
  return new QList<QSGBatchRenderer::RhiVisualizer::DrawCall>();
}

//  void QList<QSGBatchRenderer::RhiVisualizer::DrawCall>::append(const
//      QSGBatchRenderer::RhiVisualizer::DrawCall &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGBatchRenderer__RhiVisualizer__DrawCall(
    QList<QSGBatchRenderer::RhiVisualizer::DrawCall> *self,
    const QSGBatchRenderer::RhiVisualizer::DrawCall *element) {
  self->append(*element);
}

//  qsizetype QList<QSGBatchRenderer::RhiVisualizer::DrawCall>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGBatchRenderer__RhiVisualizer__DrawCall(
    const QList<QSGBatchRenderer::RhiVisualizer::DrawCall> *self) {
  return self->size();
}

//  const QSGBatchRenderer::RhiVisualizer::DrawCall
//      &QList<QSGBatchRenderer::RhiVisualizer::DrawCall>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::RhiVisualizer::DrawCall *ritual_list_at_QSGBatchRenderer__RhiVisualizer__DrawCall(
    const QList<QSGBatchRenderer::RhiVisualizer::DrawCall> *self,
    long long index) {
  return new QSGBatchRenderer::RhiVisualizer::DrawCall(self->at(index));
}

//  QList<QSGBatchRenderer::RhiVisualizer::DrawCall>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGBatchRenderer__RhiVisualizer__DrawCall(
    QList<QSGBatchRenderer::RhiVisualizer::DrawCall> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::RhiVisualizer::DrawCall, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_RhiVisualizer_DrawCall() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::RhiVisualizer::DrawCall>());
}

//  the QMetaType of QList<QSGBatchRenderer::RhiVisualizer::DrawCall>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGBatchRenderer__RhiVisualizer__DrawCall() {
  return new QMetaType(QMetaType::fromType<QList<QSGBatchRenderer::RhiVisualizer::DrawCall>>());
}

//  the QMetaSequence of QList<QSGBatchRenderer::RhiVisualizer::DrawCall>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGBatchRenderer__RhiVisualizer__DrawCall() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGBatchRenderer::RhiVisualizer::DrawCall>>());
}
