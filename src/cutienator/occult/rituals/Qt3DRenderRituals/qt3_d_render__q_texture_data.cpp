//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qtexturedata.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  QTextureDataPrivate is written Qt3DRender::QTextureDataPrivate in the two
//  d_func rituals, as Qt declares it. Kept as it is when the generator runs
//  again.
#include <Qt3DRender/qtexturedata.h>

//  Qt3DRender::QTextureDataPrivate *Qt3DRender::QTextureData::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureDataPrivate *ritual_ZN10Qt3DRender12QTextureData6d_funcEv(
    Qt3DRender::QTextureData *self) {
  return self->d_func();
}

//  const Qt3DRender::QTextureDataPrivate
//      *Qt3DRender::QTextureData::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QTextureDataPrivate *ritual_ZNK10Qt3DRender12QTextureData6d_funcEv(
    const Qt3DRender::QTextureData *self) {
  return self->d_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/QList>
#include <Qt3DRender/Qt3DRender>

//  Qt3DRender::QTextureData::QTextureData(const Qt3DRender::QTextureData
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureData *ritual_ZN10Qt3DRender12QTextureDataC1ERKS0_(
    const Qt3DRender::QTextureData *other) {
  return new Qt3DRender::QTextureData(*other);
}

//  a QList<Qt3DRender::QTextureImageDataPtr> a ritual of
//      Qt3DRender::QTextureData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QTextureData__QList_Qt3DRender_QTextureImageDataPtr(
    QList<Qt3DRender::QTextureImageDataPtr> *self) {
  delete self;
}
