//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qskeletonloader_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/6.12.0/Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/6.12.0/Qt3DCore/private/qskeletonloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::QSkeletonLoaderData::~QSkeletonLoaderData()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore19QSkeletonLoaderDataD1Ev(
    Qt3DCore::QSkeletonLoaderData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>

//  Qt3DCore::QSkeletonLoaderData::QSkeletonLoaderData()
extern "C" Q_DECL_EXPORT
Qt3DCore::QSkeletonLoaderData *ritual_ZN8Qt3DCore19QSkeletonLoaderDataC1Ev() {
  return new Qt3DCore::QSkeletonLoaderData();
}

//  Qt3DCore::QSkeletonLoaderData::QSkeletonLoaderData(const
//      Qt3DCore::QSkeletonLoaderData &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QSkeletonLoaderData *ritual_ZN8Qt3DCore19QSkeletonLoaderDataC1ERKS0_(
    const Qt3DCore::QSkeletonLoaderData *other) {
  return new Qt3DCore::QSkeletonLoaderData(*other);
}

//  reads the data member QUrl Qt3DCore::QSkeletonLoaderData::source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_8Qt3DCore19QSkeletonLoaderData6source(
    Qt3DCore::QSkeletonLoaderData *self) {
  return &self->source;
}

//  writes the data member QUrl Qt3DCore::QSkeletonLoaderData::source
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore19QSkeletonLoaderData6source(
    Qt3DCore::QSkeletonLoaderData *self,
    const QUrl *value) {
  self->source = *value;
}

//  reads the data member bool Qt3DCore::QSkeletonLoaderData::createJoints
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore19QSkeletonLoaderData12createJoints(
    Qt3DCore::QSkeletonLoaderData *self) {
  return self->createJoints;
}

//  writes the data member bool Qt3DCore::QSkeletonLoaderData::createJoints
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore19QSkeletonLoaderData12createJoints(
    Qt3DCore::QSkeletonLoaderData *self,
    bool value) {
  self->createJoints = value;
}
