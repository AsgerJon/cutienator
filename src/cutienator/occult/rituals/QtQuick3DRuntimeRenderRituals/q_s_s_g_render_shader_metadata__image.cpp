//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p
//  .h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderShaderMetadata::Image::Image()
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Image *ritual_ZN24QSSGRenderShaderMetadata5ImageC1Ev() {
  return new QSSGRenderShaderMetadata::Image();
}

//  QSSGRenderShaderMetadata::Image::Image(const Uniform &u)
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Image *ritual_ZN24QSSGRenderShaderMetadata5ImageC1ERKNS_7UniformE(
    const QSSGRenderShaderMetadata::Uniform *u) {
  return new QSSGRenderShaderMetadata::Image(*u);
}

//  QSSGRenderShaderMetadata::Image::~Image()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderShaderMetadata5ImageD1Ev(
    QSSGRenderShaderMetadata::Image *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGRenderShaderMetadata::Image::Image(const
//      QSSGRenderShaderMetadata::Image &other)
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Image *ritual_ZN24QSSGRenderShaderMetadata5ImageC1ERKS0_(
    const QSSGRenderShaderMetadata::Image *other) {
  return new QSSGRenderShaderMetadata::Image(*other);
}

//  reads the data member QByteArray
//      QSSGRenderShaderMetadata::Image::imageType
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderShaderMetadata5Image9imageType(
    QSSGRenderShaderMetadata::Image *self) {
  return &self->imageType;
}

//  writes the data member QByteArray
//      QSSGRenderShaderMetadata::Image::imageType
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata5Image9imageType(
    QSSGRenderShaderMetadata::Image *self,
    const QByteArray *value) {
  self->imageType = *value;
}

//  reads the data member QByteArray
//      QSSGRenderShaderMetadata::Image::qualifiers
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderShaderMetadata5Image10qualifiers(
    QSSGRenderShaderMetadata::Image *self) {
  return &self->qualifiers;
}

//  writes the data member QByteArray
//      QSSGRenderShaderMetadata::Image::qualifiers
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata5Image10qualifiers(
    QSSGRenderShaderMetadata::Image *self,
    const QByteArray *value) {
  self->qualifiers = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGRenderShaderMetadata::Image>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderShaderMetadata::Image> *ritual_list_make_QSSGRenderShaderMetadata__Image() {
  return new QList<QSSGRenderShaderMetadata::Image>();
}

//  void QList<QSSGRenderShaderMetadata::Image>::append(const
//      QSSGRenderShaderMetadata::Image &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderShaderMetadata__Image(
    QList<QSSGRenderShaderMetadata::Image> *self,
    const QSSGRenderShaderMetadata::Image *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRenderShaderMetadata::Image>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderShaderMetadata__Image(
    const QList<QSSGRenderShaderMetadata::Image> *self) {
  return self->size();
}

//  const QSSGRenderShaderMetadata::Image
//      &QList<QSSGRenderShaderMetadata::Image>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Image *ritual_list_at_QSSGRenderShaderMetadata__Image(
    const QList<QSSGRenderShaderMetadata::Image> *self,
    long long index) {
  return new QSSGRenderShaderMetadata::Image(self->at(index));
}

//  QList<QSSGRenderShaderMetadata::Image>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderShaderMetadata__Image(
    QList<QSSGRenderShaderMetadata::Image> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderShaderMetadata::Image, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderShaderMetadata_Image() {
  return new QMetaType(QMetaType::fromType<QSSGRenderShaderMetadata::Image>());
}

//  the QMetaType of QList<QSSGRenderShaderMetadata::Image>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderShaderMetadata__Image() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderShaderMetadata::Image>>());
}

//  the QMetaSequence of QList<QSSGRenderShaderMetadata::Image>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderShaderMetadata__Image() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderShaderMetadata::Image>>());
}
