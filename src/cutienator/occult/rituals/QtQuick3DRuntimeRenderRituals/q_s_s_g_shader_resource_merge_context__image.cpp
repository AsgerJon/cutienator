//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshaderresourcemergecon
//  text_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshaderresourcemergecontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderResourceMergeContext::Image::~Image()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderResourceMergeContext5ImageD1Ev(
    QSSGShaderResourceMergeContext::Image *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGShaderResourceMergeContext::Image::Image()
extern "C" Q_DECL_EXPORT
QSSGShaderResourceMergeContext::Image *ritual_ZN30QSSGShaderResourceMergeContext5ImageC1Ev() {
  return new QSSGShaderResourceMergeContext::Image();
}

//  QSSGShaderResourceMergeContext::Image::Image(const
//      QSSGShaderResourceMergeContext::Image &other)
extern "C" Q_DECL_EXPORT
QSSGShaderResourceMergeContext::Image *ritual_ZN30QSSGShaderResourceMergeContext5ImageC1ERKS0_(
    const QSSGShaderResourceMergeContext::Image *other) {
  return new QSSGShaderResourceMergeContext::Image(*other);
}

//  reads the data member QByteArray
//      QSSGShaderResourceMergeContext::Image::imgType
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_30QSSGShaderResourceMergeContext5Image7imgType(
    QSSGShaderResourceMergeContext::Image *self) {
  return &self->imgType;
}

//  writes the data member QByteArray
//      QSSGShaderResourceMergeContext::Image::imgType
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext5Image7imgType(
    QSSGShaderResourceMergeContext::Image *self,
    const QByteArray *value) {
  self->imgType = *value;
}

//  reads the data member QByteArray
//      QSSGShaderResourceMergeContext::Image::qualifiers
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_30QSSGShaderResourceMergeContext5Image10qualifiers(
    QSSGShaderResourceMergeContext::Image *self) {
  return &self->qualifiers;
}

//  writes the data member QByteArray
//      QSSGShaderResourceMergeContext::Image::qualifiers
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext5Image10qualifiers(
    QSSGShaderResourceMergeContext::Image *self,
    const QByteArray *value) {
  self->qualifiers = *value;
}
