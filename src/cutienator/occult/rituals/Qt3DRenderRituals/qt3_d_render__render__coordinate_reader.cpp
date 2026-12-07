//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/trianglesvisitor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/trianglesvisitor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::CoordinateReader::CoordinateReader(NodeManagers
//      *manager)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::CoordinateReader *ritual_ZN10Qt3DRender6Render16CoordinateReaderC1EPNS0_12NodeManagersE(
    Qt3DRender::Render::NodeManagers *manager) {
  return new Qt3DRender::Render::CoordinateReader(manager);
}

//  Qt3DRender::Render::CoordinateReader::~CoordinateReader()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16CoordinateReaderD1Ev(
    Qt3DRender::Render::CoordinateReader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/bufferutils_p.h>

//  Qt3DRender::Render::CoordinateReader::CoordinateReader(const
//      Qt3DRender::Render::CoordinateReader &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::CoordinateReader *ritual_ZN10Qt3DRender6Render16CoordinateReaderC1ERKS1_(
    const Qt3DRender::Render::CoordinateReader *other) {
  return new Qt3DRender::Render::CoordinateReader(*other);
}

//  reads the data member NodeManagers *
//      Qt3DRender::Render::CoordinateReader::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::NodeManagers *ritual_get_10Qt3DRender6Render16CoordinateReader9m_manager(
    Qt3DRender::Render::CoordinateReader *self) {
  return self->m_manager;
}

//  writes the data member NodeManagers *
//      Qt3DRender::Render::CoordinateReader::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16CoordinateReader9m_manager(
    Qt3DRender::Render::CoordinateReader *self,
    Qt3DRender::Render::NodeManagers *value) {
  self->m_manager = value;
}

//  reads the data member Attribute *
//      Qt3DRender::Render::CoordinateReader::m_attribute
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Attribute *ritual_get_10Qt3DRender6Render16CoordinateReader11m_attribute(
    Qt3DRender::Render::CoordinateReader *self) {
  return self->m_attribute;
}

//  writes the data member Attribute *
//      Qt3DRender::Render::CoordinateReader::m_attribute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16CoordinateReader11m_attribute(
    Qt3DRender::Render::CoordinateReader *self,
    Qt3DRender::Render::Attribute *value) {
  self->m_attribute = value;
}

//  reads the data member Buffer *
//      Qt3DRender::Render::CoordinateReader::m_buffer
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Buffer *ritual_get_10Qt3DRender6Render16CoordinateReader8m_buffer(
    Qt3DRender::Render::CoordinateReader *self) {
  return self->m_buffer;
}

//  writes the data member Buffer *
//      Qt3DRender::Render::CoordinateReader::m_buffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16CoordinateReader8m_buffer(
    Qt3DRender::Render::CoordinateReader *self,
    Qt3DRender::Render::Buffer *value) {
  self->m_buffer = value;
}

//  reads the data member BufferInfo
//      Qt3DRender::Render::CoordinateReader::m_bufferInfo
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BufferInfo *ritual_get_10Qt3DRender6Render16CoordinateReader12m_bufferInfo(
    Qt3DRender::Render::CoordinateReader *self) {
  return &self->m_bufferInfo;
}

//  writes the data member BufferInfo
//      Qt3DRender::Render::CoordinateReader::m_bufferInfo
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16CoordinateReader12m_bufferInfo(
    Qt3DRender::Render::CoordinateReader *self,
    const Qt3DRender::Render::BufferInfo *value) {
  self->m_bufferInfo = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>

//  bool Qt3DRender::Render::CoordinateReader::setGeometry(const
//      GeometryRenderer *renderer, const QString &attributeName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render16CoordinateReader11setGeometryEPKNS0_16GeometryRendererERK7QString(
    Qt3DRender::Render::CoordinateReader *self,
    const Qt3DRender::Render::GeometryRenderer *renderer,
    const QString *attributeName) {
  return self->setGeometry(renderer, *attributeName);
}

//  Vector4D Qt3DRender::Render::CoordinateReader::getCoordinate(uint
//      vertexIndex)
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZN10Qt3DRender6Render16CoordinateReader13getCoordinateEj(
    Qt3DRender::Render::CoordinateReader *self,
    uint vertexIndex) {
  return new QVector4D([](const auto &value) -> QVector4D {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(value)>, QVector4D>) {
      return value;
    } else {
      return value.toQVector4D();
    }
  }(self->getCoordinate(vertexIndex)));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::CoordinateReader, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_CoordinateReader() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::CoordinateReader>());
}
