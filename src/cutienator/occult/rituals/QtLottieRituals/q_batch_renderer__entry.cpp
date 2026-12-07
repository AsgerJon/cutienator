//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qbatchrenderer_p.h>
#include <QtLottie/private/qlottieroot_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QBatchRenderer::Entry::Entry()
extern "C" Q_DECL_EXPORT
QBatchRenderer::Entry *ritual_ZN14QBatchRenderer5EntryC1Ev() {
  return new QBatchRenderer::Entry();
}

//  reads the data member QLottieAnimation * QBatchRenderer::Entry::animator
extern "C" Q_DECL_EXPORT
QLottieAnimation *ritual_get_14QBatchRenderer5Entry8animator(
    QBatchRenderer::Entry *self) {
  return self->animator;
}

//  writes the data member QLottieAnimation * QBatchRenderer::Entry::animator
extern "C" Q_DECL_EXPORT
void ritual_set_14QBatchRenderer5Entry8animator(
    QBatchRenderer::Entry *self,
    QLottieAnimation *value) {
  self->animator = value;
}

//  reads the data member QLottieRoot *
//      QBatchRenderer::Entry::lottieTreeBlueprint
extern "C" Q_DECL_EXPORT
QLottieRoot *ritual_get_14QBatchRenderer5Entry19lottieTreeBlueprint(
    QBatchRenderer::Entry *self) {
  return self->lottieTreeBlueprint;
}

//  writes the data member QLottieRoot *
//      QBatchRenderer::Entry::lottieTreeBlueprint
extern "C" Q_DECL_EXPORT
void ritual_set_14QBatchRenderer5Entry19lottieTreeBlueprint(
    QBatchRenderer::Entry *self,
    QLottieRoot *value) {
  self->lottieTreeBlueprint = value;
}

//  reads the data member int QBatchRenderer::Entry::startFrame
extern "C" Q_DECL_EXPORT
int ritual_get_14QBatchRenderer5Entry10startFrame(
    QBatchRenderer::Entry *self) {
  return self->startFrame;
}

//  writes the data member int QBatchRenderer::Entry::startFrame
extern "C" Q_DECL_EXPORT
void ritual_set_14QBatchRenderer5Entry10startFrame(
    QBatchRenderer::Entry *self,
    int value) {
  self->startFrame = value;
}

//  reads the data member int QBatchRenderer::Entry::endFrame
extern "C" Q_DECL_EXPORT
int ritual_get_14QBatchRenderer5Entry8endFrame(QBatchRenderer::Entry *self) {
  return self->endFrame;
}

//  writes the data member int QBatchRenderer::Entry::endFrame
extern "C" Q_DECL_EXPORT
void ritual_set_14QBatchRenderer5Entry8endFrame(
    QBatchRenderer::Entry *self,
    int value) {
  self->endFrame = value;
}

//  reads the data member int QBatchRenderer::Entry::currentFrame
extern "C" Q_DECL_EXPORT
int ritual_get_14QBatchRenderer5Entry12currentFrame(
    QBatchRenderer::Entry *self) {
  return self->currentFrame;
}

//  writes the data member int QBatchRenderer::Entry::currentFrame
extern "C" Q_DECL_EXPORT
void ritual_set_14QBatchRenderer5Entry12currentFrame(
    QBatchRenderer::Entry *self,
    int value) {
  self->currentFrame = value;
}

//  reads the data member int QBatchRenderer::Entry::animDir
extern "C" Q_DECL_EXPORT
int ritual_get_14QBatchRenderer5Entry7animDir(QBatchRenderer::Entry *self) {
  return self->animDir;
}

//  writes the data member int QBatchRenderer::Entry::animDir
extern "C" Q_DECL_EXPORT
void ritual_set_14QBatchRenderer5Entry7animDir(
    QBatchRenderer::Entry *self,
    int value) {
  self->animDir = value;
}

//  reads the data member QHash<int, QLottieRoot *>
//      QBatchRenderer::Entry::frameCache
extern "C" Q_DECL_EXPORT
QHash<int, QLottieRoot *> *ritual_get_14QBatchRenderer5Entry10frameCache(
    QBatchRenderer::Entry *self) {
  return &self->frameCache;
}

//  writes the data member QHash<int, QLottieRoot *>
//      QBatchRenderer::Entry::frameCache
extern "C" Q_DECL_EXPORT
void ritual_set_14QBatchRenderer5Entry10frameCache(
    QBatchRenderer::Entry *self,
    const QHash<int, QLottieRoot *> *value) {
  self->frameCache = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QBatchRenderer::Entry::~Entry()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBatchRenderer5EntryD1Ev(QBatchRenderer::Entry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBatchRenderer::Entry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBatchRenderer_Entry() {
  return new QMetaType(QMetaType::fromType<QBatchRenderer::Entry>());
}
