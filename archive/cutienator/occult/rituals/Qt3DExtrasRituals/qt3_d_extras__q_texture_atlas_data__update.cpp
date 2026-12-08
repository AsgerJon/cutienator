//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qtextureatlas_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>

//  Qt3DExtras::QTextureAtlasData::Update::Update()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlasData::Update *ritual_ZN10Qt3DExtras17QTextureAtlasData6UpdateC1Ev() {
  return new Qt3DExtras::QTextureAtlasData::Update();
}

//  reads the data member AtlasTexture
//      Qt3DExtras::QTextureAtlasData::Update::textureInfo
extern "C" Q_DECL_EXPORT
Qt3DExtras::AtlasTexture *ritual_get_10Qt3DExtras17QTextureAtlasData6Update11textureInfo(
    Qt3DExtras::QTextureAtlasData::Update *self) {
  return &self->textureInfo;
}

//  writes the data member AtlasTexture
//      Qt3DExtras::QTextureAtlasData::Update::textureInfo
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras17QTextureAtlasData6Update11textureInfo(
    Qt3DExtras::QTextureAtlasData::Update *self,
    const Qt3DExtras::AtlasTexture *value) {
  self->textureInfo = *value;
}

//  reads the data member QImage Qt3DExtras::QTextureAtlasData::Update::image
extern "C" Q_DECL_EXPORT
QImage *ritual_get_10Qt3DExtras17QTextureAtlasData6Update5image(
    Qt3DExtras::QTextureAtlasData::Update *self) {
  return &self->image;
}

//  writes the data member QImage
//      Qt3DExtras::QTextureAtlasData::Update::image
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras17QTextureAtlasData6Update5image(
    Qt3DExtras::QTextureAtlasData::Update *self,
    const QImage *value) {
  self->image = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<Qt3DExtras::QTextureAtlasData::Update>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DExtras::QTextureAtlasData::Update> *ritual_list_make_Qt3DExtras__QTextureAtlasData__Update() {
  return new QList<Qt3DExtras::QTextureAtlasData::Update>();
}

//  void QList<Qt3DExtras::QTextureAtlasData::Update>::append(const
//      Qt3DExtras::QTextureAtlasData::Update &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DExtras__QTextureAtlasData__Update(
    QList<Qt3DExtras::QTextureAtlasData::Update> *self,
    const Qt3DExtras::QTextureAtlasData::Update *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DExtras::QTextureAtlasData::Update>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DExtras__QTextureAtlasData__Update(
    const QList<Qt3DExtras::QTextureAtlasData::Update> *self) {
  return self->size();
}

//  const Qt3DExtras::QTextureAtlasData::Update
//      &QList<Qt3DExtras::QTextureAtlasData::Update>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlasData::Update *ritual_list_at_Qt3DExtras__QTextureAtlasData__Update(
    const QList<Qt3DExtras::QTextureAtlasData::Update> *self,
    long long index) {
  return new Qt3DExtras::QTextureAtlasData::Update(self->at(index));
}

//  QList<Qt3DExtras::QTextureAtlasData::Update>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DExtras__QTextureAtlasData__Update(
    QList<Qt3DExtras::QTextureAtlasData::Update> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DExtras::QTextureAtlasData::Update::~Update()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras17QTextureAtlasData6UpdateD1Ev(
    Qt3DExtras::QTextureAtlasData::Update *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QTextureAtlasData::Update, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QTextureAtlasData_Update() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QTextureAtlasData::Update>());
}

//  the QMetaType of QList<Qt3DExtras::QTextureAtlasData::Update>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DExtras__QTextureAtlasData__Update() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DExtras::QTextureAtlasData::Update>>());
}

//  the QMetaSequence of QList<Qt3DExtras::QTextureAtlasData::Update>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DExtras__QTextureAtlasData__Update() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DExtras::QTextureAtlasData::Update>>());
}
