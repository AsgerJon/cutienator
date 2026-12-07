//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qgraphicsapifilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qgraphicsapifilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  Qt3DRender::GraphicsApiFilterData::GraphicsApiFilterData()
extern "C" Q_DECL_EXPORT
Qt3DRender::GraphicsApiFilterData *ritual_ZN10Qt3DRender21GraphicsApiFilterDataC1Ev() {
  return new Qt3DRender::GraphicsApiFilterData();
}

//  QString Qt3DRender::GraphicsApiFilterData::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10Qt3DRender21GraphicsApiFilterData8toStringEv(
    const Qt3DRender::GraphicsApiFilterData *self) {
  return new QString(self->toString());
}

//  bool Qt3DRender::GraphicsApiFilterData::operator==(const
//      GraphicsApiFilterData &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender21GraphicsApiFilterDataeqERKS0_(
    const Qt3DRender::GraphicsApiFilterData *self,
    const Qt3DRender::GraphicsApiFilterData *other) {
  return self->operator==(*other);
}

//  bool Qt3DRender::GraphicsApiFilterData::operator!=(const
//      GraphicsApiFilterData &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender21GraphicsApiFilterDataneERKS0_(
    const Qt3DRender::GraphicsApiFilterData *self,
    const Qt3DRender::GraphicsApiFilterData *other) {
  return self->operator!=(*other);
}

//  bool Qt3DRender::GraphicsApiFilterData::operator<(const
//      GraphicsApiFilterData &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender21GraphicsApiFilterDataltERKS0_(
    const Qt3DRender::GraphicsApiFilterData *self,
    const Qt3DRender::GraphicsApiFilterData *other) {
  return self->operator<(*other);
}

//  Qt3DRender::GraphicsApiFilterData::~GraphicsApiFilterData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender21GraphicsApiFilterDataD1Ev(
    Qt3DRender::GraphicsApiFilterData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DRender::GraphicsApiFilterData::GraphicsApiFilterData(const
//      Qt3DRender::GraphicsApiFilterData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::GraphicsApiFilterData *ritual_ZN10Qt3DRender21GraphicsApiFilterDataC1ERKS0_(
    const Qt3DRender::GraphicsApiFilterData *other) {
  return new Qt3DRender::GraphicsApiFilterData(*other);
}

//  reads the data member QGraphicsApiFilter::Api
//      Qt3DRender::GraphicsApiFilterData::m_api
extern "C" Q_DECL_EXPORT
Qt3DRender::QGraphicsApiFilter::Api ritual_get_10Qt3DRender21GraphicsApiFilterData5m_api(
    Qt3DRender::GraphicsApiFilterData *self) {
  return self->m_api;
}

//  writes the data member QGraphicsApiFilter::Api
//      Qt3DRender::GraphicsApiFilterData::m_api
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21GraphicsApiFilterData5m_api(
    Qt3DRender::GraphicsApiFilterData *self,
    Qt3DRender::QGraphicsApiFilter::Api value) {
  self->m_api = value;
}

//  reads the data member QGraphicsApiFilter::OpenGLProfile
//      Qt3DRender::GraphicsApiFilterData::m_profile
extern "C" Q_DECL_EXPORT
Qt3DRender::QGraphicsApiFilter::OpenGLProfile ritual_get_10Qt3DRender21GraphicsApiFilterData9m_profile(
    Qt3DRender::GraphicsApiFilterData *self) {
  return self->m_profile;
}

//  writes the data member QGraphicsApiFilter::OpenGLProfile
//      Qt3DRender::GraphicsApiFilterData::m_profile
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21GraphicsApiFilterData9m_profile(
    Qt3DRender::GraphicsApiFilterData *self,
    Qt3DRender::QGraphicsApiFilter::OpenGLProfile value) {
  self->m_profile = value;
}

//  reads the data member int Qt3DRender::GraphicsApiFilterData::m_minor
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender21GraphicsApiFilterData7m_minor(
    Qt3DRender::GraphicsApiFilterData *self) {
  return self->m_minor;
}

//  writes the data member int Qt3DRender::GraphicsApiFilterData::m_minor
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21GraphicsApiFilterData7m_minor(
    Qt3DRender::GraphicsApiFilterData *self,
    int value) {
  self->m_minor = value;
}

//  reads the data member int Qt3DRender::GraphicsApiFilterData::m_major
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender21GraphicsApiFilterData7m_major(
    Qt3DRender::GraphicsApiFilterData *self) {
  return self->m_major;
}

//  writes the data member int Qt3DRender::GraphicsApiFilterData::m_major
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21GraphicsApiFilterData7m_major(
    Qt3DRender::GraphicsApiFilterData *self,
    int value) {
  self->m_major = value;
}

//  reads the data member QStringList
//      Qt3DRender::GraphicsApiFilterData::m_extensions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_10Qt3DRender21GraphicsApiFilterData12m_extensions(
    Qt3DRender::GraphicsApiFilterData *self) {
  return &self->m_extensions;
}

//  writes the data member QStringList
//      Qt3DRender::GraphicsApiFilterData::m_extensions
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21GraphicsApiFilterData12m_extensions(
    Qt3DRender::GraphicsApiFilterData *self,
    const QList<QString> *value) {
  self->m_extensions = *value;
}

//  reads the data member QString Qt3DRender::GraphicsApiFilterData::m_vendor
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender21GraphicsApiFilterData8m_vendor(
    Qt3DRender::GraphicsApiFilterData *self) {
  return new QString(self->m_vendor);
}

//  writes the data member QString
//      Qt3DRender::GraphicsApiFilterData::m_vendor
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21GraphicsApiFilterData8m_vendor(
    Qt3DRender::GraphicsApiFilterData *self,
    const QString *value) {
  self->m_vendor = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::GraphicsApiFilterData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_GraphicsApiFilterData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::GraphicsApiFilterData>());
}
